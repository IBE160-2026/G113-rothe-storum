// The arrow in a before/after box ("€1,430 → €1,320"): seen as "→", read as
// "to" (#89, from Christian's review of #73). `aria-label` on a <p> is not
// allowed (ARIA 1.2), and VoiceOver read the values without the arrow.
import { copy } from "../copy";
import controls from "../styles/controls.module.css";

export function ToArrow() {
  return (
    <>
      <span aria-hidden="true">→</span>
      <span className={controls.visuallyHidden}> {copy.beforeAfter.to} </span>
    </>
  );
}
