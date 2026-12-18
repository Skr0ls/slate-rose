"""Checks for the Zed theme and extension package."""

import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

from generators.palette import load_palette, load_terminal_palette
from generators.zed import EDITOR, SYNTAX, render_theme

ROOT = Path(__file__).resolve().parent.parent


class ZedThemeTests(unittest.TestCase):
    def test_theme_shape_mappings_and_determinism(self) -> None:
        palette = load_palette(ROOT / "palette/colors.json")
        terminal = load_terminal_palette(ROOT / "palette/terminal.json")
        rendered = render_theme(palette, terminal)
        self.assertEqual(rendered, render_theme(palette, terminal))
        self.assertEqual(
            rendered, (ROOT / "packages/zed/themes/slate-rose.json").read_text()
        )
        theme = json.loads(rendered)
        self.assertEqual(theme["$schema"], "https://zed.dev/schema/themes/v0.2.0.json")
        self.assertEqual((theme["name"], theme["author"]), (palette.name, "Skr0ls"))
        self.assertEqual(len(theme["themes"]), 1)
        variant = theme["themes"][0]
        self.assertEqual(
            (variant["name"], variant["appearance"]), (palette.name, "dark")
        )
        style = variant["style"]
        self.assertEqual(style["editor.background"], palette.colors["bg"])
        self.assertEqual(
            style["syntax"]["type.builtin"], {"color": palette.colors["primitive"]}
        )
        self.assertEqual(
            style["syntax"]["keyword"], {"color": palette.colors["keyword"]}
        )
        self.assertEqual(
            {key: style[key] for key in EDITOR},
            {key: palette.colors[token] for key, token in EDITOR.items()},
        )
        self.assertEqual(
            style["syntax"],
            {key: {"color": palette.colors[token]} for key, token in SYNTAX.items()},
        )

        colors = palette.colors
        expected_workbench = {
            "tab.active_background": colors["bg"],
            "tab.inactive_background": colors["surface"],
            "panel.background": colors["surface"],
            "panel.focused_border": colors["accent"],
            "elevated_surface.background": colors["surface2"],
            "ghost_element.selected": colors["selection"],
            "search.match_background": colors["accent"] + "1A",
            "search.active_match_background": colors["accent"] + "33",
            "created": colors["string"],
            "modified": colors["func"],
            "deleted": colors["error"],
            "version_control.word_added": colors["string"] + "33",
            "version_control.word_deleted": colors["error"] + "33",
            "error": colors["error"],
            "warning": colors["warning"],
            "info": colors["accent"],
            "hint": colors["muted"],
            "terminal.background": colors["bg"],
            "terminal.ansi.background": colors["bg"],
            "terminal.foreground": colors["fg"],
            "players": [{"cursor": colors["accent"], "selection": colors["selection"]}],
        }
        self.assertEqual(
            {key: style[key] for key in expected_workbench}, expected_workbench
        )
        self.assertEqual(
            {
                key: value
                for key, value in style.items()
                if key.startswith("terminal.ansi.")
            },
            {
                "terminal.ansi.background": colors["bg"],
                **{
                    f"terminal.ansi.{token}": color
                    for token, color in terminal.colors.items()
                },
            },
        )

    def test_package_metadata_and_license(self) -> None:
        package = ROOT / "packages/zed"
        manifest = tomllib.loads((package / "extension.toml").read_text())
        self.assertEqual(manifest["id"], "slate-rose-theme")
        self.assertEqual(manifest["version"], "0.1.0")
        self.assertEqual(manifest["schema_version"], 1)
        self.assertEqual(manifest["authors"], ["Skr0ls"])
        self.assertEqual(manifest["repository"], "https://github.com/Skr0ls/slate-rose")
        self.assertEqual(
            (package / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes()
        )

    def test_cli_build_check_missing_and_stale(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "theme.json"

            def run(command: str, *options: str) -> subprocess.CompletedProcess[str]:
                return subprocess.run(
                    [
                        sys.executable,
                        "-m",
                        "generators",
                        command,
                        "zed",
                        "--output",
                        str(output),
                        *options,
                    ],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    check=False,
                )

            self.assertNotEqual(run("check").returncode, 0)
            self.assertEqual(run("build").returncode, 0)
            self.assertEqual(run("check").returncode, 0)
            output.write_text("stale")
            result = run("check")
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("stale", result.stderr)

            terminal = Path(directory) / "terminal.json"
            custom_palette = json.loads((ROOT / "palette/terminal.json").read_text())
            custom_palette["colors"]["bright_cyan"] = "#123456"
            terminal.write_text(json.dumps(custom_palette))
            self.assertEqual(
                run("build", "--terminal-palette", str(terminal)).returncode, 0
            )
            custom_theme = json.loads(output.read_text())
            self.assertEqual(
                custom_theme["themes"][0]["style"]["terminal.ansi.bright_cyan"],
                "#123456",
            )
            self.assertEqual(
                run("check", "--terminal-palette", str(terminal)).returncode, 0
            )
            self.assertNotEqual(run("check").returncode, 0)


if __name__ == "__main__":
    unittest.main()
