// The one storage adapter (AD-8, AR-7). Only this module touches browser
// storage. The device keeps three values: the intro flag (FR-2), the last
// traveller name (FR-1) and, since Story 6.1 (FR-20, PRD Decision S), the
// saved journey as JSON (`{ schemaVersion, state }`, validated by
// src/app/save.ts). Every key starts with `worldbound.`, because the GitHub
// Pages origin is shared with other sites.
//
// Every access is wrapped in try/catch. When storage is blocked, values live in
// memory for the current page load only, so the game still works and the intro
// shows again on every load (FR-2 assumption, EXPERIENCE → Storage unavailable).

const KEYS = {
  introSeen: "worldbound.introSeen",
  lastName: "worldbound.lastName",
  journey: "worldbound.journey",
} as const;

type Key = (typeof KEYS)[keyof typeof KEYS];

export interface DeviceStorage {
  /** True when values survive a reload (browser storage is usable). */
  readonly persistent: boolean;
  introSeen(): boolean;
  markIntroSeen(): void;
  /** The last name the player entered, or "" if none. */
  lastName(): string;
  /** Stores the name; an empty name clears it. */
  setLastName(name: string): void;
  /**
   * The stored journey (Story 6.1) exactly as stored, or null if none. It is
   * not trusted: src/app/save.ts parses and validates it.
   */
  loadJourney(): unknown | null;
  /** Stores the journey JSON (from `toSave`). */
  saveJourney(json: string): void;
  /** Removes the stored journey (Start over, or an unreadable save). */
  clearJourney(): void;
}

/** Returns browser storage only if it can actually be written. */
function usableLocalStorage(): Storage | null {
  try {
    const storage = window.localStorage;
    const probe = "worldbound.probe";
    storage.setItem(probe, "1");
    storage.removeItem(probe);
    return storage;
  } catch {
    return null;
  }
}

/**
 * Creates the adapter. `backend` is injectable for tests; by default it is the
 * browser's localStorage, or `null` when that is blocked.
 */
export function createDeviceStorage(
  backend: Storage | null = usableLocalStorage(),
): DeviceStorage {
  // What this page load last wrote, with null for a removal. It wins over the
  // backend, so a write that throws (for example a full quota) still holds for
  // the rest of the page load instead of reading back the old stored value.
  const memory = new Map<Key, string | null>();

  const read = (key: Key): string | null => {
    if (memory.has(key)) return memory.get(key) ?? null;
    if (backend) {
      try {
        return backend.getItem(key);
      } catch {
        // Unreadable storage: treat the value as missing.
      }
    }
    return null;
  };

  const write = (key: Key, value: string | null): void => {
    memory.set(key, value);
    if (!backend) return;
    try {
      if (value === null) backend.removeItem(key);
      else backend.setItem(key, value);
    } catch {
      // Keep the in-memory value; the game must never crash on storage.
    }
  };

  return {
    persistent: backend !== null,
    introSeen: () => read(KEYS.introSeen) === "1",
    markIntroSeen: () => write(KEYS.introSeen, "1"),
    lastName: () => read(KEYS.lastName) ?? "",
    setLastName: (name) => write(KEYS.lastName, name === "" ? null : name),
    loadJourney: () => read(KEYS.journey),
    saveJourney: (json) => write(KEYS.journey, json),
    clearJourney: () => write(KEYS.journey, null),
  };
}

/**
 * Story 4.6: the playtest record on the phone (spec-4-6 → Storage). Only the
 * playtest build calls this, so the normal bundle drops it and its key.
 * The record is kept as raw JSON; the playtest code validates it.
 */
export interface PlaytestStorage {
  /** True when the record survives a reload (AC 9). */
  readonly persistent: boolean;
  /** The stored record as JSON, or null. */
  readPlaytestRecord(): string | null;
  writePlaytestRecord(json: string): void;
  /**
   * Removes every `worldbound.*` key: the record, the stored traveller name
   * and the intro flag, so the next player starts as a first visit (AC 7).
   */
  clearPlaytest(): void;
}

export function createPlaytestStorage(
  backend: Storage | null = usableLocalStorage(),
): PlaytestStorage {
  const key = "worldbound.playtest.record";
  let memory: string | null = null;
  return {
    persistent: backend !== null,
    readPlaytestRecord() {
      // What this page load wrote wins, as in createDeviceStorage.
      if (memory !== null || !backend) return memory;
      try {
        return backend.getItem(key);
      } catch {
        return null;
      }
    },
    writePlaytestRecord(json) {
      memory = json;
      try {
        backend?.setItem(key, json);
      } catch {
        // Keep the in-memory copy; the laptop copy still holds the record.
      }
    },
    clearPlaytest() {
      memory = null;
      if (!backend) return;
      try {
        const keys: string[] = [];
        for (let i = 0; i < backend.length; i++) {
          const k = backend.key(i);
          if (k !== null && k.startsWith("worldbound.")) keys.push(k);
        }
        for (const k of keys) backend.removeItem(k);
      } catch {
        // Nothing more can be done; Setup shows that storage is blocked.
      }
    },
  };
}
