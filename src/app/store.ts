// The journey store (Structural Seed: `useReducer` around `apply`, AD-2).
// The only way the UI changes the game is dispatching an `Action`; `apply`
// decides. A rejected action keeps the game unchanged and records its reason,
// so the UI never computes rules itself (AD-3).
// Story 6.1 (FR-20, AD-8): the store itself never touches storage. The app
// passes `onCommit`, which the provider calls with the new game after every
// accepted action, and the app saves it. A saved journey comes back through
// the store-only `restore` message, never through `apply`.
import {
  createContext,
  createElement,
  useContext,
  useEffect,
  useMemo,
  useReducer,
  useRef,
  type Dispatch,
  type ReactNode,
} from "react";
import { apply } from "../rules/apply";
import type { Action, Content, GameState, ReasonCode } from "../rules/types";
import { useContent } from "./content";

/**
 * The last rejected action. Every rejection is a new object, and `seq` counts
 * rejections in a row, so the UI can show feedback again when the same reason
 * repeats (for example two INSUFFICIENT_FUNDS in a row).
 */
export interface Rejection {
  reason: ReasonCode;
  /** 1 for the first rejection after an accepted action, then 2, 3, … */
  seq: number;
}

export interface JourneyState {
  /** `null` until a journey has started. */
  game: GameState | null;
  /**
   * The last rejected action; cleared by the next accepted one. It is not
   * cleared on screen changes: the UI decides when an old rejection is stale.
   */
  rejection: Rejection | null;
}

export const initialJourneyState: JourneyState = {
  game: null,
  rejection: null,
};

/**
 * A message only the store understands, beside the rules' `Action` (Story
 * 6.1): replaces the game with a validated saved one and clears `rejection`.
 * It is not an `Action`, so `apply` and the rules never see it.
 */
export interface RestoreMessage {
  type: "restore";
  game: GameState;
}

export type JourneyMessage = Action | RestoreMessage;

/** Pure reducer: delegates every action to `apply`; `restore` is the store's. */
export function journeyReducer(
  state: JourneyState,
  action: JourneyMessage,
  content: Content,
): JourneyState {
  if (action.type === "restore") return { game: action.game, rejection: null };
  const result = apply(state.game, action, content);
  return result.ok
    ? { game: result.state, rejection: null }
    : {
        game: state.game,
        rejection: {
          reason: result.reason,
          seq: (state.rejection?.seq ?? 0) + 1,
        },
      };
}

interface JourneyContextValue {
  state: JourneyState;
  dispatch: Dispatch<JourneyMessage>;
}

const JourneyContext = createContext<JourneyContextValue | null>(null);

/**
 * Holds the journey for the app. Must sit inside ContentProvider.
 * `onCommit` (Story 6.1) is called once with the new game after each accepted
 * action, that is when `game` changes identity. A rejected action keeps the
 * same game object, and a restored game is the save itself, so neither calls
 * it. The playtest build passes no `onCommit`, so it never saves a journey.
 */
export function JourneyProvider({
  children,
  onCommit,
}: {
  children: ReactNode;
  onCommit?: (game: GameState) => void;
}) {
  const content = useContent();
  // `restored` marks a game that came from `restore`: it is the save itself,
  // so it is not committed again.
  const [inner, dispatch] = useReducer(
    (
      current: { journey: JourneyState; restored: boolean },
      message: JourneyMessage,
    ) => ({
      journey: journeyReducer(current.journey, message, content),
      restored: message.type === "restore",
    }),
    { journey: initialJourneyState, restored: false },
  );
  const state = inner.journey;
  // The last game seen here; a game equal to it by identity (a rejected
  // action, or StrictMode rerunning the effect) is not committed again.
  const committed = useRef<GameState | null>(null);
  const commit = useRef(onCommit);
  useEffect(() => {
    commit.current = onCommit;
  }, [onCommit]);
  useEffect(() => {
    const game = state.game;
    if (game === null || game === committed.current) return;
    committed.current = game;
    if (!inner.restored) commit.current?.(game);
  }, [state.game, inner.restored]);
  // A stable value, so consumers re-render only when the journey changes.
  const value = useMemo(() => ({ state, dispatch }), [state]);
  return createElement(JourneyContext.Provider, { value }, children);
}

/** The journey state and dispatch. Must be used inside JourneyProvider. */
export function useJourney(): JourneyContextValue {
  const value = useContext(JourneyContext);
  if (value === null) {
    throw new Error("useJourney() must be used inside <JourneyProvider>");
  }
  return value;
}
