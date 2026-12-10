export function slots(open: number, close: number): number[] {
  const out: number[] = [];
  for (let hour = open; hour < close; hour++) out.push(hour);
  return out;
}
