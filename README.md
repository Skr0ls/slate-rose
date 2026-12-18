# ![Slate Rose](docs/images/slate-rose.svg)

Slate Rose is a dark theme for VS Code, JetBrains IDEs, and Zed.

[Preview Slate Rose on the website](https://skr0ls.github.io/slate-rose/).

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=skr0ls.slate-rose"><img src="docs/images/vscode.svg" alt="Install Slate Rose from the VS Code Marketplace" width="32%"></a>
  <a href="https://plugins.jetbrains.com/plugin/36300-slate-rose"><img src="docs/images/jetbrains.svg" alt="Install Slate Rose from the JetBrains Marketplace" width="32%"></a>
  <a href="packages/zed/README.md#local-installation"><img src="docs/images/zed.svg" alt="Install Slate Rose locally in Zed" width="32%"></a>
</p>

![Slate Rose showing Kotlin code in IntelliJ IDEA](previews/jetbrains/marketplace/intellij-kotlin.png)

The [palette](palette/colors.json) pairs sand types with blue functions and
rose fields on a graphite background. Declarations use lilac, control flow
uses coral, and strings use green. Exact colors depend on the editor and
language provider.

## Installation

For manual installation, download the package for your editor from
[GitHub Releases](https://github.com/Skr0ls/slate-rose/releases).

- **VS Code** — Use the [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=skr0ls.slate-rose)
  or [install from VSIX](packages/vscode/README.md#installation) with `slate-rose.vsix`.
- **JetBrains IDEs** — Use the [JetBrains Marketplace](https://plugins.jetbrains.com/plugin/36300-slate-rose)
  or [install from disk](packages/jetbrains/README.md) with `slate-rose-jetbrains.jar`.
  The guide also covers importing just the editor scheme.
- **Zed** — Extract `slate-rose-zed.zip` and
  [install it as a development extension](packages/zed/README.md#local-installation).

For development builds, sign in to GitHub and download
`slate-rose-release-assets` from a successful theme build in the
[Quality workflow run](https://github.com/Skr0ls/slate-rose/actions/workflows/quality.yml).

## Development

The approved colors live in [palette](palette/). The Python
[generators](generators/) build the host-specific files in [packages](packages/).
[Fixtures](fixtures/) and [review evidence](previews/README.md) document examples
and observed editor behavior. See [Contributing](CONTRIBUTING.md) for development commands,
[GitHub Issues](https://github.com/Skr0ls/slate-rose/issues) for the backlog, and the
[release guide](docs/releasing.md) for preparing a GitHub Release.

The [design baseline](docs/design-baseline.md) describes the palette roles and
host design. The [VS Code mappings](docs/vscode-mappings.md) and
[terminal notes](docs/vscode-terminal.md) record host-specific limits.

## License

Slate Rose is licensed under the [MIT License](LICENSE).
