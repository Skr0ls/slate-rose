import board from '../../previews/vscode/northline/departure-board.png';
import timetable from '../../previews/jetbrains/northline/timetable.png';
import telemetry from '../../previews/zed/northline/telemetry.png';
import vscode from './icons/vscode.svg?url';
import jetbrains from './icons/jetbrains.svg?url';
import zed from './icons/zed.svg?url';
import vsCard from '../../docs/images/vscode.svg?url';
import jbCard from '../../docs/images/jetbrains.svg?url';
import zedCard from '../../docs/images/zed.svg?url';

export const repo = 'https://github.com/Skr0ls/slate-rose';

// Crop coordinates are measured from the top left of each Northline PNG.
export const editors = [
  {
    name: 'VS Code',
    icon: vscode,
    artwork: vsCard,
    accent: '#E28DA4',
    href: 'https://marketplace.visualstudio.com/items?itemName=skr0ls.slate-rose',
    file: 'DepartureBoard.tsx',
    image: board,
    crop: { x: 560, y: 778, width: 1088, height: 540 },
    alt: 'VS Code showing the Northline departure board in TSX alongside the timetable data.',
  },
  {
    name: 'JetBrains',
    icon: jetbrains,
    artwork: jbCard,
    accent: '#CAA1DE',
    href: 'https://plugins.jetbrains.com/plugin/36300-slate-rose',
    file: 'TimetableService.kt',
    image: timetable,
    crop: { x: 988, y: 396, width: 1160, height: 504 },
    alt: 'IntelliJ IDEA showing the Kotlin delay rules and the expected departure time for NL204.',
  },
  {
    name: 'Zed',
    icon: zed,
    artwork: zedCard,
    accent: '#8CC6F1',
    href: repo + '/blob/main/packages/zed/README.md#local-installation',
    file: 'telemetry.rs',
    image: telemetry,
    crop: { x: 48, y: 534, width: 1088, height: 732 },
    alt: 'Zed showing Rust telemetry for train NL204 with the position field highlighted.',
  },
] as const;
