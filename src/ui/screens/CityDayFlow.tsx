// City day → Day complete (Story 2.4). The one place that connects the two
// screens to the store: "End the day" dispatches `spendCityDay` and `apply`
// decides (AD-2). Once the game state has changed, the day was accepted and
// Day complete shows the result; a rejected day leaves the state unchanged and
// City day stays, with its draft. The App opens this flow from "Plan the day"
// (Story 2.3) and returns to the Map with `onDone`, also on Esc; the App
// handles browser Back (one history entry for the flow).
import { useEffect, useRef, useState } from "react";
import { useJourney } from "../../app/store";
import { spendCityDay } from "../../rules/apply";
import type { GameState } from "../../rules/types";
import { CityDayScreen } from "./CityDayScreen";
import { DayCompleteScreen } from "./DayCompleteScreen";

interface Props {
  /** "‹ Map" on City day and "Back to the map" on Day complete. */
  onDone: () => void;
}

export function CityDayFlow({ onDone }: Props) {
  const { state, dispatch } = useJourney();
  const [before, setBefore] = useState<GameState | null>(null);
  const onDoneRef = useRef(onDone);
  const game = state.game;

  useEffect(() => {
    onDoneRef.current = onDone;
  });

  // Esc returns to the Map from both screens (EXPERIENCE → Back navigation).
  // An open Polaroid sheet stops its own Esc, so it closes first.
  useEffect(() => {
    function onKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") onDoneRef.current();
    }
    document.addEventListener("keydown", onKeyDown);
    return () => document.removeEventListener("keydown", onKeyDown);
  }, []);

  if (game === null) return null;

  if (before !== null && game !== before) {
    return <DayCompleteScreen before={before} game={game} onDone={onDone} />;
  }
  return (
    <CityDayScreen
      game={game}
      onBack={onDone}
      onEnd={(sightIds) => {
        setBefore(game);
        dispatch(spendCityDay({ sightIds }));
      }}
    />
  );
}
