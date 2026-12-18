# Northline in VS Code

Website pilot for [#61](https://github.com/Skr0ls/slate-rose/issues/61).
The approved two-column composition pairs the board with its data.

![Slate Rose in VS Code with the Northline departure board on the left and train times for Bergen and Oslo on the right.](departure-board.png)

## Reproduce the frame

1. Copy the [Northline fixtures](../../../fixtures/northline/) to a folder
   named `Northline`. Use a clean VS Code 1.151.0 profile on macOS with Slate
   Rose 0.3.1 and the built-in TypeScript and JavaScript language features.
2. Set the workbench to 1440 × 900 logical pixels at 2× scale. Use Menlo
   Regular at 16 px with a 24 px line height and 12 px top padding. Hide the
   minimap, breadcrumbs, secondary sidebar, and code action lightbulb.
3. Expand all three project folders in Explorer. Position the Explorer divider
   at x = 260 and the editor divider at x = 934 in logical pixels.
4. Open `DepartureBoard.tsx` on the left and `departures.ts` on the right.
   Keep both files scrolled to the top. Click line 14 on the right, then
   line 16, column 7 on the left. Use a solid caret and full-line highlighting.
5. Let TypeScript finish loading and dismiss overlays. The source PNG is the
   full Electron workbench surface captured at 2880 × 1800, without OS window
   controls or shadows.

The captured Git blobs are `7da0482098a8` for `DepartureBoard.tsx` and
`4ff7d93ee6ce` for `departures.ts`.

## Hero crop

Use the source PNG at **x = 560, y = 778, width = 1088, height = 540**,
measured in pixels from the top left. This keeps lines 14–24 together with
the active line on `departures.map`. At 390 px wide the full markup fits,
though the type is small. Keep the full image available for zooming.

Suggested alt text for the crop is “Northline TSX showing how each departure
displays its time, destination, platform, and delay in Slate Rose.”
