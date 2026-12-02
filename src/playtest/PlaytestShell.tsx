// Story 4.6: the playtest build's own screens around the game (spec-4-6 →
// Screens). Only the facilitator uses them; they are in English like the
// rest of the app (NFR-6). Lazy-loaded from App.tsx, and only in the
// playtest build.
// - Setup: P1–P5, whose phone, phone kind and browser; "Hand over" opens
//   the consent (AC 2).
// - Consent (part 2, spec-4-6-digital-playtest): the player's «Ja» / «Nei»
//   on the phone, then «Har du sett eller spilt Worldbound før?». A person
//   who says no, or has seen the game, gets «Takk likevel» / «Takk!» and
//   «Gi telefonen tilbake», then Export; there is no game.
// - The journey: the normal game, unchanged, with the recorder beside it and
//   the facilitator's "Stop session → questions" control.
// - Questions (part 2): Q1–Q4 on the phone, after "New journey" on the
//   Journey summary or in the menu, or after the facilitator stopped the
//   session. Then the hand-back screen and Export.
// - Export: the record as JSON and as one Players row, with the answers;
//   "Delete and finish" clears every `worldbound.*` key (the record and its
//   answers included) and returns to Setup (AC 7).
// - Interrupted: a record during play at page load (a reload, AC 5). Only
//   reloads during play are counted (decision D1 in the review, 2026-12-01):
//   a page load on the consent, the seen-before question or the questions
//   returns there, a page load on the hand-back screen returns to it until
//   the facilitator taps through to Export, and after that, or once Export
//   was opened from Interrupted, it opens Export (`resumePhase` in
//   progress.ts).
import {
  useEffect,
  useLayoutEffect,
  useMemo,
  useRef,
  useState,
  useSyncExternalStore,
  type ReactNode,
} from "react";
import { useContent } from "../app/content";
import {
  createDeviceStorage,
  createPlaytestStorage,
  type DeviceStorage,
  type PlaytestStorage,
} from "../app/storage";
import type { Content } from "../rules/types";
import controls from "../ui/styles/controls.module.css";
import {
  PLAYERS,
  Q3_OPTIONS,
  STOP_REASONS,
  STOP_REASON_TEXT,
  appendEvents,
  parseRecord,
  playersRow,
  type PlaytestAnswers,
  type PlaytestEvent,
  type PlaytestRecord,
  type StopReason,
} from "./record";
import { Consent, HandBack } from "./Consent";
import { resumePhase } from "./progress";
import { Questions } from "./Questions";
import { useJourneyRecorder, type JourneyDiff } from "./recorder";
import { createSender, tokenFromLocation, type Sender } from "./sender";
import styles from "./PlaytestShell.module.css";

export interface GameSlot {
  /** Device storage for this session only. */
  storage: DeviceStorage;
  /** "New journey" after the end: go to Export. */
  onJourneyOver: () => void;
  /** Render inside the JourneyProvider. */
  recorder: ReactNode;
}

type Phase =
  | "setup"
  | "consent"
  | "seenBefore"
  | "game"
  | "questions"
  | "handBack"
  | "export"
  | "interrupted";
type Device = PlaytestRecord["device"];
type Phone = PlaytestRecord["phone"];
type Browser = PlaytestRecord["browser"];

const COMMIT: string = import.meta.env.VITE_COMMIT ?? "unknown";

function newSessionId(): string {
  // crypto.randomUUID needs a secure context; the laptop preview is plain
  // HTTP, so random bytes are used instead.
  const bytes = crypto.getRandomValues(new Uint8Array(16));
  return [...bytes].map((b) => b.toString(16).padStart(2, "0")).join("");
}

function placeNames(content: Content): (id: string) => string {
  const names = new Map<string, string>([[content.home.id, content.home.name]]);
  for (const d of content.destinations) names.set(d.id, d.name);
  return (id) => names.get(id) ?? id;
}

function clock(iso: string): string {
  return new Date(iso).toLocaleTimeString("en-GB", {
    hour: "2-digit",
    minute: "2-digit",
  });
}

function describeEvent(
  event: PlaytestEvent | undefined,
  name: (id: string) => string,
): string {
  if (!event) return "none";
  switch (event.type) {
    case "leg":
      return `${name(event.from)} → ${name(event.to)} ${event.mode}`;
    case "cityDay":
      return `city day in ${name(event.at)}`;
    case "callHome":
      return "call home";
    case "rejected":
      return `not allowed (${event.code})`;
  }
}

/** When the last thing happened: the last event, or the hand-over. */
function lastEventAt(record: PlaytestRecord): string {
  const last = record.events.at(-1);
  if (!last || !record.journeyStartedAt) return record.startedAt;
  return new Date(
    Date.parse(record.journeyStartedAt) + last.t * 1000,
  ).toISOString();
}

function RecorderBridge({ onDiff }: { onDiff: (diff: JourneyDiff) => void }) {
  useJourneyRecorder(onDiff);
  return null;
}

function useSendState(sender: Sender) {
  return useSyncExternalStore(sender.subscribe, sender.state);
}

function Choice<T extends string>({
  legend,
  name,
  options,
  value,
  onChange,
}: {
  legend: string;
  name: string;
  options: readonly { value: T; label: string }[];
  value: T | null;
  onChange: (value: T) => void;
}) {
  return (
    <fieldset className={styles.fieldset}>
      <legend className={styles.legend}>{legend}</legend>
      <div className={styles.options}>
        {options.map((option) => (
          <label key={option.value} className={styles.option}>
            <input
              type="radio"
              name={name}
              value={option.value}
              checked={value === option.value}
              onChange={() => onChange(option.value)}
            />
            <span>{option.label}</span>
          </label>
        ))}
      </div>
    </fieldset>
  );
}

function Heading({ children }: { children: ReactNode }) {
  const ref = useRef<HTMLHeadingElement>(null);
  useEffect(() => ref.current?.focus(), []);
  return (
    <h1 ref={ref} tabIndex={-1} className={styles.heading}>
      {children}
    </h1>
  );
}

function CopyBox({ label, text }: { label: string; text: string }) {
  const ref = useRef<HTMLTextAreaElement>(null);
  const [copied, setCopied] = useState(false);
  // As tall as the text, so the facilitator can read it on the phone (found
  // in the phone check, 2026-12-01); the CSS caps it at 60% of the screen.
  useLayoutEffect(() => {
    const box = ref.current;
    if (!box) return;
    box.style.height = "auto";
    box.style.height = `${box.scrollHeight + box.offsetHeight - box.clientHeight}px`;
  }, [text]);
  async function copy() {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
    } catch {
      // No Clipboard API over plain HTTP: select the text instead.
      ref.current?.focus();
      ref.current?.select();
    }
  }
  return (
    <div className={styles.copyBox}>
      <label className={styles.legend}>
        {label}
        <textarea
          ref={ref}
          className={styles.text}
          readOnly
          rows={4}
          value={text}
        />
      </label>
      <button
        type="button"
        className={controls.textLink}
        onClick={() => void copy()}
      >
        {copied ? "Copied" : `Copy ${label.toLowerCase()}`}
      </button>
    </div>
  );
}

/** The facilitator's control during the game: a small button, then a confirm. */
function StopControl({ onStop }: { onStop: (reason: StopReason) => void }) {
  const [open, setOpen] = useState(false);
  const [reason, setReason] = useState<StopReason | null>(null);
  if (!open) {
    return (
      <button
        type="button"
        className={styles.stopButton}
        aria-label="Stop session → questions (facilitator)"
        onClick={() => setOpen(true)}
      >
        <span aria-hidden="true">■</span>
      </button>
    );
  }
  return (
    <div
      className={styles.stopPanel}
      role="dialog"
      aria-modal="true"
      aria-labelledby="playtest-stop-title"
    >
      <div className={styles.stopCard}>
        <h2 id="playtest-stop-title" className={styles.heading}>
          Stop session → questions?
        </h2>
        <p className={styles.body}>
          Facilitator only. The journey ends here, without a result, and the
          questions follow.
        </p>
        <Choice
          legend="Why"
          name="stopReason"
          options={STOP_REASONS.map((r) => ({
            value: r,
            label: STOP_REASON_TEXT[r],
          }))}
          value={reason}
          onChange={setReason}
        />
        <div className={styles.actions}>
          <button
            type="button"
            className={controls.primary}
            aria-disabled={reason === null}
            onClick={() => {
              if (reason) onStop(reason);
            }}
          >
            Stop → questions
          </button>
          <button
            type="button"
            className={controls.textLink}
            onClick={() => {
              setOpen(false);
              setReason(null);
            }}
          >
            Cancel
          </button>
        </div>
      </div>
    </div>
  );
}

/** The player's answers on Export, in English for the facilitator. */
function AnswersList({
  record,
  name,
}: {
  record: PlaytestRecord;
  name: (id: string) => string;
}) {
  const a = record.answers ?? {};
  const legs = (a.sm2bLegs ?? []).map((i) => {
    const e = record.events[i];
    return e?.type === "leg"
      ? `${name(e.from)} → ${name(e.to)} ${e.mode}`
      : "?";
  });
  const sm2b =
    a.sm2b === "yes"
      ? `yes${legs.length ? `; ${legs.join(", ")}` : ""}`
      : a.sm2b === "no"
        ? "no"
        : a.sm2b === "dontKnow"
          ? "don't know (= no)"
          : "not answered";
  const q3 = a.q3
    ? a.q3
        .map((id) => Q3_OPTIONS.find((o) => o.id === id)?.english ?? id)
        .join(", ") + (a.q3Other ? ` («${a.q3Other}»)` : "")
    : "not answered";
  return (
    <dl className={styles.answers} aria-label="Answers">
      {record.stoppedEarly && (
        <>
          <dt>Stopped early</dt>
          <dd>{STOP_REASON_TEXT[record.stoppedEarly]}</dd>
        </>
      )}
      <dt>Q1 goal</dt>
      <dd>
        {a.q1DontKnow ? "don't know" : a.q1 ? `«${a.q1}»` : "not answered"}
      </dd>
      <dt>SM-2b</dt>
      <dd>{sm2b}</dd>
      <dt>Q3 confusing</dt>
      <dd>{q3}</dd>
      <dt>Q4 play again</dt>
      <dd>{a.q4 ?? "not answered"}</dd>
    </dl>
  );
}

export default function PlaytestShell({
  renderGame,
  playtestStorage,
  sender: injectedSender,
}: {
  renderGame: (slot: GameSlot) => ReactNode;
  /** Injectable for tests. */
  playtestStorage?: PlaytestStorage;
  sender?: Sender;
}) {
  const content = useContent();
  const name = useMemo(() => placeNames(content), [content]);
  const [store] = useState(() => playtestStorage ?? createPlaytestStorage());
  const [sender] = useState(
    () => injectedSender ?? createSender(tokenFromLocation(location.search)),
  );
  const sendState = useSendState(sender);

  // The record found at page load decides the first screen. Pure: the
  // counted reload is stored by the effect below (StrictMode runs this twice
  // in development).
  const [initial] = useState(() => {
    const raw = store.readPlaytestRecord();
    let found: PlaytestRecord | null;
    try {
      found = raw ? parseRecord(JSON.parse(raw)) : null;
    } catch {
      found = null;
    }
    if (!found) return { phase: "setup" as Phase, record: null };
    const { phase, countReload } = resumePhase(found);
    const record = countReload
      ? { ...found, reloads: found.reloads + 1 }
      : found;
    return { phase: phase as Phase, record };
  });
  const [phase, setPhase] = useState<Phase>(initial.phase);
  const [record, setRecord] = useState<PlaytestRecord | null>(initial.record);
  const recordRef = useRef(record);
  const [session, setSession] = useState(0);
  // A new device storage for every session, so this page load's in-memory
  // copy of the intro flag and the name does not reach the next player.
  const [gameStorage, setGameStorage] = useState<DeviceStorage>(() =>
    createDeviceStorage(),
  );

  // Setup choices.
  const [player, setPlayer] = useState<PlaytestRecord["player"] | null>(null);
  const [device, setDevice] = useState<Device | null>(null);
  const [phone, setPhone] = useState<Phone | null>(null);
  const [browser, setBrowser] = useState<Browser | null>(null);
  const [laptop, setLaptop] = useState<"checking" | "yes" | "no">("checking");

  useEffect(() => {
    if (!initial.record) return;
    // Idempotent: the same record, written and sent again.
    store.writePlaytestRecord(JSON.stringify(initial.record));
    sender.send(initial.record);
  }, [initial, sender, store]);

  useEffect(() => {
    if (phase !== "setup") return;
    let live = true;
    void sender.probe().then((ok) => {
      if (live) setLaptop(ok ? "yes" : "no");
    });
    return () => {
      live = false;
    };
  }, [phase, sender]);

  function save(next: PlaytestRecord) {
    recordRef.current = next;
    setRecord(next);
    store.writePlaytestRecord(JSON.stringify(next));
    sender.send(next);
  }

  function handOver() {
    if (!player || !device || !phone || !browser) return;
    save({
      version: 1,
      sessionId: newSessionId(),
      player,
      device,
      phone,
      browser,
      commit: COMMIT,
      startedAt: new Date().toISOString(),
      reloads: 0,
      events: [],
    });
    setGameStorage(createDeviceStorage());
    setSession((s) => s + 1);
    setPhase("consent");
  }

  /** The player's «Ja» / «Nei» on the consent screen. */
  function onConsent(yes: boolean) {
    const current = recordRef.current;
    if (!current) return;
    if (yes) {
      save({ ...current, consentAt: new Date().toISOString() });
      setPhase("seenBefore");
    } else {
      save({ ...current, excluded: "noConsent" });
      setPhase("handBack");
    }
  }

  /** «Har du sett eller spilt Worldbound før?» */
  function onSeenBefore(yes: boolean) {
    const current = recordRef.current;
    if (!current) return;
    save({
      ...current,
      seenBefore: yes,
      ...(yes ? { excluded: "seenBefore" as const } : {}),
    });
    setPhase(yes ? "handBack" : "game");
  }

  /** "Stop session → questions": ends the session without a result. */
  function stopSession(reason: StopReason) {
    const current = recordRef.current;
    if (!current || current.endedAt) return;
    save({
      ...current,
      endedAt: new Date().toISOString(),
      stoppedEarly: reason,
    });
    setPhase("questions");
  }

  /** One answer, saved and sent at once; after Q4, the hand-back. */
  function onAnswer(patch: Partial<PlaytestAnswers>) {
    const current = recordRef.current;
    if (!current) return;
    save({ ...current, answers: { ...current.answers, ...patch } });
    if (patch.doneAt) setPhase("handBack");
  }

  function onDiff(diff: JourneyDiff) {
    const current = recordRef.current;
    if (!current) return;
    const now = Date.now();
    const journeyStartedAt =
      current.journeyStartedAt ??
      (diff.started ? new Date(now).toISOString() : undefined);
    const origin = Date.parse(journeyStartedAt ?? current.startedAt);
    const t = Math.max(0, Math.round((now - origin) / 100) / 10);
    save({
      ...current,
      ...(journeyStartedAt ? { journeyStartedAt } : {}),
      events: appendEvents(
        current.events,
        diff.events.map((e) => ({ ...e, t })),
      ),
      ...(diff.ended
        ? { endedAt: new Date(now).toISOString(), result: diff.ended }
        : {}),
    });
  }

  function deleteAndFinish() {
    store.clearPlaytest();
    recordRef.current = null;
    setRecord(null);
    setPlayer(null);
    setDevice(null);
    setPhone(null);
    setBrowser(null);
    setLaptop("checking");
    setPhase("setup");
  }

  if (phase === "game" && record) {
    return (
      <>
        {renderGame({
          storage: gameStorage,
          onJourneyOver: () => setPhase("questions"),
          recorder: <RecorderBridge key={session} onDiff={onDiff} />,
        })}
        {!record.endedAt && <StopControl onStop={stopSession} />}
      </>
    );
  }

  if ((phase === "consent" || phase === "seenBefore") && record) {
    return (
      <Consent
        step={phase}
        onAnswer={phase === "consent" ? onConsent : onSeenBefore}
      />
    );
  }

  if (phase === "questions" && record) {
    return <Questions record={record} placeName={name} onAnswer={onAnswer} />;
  }

  if (phase === "handBack" && record) {
    return (
      <HandBack
        thanks={record.excluded === "noConsent" ? "thanksAnyway" : "thanks"}
        onExport={() => {
          save({ ...record, handedBackAt: new Date().toISOString() });
          setPhase("export");
        }}
      />
    );
  }

  if (phase === "interrupted" && record) {
    return (
      <main className={styles.screen}>
        <Heading>Session {record.player} was interrupted</Heading>
        <p className={styles.body}>
          At {clock(lastEventAt(record))} (last event:{" "}
          {describeEvent(record.events.at(-1), name)}). Reloads:{" "}
          {record.reloads}.
        </p>
        <div className={styles.actions}>
          <button
            type="button"
            className={controls.primary}
            onClick={() => {
              save({ ...record, exportedAt: new Date().toISOString() });
              setPhase("export");
            }}
          >
            Export
          </button>
          <button
            type="button"
            className={controls.textLink}
            onClick={deleteAndFinish}
          >
            Discard
          </button>
        </div>
      </main>
    );
  }

  if (phase === "export" && record) {
    // "Saved" only when the laptop confirmed this very record (P1).
    const sent =
      sendState.kind === "sent" && sendState.record === record
        ? `Saved on the laptop ✓ (${sendState.at.toLocaleTimeString("en-GB")})`
        : sendState.kind === "sending" || sendState.kind === "sent"
          ? "Sending to the laptop…"
          : "Not sent: copy the row below";
    return (
      <main className={styles.screen}>
        <Heading>Session {record.player}: export</Heading>
        <p className={styles.body}>Build {record.commit}</p>
        <p className={styles.status} role="status">
          {sent}
        </p>
        {record.excluded ? (
          <p className={styles.status}>
            Not tested, not counted as a player:{" "}
            {record.excluded === "noConsent"
              ? "no consent"
              : "has seen or played Worldbound before"}
            .
          </p>
        ) : (
          <AnswersList record={record} name={name} />
        )}
        <CopyBox label="Players row" text={playersRow(record, name)} />
        <CopyBox label="Record" text={JSON.stringify(record, null, 2)} />
        <div className={styles.actions}>
          <button
            type="button"
            className={controls.primary}
            onClick={deleteAndFinish}
          >
            Delete and finish
          </button>
        </div>
      </main>
    );
  }

  const ready = player && device && phone && browser;
  return (
    <main className={styles.screen}>
      <Heading>Playtest setup</Heading>
      <p className={styles.body}>Build {COMMIT}</p>
      <p className={styles.status} role="status">
        {sendState.kind === "noToken"
          ? "No laptop link: open the address the laptop printed. The record stays on this phone."
          : laptop === "checking"
            ? "Checking the laptop…"
            : laptop === "yes"
              ? "Laptop connected"
              : "Laptop not reachable: the record stays on this phone"}
      </p>
      {!store.persistent && (
        <p className={styles.status}>
          Storage is blocked: the record lasts only until a reload.
        </p>
      )}
      <Choice
        legend="Player"
        name="player"
        options={PLAYERS.map((p) => ({ value: p, label: p }))}
        value={player}
        onChange={setPlayer}
      />
      <Choice
        legend="Whose phone"
        name="device"
        options={[
          { value: "own", label: "Player's own" },
          { value: "facilitator", label: "Facilitator's" },
        ]}
        value={device}
        onChange={setDevice}
      />
      <Choice
        legend="Phone kind"
        name="phone"
        options={[
          { value: "iPhone", label: "iPhone" },
          { value: "Android", label: "Android" },
        ]}
        value={phone}
        onChange={setPhone}
      />
      <Choice
        legend="Browser"
        name="browser"
        options={[
          { value: "Safari", label: "Safari" },
          { value: "Chrome", label: "Chrome" },
          { value: "Other", label: "Other" },
        ]}
        value={browser}
        onChange={setBrowser}
      />
      <div className={styles.actions}>
        <button
          type="button"
          className={controls.primary}
          aria-disabled={!ready}
          onClick={handOver}
        >
          Hand over
        </button>
        {!ready && (
          <p className={styles.body}>
            Choose the player, whose phone, the phone kind and the browser.
          </p>
        )}
      </div>
    </main>
  );
}
