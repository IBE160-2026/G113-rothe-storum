// DESIGN → button-unavailable (NFR-4, not colour alone): an unavailable
// primary looks unavailable. The route sheet's "Choose how to travel" is
// aria-disabled until a mode is picked; then the primary is the active one.
import { expect, test } from "@playwright/test";

test("an unavailable primary uses the unavailable style, an available one the primary style", async ({
  page,
}) => {
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();
  await page.getByRole("button", { name: /^Copenhagen/ }).click();

  const token = (name: string) =>
    page.evaluate((n) => {
      const probe = document.createElement("div");
      probe.style.backgroundColor = `var(${n})`;
      document.body.append(probe);
      const value = getComputedStyle(probe).backgroundColor;
      probe.remove();
      return value;
    }, name);
  const style = (name: string) =>
    page.getByRole("button", { name }).evaluate((el) => {
      const s = getComputedStyle(el);
      return { bg: s.backgroundColor, border: s.borderTopStyle };
    });

  const choose = await style("Choose how to travel");
  expect(choose.bg).toBe(await token("--color-unavailable"));
  expect(choose.border).toBe("dashed");

  await page.getByRole("radio", { name: /^Bus/ }).check({ force: true });
  const take = await style("Take the bus · €70");
  expect(take.bg).toBe(await token("--color-primary"));
  expect(take.border).not.toBe("dashed");
});

test("an unavailable Plan the day on the city-day card is dashed, not colour only", async ({
  page,
}) => {
  // Travel only (no city day): Bergen → Tokyo → Istanbul → Tokyo by plane
  // leaves €0 in Tokyo, where a city day costs more (found with the rules).
  await page.goto("/");
  await page.evaluate(() =>
    window.localStorage.setItem("worldbound.introSeen", "1"),
  );
  await page.reload();
  await page.getByRole("button", { name: "New journey" }).click();
  for (const [city, price] of [
    ["Tokyo", 600],
    ["Istanbul", 450],
    ["Tokyo", 450],
  ] as const) {
    await page.getByRole("button", { name: new RegExp(`^${city}`) }).click();
    await page.getByRole("radio", { name: /^Plane/ }).check({ force: true });
    await page
      .getByRole("button", { name: `Take the plane · €${price}` })
      .click();
    await page
      .getByRole("dialog", { name: new RegExp(`${city}$`) })
      .getByRole("button", { name: "Just passing through" })
      .click();
  }
  const plan = page
    .getByRole("region", { name: /^City day in Tokyo/ })
    .getByRole("button", { name: "Plan the day" });
  await expect(plan).toHaveAttribute("aria-disabled", "true");
  const style = await plan.evaluate((el) => {
    const s = getComputedStyle(el);
    return { border: s.borderTopStyle, bg: s.backgroundColor };
  });
  expect(style.border).toBe("dashed");
  const unavailable = await page.evaluate(() => {
    const probe = document.createElement("div");
    probe.style.backgroundColor = "var(--color-unavailable)";
    document.body.append(probe);
    const value = getComputedStyle(probe).backgroundColor;
    probe.remove();
    return value;
  });
  expect(style.bg).toBe(unavailable);
});
