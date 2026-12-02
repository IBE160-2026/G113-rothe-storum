// Story 4.6 part 2 (spec-4-6-digital-playtest): the player's screens before
// the game, on the phone and in Norwegian. The facilitator reads the consent
// line, the P_ sentence and the two data sentences aloud before the player
// answers «Ja» or «Nei» here; the data sentences are shown above the buttons
// too. Then the seen-before question. Also the hand-back screen (after the questions, or for a person
// who is not tested): «Takk!» and «Gi telefonen tilbake», with the
// facilitator's way on to Export.
import { useEffect, useRef, type ReactNode } from "react";
import controls from "../ui/styles/controls.module.css";
import { PHONE_TEXT as T } from "./phoneText";
import styles from "./PhoneScreens.module.css";

/** An h1 that takes the focus when the screen appears. */
export function PhoneHeading({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLHeadingElement>(null);
  useEffect(() => ref.current?.focus(), []);
  return (
    <h1 ref={ref} tabIndex={-1} className={styles.heading}>
      {children}
    </h1>
  );
}

function YesNo({ onAnswer }: { onAnswer: (yes: boolean) => void }) {
  return (
    <div className={styles.actions}>
      <button
        type="button"
        className={controls.primary}
        onClick={() => onAnswer(true)}
      >
        {T.yes}
      </button>
      <button
        type="button"
        className={styles.secondary}
        onClick={() => onAnswer(false)}
      >
        {T.no}
      </button>
    </div>
  );
}

export function Consent({
  step,
  onAnswer,
}: {
  step: "consent" | "seenBefore";
  onAnswer: (yes: boolean) => void;
}) {
  return (
    <main className={styles.screen} lang="nb" key={step}>
      {step === "consent" ? (
        <>
          <PhoneHeading>{T.consent}</PhoneHeading>
          <p className={styles.body}>{T.recordSentence}</p>
          <p className={styles.body}>{T.answersSentence}</p>
          <YesNo onAnswer={onAnswer} />
        </>
      ) : (
        <>
          <PhoneHeading>{T.seenBefore}</PhoneHeading>
          <YesNo onAnswer={onAnswer} />
        </>
      )}
    </main>
  );
}

export function HandBack({
  thanks,
  onExport,
}: {
  thanks: "thanks" | "thanksAnyway";
  onExport: () => void;
}) {
  return (
    <main className={styles.screen}>
      <div lang="nb">
        <PhoneHeading>{T[thanks]}</PhoneHeading>
        <p className={styles.body}>{T.handBack}</p>
      </div>
      {/* The facilitator's way on, in English like the other facilitator
          screens. Until it is tapped, a reload returns here, never to Export. */}
      <button
        type="button"
        className={`${controls.textLink} ${styles.facilitator}`}
        onClick={onExport}
      >
        Facilitator: open Export
      </button>
    </main>
  );
}
