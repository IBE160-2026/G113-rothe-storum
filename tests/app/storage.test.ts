// @vitest-environment jsdom
// AD-8 / AR-7 storage adapter (Story 1.5): the intro flag (FR-2) and the last
// name (FR-1) are the only values kept on the device; a journey is never saved
// (Decision L). Blocked or throwing storage never crashes the game.
import { beforeEach, describe, expect, it } from "vitest";
import {
  createDeviceStorage,
  createPlaytestStorage,
} from "../../src/app/storage";

/** A Storage whose every method throws, like Safari with storage disabled. */
function throwingStorage(): Storage {
  const fail = () => {
    throw new DOMException("blocked", "SecurityError");
  };
  return {
    length: 0,
    clear: fail,
    getItem: fail,
    key: fail,
    removeItem: fail,
    setItem: fail,
  };
}

beforeEach(() => {
  window.localStorage.clear();
});

describe("AD-8 device storage (FR-1, FR-2)", () => {
  it("starts with no intro flag and no name", () => {
    const storage = createDeviceStorage(window.localStorage);
    expect(storage.persistent).toBe(true);
    expect(storage.introSeen()).toBe(false);
    expect(storage.lastName()).toBe("");
  });

  it("keeps the intro flag and the last name across adapter instances (reloads)", () => {
    createDeviceStorage(window.localStorage).markIntroSeen();
    createDeviceStorage(window.localStorage).setLastName("Ingrid");

    const reloaded = createDeviceStorage(window.localStorage);
    expect(reloaded.introSeen()).toBe(true);
    expect(reloaded.lastName()).toBe("Ingrid");
  });

  it("clears the name when an empty name is stored", () => {
    const storage = createDeviceStorage(window.localStorage);
    storage.setLastName("Ingrid");
    storage.setLastName("");
    expect(storage.lastName()).toBe("");
    expect(window.localStorage.length).toBe(0);
  });

  it("stores only the intro flag and the name, never a journey (Decision L)", () => {
    const storage = createDeviceStorage(window.localStorage);
    storage.markIntroSeen();
    storage.setLastName("Ingrid");

    const keys = Array.from({ length: window.localStorage.length }, (_, i) =>
      window.localStorage.key(i),
    ).sort();
    expect(keys).toEqual(["worldbound.introSeen", "worldbound.lastName"]);
  });

  it("falls back to memory for this page load when storage is blocked", () => {
    const storage = createDeviceStorage(null);
    expect(storage.persistent).toBe(false);

    storage.markIntroSeen();
    storage.setLastName("Ingrid");
    expect(storage.introSeen()).toBe(true);
    expect(storage.lastName()).toBe("Ingrid");

    // A reload starts a new adapter: nothing survived, so the intro shows again.
    const reloaded = createDeviceStorage(null);
    expect(reloaded.introSeen()).toBe(false);
    expect(reloaded.lastName()).toBe("");
  });

  it("never throws when every storage call throws", () => {
    const storage = createDeviceStorage(throwingStorage());

    expect(() => storage.markIntroSeen()).not.toThrow();
    expect(() => storage.setLastName("Ingrid")).not.toThrow();
    expect(storage.introSeen()).toBe(true);
    expect(storage.lastName()).toBe("Ingrid");
  });

  it("keeps a write that fails after the probe for the rest of the page load", () => {
    // Usable at start, then full: reads succeed, writes throw (QuotaExceeded).
    window.localStorage.setItem("worldbound.lastName", "Ola");
    const full: Storage = {
      ...window.localStorage,
      length: window.localStorage.length,
      clear: () => window.localStorage.clear(),
      getItem: (key) => window.localStorage.getItem(key),
      key: (i) => window.localStorage.key(i),
      removeItem: () => {
        throw new DOMException("full", "QuotaExceededError");
      },
      setItem: () => {
        throw new DOMException("full", "QuotaExceededError");
      },
    };
    const storage = createDeviceStorage(full);

    storage.markIntroSeen();
    storage.setLastName("Kari");
    expect(storage.introSeen()).toBe(true);
    expect(storage.lastName()).toBe("Kari");

    storage.setLastName("");
    expect(storage.lastName()).toBe("");
  });

  it("detects blocked browser storage by default", () => {
    const original = Object.getOwnPropertyDescriptor(window, "localStorage");
    Object.defineProperty(window, "localStorage", {
      configurable: true,
      get() {
        throw new DOMException("blocked", "SecurityError");
      },
    });
    try {
      const storage = createDeviceStorage();
      expect(storage.persistent).toBe(false);
      expect(storage.introSeen()).toBe(false);
    } finally {
      if (original) Object.defineProperty(window, "localStorage", original);
    }
  });
});

describe("Story 4.6 playtest storage (AD-8, AC 7, AC 9)", () => {
  it("keeps the record across a new adapter (a reload)", () => {
    createPlaytestStorage(window.localStorage).writePlaytestRecord('{"a":1}');
    const after = createPlaytestStorage(window.localStorage);
    expect(after.persistent).toBe(true);
    expect(after.readPlaytestRecord()).toBe('{"a":1}');
  });

  it("clears every worldbound.* key and nothing else", () => {
    const device = createDeviceStorage(window.localStorage);
    device.markIntroSeen();
    device.setLastName("Ingrid");
    window.localStorage.setItem("other.key", "kept");
    const playtest = createPlaytestStorage(window.localStorage);
    playtest.writePlaytestRecord("{}");
    playtest.clearPlaytest();
    expect(playtest.readPlaytestRecord()).toBeNull();
    expect(
      Object.keys(window.localStorage).filter((k) =>
        k.startsWith("worldbound."),
      ),
    ).toEqual([]);
    expect(window.localStorage.getItem("other.key")).toBe("kept");
    const fresh = createDeviceStorage(window.localStorage);
    expect(fresh.introSeen()).toBe(false);
    expect(fresh.lastName()).toBe("");
  });

  it("works in memory when storage is blocked or throws", () => {
    for (const backend of [null, throwingStorage()]) {
      const playtest = createPlaytestStorage(backend);
      playtest.writePlaytestRecord('{"b":2}');
      expect(playtest.readPlaytestRecord()).toBe('{"b":2}');
      expect(() => playtest.clearPlaytest()).not.toThrow();
      expect(playtest.readPlaytestRecord()).toBeNull();
    }
    expect(createPlaytestStorage(null).persistent).toBe(false);
  });
});
