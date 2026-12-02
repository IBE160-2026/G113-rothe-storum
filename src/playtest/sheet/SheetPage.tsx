// Story 4.6 part 2 (spec-4-6-digital-playtest): the observation sheet on the
// facilitator's laptop. The fields are the plan's (SHEET_FIELDS, in order).
// The record and the phone answers are shown read-only next to them; the
// facilitator's own fields are ticks and choices with optional notes. Every
// change is saved at once as `<sessionId>.sheet.json`. The page polls the
// laptop every 2 seconds and picks the newest session (by hand-over time)
// by itself, so the ticks never jump to an older, stale session.
// The clocks are only here, never on the phone. English, like the other
// facilitator screens (NFR-6). Free text says "No names".
import {
  useCallback,
  useEffect,
  useMemo,
  useRef,
  useState,
  type ReactNode,
} from "react";
import destinations from "../../../content/destinations.json";
import {
  DISCARD_REASONS,
  DISCARD_TEXT,
  finished,
  HELP_KINDS,
  HELP_TEXT,
  legsOf,
  MAX_TEXT,
  outcomeText,
  parseSheet,
  playersRow,
  Q3_OPTIONS,
  q3Text,
  SCREENS,
  SCREEN_TEXT,
  SESSIONS_PATH,
  SHEET_FIELDS,
  STOP_REASONS,
  STOP_REASON_TEXT,
  type PlaytestAnswers,
  type PlaytestRecord,
  type PlaytestSheet,
  type ScreenId,
} from "../record";
import { tokenFromLocation } from "../sender";
import { createSheetSaver, type SaveState } from "./saver";
import styles from "./SheetPage.module.css";

interface Session {
  record: PlaytestRecord;
  sheet: PlaytestSheet | null;
}

type Notes = NonNullable<PlaytestSheet["notes"]>;
type Field = (typeof SHEET_FIELDS)[number];

const POLL_MS = 2000;

const names = new Map<string, string>([
  [destinations.home.id, destinations.home.name],
  ...destinations.destinations.map((d) => [d.id, d.name] as [string, string]),
]);
const placeName = (id: string) => names.get(id) ?? id;

function clock(iso: string | undefined): string {
  if (!iso) return "—";
  return new Date(iso).toLocaleTimeString("en-GB");
}

function minutes(ms: number): string {
  const s = Math.max(0, Math.floor(ms / 1000));
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
}

function lastEventMs(record: PlaytestRecord): number {
  const last = record.events.at(-1);
  const origin = Date.parse(record.journeyStartedAt ?? record.startedAt);
  return last ? origin + last.t * 1000 : origin;
}

function emptySheet(sessionId: string): PlaytestSheet {
  return { version: 1, sessionId, updatedAt: new Date().toISOString() };
}

/** No control characters in a one-line note. */
function clean(text: string): string {
  return text.replace(/\p{Cc}/gu, " ").slice(0, MAX_TEXT);
}

function Row({ field, children }: { field: Field; children: ReactNode }) {
  return (
    <section className={styles.row} aria-label={field} data-field={field}>
      <h2 className={styles.label}>{field}</h2>
      <div className={styles.value}>{children}</div>
    </section>
  );
}

function Radios<T extends string>({
  name,
  legend,
  options,
  value,
  onChange,
}: {
  name: string;
  legend: string;
  options: readonly { value: T; label: string }[];
  value: T | undefined;
  onChange: (value: T) => void;
}) {
  return (
    <fieldset className={styles.fieldset}>
      <legend className={styles.visuallyHidden}>{legend}</legend>
      {options.map((o) => (
        <label key={o.value} className={styles.choice}>
          <input
            type="radio"
            name={name}
            checked={value === o.value}
            onChange={() => onChange(o.value)}
          />
          {o.label}
        </label>
      ))}
    </fieldset>
  );
}

function ScreenTicks({
  legend,
  value,
  onChange,
}: {
  legend: string;
  value: readonly ScreenId[] | undefined;
  onChange: (value: ScreenId[]) => void;
}) {
  const ticks = value ?? [];
  return (
    <fieldset className={styles.fieldset}>
      <legend className={styles.visuallyHidden}>{legend}</legend>
      {SCREENS.map((s) => (
        <label key={s} className={styles.choice}>
          <input
            type="checkbox"
            checked={ticks.includes(s)}
            onChange={(e) =>
              onChange(
                SCREENS.filter((x) =>
                  x === s ? e.target.checked : ticks.includes(x),
                ),
              )
            }
          />
          {SCREEN_TEXT[s]}
        </label>
      ))}
    </fieldset>
  );
}

function Note({
  label,
  value,
  onChange,
}: {
  label: string;
  value: string | undefined;
  onChange: (value: string) => void;
}) {
  return (
    <label className={styles.note}>
      <span>
        {label} <span className={styles.muted}>(optional, No names)</span>
      </span>
      <input
        type="text"
        autoComplete="off"
        maxLength={MAX_TEXT}
        value={value ?? ""}
        onChange={(e) => onChange(clean(e.target.value))}
      />
    </label>
  );
}

function Select<T extends string>({
  label,
  options,
  value,
  onChange,
}: {
  label: string;
  options: readonly { value: T; label: string }[];
  value: T | undefined;
  onChange: (value: T) => void;
}) {
  return (
    <label className={styles.inline}>
      {label}{" "}
      <select
        value={value ?? ""}
        onChange={(e) => onChange(e.target.value as T)}
      >
        <option value="" disabled>
          choose
        </option>
        {options.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
    </label>
  );
}

const screenOptions = SCREENS.map((s) => ({ value: s, label: SCREEN_TEXT[s] }));
const stopOptions = STOP_REASONS.map((r) => ({
  value: r,
  label: STOP_REASON_TEXT[r],
}));

function legText(record: PlaytestRecord, index: number): string {
  const e = record.events[index];
  return e?.type === "leg"
    ? `${placeName(e.from)} → ${placeName(e.to)} ${e.mode}`
    : "?";
}

function PhoneAnswer({
  record,
  question,
}: {
  record: PlaytestRecord;
  question: 1 | 2 | 3 | 4;
}) {
  const a = record.answers ?? {};
  const none = <span className={styles.muted}>not answered on the phone</span>;
  let text: ReactNode = none;
  if (question === 1 && (a.q1 || a.q1DontKnow)) {
    text = a.q1DontKnow ? "«Vet ikke» (counts as not understood)" : `«${a.q1}»`;
  } else if (question === 2 && a.sm2b) {
    const legs = (a.sm2bLegs ?? []).map((i) => legText(record, i));
    text =
      a.sm2b === "yes"
        ? `Ja${legs.length ? `: ${legs.join(", ")}` : ""}`
        : a.sm2b === "no"
          ? "Nei"
          : "Vet ikke (counts as no)";
  } else if (question === 3 && (a.q3 || a.q3Open)) {
    // The open answer first, word for word, then the ticks (decision 3).
    text = q3Text(a, "label");
  } else if (question === 4 && a.q4 !== undefined) {
    text = String(a.q4);
  }
  return <p className={styles.readOnly}>Phone: {text}</p>;
}

/** Q1–Q4 taken on paper after a tooling fault (source: paper, P9). */
function PaperAnswers({
  record,
  value,
  onChange,
}: {
  record: PlaytestRecord;
  value: PlaytestAnswers | undefined;
  onChange: (value: PlaytestAnswers | undefined) => void;
}) {
  const a = value ?? {};
  const set = (patch: Partial<PlaytestAnswers>) => {
    const next: PlaytestAnswers = { ...a, ...patch };
    for (const k of Object.keys(next) as (keyof PlaytestAnswers)[]) {
      if (next[k] === undefined || next[k] === "") delete next[k];
    }
    onChange(Object.keys(next).length ? next : undefined);
  };
  const legs = legsOf(record);
  const q3 = a.q3 ?? [];
  return (
    <details className={styles.paper} open={value !== undefined}>
      <summary>Answers taken on paper (only after a tooling fault)</summary>
      <label className={styles.note}>
        <span>
          Q1 goal <span className={styles.muted}>(No names)</span>
        </span>
        <input
          type="text"
          autoComplete="off"
          maxLength={MAX_TEXT}
          value={a.q1 ?? ""}
          onChange={(e) =>
            set({
              q1: clean(e.target.value) || undefined,
              q1DontKnow: undefined,
            })
          }
        />
      </label>
      <label className={styles.choice}>
        <input
          type="checkbox"
          checked={a.q1DontKnow === true}
          onChange={(e) =>
            set({
              q1DontKnow: e.target.checked ? true : undefined,
              ...(e.target.checked ? { q1: undefined } : {}),
            })
          }
        />
        Q1 don't know
      </label>
      <Radios
        name={`paper-sm2b-${record.sessionId}`}
        legend="SM-2b on paper"
        options={[
          { value: "yes", label: "SM-2b yes" },
          { value: "no", label: "no" },
          { value: "dontKnow", label: "don't know" },
        ]}
        value={a.sm2b}
        onChange={(sm2b) =>
          set({ sm2b, ...(sm2b !== "yes" ? { sm2bLegs: undefined } : {}) })
        }
      />
      {a.sm2b === "yes" && legs.length > 0 && (
        <fieldset className={styles.fieldset}>
          <legend>When? Which route?</legend>
          {legs.map((leg) => (
            <label key={leg.index} className={styles.choice}>
              <input
                type="checkbox"
                checked={(a.sm2bLegs ?? []).includes(leg.index)}
                onChange={(e) => {
                  const now = a.sm2bLegs ?? [];
                  const next = e.target.checked
                    ? [...now, leg.index].sort((x, y) => x - y)
                    : now.filter((i) => i !== leg.index);
                  set({ sm2bLegs: next.length ? next : undefined });
                }}
              />
              {legText(record, leg.index)}
            </label>
          ))}
        </fieldset>
      )}
      <label className={styles.note}>
        <span>
          Q3 open answer, word for word{" "}
          <span className={styles.muted}>(No names)</span>
        </span>
        <input
          type="text"
          autoComplete="off"
          maxLength={MAX_TEXT}
          value={a.q3Open ?? ""}
          onChange={(e) => set({ q3Open: clean(e.target.value) || undefined })}
        />
      </label>
      <fieldset className={styles.fieldset}>
        <legend>Q3 categories (paper, after the open answer)</legend>
        {Q3_OPTIONS.map((o) => (
          <label key={o.id} className={styles.choice}>
            <input
              type="checkbox"
              checked={q3.includes(o.id)}
              onChange={(e) => {
                const on = e.target.checked;
                let next = on
                  ? o.id === "nothing"
                    ? ["nothing" as const]
                    : [...q3.filter((x) => x !== "nothing"), o.id]
                  : q3.filter((x) => x !== o.id);
                next = Q3_OPTIONS.map((x) => x.id).filter((x) =>
                  next.includes(x),
                );
                set({
                  q3: next.length ? next : undefined,
                  ...(next.includes("other") ? {} : { q3Other: undefined }),
                });
              }}
            />
            {o.english}
          </label>
        ))}
      </fieldset>
      {q3.includes("other") && (
        <Note
          label="Q3 other"
          value={a.q3Other}
          onChange={(v) => set({ q3Other: v || undefined })}
        />
      )}
      <Radios
        name={`paper-q4-${record.sessionId}`}
        legend="Q4 on paper"
        options={(["1", "2", "3", "4", "5"] as const).map((n) => ({
          value: n,
          label: `Q4 ${n}`,
        }))}
        value={a.q4 === undefined ? undefined : (String(a.q4) as "1")}
        onChange={(n) => set({ q4: Number(n) })}
      />
      {value !== undefined && (
        <button
          type="button"
          className={styles.small}
          onClick={() => onChange(undefined)}
        >
          Clear the paper answers
        </button>
      )}
    </details>
  );
}

function SheetForm({
  record,
  sheet,
  now,
  onChange,
}: {
  record: PlaytestRecord;
  sheet: PlaytestSheet;
  now: number;
  onChange: (patch: Partial<PlaytestSheet>) => void;
}) {
  const notes = sheet.notes ?? {};
  const setNote = (key: keyof Notes, value: string) => {
    const next: Notes = { ...notes, [key]: value || undefined };
    if (!value) delete next[key];
    onChange({ notes: Object.keys(next).length ? next : undefined });
  };
  const done = finished(record);
  const ended = record.endedAt !== undefined;
  const legs = legsOf(record);
  const rejected = record.events.flatMap((e, i) =>
    e.type === "rejected" ? [{ index: i, code: e.code, t: e.t }] : [],
  );
  const verdict = (i: number) =>
    sheet.notAllowed?.find((n) => n.event === i)?.reasonEnough;
  const sinceStart = record.journeyStartedAt
    ? (record.endedAt ? Date.parse(record.endedAt) : now) -
      Date.parse(record.journeyStartedAt)
    : null;
  const sinceLast =
    (record.endedAt ? Date.parse(record.endedAt) : now) - lastEventMs(record);
  const r = record.result;

  return (
    <div className={styles.form}>
      <Row field="Player">
        <p className={styles.player}>{record.player}</p>
      </Row>
      <Row field="Phone kind and browser">
        <p className={styles.readOnly}>
          {record.phone} / {record.browser} (
          {record.device === "own" ? "own phone" : "facilitator's phone"})
        </p>
      </Row>
      <Row field="Build (commit hash)">
        <p className={styles.readOnly}>{record.commit}</p>
      </Row>
      <Row field="Seen Worldbound before?">
        <p className={styles.readOnly}>
          Consent:{" "}
          {record.consentAt
            ? `yes (${clock(record.consentAt)})`
            : record.excluded === "noConsent"
              ? "no: not tested"
              : "not yet"}
          {" · "}Seen before:{" "}
          {record.seenBefore === undefined
            ? "not yet"
            : record.seenBefore
              ? "yes: not tested"
              : "no"}
        </p>
      </Row>
      <Row field="Start and end time">
        <p className={styles.readOnly}>
          Hand-over {clock(record.startedAt)} · journey{" "}
          {clock(record.journeyStartedAt)} · end {clock(record.endedAt)} ·
          reloads {record.reloads}
        </p>
        <div className={styles.clocks} aria-label="Clocks (laptop only)">
          <p>
            <span className={styles.muted}>Since the journey started</span>{" "}
            <strong data-clock="start">
              {sinceStart === null ? "—" : minutes(sinceStart)}
            </strong>{" "}
            <span className={styles.muted}>(25 min rule)</span>
          </p>
          <p>
            <span className={styles.muted}>Since the last event</span>{" "}
            <strong data-clock="last">{minutes(sinceLast)}</strong>{" "}
            <span className={styles.muted}>
              (a hint for the 3 min rule: an action is not progress, and
              not-allowed taps count as events)
            </span>
          </p>
        </div>
      </Row>
      <Row field="Session valid?">
        <Radios
          name={`valid-${record.sessionId}`}
          legend="Session valid?"
          options={[
            { value: "yes", label: "yes" },
            { value: "discarded", label: "discarded" },
          ]}
          value={sheet.valid}
          onChange={(valid) =>
            onChange({
              valid,
              ...(valid === "yes" ? { discardReason: undefined } : {}),
            })
          }
        />
        {sheet.valid === "discarded" && (
          <>
            <Radios
              name={`discard-${record.sessionId}`}
              legend="Why discarded"
              options={DISCARD_REASONS.map((d) => ({
                value: d,
                label: DISCARD_TEXT[d],
              }))}
              value={sheet.discardReason}
              onChange={(discardReason) => onChange({ discardReason })}
            />
            <Note
              label="Why"
              value={notes.discard}
              onChange={(v) => setNote("discard", v)}
            />
          </>
        )}
        <p className={styles.muted}>
          A fault in the playtest tooling: finish on paper; the session stays
          valid (discard only if paper is impossible too).
        </p>
      </Row>
      <Row field="Finished?">
        <p className={styles.readOnly} data-derived="finished">
          {done
            ? "yes (reached the Journey summary)"
            : record.stoppedEarly
              ? `no (stopped: ${STOP_REASON_TEXT[record.stoppedEarly]})`
              : ended
                ? "no"
                : "still playing"}
        </p>
      </Row>
      <Row field="Help given">
        <Radios
          name={`help-${record.sessionId}`}
          legend="Help given"
          options={[
            { value: "none", label: "none" },
            { value: "given", label: "help given" },
          ]}
          value={sheet.help}
          onChange={(help) =>
            onChange({
              help,
              ...(help === "none" ? { helpGiven: undefined } : {}),
            })
          }
        />
        {sheet.help === "given" && (
          <div className={styles.stack}>
            {(sheet.helpGiven ?? []).map((h, i) => (
              <div key={i} className={styles.inlineRow}>
                <Select
                  label="What"
                  options={HELP_KINDS.map((k) => ({
                    value: k,
                    label: HELP_TEXT[k],
                  }))}
                  value={h.kind}
                  onChange={(kind) =>
                    onChange({
                      helpGiven: (sheet.helpGiven ?? []).map((x, j) =>
                        j === i ? { ...x, kind } : x,
                      ),
                    })
                  }
                />
                <Select
                  label="on"
                  options={screenOptions}
                  value={h.screen}
                  onChange={(screen) =>
                    onChange({
                      helpGiven: (sheet.helpGiven ?? []).map((x, j) =>
                        j === i ? { ...x, screen } : x,
                      ),
                    })
                  }
                />
                <button
                  type="button"
                  className={styles.small}
                  onClick={() => {
                    const next = (sheet.helpGiven ?? []).filter(
                      (_, j) => j !== i,
                    );
                    onChange({ helpGiven: next.length ? next : undefined });
                  }}
                >
                  Remove
                </button>
              </div>
            ))}
            {(sheet.helpGiven?.length ?? 0) < 20 && (
              <button
                type="button"
                className={styles.small}
                onClick={() =>
                  onChange({
                    helpGiven: [
                      ...(sheet.helpGiven ?? []),
                      { kind: "namedButton", screen: "map" },
                    ],
                  })
                }
              >
                Add help
              </button>
            )}
            <Note
              label="What was said"
              value={notes.help}
              onChange={(v) => setNote("help", v)}
            />
          </div>
        )}
        <label className={styles.choice}>
          <input
            type="checkbox"
            checked={sheet.helpOutside === true}
            onChange={(e) =>
              onChange({ helpOutside: e.target.checked ? true : undefined })
            }
          />
          help outside the game (phone, Wi-Fi, zoom): not help
        </label>
      </Row>
      <Row field="Finished without help?">
        <p className={styles.readOnly} data-derived="withoutHelp">
          {sheet.help === undefined
            ? "tick Help given first"
            : done && sheet.help === "none"
              ? "yes"
              : "no"}
        </p>
      </Row>
      <Row field="Where it stopped (if not finished)">
        {done ? (
          <p className={styles.muted}>finished: nothing to fill in</p>
        ) : (
          <div className={styles.inlineRow}>
            <Select
              label="Screen"
              options={screenOptions}
              value={sheet.stoppedAt}
              onChange={(stoppedAt) => onChange({ stoppedAt })}
            />
            <Select
              label="Why"
              options={stopOptions}
              value={sheet.stopReason ?? record.stoppedEarly}
              onChange={(stopReason) => onChange({ stopReason })}
            />
            <Note
              label="What happened"
              value={notes.stopped}
              onChange={(v) => setNote("stopped", v)}
            />
          </div>
        )}
      </Row>
      <Row field="Outcome">
        <p className={styles.readOnly}>{outcomeText(r) || "—"}</p>
      </Row>
      <Row field="Stamps, days used, money left">
        <p className={styles.readOnly}>
          {r ? `${r.stamps} · ${r.daysUsed} · €${r.moneyLeft}` : "—"}
        </p>
      </Row>
      <Row field="Transport per leg">
        <ol className={styles.legs}>
          {legs.map((leg) => (
            <li key={leg.index}>{legText(record, leg.index)}</li>
          ))}
          {record.events.some((e) => e.type === "callHome") && (
            <li>call home</li>
          )}
        </ol>
        <label className={styles.choice}>
          <input
            type="checkbox"
            checked={sheet.recordMatches === true}
            onChange={(e) => onChange({ recordMatches: e.target.checked })}
          />
          matches what I saw on the summary
        </label>
        <Note
          label="Difference (a finding)"
          value={notes.difference}
          onChange={(v) => setNote("difference", v)}
        />
      </Row>
      <Row field="Actions not allowed (what they tried)">
        {rejected.length === 0 ? (
          <p className={styles.muted}>none recorded</p>
        ) : (
          <ul className={styles.stack}>
            {rejected.map((x) => (
              <li key={x.index} className={styles.inlineRow}>
                <span>
                  {x.code}{" "}
                  <span className={styles.muted}>at {minutes(x.t * 1000)}</span>
                </span>
                <Radios
                  name={`enough-${record.sessionId}-${x.index}`}
                  legend={`Reason enough for ${x.code}?`}
                  options={[
                    { value: "yes", label: "reason enough" },
                    { value: "no", label: "not enough" },
                  ]}
                  value={
                    verdict(x.index) === undefined
                      ? undefined
                      : verdict(x.index)
                        ? "yes"
                        : "no"
                  }
                  onChange={(v) =>
                    onChange({
                      notAllowed: [
                        ...(sheet.notAllowed ?? []).filter(
                          (n) => n.event !== x.index,
                        ),
                        { event: x.index, reasonEnough: v === "yes" },
                      ].sort((a, b) => a.event - b.event),
                    })
                  }
                />
              </li>
            ))}
          </ul>
        )}
        <Note
          label="What they tried"
          value={notes.notAllowed}
          onChange={(v) => setNote("notAllowed", v)}
        />
      </Row>
      <Row field="Moments of hesitation">
        <ScreenTicks
          legend="Moments of hesitation"
          value={sheet.hesitation}
          onChange={(v) => onChange({ hesitation: v.length ? v : undefined })}
        />
        <Note
          label="What happened"
          value={notes.hesitation}
          onChange={(v) => setNote("hesitation", v)}
        />
      </Row>
      <Row field="Bugs or layout problems">
        <ScreenTicks
          legend="Bugs or layout problems"
          value={sheet.bugs}
          onChange={(v) => onChange({ bugs: v.length ? v : undefined })}
        />
        <Note
          label="What"
          value={notes.bugs}
          onChange={(v) => setNote("bugs", v)}
        />
      </Row>
      <Row field="Q1 goal understood">
        <PhoneAnswer record={record} question={1} />
      </Row>
      <Row field="SM-2b answer (word for word)">
        <PhoneAnswer record={record} question={2} />
      </Row>
      <Row field="Q3 confusing">
        <PhoneAnswer record={record} question={3} />
      </Row>
      <Row field="Q4 play again (1–5)">
        <PhoneAnswer record={record} question={4} />
      </Row>
      <PaperAnswers
        record={record}
        value={sheet.paperAnswers}
        onChange={(paperAnswers) => onChange({ paperAnswers })}
      />
      <Note
        label="Other notes"
        value={notes.other}
        onChange={(v) => setNote("other", v)}
      />
      <label className={styles.note}>
        <span>Players row (as the report will print it)</span>
        <textarea
          readOnly
          rows={3}
          value={playersRow(record, placeName, sheet)}
        />
      </label>
    </div>
  );
}

export function SheetPage({
  token = tokenFromLocation(location.search),
  pollMs = POLL_MS,
}: {
  token?: string | null;
  pollMs?: number;
}) {
  const [sessions, setSessions] = useState<Session[] | null>(null);
  const [error, setError] = useState(false);
  const [chosen, setChosen] = useState<string | null>(null);
  const [drafts, setDrafts] = useState<Record<string, PlaytestSheet>>({});
  const [saves, setSaves] = useState<Record<string, SaveState>>({});
  const [now, setNow] = useState(() => Date.now());
  const draftsRef = useRef(drafts);

  const saver = useMemo(
    () =>
      token
        ? createSheetSaver(token, (id, state) =>
            setSaves((s) => ({ ...s, [id]: state })),
          )
        : null,
    [token],
  );

  useEffect(() => {
    if (!token) return;
    let live = true;
    async function poll() {
      try {
        const response = await fetch(`${SESSIONS_PATH}?k=${token}`, {
          cache: "no-store",
        });
        if (!response.ok) throw new Error(String(response.status));
        const data = (await response.json()) as { sessions: Session[] };
        if (!live) return;
        setSessions(data.sessions);
        setError(false);
        // A session seen for the first time starts from the saved sheet.
        const fresh: Record<string, PlaytestSheet> = {};
        for (const s of data.sessions) {
          const id = s.record.sessionId;
          if (!draftsRef.current[id]) fresh[id] = s.sheet ?? emptySheet(id);
        }
        if (Object.keys(fresh).length) {
          draftsRef.current = { ...draftsRef.current, ...fresh };
          setDrafts(draftsRef.current);
        }
      } catch {
        if (live) setError(true);
      }
    }
    void poll();
    const timer = setInterval(() => void poll(), pollMs);
    return () => {
      live = false;
      clearInterval(timer);
    };
  }, [token, pollMs]);

  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(timer);
  }, []);

  const update = useCallback(
    (id: string, patch: Partial<PlaytestSheet>) => {
      const base = draftsRef.current[id] ?? emptySheet(id);
      const next = {
        ...base,
        ...patch,
        updatedAt: new Date().toISOString(),
      } as PlaytestSheet;
      for (const k of Object.keys(next) as (keyof PlaytestSheet)[]) {
        if (next[k] === undefined) delete next[k];
      }
      draftsRef.current = { ...draftsRef.current, [id]: next };
      setDrafts(draftsRef.current);
      if (!parseSheet(next)) {
        setSaves((s) => ({ ...s, [id]: { kind: "failed" } }));
        return;
      }
      saver?.save(next);
    },
    [saver],
  );

  if (!token) {
    return (
      <main className={styles.page}>
        <h1>Playtest sheet</h1>
        <p role="status">
          No token: open the sheet address the laptop printed.
        </p>
      </main>
    );
  }

  const list = sessions ?? [];
  // Newest hand-over first (the server sorts by `startedAt`), so the choice
  // is the same on every poll until the next player is handed the phone.
  const auto = list[0] ?? null;
  const current = list.find((s) => s.record.sessionId === chosen) ?? auto;
  const id = current?.record.sessionId;
  const save = id ? saves[id] : undefined;

  return (
    <main className={styles.page}>
      <header className={styles.header}>
        <h1 className={styles.title}>
          Playtest sheet{current ? ` · ${current.record.player}` : ""}
        </h1>
        <p className={styles.status} role="status">
          {error
            ? "Cannot read the records: is the preview running?"
            : sessions === null
              ? "Loading…"
              : !save || save.kind === "idle"
                ? ""
                : save.kind === "saving"
                  ? "Saving…"
                  : save.kind === "saved"
                    ? `Saved ✓ ${save.at.toLocaleTimeString("en-GB")}`
                    : "Not saved: check the last change, or use paper"}
        </p>
        {list.length > 0 && (
          <label className={styles.inline}>
            Session{" "}
            <select
              value={chosen ?? ""}
              onChange={(e) => setChosen(e.target.value || null)}
            >
              <option value="">newest (automatic)</option>
              {list.map((s) => (
                <option key={s.record.sessionId} value={s.record.sessionId}>
                  {s.record.player} · {clock(s.record.startedAt)}
                  {s.record.excluded ? " · not tested" : ""}
                  {s.record.answers?.doneAt ? " · questions done" : ""}
                </option>
              ))}
            </select>
          </label>
        )}
      </header>
      {sessions !== null && !current && (
        <p>No session yet: hand over a phone first.</p>
      )}
      {current && id && (
        <SheetForm
          key={id}
          record={current.record}
          sheet={drafts[id] ?? emptySheet(id)}
          now={now}
          onChange={(patch) => update(id, patch)}
        />
      )}
    </main>
  );
}
