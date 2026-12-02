// Story 4.6 part 2 (spec-4-6-digital-playtest): the four questions after the
// game, answered by the player on the phone, in Norwegian, one per screen and
// in the plan's order (Q1 goal → Q2 SM-2b → Q3a → Q3b → Q4), with no way
// back. Each answer is handed to `onAnswer` as soon as it is given, and the
// shell saves and sends it. Q3 is asked open first (Q3a, the player's words,
// recorded word for word); the tick list (Q3b) comes only after and only
// categorises that answer, so the options are never shown before it (Thomas,
// decision 3). Free text only in Q1, Q3a and Q3 «Annet», each at most 200
// characters and marked «Ikke skriv navnet ditt». The player never sees the
// facilitator's notes, such as "(= nei)" (P11).
import { useId, useState } from "react";
import controls from "../ui/styles/controls.module.css";
import { PhoneHeading } from "./Consent";
import { legTextNo, PHONE_TEXT as T } from "./phoneText";
import { nextQuestion } from "./progress";
import {
  legsOf,
  MAX_TEXT,
  Q3_OPTIONS,
  type PlaytestAnswers,
  type PlaytestRecord,
  type Q3Option,
} from "./record";
import styles from "./PhoneScreens.module.css";

type Patch = Partial<PlaytestAnswers>;

function Next({ ready, onNext }: { ready: boolean; onNext: () => void }) {
  return (
    <button
      type="button"
      className={controls.primary}
      aria-disabled={!ready}
      onClick={() => {
        if (ready) onNext();
      }}
    >
      {T.next}
    </button>
  );
}

/**
 * An open question with one line of free text (Q1 and Q3a). «Neste» once the
 * trimmed text is not empty; «Vet ikke» only when `onDontKnow` is given.
 */
function OpenQuestion({
  question,
  onText,
  onDontKnow,
}: {
  question: string;
  onText: (answer: string) => void;
  onDontKnow?: () => void;
}) {
  const [text, setText] = useState("");
  const headingId = useId();
  const hintId = useId();
  const answer = text.trim();
  return (
    <>
      <div id={headingId}>
        <PhoneHeading>{question}</PhoneHeading>
      </div>
      <input
        className={styles.input}
        type="text"
        enterKeyHint="next"
        autoComplete="off"
        autoCorrect="off"
        spellCheck={false}
        maxLength={MAX_TEXT}
        aria-labelledby={headingId}
        aria-describedby={hintId}
        value={text}
        onChange={(e) => setText(e.target.value.replace(/\p{Cc}/gu, " "))}
        onKeyDown={(e) => {
          if (e.key === "Enter" && answer) onText(answer);
        }}
      />
      <p id={hintId} className={styles.hint}>
        {T.noName}
      </p>
      <div className={styles.actions}>
        <Next ready={answer !== ""} onNext={() => onText(answer)} />
        {onDontKnow && (
          <button
            type="button"
            className={styles.secondary}
            onClick={onDontKnow}
          >
            {T.dontKnow}
          </button>
        )}
      </div>
    </>
  );
}

function Q1({ onAnswer }: { onAnswer: (patch: Patch) => void }) {
  return (
    <OpenQuestion
      question={T.q1}
      onText={(q1) => onAnswer({ q1 })}
      onDontKnow={() => onAnswer({ q1DontKnow: true })}
    />
  );
}

/** Q3a: the open question alone, with no «Vet ikke» and no options. */
function Q3Open({ onAnswer }: { onAnswer: (patch: Patch) => void }) {
  return (
    <OpenQuestion question={T.q3} onText={(q3Open) => onAnswer({ q3Open })} />
  );
}

function Q2({
  record,
  placeName,
  onAnswer,
}: {
  record: PlaytestRecord;
  placeName: (id: string) => string;
  onAnswer: (patch: Patch) => void;
}) {
  const [choice, setChoice] = useState<PlaytestAnswers["sm2b"] | null>(null);
  const [ticked, setTicked] = useState<number[]>([]);
  const name = useId();
  const legs = legsOf(record);
  const ready =
    choice !== null &&
    (choice !== "yes" || legs.length === 0 || ticked.length > 0);
  const options = [
    { value: "yes", label: T.yes },
    { value: "no", label: T.no },
    { value: "dontKnow", label: T.dontKnow },
  ] as const;
  return (
    <>
      <fieldset className={styles.fieldset}>
        <legend className={styles.legend}>
          <PhoneHeading>{T.q2}</PhoneHeading>
        </legend>
        <div className={styles.list}>
          {options.map((o) => (
            <label key={o.value} className={styles.option}>
              <input
                type="radio"
                name={name}
                checked={choice === o.value}
                onChange={() => setChoice(o.value)}
              />
              <span>{o.label}</span>
            </label>
          ))}
        </div>
      </fieldset>
      {choice === "yes" && legs.length > 0 && (
        <fieldset className={styles.fieldset}>
          <legend className={styles.legend}>{T.q2When}</legend>
          <div className={styles.list}>
            {legs.map((leg) => (
              <label key={leg.index} className={styles.option}>
                <input
                  type="checkbox"
                  checked={ticked.includes(leg.index)}
                  onChange={(e) =>
                    setTicked((t) =>
                      e.target.checked
                        ? [...t, leg.index].sort((a, b) => a - b)
                        : t.filter((i) => i !== leg.index),
                    )
                  }
                />
                <span>{legTextNo(leg, placeName)}</span>
              </label>
            ))}
          </div>
        </fieldset>
      )}
      <div className={styles.actions}>
        <Next
          ready={ready}
          onNext={() =>
            onAnswer(
              choice === "yes" && legs.length > 0
                ? { sm2b: "yes", sm2bLegs: ticked }
                : { sm2b: choice! },
            )
          }
        />
      </div>
    </>
  );
}

/** Q3 rule: «Nei, ingenting» clears the other ticks, and they clear it. */
export function toggleQ3(
  ticks: readonly Q3Option[],
  id: Q3Option,
  on: boolean,
): Q3Option[] {
  if (!on) return ticks.filter((t) => t !== id);
  if (id === "nothing") return ["nothing"];
  const next = ticks.filter((t) => t !== "nothing" && t !== id);
  next.push(id);
  // Keep the list's order.
  return Q3_OPTIONS.map((o) => o.id).filter((o) => next.includes(o));
}

/** Q3b: the tick list, after the open answer, to categorise it. */
function Q3Ticks({ onAnswer }: { onAnswer: (patch: Patch) => void }) {
  const [ticks, setTicks] = useState<Q3Option[]>([]);
  const [other, setOther] = useState("");
  const hintId = useId();
  const otherText = other.trim();
  return (
    <>
      <fieldset className={styles.fieldset}>
        <legend className={styles.legend}>
          <PhoneHeading>{T.q3Categorise}</PhoneHeading>
        </legend>
        <div className={styles.list}>
          {Q3_OPTIONS.map((o) => (
            <label key={o.id} className={styles.option}>
              <input
                type="checkbox"
                checked={ticks.includes(o.id)}
                onChange={(e) =>
                  setTicks((t) => toggleQ3(t, o.id, e.target.checked))
                }
              />
              <span>{o.label}</span>
            </label>
          ))}
        </div>
      </fieldset>
      {ticks.includes("other") && (
        <>
          <input
            className={styles.input}
            type="text"
            autoComplete="off"
            autoCorrect="off"
            spellCheck={false}
            maxLength={MAX_TEXT}
            aria-label={Q3_OPTIONS.find((o) => o.id === "other")!.label}
            aria-describedby={hintId}
            value={other}
            onChange={(e) => setOther(e.target.value.replace(/\p{Cc}/gu, " "))}
          />
          <p id={hintId} className={styles.hint}>
            {T.noName}
          </p>
        </>
      )}
      <div className={styles.actions}>
        <Next
          ready={ticks.length > 0}
          onNext={() =>
            onAnswer({
              q3: ticks,
              ...(ticks.includes("other") && otherText
                ? { q3Other: otherText }
                : {}),
            })
          }
        />
      </div>
    </>
  );
}

function Q4({ onAnswer }: { onAnswer: (patch: Patch) => void }) {
  const [value, setValue] = useState<number | null>(null);
  return (
    <>
      <PhoneHeading>{T.q4}</PhoneHeading>
      <div className={styles.scale} role="group" aria-label={T.q4}>
        {[1, 2, 3, 4, 5].map((n) => (
          <button
            key={n}
            type="button"
            className={styles.scaleButton}
            aria-pressed={value === n}
            onClick={() => setValue(n)}
          >
            {n}
          </button>
        ))}
      </div>
      <p className={styles.scaleEnds}>
        <span>1 = {T.q4Low}</span>
        <span>5 = {T.q4High}</span>
      </p>
      <div className={styles.actions}>
        <Next
          ready={value !== null}
          onNext={() =>
            onAnswer({ q4: value!, doneAt: new Date().toISOString() })
          }
        />
      </div>
    </>
  );
}

/**
 * The next unanswered question of `record`. A new question remounts, so a
 * draft never carries over, and an answered one never comes back.
 */
export function Questions({
  record,
  placeName,
  onAnswer,
}: {
  record: PlaytestRecord;
  placeName: (id: string) => string;
  onAnswer: (patch: Patch) => void;
}) {
  const step = nextQuestion(record.answers);
  if (step === null) return null;
  return (
    <main className={styles.screen} lang="nb" key={step}>
      {step === 1 && <Q1 onAnswer={onAnswer} />}
      {step === 2 && (
        <Q2 record={record} placeName={placeName} onAnswer={onAnswer} />
      )}
      {step === "3a" && <Q3Open onAnswer={onAnswer} />}
      {step === "3b" && <Q3Ticks onAnswer={onAnswer} />}
      {step === 4 && <Q4 onAnswer={onAnswer} />}
    </main>
  );
}
