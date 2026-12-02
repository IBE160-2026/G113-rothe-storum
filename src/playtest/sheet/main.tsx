// Story 4.6 part 2 (spec-4-6-digital-playtest): the entry of the laptop's
// observation sheet page (`sheet.html`, playtest build only).
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "../../ui/styles/tokens.css";
import { SheetPage } from "./SheetPage";

const root = document.getElementById("root");
if (!root) throw new Error("Missing #root element in sheet.html");

createRoot(root).render(
  <StrictMode>
    <SheetPage />
  </StrictMode>,
);
