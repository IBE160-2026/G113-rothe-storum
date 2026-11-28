// All player-facing text (AD-9). Keys follow the EXPERIENCE copy keys; the
// `error.*` keys are new in Story 1.3 (fallback screen of the error boundary).
// Story 1.5 adds `start.*`, `intro.*`, the "How to play" row of `menu` and the
// hidden map heading. Strings not in the EXPERIENCE copy table come from the
// mockups and are listed in spec-1-5 (intro steps from screens-core S2, the
// passport help line from screens-ext-1 X1a).
// Story 1.6 adds `map.*` (panel, chips, key), `status.*` and `route.*`.

/** `{money}`, `{price}`: "€" + whole euros with a thousands comma. */
function euros(amount: number): string {
  return `€${amount.toLocaleString("en-US")}`;
}

/** `{days}`: "1 day" / "{n} days". */
function dayCount(n: number): string {
  return n === 1 ? "1 day" : `${n} days`;
}

export const copy = {
  start: {
    title: "WORLDBOUND: NOMAD",
    tagline: "Round trip or one-way ticket?",
    newJourney: "New journey",
    howToPlay: "How to play",
    name: {
      label: "Your name",
      optional: "optional",
      placeholder: "Traveller",
      counter: (count: number, max: number) => `${count}/${max}`,
      atLimit: (max: number) => `${max} characters, the maximum.`,
      help: "Goes on your passport:",
      passportMode: "EXPLORER PASSPORT",
    },
  },
  intro: {
    heading: "How to play",
    caption: "Your journey",
    goalCaption: "The goal",
    goal: (stamps: number, days: number) =>
      `Collect ${stamps} passport stamps and get home to Bergen within ${days} days.`,
    moneyLabel: "You start with",
    money: (euros: number) => `€${euros.toLocaleString("en-US")}`,
    daysLabel: "To get home",
    days: (days: number) => `${days} days`,
    steps: [
      {
        title: "Travel",
        body: "Plane is fast, bus is cheap. Every trip costs days and money.",
      },
      {
        title: "Spend city days",
        body: "Stay a day to earn that city's stamp. Add sights for your album.",
      },
      {
        title: "Get home",
        body: "Travel back to Bergen. Your journey ends when you land.",
      },
    ],
    letsGo: "Let's go",
    backToJourney: "Back to my journey",
    gotIt: "Got it",
    reopenHint: "You can open this again from the menu.",
    close: "Close",
  },
  menu: {
    open: "Menu",
    title: "Menu",
    howToPlay: "How to play",
    close: "Close",
  },
  // Polaroid and Polaroid sheet (shared by Stories 2.4, 2.5 and 3.3). The meta
  // line is written in normal case and shown in caps by CSS (DESIGN →
  // Polaroid: "PARIS · DAY 6"), so screen readers do not spell it out.
  polaroid: {
    // A no-break space keeps "Day 6" on one line.
    meta: (city: string, day: number) => `${city} · Day\u00a0${day}`,
    label: (name: string, city: string, day: number) =>
      `${name}, ${city}, Day ${day}`,
    empty: "Your next photo goes here",
    close: "Close",
  },
  map: {
    heading: "Map",
    srWhere: (city: string) => `You're in ${city}. Routes are listed below.`,
    panelTitle: (place: string) => `You're in ${place}`,
    panelHint: "Tap a city to see routes",
    panelCaption: (place: string) =>
      `From ${place} you can reach · cheapest fare`,
    chipFrom: (price: number) => `from ${euros(price)}`,
    chipHome: (price: number) => `${euros(price)} · ends the journey`,
    // Decision (Thomas, 2026-11-24, spec-1-6): the short chip names the reason
    // reported by routesFrom() instead of an amount the UI would compute.
    chipShort: "Not enough money",
    key: {
      here: "You're here",
      home: "Home",
      stamped: "Stamped",
      notYet: "Not yet",
    },
  },
  status: {
    day: (day: number, total: number) => `Day ${day} of ${total}`,
    left: (n: number) =>
      n <= 0 ? "No days left" : n === 1 ? "1 day left" : `${n} days left`,
    money: "Money",
    moneyValue: (amount: number) => euros(amount),
    strip: (stamps: number, goal: number) => `EXPLORER · ${stamps}/${goal}`,
    stripLabel: (stamps: number, goal: number, cities: readonly string[]) =>
      `Explorer passport, ${stamps} of ${goal} stamps` +
      (cities.length > 0 ? `: ${cities.join(", ")}` : ""),
  },
  route: {
    header: (from: string, to: string) => `${from} → ${to}`,
    notStamped: (to: string) => `${to} isn't stamped yet.`,
    stamped: (to: string) => `You already have your ${to} stamp.`,
    modeName: { plane: "Plane", train: "Train", bus: "Bus" },
    row: (days: number, arrivalDayLabel: number) =>
      `${dayCount(days)} · arrive Day ${arrivalDayLabel}`,
    price: (price: number) => euros(price),
    choose: "Choose how to travel",
    verb: {
      plane: "Take the plane",
      train: "Take the train",
      bus: "Take the bus",
    },
    primary: (verb: string, price: number) => `${verb} · ${euros(price)}`,
    continueHome: (price: number) => `Continue · ${euros(price)}`,
    notEnoughMoney: (money: number) =>
      `Not enough money (you have ${euros(money)})`,
    notEnoughDays: (daysAfter: number, total: number) =>
      `You'd use ${daysAfter} days, over the ${total}-day limit.`,
    // routesFrom() returns only the two codes above for a running journey; no
    // EXPERIENCE string exists for the rest. Placeholder noted in spec-1-6.
    unavailable: "Not available",
    warning: "Heads up: after this trip you can't get home in time.",
    noneFits: (city: string, money: number) =>
      `No route from ${city} fits your ${euros(money)}.`,
    options: "How to travel",
    close: "Close",
  },
  error: {
    title: "Travel interrupted",
    // #37: a reload cannot fix invalid content (it is bundled at build time),
    // so the text does not promise that it will.
    body: "Something went wrong. Reload the page, or try again later.",
    reload: "Reload",
  },
  // Story 2.4 (EXPERIENCE → Copy templates: cityday, cityday.repeat,
  // cityday.sightUnavailable, cityday.warning, dc.*, a11y running total and
  // Day complete focus). `cityday.tight` is not here: it needs a rules query
  // for the cheapest fare out (spec-2-4).
  cityDay: {
    eyebrow: "City day · planning",
    title: (city: string) => `A day in ${city}`,
    titleRepeat: (city: string) => `Back in ${city}`,
    repeatLine: "No new stamp this time",
    back: "Map",
    stay: "Guesthouse, one night",
    stayNote: "Always part of a city day",
    sights: "Sights · optional",
    sightsNote: "Pick up to 2",
    add: "Add",
    added: "Added",
    // The toggle's name includes the price (EXPERIENCE → Sight card).
    toggleLabel: (sight: string, price: number) => `${sight}, ${euros(price)}`,
    inAlbum: (sight: string) => `${sight} — in your album`,
    inAlbumOpen: (sight: string) => `${sight}, in your album. Open the photo.`,
    sightUnavailable: (moneyLeft: number) =>
      `Not enough left after your stay — you'd have ${euros(moneyLeft)}`,
    unavailable: "Not available",
    warning: "Heads up: after today you can't get home in time.",
    sum: (stay: number, sights: readonly { name: string; price: number }[]) =>
      [
        `Today: stay ${euros(stay)}`,
        ...sights.map((s) => `${s.name} ${euros(s.price)}`),
      ].join(" + "),
    price: (amount: number) => euros(amount),
    endDay: (total: number) => `End the day — ${euros(total)}`,
    totalLive: (total: number, moneyAfter: number) =>
      `Total ${euros(total)}, money after ${euros(moneyAfter)}`,
    moneyAfter: (before: number, after: number) =>
      `Money: ${euros(before)} to ${euros(after)}`,
    dayAfter: (before: number, after: number, total: number) =>
      `Day ${before} to Day ${after} of ${total}`,
    day: (n: number) => `Day ${n}`,
    ofTotal: (total: number) => `of ${total}`,
  },
  dayComplete: {
    eyebrowFirst: (city: string) => `${city} stamp added to your passport`,
    titleFirst: (city: string) => `${city}, stamped.`,
    // a11y: the focused headline announces the stamp.
    titleFirstSr: (city: string, n: number, goal: number) =>
      ` ${city} stamp added to your passport. ${n} of ${goal}.`,
    ledeFirst: (n: number, goal: number) => {
      const words = ["No", "One", "Two", "Three", "Four", "Five"];
      const toGo = goal - n;
      return `A full day, well spent. That's ${n} of ${goal} in your passport. ${words[toGo] ?? toGo} to go.`;
    },
    ledeFifth: (goal: number) =>
      `A full day, well spent. That's ${goal} of ${goal} — now get home to Bergen.`,
    eyebrowRepeat: "Day complete",
    titleRepeat: (city: string) => `Another day in ${city}.`,
    ledeRepeat: "A full day, well spent. No new stamp this time.",
    spent: "Spent today",
    spentDetail: (
      stay: number,
      sights: readonly { name: string; price: number }[],
    ) =>
      [
        `Stay ${euros(stay)}`,
        ...sights.map((s) => `${s.name} ${euros(s.price)}`),
      ].join(" + "),
    moneyLeft: "Money left",
    now: "It's now",
    daysLeft: (n: number) =>
      n <= 0 ? "No days left" : n === 1 ? "1 day left" : `${n} days left`,
    newInAlbum: "New in album",
    backToMap: "Back to the map",
    amount: (amount: number) => euros(amount),
    day: (n: number) => `Day ${n}`,
    pageTitle: "Day complete — Worldbound",
  },
} as const;
