// Shift (question) screen (Story 5.3; FR-15, FR-16; EXPERIENCE → Shift
// (question), Work components, Back navigation, a11y answer names; DESIGN →
// Question card, Answer row, Progress dots, Feedback box, Earnings pill).
// One question at a time, no timer. The screen never checks an answer or
// computes pay (AD-1, AD-3): it shows `nextQuestion()` (which has no answer),
// dispatches `answerQuestion({ choice })` and, once the rules have stored the
// answer, shows `lastAnswer()`: the pick, the right answer and the feedback.
// - A tap answers at once and locks all four rows (`aria-disabled`, still
//   focusable) with result names; focus moves to the feedback box
//   (`role="status"`), then "Next question" waits for the player.
// - The status chips stay at their shift-start values (`run`), because the
//   rules pay per answer and add the day at the first one (spec-5-1 R3); the
//   earnings pill shows the money earned since the start, from the state.
//   A resumed shift (6.1 reload) leaves the pill out and says only "{n} to
//   go": its earlier answers were paid before `moneyBefore` and their
//   results are not saved, so the pill and "right so far" would undercount
//   (#167; the Shift result already drops +€X and "{n} of 5" for a resumed
//   run).
// - "You saw this in your album" (a question about a sight in the album)
//   opens that Polaroid sheet and returns to the question.
// - The question's picture (`QuestionView.picture`: the quiz drawing, or the
//   sight's polaroid for a sight question) sits on the card under the
//   question, before the answer (spec 5.2, decision B; #179). Loaded through
//   <img> with its `imageAlt`, never inlined.
// - Back and Esc do nothing here (App keeps the history entry).
import { useEffect, useRef, useState } from "react";
import { useContent } from "../../app/content";
import { useJourney } from "../../app/store";
import { answerQuestion } from "../../rules/apply";
import { lastAnswer, nextQuestion, shiftStatus } from "../../rules/queries";
import type { AnswerView, QuestionView } from "../../rules/types";
import { Icon } from "../components/Icon";
import { ProgressDots } from "../components/ProgressDots";
import { StatusBar } from "../components/StatusBar";
import { copy } from "../copy";
import { useDocumentTitle } from "../hooks/useDocumentTitle";
import { usePolaroidSheet } from "../hooks/usePolaroidSheet";
import controls from "../styles/controls.module.css";
import styles from "./ShiftScreen.module.css";
import { dotStates, type ShiftRun } from "./shiftRun";

interface Props {
  run: ShiftRun;
  /** "Next question": the answer shown was right or wrong. */
  onNext: (correct: boolean) => void;
  /** After the shift's last answer: on to the Shift result. */
  onFinish: (correct: boolean) => void;
}

type RowState = "open" | "rightPick" | "right" | "wrongPick" | "locked";

function rowState(i: number, answer: AnswerView | null): RowState {
  if (answer === null) return "open";
  if (i === answer.correctOption) {
    return i === answer.choice ? "rightPick" : "right";
  }
  return i === answer.choice ? "wrongPick" : "locked";
}

export function ShiftScreen({ run, onNext, onFinish }: Props) {
  const content = useContent();
  const { state, dispatch } = useJourney();
  const game = state.game;
  const headingRef = useRef<HTMLHeadingElement>(null);
  const feedbackRef = useRef<HTMLDivElement>(null);
  const polaroid = usePolaroidSheet();
  // The question on screen. It stays after the answer is stored, while
  // `nextQuestion()` already points at the next one.
  const [current, setCurrent] = useState<QuestionView | null>(() =>
    game === null ? null : nextQuestion(game, content),
  );
  useDocumentTitle(copy.titles.shift);

  const stored = game === null ? null : lastAnswer(game, content);
  const answer =
    current !== null && stored !== null && stored.questionId === current.id
      ? stored
      : null;
  const answered = answer !== null;

  useEffect(() => {
    if (answered) feedbackRef.current?.focus();
    else headingRef.current?.focus();
  }, [answered, current?.id]);

  if (game === null || current === null) return null;

  const status = shiftStatus(game, content);
  const total = status.questionsPerShift;
  // After the last answer of the shift, it is no longer open.
  const last = answered && !status.open;
  const results = answer ? [...run.results, answer.correct] : run.results;
  const dots = dotStates(results, total, answered ? null : current.number - 1);
  const right = results.filter((r) => r === true).length;
  const toGo = total - results.length;
  const earned = game.money - run.moneyBefore;
  // The chips keep their shift-start values until the Shift result.
  const frozen = {
    ...game,
    money: run.moneyBefore,
    daysUsed: run.daysUsedBefore,
  };
  const albumEntry =
    current.sightId === null
      ? undefined
      : game.album.find((entry) => entry.id === current.sightId);
  const letters = copy.work.letters;

  function pick(choice: number) {
    if (answered) return;
    dispatch(answerQuestion({ choice }));
  }

  function next() {
    if (answer === null || game === null) return;
    if (last) {
      onFinish(answer.correct);
      return;
    }
    onNext(answer.correct);
    setCurrent(nextQuestion(game, content));
  }

  return (
    <>
      <main className={styles.screen} inert={polaroid.isOpen}>
        <StatusBar game={frozen} />

        <div className={styles.progress}>
          <ProgressDots states={dots} />
          <p className={styles.progressText}>
            {run.resumed
              ? copy.work.progressResumed(toGo)
              : copy.work.progress(right, toGo)}
          </p>
          {!run.resumed && (
            <p className={styles.pill} data-testid="earnings">
              <Icon name="coin" size={18} className={styles.pillIcon} />
              <span className={styles.pillValue}>
                {copy.work.soFar(earned)}
              </span>
            </p>
          )}
        </div>

        <section className={styles.card} aria-labelledby="shift-question">
          <p className={styles.caption}>{copy.work.question(current.number)}</p>
          <h1
            id="shift-question"
            ref={headingRef}
            tabIndex={-1}
            className={styles.question}
          >
            {current.prompt}
          </h1>
          {current.picture && (
            <img
              className={styles.picture}
              src={`${import.meta.env.BASE_URL}${current.picture.image}`}
              alt={current.picture.imageAlt}
              width={800}
              height={600}
            />
          )}
        </section>

        <ul className={styles.answers}>
          {current.options.map((option, i) => {
            const row = rowState(i, answer);
            const letter = letters[i] ?? String(i + 1);
            const name =
              row === "rightPick"
                ? copy.work.a11y.rightPick(letter, option)
                : row === "right"
                  ? copy.work.a11y.right(letter, option)
                  : row === "wrongPick"
                    ? copy.work.a11y.wrongPick(letter, option)
                    : copy.work.a11y.option(letter, option);
            const tag =
              row === "rightPick" || row === "right"
                ? copy.work.rightAnswer
                : row === "wrongPick"
                  ? copy.work.yourAnswer
                  : null;
            return (
              <li key={option}>
                <button
                  type="button"
                  className={styles.answer}
                  data-state={row}
                  aria-label={name}
                  aria-disabled={answered || undefined}
                  onClick={() => pick(i)}
                >
                  <span className={styles.disc} aria-hidden="true">
                    {row === "rightPick" || row === "right" ? (
                      <Icon name="check" size={16} />
                    ) : row === "wrongPick" ? (
                      <Icon name="close" size={14} />
                    ) : (
                      letter
                    )}
                  </span>
                  <span className={styles.answerText} aria-hidden="true">
                    {option}
                  </span>
                  {tag && (
                    <span className={styles.tag} aria-hidden="true">
                      {tag}
                    </span>
                  )}
                </button>
              </li>
            );
          })}
        </ul>

        {/* Always in the page, so its content is announced when it fills. */}
        <div
          ref={feedbackRef}
          role="status"
          tabIndex={-1}
          className={
            answer === null
              ? styles.feedbackEmpty
              : answer.correct
                ? styles.feedbackRight
                : styles.feedbackWrong
          }
        >
          {answer && (
            <>
              <p className={styles.feedbackLine}>
                <Icon
                  name={answer.correct ? "check" : "open"}
                  size={answer.correct ? 26 : 20}
                  className={styles.feedbackIcon}
                />
                <span>
                  {answer.correct
                    ? copy.work.correct(status.payPerCorrect)
                    : copy.work.wrong}
                </span>
              </p>
              {answer.explanation && (
                <p className={styles.explanation}>{answer.explanation}</p>
              )}
              {albumEntry && (
                <button
                  type="button"
                  className={`${controls.textLink} ${styles.albumLink}`}
                  aria-haspopup="dialog"
                  onClick={(event) =>
                    polaroid.open(albumEntry, event.currentTarget)
                  }
                >
                  {copy.work.sawInAlbum}
                </button>
              )}
            </>
          )}
        </div>

        {answered && (
          <div className={styles.foot}>
            <button type="button" className={controls.primary} onClick={next}>
              {last ? copy.work.finish : copy.work.next}
            </button>
          </div>
        )}
      </main>
      {polaroid.sheet}
    </>
  );
}
