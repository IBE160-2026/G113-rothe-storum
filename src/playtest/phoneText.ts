// Story 4.6 part 2 (spec-4-6-digital-playtest): every Norwegian string the
// player sees on the phone before and after the game. The wording is fixed
// in `playtest-plan.md` → "Language", and a test checks that each string
// here is in that table (P7), so the phone and the card never drift apart.
// The facilitator's own screens stay in English (NFR-6).

export const PHONE_TEXT = {
  /** The approved consent line, read aloud and shown on the phone. */
  consent:
    "Vi tester spillet, ikke deg. Du kan stoppe når som helst uten å si hvorfor. Vi skriver ned hva som skjer på skjermen og svarene dine, men ikke navnet ditt. Er det greit?",
  /** The two data sentences, read aloud and shown above «Ja» / «Nei». */
  recordSentence:
    "Spillet registrerer selv hvilke ruter du velger, men ikke navnet ditt. Det havner bare på testlederens maskin og slettes når rapporten er skrevet.",
  answersSentence:
    "Svarene dine på spørsmålene etter spillet lagres bare på testlederens maskin og slettes når rapporten er skrevet.",
  seenBefore: "Har du sett eller spilt Worldbound før?",
  q1: "Hva var målet med spillet?",
  q2: "Valgte du minst én gang en raskere og dyrere (eller tregere og billigere) transportmåte på grunn av dagene?",
  q2When: "Når? Hvilken rute?",
  /** Q3a: asked open first; the tick list is not shown before the answer. */
  q3: "Var noe forvirrende eller vanskelig å finne?",
  /** Q3b: the tick list, only to categorise the answer just given. */
  q3Categorise: "Hva handlet det om? Kryss av alt som passer.",
  q4: "Hvor gjerne ville du spilt igjen?",
  q4Low: "ikke i det hele tatt",
  q4High: "veldig gjerne",
  yes: "Ja",
  no: "Nei",
  dontKnow: "Vet ikke",
  next: "Neste",
  noName: "Ikke skriv navnet ditt",
  thanks: "Takk!",
  thanksAnyway: "Takk likevel",
  handBack: "Gi telefonen tilbake",
} as const;

/** Norwegian place names for the Q2 leg list (the game itself is English). */
const PLACE_NO: Record<string, string> = {
  home: "Bergen",
  copenhagen: "København",
  rome: "Roma",
};

const MODE_NO: Record<string, string> = {
  plane: "fly",
  train: "tog",
  bus: "buss",
  unknown: "ukjent",
};

/** «Bergen → København, tog». `name` gives the game's (English) name. */
export function legTextNo(
  leg: { from: string; to: string; mode: string },
  name: (id: string) => string,
): string {
  const place = (id: string) => PLACE_NO[id] ?? name(id);
  return `${place(leg.from)} → ${place(leg.to)}, ${MODE_NO[leg.mode] ?? leg.mode}`;
}
