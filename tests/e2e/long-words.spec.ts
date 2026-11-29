// Story 4.3 (#97; epic-4-context: "the layout survives 200 % text"): at
// 320 px with 200 % text a long word ("Copenhagen" in the panel title, the
// day chip) was wider than its box and ran out of it. `overflow-wrap:
// break-word` on body breaks such a word instead; words that fit are never
// broken, so the default look is unchanged.
import { expect, test } from "@playwright/test";

test("320 px with 200 % text: no text runs out of its box on the Map in Copenhagen", async ({
  page,
}) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await page.getByRole("button", { name: "Take the bus · €70" }).click();
  await page
    .getByRole("dialog", { name: "Welcome to Copenhagen" })
    .getByRole("button", { name: "Just passing through" })
    .click();

  const spill = await page.evaluate(() =>
    [...document.querySelectorAll("body *")]
      .filter((el) => {
        const e = el as HTMLElement;
        return (
          e.clientWidth > 0 &&
          e.scrollWidth > e.clientWidth + 1 &&
          getComputedStyle(e).overflowX === "visible" &&
          [...e.childNodes].some(
            (n) => n.nodeType === 3 && n.textContent?.trim(),
          )
        );
      })
      .map((el) => el.textContent?.trim().slice(0, 30)),
  );
  expect(spill, "text wider than its box").toEqual([]);
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw).toBeLessThanOrEqual(cw);
});
