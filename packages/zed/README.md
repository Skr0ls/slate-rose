# Slate Rose for Zed

Slate Rose is a dark editor theme generated from the shared
[palette](https://github.com/Skr0ls/slate-rose/blob/dev/palette/colors.json). The package contains a theme manifest,
one generated theme, and the MIT notice.

## Local installation

Choose a package source:

- From a source checkout, run `python -m generators check zed` at the
  repository root and use its `packages/zed` directory.
- From [GitHub Releases](https://github.com/Skr0ls/slate-rose/releases), use
  `slate-rose-zed.zip`. The same ZIP is in the
  `slate-rose-release-assets` workflow artifact.
- Download the `slate-rose-zed` artifact from a successful Quality workflow
  run on [GitHub Actions](https://github.com/Skr0ls/slate-rose/actions/workflows/quality.yml).
  GitHub requires sign-in to download artifacts; see its
  [artifact download documentation](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).

Extract downloads to a stable directory, since the development extension
installation references that directory.

In Zed, run **zed: install dev extension** from the command palette and select
the package directory. Run **theme selector: toggle** and choose **Slate Rose**.

After a palette mapping change, run `python -m generators build zed` from the
repository root and reload the development extension if needed. The
[Zed extension development guide](https://zed.dev/docs/extensions/developing-extensions#developing-an-extension-locally)
describes local installation.

## Scope and verification

| Area | Slate Rose coverage |
| --- | --- |
| Tabs and panels | Editor-colored active tabs, graphite tab bars and panels, and accent focus borders. |
| Completion and search | Elevated popovers, selection-colored list rows, and accent overlays for passive and active matches. The terminal uses the shared passive search color. |
| Git and diff | Green additions, blue modifications, and rose removals. Zed derives line diff highlights from the Git status colors in 1.28.1. Word diff overlays use the corresponding palette colors. |
| Diagnostics | Error rose, amber warnings, accent information, and muted hints. Zed supplies diagnostic backgrounds and borders. |
| Terminal | Editor background and foreground, all sixteen colors from the [approved ANSI palette](https://github.com/Skr0ls/slate-rose/blob/dev/palette/terminal.json), and the shared local-player cursor and selection. Dim ANSI values and terminal contrast adjustment follow Zed defaults and user settings. |
| Editor syntax | Documented [Tree-sitter captures](https://zed.dev/docs/extensions/languages#syntax-highlighting) for roles including types, functions, properties, and strings. Capture coverage depends on the language grammar, and a shared `keyword` capture cannot distinguish declarations from flow control. |

The published [v0.2.0 schema](https://zed.dev/schema/themes/v0.2.0.json) validates
this package. The published schema permits additional style keys. The Zed 1.28.1
[style definitions](https://github.com/zed-industries/zed/blob/v1.28.1/crates/settings_content/src/theme.rs)
and [style conversion](https://github.com/zed-industries/zed/blob/v1.28.1/crates/theme_settings/src/schema.rs)
confirm the active search and word diff keys. Zed provides the default
styles for additional features such as collaborative participants.

The initial editor package installed as a development extension in Zed 1.28.1
on macOS. In an isolated profile, Slate Rose appeared in the selector and
rendered the [TypeScript fixture](https://github.com/Skr0ls/slate-rose/blob/dev/fixtures/showcase.ts)
with sand types, blue functions, rose property access, and green strings. The
sampled declaration and control words were lilac through the common keyword
style.

An isolated Zed 1.33.0 session on macOS showed the updated tabs and panels,
active and passive search matches, word completion, Git changes, split diffs
and all sixteen terminal colors. Diff file headers remained nearly black.
Language server completion and diagnostic popovers still need native review.
