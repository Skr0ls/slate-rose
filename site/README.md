# Slate Rose landing page

Use Node.js 22.23.4 or newer and npm 9.6.5 or newer. From the repository root run

```sh
cd site
npm ci
npm run dev
```

Run `npm run build` in `site/` to produce the static site in `site/dist/`.
Use `npm run preview` to serve that build locally. The source imports artwork
and native screenshots from the repository. Only the output directory is
needed to serve the page at the root of a site.

The gallery uses the [Northline captures](../fixtures/northline/README.md).
Editor marks come from [Visual Studio Code](https://code.visualstudio.com/brand),
[JetBrains](https://resources.jetbrains.com/storage/logos/web/jetbrains/jetbrains.svg)
and [Zed](https://zed.dev/brand). The JetBrains and Zed SVGs use the symbol
from each lockup without the accompanying text.
