// @vitest-environment jsdom
// Story 5.3 (D2): the chosen small transport icons from the style test.
// Stroked line art on the 24 grid (stroke 1.5, round caps, `currentColor`),
// so they follow the theme's ink in light and dark mode; the stand-in filled
// plane is gone. The other icons keep their single stroked path.
import { render } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { Icon } from "../../src/ui/components/Icon";

describe("Story 5.3 transport icons (D2)", () => {
  it.each([
    ["plane", 3],
    ["train", 7],
    ["bus", 4],
  ] as const)(
    "%s: %i stroked paths, stroke 1.5, no fill, aria-hidden",
    (mode, paths) => {
      const { container } = render(<Icon name={mode} size={22} />);
      const svg = container.querySelector("svg");
      expect(svg).toHaveAttribute("viewBox", "0 0 24 24");
      expect(svg).toHaveAttribute("width", "22");
      expect(svg).toHaveAttribute("aria-hidden", "true");
      expect(svg).toHaveAttribute("fill", "none");
      expect(svg).toHaveAttribute("stroke", "currentColor");
      expect(svg).toHaveAttribute("stroke-width", "1.5");
      expect(svg).toHaveAttribute("stroke-linecap", "round");
      expect(container.querySelectorAll("path")).toHaveLength(paths);
    },
  );

  it("keeps the other icons as one path at stroke 2", () => {
    const { container } = render(<Icon name="check" />);
    expect(container.querySelector("svg")).toHaveAttribute("stroke-width", "2");
    expect(container.querySelectorAll("path")).toHaveLength(1);
  });
});
