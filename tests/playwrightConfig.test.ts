// #95 review (Christian, finding 8): the e2e settings that keep CI honest.
// A stray `test.only` must fail CI, not skip the rest; no retries hide a
// flaky test; WebKit (iOS Safari's engine) runs the whole journeys on CI.
import { afterEach, describe, expect, it, vi } from "vitest";

async function loadConfig() {
  vi.resetModules();
  return (await import("../playwright.config")).default;
}

afterEach(() => {
  vi.unstubAllEnvs();
});

describe("playwright.config", () => {
  it("forbids test.only, retries nothing and adds WebKit on CI", async () => {
    vi.stubEnv("CI", "true");
    const config = await loadConfig();
    expect(config.forbidOnly).toBe(true);
    expect(config.retries).toBe(0);
    expect(config.timeout).toBeGreaterThan(0);
    expect(config.projects?.map((p) => p.name)).toContain("webkit-phone");
  });

  it("allows test.only locally and leaves WebKit out", async () => {
    vi.stubEnv("CI", "");
    vi.stubEnv("PW_WEBKIT", "");
    const config = await loadConfig();
    expect(config.forbidOnly).toBe(false);
    expect(config.projects?.map((p) => p.name)).toEqual([
      "chromium",
      "desktop",
    ]);
  });
});
