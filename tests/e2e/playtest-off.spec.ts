// Story 4.6 (AC 1, AC 12): the normal build has no playtest code. After a
// journey no playtest key is stored, the served JavaScript has no playtest
// string, and the normal preview has no record endpoint.
import { expect, test } from "@playwright/test";
import { passThrough, start, travel } from "./helpers";

test("AC 1, AC 12: no playtest key, string or endpoint in the normal build", async ({
  page,
  request,
}) => {
  await start(page, "Ingrid");
  await travel(page, "London", "Plane", 150);
  await passThrough(page, "London");
  const keys = await page.evaluate(() => Object.keys(window.localStorage));
  expect(keys.filter((k) => k.startsWith("worldbound.playtest"))).toEqual([]);

  const scripts = await page.evaluate(() =>
    [...document.querySelectorAll("script[src]")].map(
      (s) => (s as HTMLScriptElement).src,
    ),
  );
  expect(scripts.length).toBeGreaterThan(0);
  for (const src of scripts) {
    const js = await (await request.get(src)).text();
    expect(js).not.toContain("worldbound.playtest");
    expect(js).not.toContain("__playtest");
    expect(js).not.toContain("PlaytestShell");
    // Part 2 (spec-4-6-digital-playtest): no phone screen or sheet string.
    expect(js).not.toContain("Takk likevel");
    expect(js).not.toContain("Vet ikke");
    expect(js).not.toContain("Gi telefonen tilbake");
    expect(js).not.toContain("__playtest/sheet");
  }

  expect((await request.put("/__playtest/record", { data: {} })).status()).toBe(
    404,
  );
});
