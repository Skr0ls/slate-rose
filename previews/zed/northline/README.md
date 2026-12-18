# Northline in Zed

Website candidate for [#61](https://github.com/Skr0ls/slate-rose/issues/61).

![Zed in Slate Rose with Rust telemetry for train NL204, the position field highlighted, and the Northline project tree on the right.](telemetry.png)

## Reproduce the frame

1. Open a copy of [Northline](../../../fixtures/northline/) in Zed 1.33.0
   on macOS. Select Slate Rose 0.1.0 with the updated panel and tab colors.
   The isolated profile loaded [slate-rose.json](../../../packages/zed/themes/slate-rose.json)
   with Git blob ID `cc878b254063`.
   The test profile used Menlo at 16 px, a 1.5 line height, and built-in
   Rust syntax highlighting with the language server disabled.
2. Dock the project panel on the right at 262 logical pixels. Expand
   `crates/telemetry` and open [telemetry.rs](../../../fixtures/northline/crates/telemetry/telemetry.rs)
   as the only tab. The fixture has Git blob ID `eae584897bcf`.
3. Keep the breadcrumbs visible and hide the minimap and terminal.
   Place line 8 at the top and the caret at line 17, column 24.
   Keep the window in focus so the blue caret is visible.

The supplied 3164 × 2070 macOS screenshot includes a window shadow. The
stored PNG retains the 2940 × 1846 window (1470 × 923 logical pixels at 2×)
at x = 112, y = 76 in the original image, including its title bar and
Display P3 profile. The window is slightly
larger than the VS Code and IDEA captures. Preserve its aspect ratio.

## Hero crop

Use **x = 48, y = 534, width = 1088, height = 732** in pixels from the top
left of the stored PNG. This taller crop keeps the active line in the
`Telemetry` definition and the entire NL204 initializer in view (lines 15–29).

Suggested alt text is “Rust telemetry for train NL204 with the position
field highlighted and a seven-minute delay.”

## Workbench checks

These observations come from a separate session with the same theme file.

- A case-insensitive search for `position` found nine matches. The active
  match had a stronger blue background than the other matches.
- Word completion for `pos` offered `position` and `Position` with a blue
  selection row. This check did not cover Rust language server suggestions.
- A temporary Git repository showed green additions, blue changes and rose
  deletions in the gutter and Git panel. The split diff highlighted changed
  words within lines. Its file headers still appeared nearly black.
- The integrated terminal displayed the NL204 report and both rows of
  ANSI swatches (30–37 and 90–97). The darkest background swatch was
  close to the terminal background.
