// Why no shift can start here, as one line of copy (Story 5.3; EXPERIENCE →
// Copy → work.unavailable, D3's "No work in {city} on this trip."). The same
// pattern as cityDayReason.ts: the reason itself comes from shiftStatus()
// (AD-3); this only picks the string.
import type { ShiftStatus } from "../rules/types";
import { copy } from "./copy";

/**
 * The reason line, or `null` when a question can be answered here, or when
 * the reason is not one the city-day card shows (at home, journey ended).
 * `answeredHere` is the game state's questions used at this destination, for
 * "you've answered all {n} questions here".
 */
export function workReason(
  shift: ShiftStatus,
  city: string,
  answeredHere: number,
): string | null {
  if (shift.available) return null;
  const t = copy.work.unavailable;
  switch (shift.reason) {
    case "NO_WORK_HERE":
      return t.noWork(city);
    case "NO_CITY_DAY_HERE":
      return t.noCityDay;
    case "NO_QUESTIONS_LEFT":
      return shift.questionsLeft === 0
        ? t.usedUp(city, answeredHere)
        : t.tooFew;
    case "NOT_ENOUGH_DAYS":
      return t.noDays;
    default:
      return null;
  }
}
