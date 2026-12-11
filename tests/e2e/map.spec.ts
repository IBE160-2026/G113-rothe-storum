// Story 1.6 in the browser at 375 × 812 (FR-3, FR-4, UX-DR2, NFR-4):
// the map with status and destinations fits without horizontal scroll; a chip
// opens the route sheet; Esc and browser Back close it and focus returns to
// the chip; Back with the sheet closed by Esc does not leave the map.
import { expect, test, type Page } from "@playwright/test";
import { cityDay, start, travel } from "./helpers";

async function expectNoHorizontalScroll(page: Page) {
  const { scrollWidth, clientWidth } = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    clientWidth: document.documentElement.clientWidth,
  }));
  expect(scrollWidth).toBeLessThanOrEqual(clientWidth);
}

test("map, route sheet, Esc and browser Back at 375 px", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();

  await expect(page.getByText("Day 1 of 30")).toBeVisible();
  await expect(page.getByText("30 days left")).toBeVisible();
  await expect(page.getByText("€1,500")).toBeVisible();
  await expect(page.locator("[data-place]")).toHaveCount(9);
  await expectNoHorizontalScroll(page);

  const copenhagen = page.getByRole("button", { name: /^Copenhagen/ });
  await copenhagen.click();
  const sheet = page.getByRole("dialog", { name: "Bergen → Copenhagen" });
  await expect(sheet).toBeVisible();
  await expect(sheet.getByRole("radio")).toHaveCount(3);
  await expectNoHorizontalScroll(page);

  await page.keyboard.press("Escape");
  await expect(sheet).toHaveCount(0);
  await expect(copenhagen).toBeFocused();

  await copenhagen.click();
  await expect(sheet).toBeVisible();
  await page.goBack();
  await expect(sheet).toHaveCount(0);
  await expect(copenhagen).toBeFocused();
  await expect(page.getByRole("button", { name: "Menu" })).toBeVisible();
});

// gh-160 (closes #122): in Paris with Copenhagen and Paris stamped, the Europe
// inset shows both names with "stamped" under them, measured in the browser
// with the real font's widths: no inset text overlaps another text or a
// marker shape or leaves the inset, and every map text is at least 11 px.
// It runs twice: with the platform's font, and with a wide fallback font.
// "Avenir Next" exists on Apple devices only; Linux (CI) falls back to DejaVu
// Sans and other systems to their own fonts, so the layout must hold for a
// wide font too. Verdana (macOS, Windows) has nearly DejaVu Sans' widths.
const LABEL_FONTS = [
  { name: "the platform font", family: null },
  {
    name: "a wide fallback font",
    family: 'Verdana, "DejaVu Sans", sans-serif',
  },
];
for (const font of LABEL_FONTS)
  test(`gh-160 #122: Paris and Copenhagen stamped, readable in the inset at 375 × 812, ${font.name}`, async ({
    page,
  }) => {
    await start(page, "Ingrid");
    if (font.family)
      await page.addStyleTag({
        content: `:root { --font-map-label-family: ${font.family} !important; }`,
      });
    await travel(page, "Copenhagen", "Bus", 70);
    await cityDay(page, "Copenhagen", 90);
    await travel(page, "Paris", "Bus", 70);
    await cityDay(page, "Paris", 80);

    const inset = page.locator('[data-inset="europe"]');
    for (const id of ["paris", "copenhagen"]) {
      await expect(
        inset.locator(`[data-inset-place="${id}"] [data-sublabel]`),
      ).toHaveText("stamped");
    }

    const problems = await page.evaluate(() => {
      const out: string[] = [];
      const svg = document.querySelector<SVGSVGElement>(
        '[data-testid="world-map"]',
      );
      const ctm = svg?.getScreenCTM();
      if (!svg || !ctm) return ["no map"];
      type Box = { left: number; right: number; top: number; bottom: number };
      const hit = (a: Box, b: Box) =>
        a.left < b.right - 0.01 &&
        b.left < a.right - 0.01 &&
        a.top < b.bottom - 0.01 &&
        b.top < a.bottom - 0.01;
      // Real rendered width; height from the baseline, 0.75 em above to
      // 0.25 em below (the font's line box is 1.35 em, taller than its glyphs).
      const textBox = (t: SVGTextElement): Box => {
        const r = t.getBoundingClientRect();
        const em = parseFloat(getComputedStyle(t).fontSize) * ctm.a;
        const base = ctm.f + Number(t.getAttribute("y")) * ctm.d;
        return {
          left: r.left,
          right: r.right,
          top: base - 0.75 * em,
          bottom: base + 0.25 * em,
        };
      };
      for (const t of svg.querySelectorAll("text")) {
        const px = parseFloat(getComputedStyle(t).fontSize) * ctm.a;
        if (px < 11) out.push(`${t.textContent} ${px.toFixed(1)} px`);
      }
      const inset = svg.querySelector('[data-inset="europe"]');
      const frame = inset?.querySelector("rect")?.getBoundingClientRect();
      const texts = [...(inset?.querySelectorAll("text") ?? [])];
      // The marker shape: the last circle or rect in each inset group (the
      // current position's first circle is its 20 % halo).
      const markers = [...svg.querySelectorAll("[data-inset-place]")].map(
        (g) => {
          const shapes = g.querySelectorAll("circle, rect");
          return shapes[shapes.length - 1].getBoundingClientRect();
        },
      );
      texts.forEach((a, i) => {
        const box = textBox(a);
        if (
          frame &&
          (box.left < frame.left ||
            box.right > frame.right ||
            box.top < frame.top ||
            box.bottom > frame.bottom)
        )
          out.push(`${a.textContent} outside the inset`);
        for (const b of texts.slice(i + 1))
          if (hit(box, textBox(b)))
            out.push(`${a.textContent} × ${b.textContent}`);
        markers.forEach((m, k) => {
          if (hit(box, m)) out.push(`${a.textContent} × marker ${k}`);
        });
      });
      return out;
    });
    expect(problems).toEqual([]);

    // Every pointer target's hit circle (the first circle in its group) is at
    // least 44 px wide as rendered at 375 × 812, measured in the browser.
    const hitWidths = await page
      .locator('[data-testid="world-map"] [data-target]')
      .evaluateAll((groups) =>
        groups.map(
          (g) => g.querySelector("circle")!.getBoundingClientRect().width,
        ),
      );
    expect(hitWidths.length).toBeGreaterThan(0);
    for (const w of hitWidths) expect(w).toBeGreaterThanOrEqual(44);
  });
