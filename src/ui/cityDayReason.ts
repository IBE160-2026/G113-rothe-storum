// Why a city day is unavailable, as one line of copy (EXPERIENCE → Copy →
// map.card.unavailable; the arrival card uses the same strings). One helper
// for the city-day card and the arrival card (#83 review, suggestion 2). The
// reason itself comes from cityDayStatus() (AD-3).
import type { CityDayStatus } from "../rules/types";
import { copy } from "./copy";

/** The reason line, or `null` when the city day is available. */
export function cityDayReason(
  cityDay: CityDayStatus,
  money: number,
): string | null {
  if (cityDay.available) return null;
  switch (cityDay.reason) {
    case "NOT_ENOUGH_MONEY":
      return copy.arrival.notEnoughMoney(money);
    case "NOT_ENOUGH_DAYS":
      return copy.arrival.noDays;
    default:
      return null;
  }
}
