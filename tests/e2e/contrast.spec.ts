// Story 4.3 (NFR-4; DESIGN → Contrast targets: text ≥ 4.5:1, large text
// ≥ 3:1): the computed text colour of every visible text element, measured
// against its opaque background in the browser, in light and dark mode, on
// the screens of `main`. The arrival card, City day and Day complete are
// added when #83 and #91 are merged; a scratch run over them on 2026-11-28
// found no failures (accessibility report, Story 4.3).
import { expect, test, type Page } from "@playwright/test";

/** Text elements below the WCAG contrast ratio for their size. */
function lowContrast(page: Page) {
  return page.evaluate(() => {
    type Rgba = { r: number; g: number; b: number; a: number };
    const parse = (c: string): Rgba => {
      const m = (c.match(/[\d.]+/g) ?? ["0", "0", "0"]).map(Number);
      return { r: m[0], g: m[1], b: m[2], a: m[3] ?? 1 };
    };
    const lin = (v: number) => {
      const s = v / 255;
      return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
    };
    const lum = (c: Rgba) =>
      0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
    const over = (fg: Rgba, bg: Rgba): Rgba => ({
      r: fg.r * fg.a + bg.r * (1 - fg.a),
      g: fg.g * fg.a + bg.g * (1 - fg.a),
      b: fg.b * fg.a + bg.b * (1 - fg.a),
      a: 1,
    });
    const background = (el: Element): Rgba => {
      const layers: Rgba[] = [];
      for (let e: Element | null = el; e; e = e.parentElement) {
        const c = parse(getComputedStyle(e).backgroundColor);
        if (c.a > 0) layers.push(c);
        if (c.a >= 0.99) break;
      }
      let base =
        layers.length && layers[layers.length - 1].a >= 0.99
          ? (layers.pop() as Rgba)
          : parse(getComputedStyle(document.body).backgroundColor);
      while (layers.length) base = over(layers.pop() as Rgba, base);
      return base;
    };
    const failures: string[] = [];
    for (const el of document.querySelectorAll("body *")) {
      const he = el as HTMLElement;
      if (he.closest("[inert], svg, [aria-hidden='true']")) continue;
      const own = [...el.childNodes]
        .filter((n) => n.nodeType === 3 && n.textContent?.trim())
        .map((n) => n.textContent?.trim())
        .join(" ");
      const box = he.getBoundingClientRect();
      if (!own || box.width <= 1 || box.height <= 1) continue;
      const cs = getComputedStyle(el);
      if (cs.visibility === "hidden") continue;
      const bg = background(el);
      const fg = over(parse(cs.color), bg);
      const [hi, lo] = [lum(fg), lum(bg)].sort((a, b) => b - a);
      const ratio = (hi + 0.05) / (lo + 0.05);
      const size = parseFloat(cs.fontSize);
      const large =
        size >= 24 || (size >= 18.66 && Number(cs.fontWeight) >= 700);
      if (ratio < (large ? 3 : 4.5)) {
        failures.push(`"${own.slice(0, 40)}" ${ratio.toFixed(2)}:1`);
      }
    }
    return failures;
  });
}

for (const scheme of ["light", "dark"] as const) {
  test(`text contrast on the screens of main, ${scheme}`, async ({ page }) => {
    await page.emulateMedia({ colorScheme: scheme });
    await page.goto("/");
    expect(await lowContrast(page), "Start").toEqual([]);
    await page.getByRole("button", { name: "How to play" }).click();
    expect(await lowContrast(page), "Intro").toEqual([]);
    await page.keyboard.press("Escape");
    await page.evaluate(() =>
      window.localStorage.setItem("worldbound.introSeen", "1"),
    );
    await page.reload();
    await page.getByRole("button", { name: "New journey" }).click();
    expect(await lowContrast(page), "the Map").toEqual([]);
    await page.getByRole("button", { name: "Menu" }).click();
    expect(await lowContrast(page), "the menu").toEqual([]);
    // Story 2.5: the Passport, both tabs (empty), from Menu → "Album".
    await page.getByRole("button", { name: "Album" }).click();
    expect(await lowContrast(page), "the Passport, Album").toEqual([]);
    await page.getByRole("tab", { name: /^Stamps/ }).click();
    expect(await lowContrast(page), "the Passport, Stamps").toEqual([]);
    await page.keyboard.press("Escape");
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    expect(await lowContrast(page), "the route sheet").toEqual([]);
    await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
    await page.getByRole("button", { name: "Take the bus · €70" }).click();
    // Story 2.3 (#83, merged): the arrival card opens after the trip. Wait
    // for it, measure it and close it (Christian's review of #99).
    const arrival = page.getByRole("dialog", { name: "Welcome to Copenhagen" });
    await expect(arrival).toBeVisible();
    expect(await lowContrast(page), "the arrival card").toEqual([]);
    await arrival.getByRole("button", { name: "Just passing through" }).click();
    await expect(arrival).toHaveCount(0);
    await page.getByRole("button", { name: /^Bergen/ }).click();
    await page.getByRole("radio", { name: /^Train/ }).check({ force: true });
    await page.getByRole("button", { name: "Continue · €110" }).click();
    expect(await lowContrast(page), "Travel home").toEqual([]);
    await page
      .getByRole("button", { name: "Take the train home · €110" })
      .click();
    await expect(
      page.getByRole("heading", { level: 1, name: "Almost there." }),
    ).toBeVisible();
    expect(await lowContrast(page), "the end screen").toEqual([]);
  });
}

test("the check finds low contrast (control)", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() => {
    const probe = document.createElement("p");
    probe.textContent = "probe";
    probe.style.cssText = "color: #bbbbbb; background: #ffffff";
    document.body.prepend(probe);
  });
  expect(await lowContrast(page)).toEqual(['"probe" 1.92:1']);
});
