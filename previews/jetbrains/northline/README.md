# Northline in IntelliJ IDEA

Website candidate for [#61](https://github.com/Skr0ls/slate-rose/issues/61).

![IntelliJ IDEA in Slate Rose with the Train structure, Kotlin delay rules, and the Run output for NL204 to Bergen at 18:54.](timetable.png)

## Reproduce the frame

1. Use IntelliJ IDEA 2026.3.1 on macOS with the bundled Kotlin plugin and JBR
   25. Select Slate Rose 0.1.2 for both the IDE theme and editor color scheme.
   Use Menlo Regular at 16 px and a measured 24 px line height.
2. Open a copy of [Northline](../../../fixtures/northline/) as a Kotlin/JVM
   project. Mark `services/timetable` as a source root and include the Kotlin
   standard library. The captured [TimetableService.kt](../../../fixtures/northline/services/timetable/TimetableService.kt)
   has Git blob ID `e6df0cca3b3a`.
3. Use a 1440 × 900 logical window at 2× scale. Replace Project with Structure
   on the left, expand `Train`, and leave about 446 px for the panel. Keep
   sticky lines enabled and turn off inlay hints. Scroll until line 10 sits
   below the sticky class declaration. Place the caret at line 18, column 9.
4. Compile the fixture with `kotlinc services/timetable/TimetableService.kt -include-runtime -d northline.jar`.
   Run `java -jar northline.jar` in the output directory. Dock Run at the
   bottom with its top edge near y = 665. Confirm the output shows platform
   4, a delay, and an expected departure of 18:54.

The 2880 × 1800 PNG comes from the IDE's Swing root pane at 2×. A temporary
local helper connected the process to the Run console and captured the pane.
Native macOS window controls are outside this surface.

## Hero crop

Crop **x = 988, y = 396, width = 1160, height = 504** in source pixels from
the top left. Lines 14–23 show the expected time and all three delay states.
At 390 px wide the longest expression fits, with small text. Offer zoom.

Suggested alt text is “Kotlin calculates the expected departure and chooses
On time, Delayed, or Disrupted based on the delay in minutes.”
