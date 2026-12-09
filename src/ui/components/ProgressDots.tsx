// Progress dots (Story 5.3; EXPERIENCE → Progress dots; DESIGN → Progress
// dots): one per question in the shift. Correct, missed and current are told
// by icon plus text, never colour alone: a check, a cross, a double ring, a
// dashed numeral; each dot's state is in the list's text for screen readers.
import { copy } from "../copy";
import controls from "../styles/controls.module.css";
import type { DotState } from "../screens/shiftRun";
import { Icon } from "./Icon";
import styles from "./ProgressDots.module.css";

export function ProgressDots({
  states,
  size = "small",
}: {
  states: readonly DotState[];
  /** 28 px on the question screen, 36 px on the Shift result. */
  size?: "small" | "large";
}) {
  const t = copy.work.dot;
  return (
    <ol
      className={size === "large" ? styles.dotsLarge : styles.dots}
      aria-label={copy.work.progressLabel}
    >
      {states.map((state, i) => {
        const n = i + 1;
        const label =
          state === "correct"
            ? t.correct(n)
            : state === "missed"
              ? t.missed(n)
              : state === "answered"
                ? t.answered(n)
                : state === "current"
                  ? t.current(n)
                  : t.pending(n);
        return (
          <li
            key={n}
            className={styles.dot}
            data-state={state}
            aria-current={state === "current" ? "step" : undefined}
          >
            <span aria-hidden="true" className={styles.mark}>
              {state === "correct" ? (
                <Icon name="check" size={16} />
              ) : state === "missed" ? (
                <Icon name="close" size={14} />
              ) : (
                n
              )}
            </span>
            <span className={controls.visuallyHidden}>{label}</span>
          </li>
        );
      })}
    </ol>
  );
}
