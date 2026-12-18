export interface Departure {
  number: string;
  destination: string;
  platform: number;
  expected: string;
  delayMinutes: number;
}

export const departures: Departure[] = [
  {
    number: "NL204",
    destination: "Bergen",
    platform: 4,
    expected: "18:54",
    delayMinutes: 7,
  },
  {
    number: "NL318",
    destination: "Oslo",
    platform: 2,
    expected: "19:10",
    delayMinutes: 0,
  },
];
