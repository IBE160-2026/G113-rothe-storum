// Story 4.6: the playtest build's own screens around the game (spec-4-6 →
// Screens). Only the facilitator uses them; they are in English like the
// rest of the app (NFR-6). Lazy-loaded from App.tsx, and only in the
// playtest build.
// - Setup: P1–P5, whose phone, phone kind and browser; "Hand over" starts
//   the normal Start screen (AC 2).
// - The journey: the normal game, unchanged, with the recorder beside it.
// - Export: after "New journey" on the Journey summary or in the menu. The
//   record as JSON and as one Players row; "Delete and finish" clears every
//   `worldbound.*` key and returns to Setup (AC 7).
// - Interrupted: a record without an end at page load (a reload, AC 5).
//   Only reloads during play are counted: after the end, or once Export was
//   opened from Interrupted, a page load opens Export again (decision D1 in
//   the review, 2026-12-01).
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
  appendEvents,
  parseRecord,
  playersRow,
  type PlaytestEvent,
  type PlaytestRecord,
} from "./record";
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

type Phase = "setup" | "game" | "export" | "interrupted";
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
    // Not the player's reload: the journey ended, or Export was opened.
    if (found.endedAt || found.exportedAt) {
      return { phase: "export" as Phase, record: found };
    }
    const reloaded = { ...found, reloads: found.reloads + 1 };
    return { phase: "interrupted" as Phase, record: reloaded };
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
    setPhase("game");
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
          onJourneyOver: () => setPhase("export"),
          recorder: <RecorderBridge key={session} onDiff={onDiff} />,
        })}
      </>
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
