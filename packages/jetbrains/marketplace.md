# JetBrains Marketplace submission

| Field | Value |
| --- | --- |
| Name | Slate Rose |
| Plugin ID | `com.github.skr0ls.slaterose` |
| Version | `0.1.2` |
| Vendor | `Skr0ls` |
| Channel | Stable |
| Pricing | Free |
| Tags | Select the relevant theme tag offered by the upload form |
| Source | https://github.com/Skr0ls/slate-rose |
| License | [MIT](https://github.com/Skr0ls/slate-rose/blob/main/LICENSE) |
| Support | [GitHub Issues](https://github.com/Skr0ls/slate-rose/issues) |

## Description

Slate Rose is a dark theme for JetBrains IDEs. It pairs graphite editor
surfaces with sand types, blue functions, rose fields, lilac declarations,
and green strings. The theme styles the Islands Dark window frame, tool
windows, tabs, and status bar. The integrated terminal uses matching
foreground, background, and ANSI colors.

Select **Slate Rose** under **Settings → Appearance & Behavior → Appearance**
after installing. Exact syntax colors depend on the IDE and language plugin.

## Change notes

Apply Slate Rose foreground, background, and ANSI colors to the Reworked
and Classic terminals.

## Screenshots

Use these three 1280 × 800 PNGs for the Slate Rose 0.1.2 gallery, in order:

1. [IntelliJ IDEA with Kotlin](../../previews/jetbrains/marketplace/intellij-kotlin.png):
   editor, project tree, and tabs.
2. [Rider with C#](../../previews/jetbrains/marketplace/rider-csharp.png):
   solution tree, tabs, and a type tooltip in the editor.
3. [IntelliJ IDEA terminal palette](../../previews/jetbrains/marketplace/terminal.png):
   editor and terminal together, including all 16 ANSI swatches.

The earlier [Kotlin editor close-up](../../previews/jetbrains/marketplace/editor.png)
remains a supplementary reference.

The local IntelliJ IDEA 2026.3 check covered the default text color,
background, and all 16 ANSI swatches in both terminal engines.
Plugin Verifier 1.411 reported compatibility with IntelliJ IDEA
`IU-263.7307.200` and Rider `RD-263.7307.325`.

## Maintainer handoff

For a gallery-only refresh, update the screenshots on the existing Marketplace
listing. A new plugin upload is not part of this refresh.

For a plugin update, build or check `dist/slate-rose-jetbrains.jar` using the
[package guide](README.md).

1. Open the [Slate Rose listing](https://plugins.jetbrains.com/plugin/36300-slate-rose)
   as the `Skr0ls` Vendor and select
   **Upload Update**. Upload the verified JAR to the default Stable channel.
2. Update the listing description and screenshots.
3. After approval, update Slate Rose from Marketplace and check the terminal
   with Slate Rose selected in Appearance settings.

## Future updates

The [plugin upload API](https://plugins.jetbrains.com/docs/marketplace/plugin-upload.html)
uses a permanent Marketplace token from **My Tokens**. OIDC trusted publishing
is tracked in [MP-8671](https://youtrack.jetbrains.com/issue/MP-8671).

| API field | Value |
| --- | --- |
| `pluginXmlId` | `com.github.skr0ls.slaterose` |
| `file` | Verified `slate-rose-jetbrains.jar` |
| `channel` | Omit or leave empty for Stable |
