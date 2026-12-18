import { departures, type Departure } from "./departures";

function statusLabel(train: Departure): string {
  const { delayMinutes } = train;

  if (delayMinutes === 0) return "On time";
  if (delayMinutes >= 15) return "Disrupted";

  return `Delayed by ${delayMinutes} min`;
}

export function DepartureBoard() {
  return (
    <section aria-label="Northline departures">
      <h1>Next departures</h1>
      {departures.map((train) => (
        <article key={train.number}>
          <time>{train.expected}</time>
          <h2>{train.destination}</h2>
          <span>Platform {train.platform}</span>
          <strong>{statusLabel(train)}</strong>
        </article>
      ))}
    </section>
  );
}
