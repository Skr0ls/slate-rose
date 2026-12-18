# Northline

Copy this directory to a folder named **Northline** and open it in each editor.
The three independent examples share fictional data for train NL204 to Bergen,
departing from platform 4 at 18:54 after a seven-minute delay.

| Editor | File | Scene |
| --- | --- | --- |
| VS Code | [DepartureBoard.tsx](apps/departure-board/DepartureBoard.tsx) | Render destination, platform, departure time, and delay. |
| IntelliJ IDEA | [TimetableService.kt](services/timetable/TimetableService.kt) | Calculate the expected departure and classify the delay. |
| Zed | [telemetry.rs](crates/telemetry/telemetry.rs) | Validate the train's position and report the delay. |

See the [VS Code departure board](../../previews/vscode/northline/README.md),
[IntelliJ IDEA timetable](../../previews/jetbrains/northline/README.md),
and [Zed telemetry](../../previews/zed/northline/README.md)
for the capture settings and crop bounds.

## Local checks

Run from this directory with TypeScript, Kotlin/JVM, a JDK, and Rust installed.
The board uses local JSX declarations for type checking only. It has no browser
runtime. Kotlin and Rust run without a server or network access.

```sh
out=$(mktemp -d)
tsc --project apps/departure-board
kotlinc services/timetable/TimetableService.kt -include-runtime -d "$out/timetable.jar"
java -jar "$out/timetable.jar"
rustc --test crates/telemetry/telemetry.rs -o "$out/check-telemetry"
"$out/check-telemetry"
rustc crates/telemetry/telemetry.rs -o "$out/telemetry"
"$out/telemetry"
```
