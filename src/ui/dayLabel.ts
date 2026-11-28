// The "Day X" label (PRD glossary → Day counter; EXPERIENCE → `{day}` and
// Day 30: "never shows Day 31", "before/after boxes never show past Day 30").
// One helper for every place that turns days used into a label: the status
// chip, the route rows, the route consequence, Travel home, the arrival card
// and City day (#90). Days used is what the rules return (`daysUsed`,
// `arrivalDay`, `daysUsedAfter`); the label is `min(daysUsed + 1, total)`.

/** "Day X" for a number of days used, capped at the journey's total. */
export function dayLabel(daysUsed: number, total: number): number {
  return Math.min(daysUsed + 1, total);
}
