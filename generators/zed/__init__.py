"""Render the Zed theme from the validated palettes."""

import json

from ..palette import Palette

EDITOR = {
    "editor.background": "bg",
    "editor.foreground": "fg",
    "editor.gutter.background": "bg",
    "editor.line_number": "muted",
    "editor.active_line_number": "fg",
    "editor.active_line.background": "surface",
}
WORKBENCH = {
    "background": "bg",
    "surface.background": "surface",
    "elevated_surface.background": "surface2",
    "border": "surface2",
    "border.variant": "surface2",
    "border.focused": "accent",
    "border.selected": "accent",
    "text": "fg",
    "text.accent": "accent",
    "text.muted": "muted",
    "text.disabled": "muted",
    "text.placeholder": "muted",
    "icon": "fg",
    "icon.accent": "accent",
    "icon.muted": "muted",
    "icon.disabled": "muted",
    "icon.placeholder": "muted",
    "element.background": "surface2",
    "element.hover": "surface2",
    "element.selected": "selection",
    "ghost_element.hover": "surface2",
    "ghost_element.selected": "selection",
    "title_bar.background": "bg",
    "title_bar.inactive_background": "bg",
    "status_bar.background": "surface",
    "toolbar.background": "surface",
    "tab_bar.background": "surface",
    "tab.active_background": "bg",
    "tab.inactive_background": "surface",
    "panel.background": "surface",
    "panel.focused_border": "accent",
    "pane.focused_border": "accent",
    "pane_group.border": "surface2",
    "created": "string",
    "modified": "func",
    "deleted": "error",
    "error": "error",
    "warning": "warning",
    "info": "accent",
    "hint": "muted",
    "terminal.background": "bg",
    "terminal.ansi.background": "bg",
    "terminal.foreground": "fg",
}
OVERLAYS: dict[str, tuple[str, str]] = {
    "search.match_background": ("accent", "1A"),
    "search.active_match_background": ("accent", "33"),
    "editor.document_highlight.read_background": ("accent", "1A"),
    "editor.document_highlight.write_background": ("accent", "1A"),
    "version_control.word_added": ("string", "33"),
    "version_control.word_deleted": ("error", "33"),
    "scrollbar.thumb.background": ("muted", "33"),
    "scrollbar.thumb.hover_background": ("muted", "55"),
}
SYNTAX = {
    "attribute": "attribute",
    "comment": "muted",
    "comment.doc": "muted",
    "constant": "constant",
    "constructor": "func",
    "function": "func",
    "keyword": "keyword",
    "number": "number",
    "operator": "operator",
    "property": "property",
    "punctuation": "fg",
    "string": "string",
    "type": "type",
    "type.builtin": "primitive",
    "variable": "variable",
    "variable.parameter": "parameter",
}


def render_theme(palette: Palette, terminal: Palette) -> str:
    """Render deterministic JSON without touching the filesystem."""
    colors = palette.colors
    theme = {
        "$schema": "https://zed.dev/schema/themes/v0.2.0.json",
        "name": palette.name,
        "author": "Skr0ls",
        "themes": [
            {
                "name": palette.name,
                "appearance": "dark",
                "style": {
                    **{key: colors[token] for key, token in EDITOR.items()},
                    **{key: colors[token] for key, token in WORKBENCH.items()},
                    **{
                        key: colors[token] + alpha
                        for key, (token, alpha) in OVERLAYS.items()
                    },
                    **{
                        f"terminal.ansi.{token}": color
                        for token, color in terminal.colors.items()
                    },
                    "players": [
                        {"cursor": colors["accent"], "selection": colors["selection"]}
                    ],
                    "syntax": {
                        key: {"color": colors[token]} for key, token in SYNTAX.items()
                    },
                },
            }
        ],
    }
    return json.dumps(theme, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
