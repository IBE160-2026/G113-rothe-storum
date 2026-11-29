import "@testing-library/jest-dom/vitest";
import { cleanup } from "@testing-library/react";
import { afterEach } from "vitest";
import { resetBackToClose } from "../src/ui/hooks/useBackToClose";

afterEach(() => {
  cleanup();
  // A stubbed history.back() never sends its popstate (useBackToClose).
  resetBackToClose();
});
