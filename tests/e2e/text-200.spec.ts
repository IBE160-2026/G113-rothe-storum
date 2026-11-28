// Story 4.3 (NFR-4, NFR-5; epic-4-context: "type sizes in rem", "the layout
// survives 200 % text without horizontal scroll"; #97). A 200 % root font
// size stands in for a reader's larger text setting: the text must grow,
// and no screen may scroll sideways. Sheets scroll inside instead.
import { expect, test, type Page } from "@playwright/test";

async function noHorizontalScroll(page: Page, where: string) {
  const { sw, cw } = await page.evaluate(() => ({
    sw: document.documentElement.scrollWidth,
    cw: document.documentElement.clientWidth,
  }));
  expect(sw, `no horizontal scroll on ${where}`).toBeLessThanOrEqual(cw);
}

test("200 % text: the text grows and no screen scrolls sideways", async ({
  page,
}) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  const h1 = () =>
    page.evaluate(() =>
      parseFloat(getComputedStyle(document.querySelector("h1")!).fontSize),
    );
  const normal = await h1();
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  expect(await h1()).toBeCloseTo(normal * 2, 0);
  await noHorizontalScroll(page, "Start");

  await page.getByRole("button", { name: "New journey" }).click();
  await noHorizontalScroll(page, "the Map");
  // Nothing in the status chips is cut off or hidden under the next chip:
  // no text overflows its box, and no box passes its chip's edge.
  const spill = await page.evaluate(() =>
    [...document.querySelectorAll("main p")]
      .filter((chip) => /Day \d+ of|Money/.test(chip.textContent ?? ""))
      .flatMap((chip) => {
        const box = chip.getBoundingClientRect();
        return [...chip.querySelectorAll("span")]
          .filter(
            (s) =>
              s.scrollWidth > s.clientWidth + 1 ||
              s.getBoundingClientRect().right > box.right + 1,
          )
          .map((s) => s.textContent);
      }),
  );
  expect(spill, "status chip text inside its chip").toEqual([]);
  await page.getByRole("button", { name: /^Copenhagen/ }).click();
  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  await noHorizontalScroll(page, "the route sheet");
  const primary = page.getByRole("button", { name: "Take the bus · €70" });
  await primary.scrollIntoViewIfNeeded();
  await expect(primary).toBeInViewport();
  await primary.click();
  // Story 2.3 (#83, merged): a trip to a destination opens the arrival
  // card. It must be there; check it at 200 % and close it (Christian's
  // review of #99: wait for it instead of counting once).
  const arrival = page.getByRole("dialog", { name: "Welcome to Copenhagen" });
  await expect(arrival).toBeVisible();
  await noHorizontalScroll(page, "the arrival card");
  await arrival.getByRole("button", { name: "Just passing through" }).click();
  await expect(arrival).toHaveCount(0);

  await page.getByRole("button", { name: /^Bergen/ }).click();
  await page.getByRole("radio", { name: /^Train/ }).check({ force: true });
  await page.getByRole("button", { name: "Continue · €110" }).click();
  await noHorizontalScroll(page, "Travel home");
  await page
    .getByRole("button", { name: "Take the train home · €110" })
    .click();
  await expect(
    page.getByRole("heading", { level: 1, name: "Almost there." }),
  ).toBeVisible();
  await noHorizontalScroll(page, "the end screen");
});

test("200 % text at 320 px: the Map does not scroll sideways", async ({
  page,
}) => {
  await page.setViewportSize({ width: 320, height: 640 });
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.addStyleTag({ content: "html { font-size: 200% !important; }" });
  await noHorizontalScroll(page, "Start at 320 px");
  await page.getByRole("button", { name: "New journey" }).click();
  // The wordmark is the logo (aria-hidden) and keeps its px size.
  await noHorizontalScroll(page, "the Map at 320 px");
});
