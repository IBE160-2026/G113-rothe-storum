// Story 4.3 (NFR-4; epic-4-context: "Targets are ≥ 44 × 44 px"): every
// visible button, link and option row on the screens of `main` is at least
// 44 × 44 px, also at 320 px wide and with 200 % text, where the sheet's
// close button and the menu button used to shrink (flex) to 28–42 px.
import { expect, test, type Page } from "@playwright/test";

async function smallTargets(page: Page) {
  return page.evaluate(() =>
    [...document.querySelectorAll("button, a, input[type=radio]")]
      .filter(
        (e) =>
          !(e as HTMLElement).closest("[inert]") &&
          (e as HTMLElement).offsetParent !== null,
      )
      .map((e) => {
        const target = (
          e.tagName === "INPUT" ? e.closest("label") : e
        ) as HTMLElement;
        const box = target.getBoundingClientRect();
        const name = (e.getAttribute("aria-label") ?? e.textContent ?? "")
          .trim()
          .slice(0, 30);
        return { name, w: Math.round(box.width), h: Math.round(box.height) };
      })
      .filter((t) => t.w > 0 && (t.w < 44 || t.h < 44))
      .map((t) => `${t.name} ${t.w}×${t.h}`),
  );
}

for (const [width, text] of [
  [375, "100%"],
  [320, "100%"],
  [375, "200%"],
] as const) {
  test(`targets ≥ 44 px at ${width} px, ${text} text`, async ({ page }) => {
    await page.setViewportSize({ width, height: 812 });
    await page.goto("/");
    await page.evaluate(() =>
      window.localStorage.setItem("worldbound.introSeen", "1"),
    );
    await page.reload();
    await page.addStyleTag({
      content: `html { font-size: ${text} !important; }`,
    });
    expect(await smallTargets(page), "Start").toEqual([]);
    await page.getByRole("button", { name: "New journey" }).click();
    expect(await smallTargets(page), "the Map").toEqual([]);
    await page.getByRole("button", { name: "Menu" }).click();
    expect(await smallTargets(page), "the menu").toEqual([]);
    await page.keyboard.press("Escape");
    await page.getByRole("button", { name: /^Copenhagen/ }).click();
    expect(await smallTargets(page), "the route sheet").toEqual([]);
  });
}
