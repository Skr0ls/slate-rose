// Only the markup used by the board needs types for the editor preview.
declare namespace JSX {
  interface ElementChildrenAttribute {
    children: unknown;
  }

  interface IntrinsicElements {
    section: { "aria-label": string; children: unknown };
    article: { key: string; children: unknown };
    h1: { children: string };
    h2: { children: string };
    time: { children: string };
    span: { children: unknown };
    strong: { children: string };
  }
}
