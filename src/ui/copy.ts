// All player-facing text (AD-9). Keys follow the EXPERIENCE copy keys; the
// `error.*` keys are new in Story 1.3 (fallback screen of the error boundary).
// Story 1.5 adds `start.*`, `intro.*`, the "How to play" row of `menu` and the
// hidden map heading. Strings not in the EXPERIENCE copy table come from the
// mockups and are listed in spec-1-5 (intro steps from screens-core S2, the
// passport help line from screens-ext-1 X1a).
// Story 1.6 adds `map.*` (panel, chips, key), `status.*` and `route.*`.
// Story 3.3 adds `sum.*` (Journey summary) and the menu's "New journey" row,
// and removes the temporary `end.*` strings of Story 1.7: EXPERIENCE uses the
// `end.*` keys for the Can't-continue sheet, which Story 3.2 adds.
// Story 3.2 adds `call` / `call.noStamps` (Call home sheet), `end.stranded` /
// `end.outOfDays` (Can't-continue sheet) and `map.card.callHome`.
// Story 5.3 adds `work.*` (city-day card work variant, Shift, Shift result;
// EXPERIENCE → work, work.unlock, work.left, work.unavailable, a11y answer
// names), `rank.*` (FR-25, D4) and `titles.shift` / `titles.shiftResult`.
// Story 6.1 adds the saved journey on Start (`start.ext` "Welcome back" and
// the replace line, `start.unreadable`, `start.storageOff`, "Continue
// journey", the card's texts from mockup X1b) and the `menu` confirm strings,
// which Start's confirm uses (EXPERIENCE → Confirm block).

/** `{money}`, `{price}`: "€" + whole euros with a thousands comma. */
function euros(amount: number): string {
  return `€${amount.toLocaleString("en-US")}`;
}

/** `{days}`: "1 day" / "{n} days". */
function dayCount(n: number): string {
  return n === 1 ? "1 day" : `${n} days`;
}

/** `{stamps}`: "No stamps" / "1 stamp" / "{n} stamps". */
function stampCount(n: number): string {
  return n === 0 ? "No stamps" : n === 1 ? "1 stamp" : `${n} stamps`;
}

/** "7 days and one stamp" (EXPERIENCE → call; stampPenalty is 1). */
function callCost(days: number, stampsLost: number): string {
  const stamps = stampsLost === 1 ? "one stamp" : `${stampsLost} stamps`;
  return `${dayCount(days)} and ${stamps}`;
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
    // Story 6.1, [EXT] (EXPERIENCE → start.ext, mockup X1b).
    welcomeBack: "Welcome back",
    continueJourney: "Continue journey",
    // "Starting over replaces this journey. **We'll ask first.**"
    replaces: "Starting over replaces this journey.",
    askFirst: "We'll ask first.",
    saved: {
      // The card's accessible name (X1b): "Saved journey: Ingrid · Explorer ·
      // Day 5 of 30 · Paris · €1,270 · 1/5".
      label: (
        name: string,
        modeWord: string,
        day: number,
        total: number,
        city: string,
        money: number,
        stamps: number,
        goal: number,
      ) =>
        `Saved journey: ${name} · ${modeWord} · Day ${day} of ${total} · ${city} · ${euros(money)} · ${stamps}/${goal}`,
      modeWord: { explorer: "Explorer", nomad: "Nomad" },
      // "**Day 5** of 30", split so the day can be bold.
      day: (day: number) => `Day ${day}`,
      ofTotal: (total: number) => `of ${total}`,
      money: (amount: number) => euros(amount),
      stamps: (n: number, goal: number) => `${n} of ${goal} stamps`,
    },
    // "We couldn't read your saved journey, so it's been cleared. **Fresh
    // start!**" (X1c).
    unreadable: {
      text: "We couldn't read your saved journey, so it's been cleared.",
      fresh: "Fresh start!",
      dismiss: "Dismiss",
    },
    // [ASSUMPTION] in EXPERIENCE.
    storageOff: "This browser can't save your journey.",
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
    // Story 2.5: opens the Passport on the Album tab (EXPERIENCE → menu).
    album: "Album",
    // Only after the journey has ended (Story 3.3, D5): no confirm, since
    // nothing can be lost. The in-journey row with its confirm comes later.
    newJourney: "New journey",
    close: "Close",
    // The New journey confirm (EXPERIENCE → menu). Story 6.1 uses it on Start
    // with a saved journey; the Menu has no in-journey row (6.1 decision).
    confirm: {
      title: "Start a new journey?",
      // `{journeyRef}` = "{name}'s journey" or "Your journey".
      body: (journeyRef: string, city: string, day: number, stamps: number) =>
        `${journeyRef} (${city}, Day ${day}, ${stampCount(stamps)}) will be lost. It can't be brought back.`,
      journeyRef: (name: string | null) =>
        name === null ? "Your journey" : `${name}'s journey`,
      keep: "Keep my journey",
      startOver: "Start over",
    },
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
    // #64 (Thomas, 2026-11-25): the same chip when no mode fits the days left.
    // Wording confirmed by Christian in his review of #73 (2026-11-28).
    chipNoDays: "Not enough days",
    // Story 2.3: the city-day card (EXPERIENCE → Copy → map.card,
    // map.card.repeat; the unavailable reasons are copy.arrival's, which
    // EXPERIENCE defines as the same strings).
    card: {
      eyebrow: (city: string) => `You're in ${city}`,
      title: (city: string, price: number) =>
        `City day in ${city} — ${euros(price)}`,
      hintFirst: (city: string) => `Finish the day to earn your ${city} stamp`,
      hintRepeat: (city: string) => `You already have your ${city} stamp.`,
      planDay: "Plan the day",
      about: (city: string) => `About ${city}`,
      // EXPERIENCE → Copy → map.card.callHome: shown while FR-12 holds.
      callHome: "Call home",
    },
    // Story 2.5, D2: the muted second line under a stamped place's name
    // label (DESIGN → Map → Markers: "stamped" underneath in ink-muted).
    stampedLabel: "stamped",
    // gh-160: the caption inside the Europe inset (DESIGN → Region loupe).
    europeInset: "EUROPE",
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
    // EXPERIENCE → route.consequence; the day and money come from
    // travelPreview() (#71), the day label as everywhere: daysUsed + 1.
    consequence: (to: string, dayLabel: number, moneyAfter: number) =>
      `You'll reach ${to} on Day ${dayLabel} with ${euros(moneyAfter)} left.`,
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
  // Story 2.3 (EXPERIENCE → Copy templates: arrival, arrival.repeat,
  // arrival.unavailable = map.card.unavailable; DESIGN → Fact card caption).
  arrival: {
    eyebrow: (day: number, total: number, money: number) =>
      `You've arrived · Day ${day} of ${total} · ${euros(money)}`,
    welcome: (city: string) => `Welcome to ${city}`,
    backIn: (city: string) => `Back in ${city}`,
    trip: (
      mode: "plane" | "train" | "bus",
      from: string,
      days: number,
      price: number,
    ) =>
      `${{ plane: "Plane", train: "Train", bus: "Bus" }[mode]} from ${from} · ${dayCount(days)} · ${euros(price)}`,
    about: (city: string) => `About ${city}`,
    planDay: "Plan the day",
    costFirst: (price: number, city: string) =>
      `A city day here costs ${euros(price)} and 1 day, and earns your ${city} stamp.`,
    costRepeat: (price: number) =>
      `A city day here costs ${euros(price)} and 1 day. No new stamp this time.`,
    passThrough: "Just passing through",
    noStampYet: "No stamp unless you spend a day here",
    stamped: (city: string) => `You already have your ${city} stamp.`,
    notEnoughMoney: (money: number) =>
      `Not enough for a night here (you have ${euros(money)})`,
    noDays: "No days left for a city day",
    close: "Close",
  },
  // Story 1.7 (EXPERIENCE → Copy templates: home, {verb} home forms).
  home: {
    verb: {
      plane: "Fly home",
      train: "Take the train home",
      bus: "Take the bus home",
    },
    title: (mode: "plane" | "train" | "bus", verb: string) =>
      mode === "plane" ? "Fly home to Bergen?" : `${verb} to Bergen?`,
    // DESIGN → Travel home sheet: "Istanbul → Bergen · Plane €250 · 1 day".
    routeLine: (
      from: string,
      mode: "plane" | "train" | "bus",
      price: number,
      days: number,
    ) =>
      `${from} → Bergen · ${{ plane: "Plane", train: "Train", bus: "Bus" }[mode]} ${euros(price)} · ${dayCount(days)}`,
    stamps: (n: number, goal: number) => `Stamps ${n}/${goal}`,
    // The goal line answers first; which one shows is travelPreview()'s
    // outcome (#71, AD-3).
    goalReached: "Goal will be reached",
    goalNotReached: (n: number, goal: number) =>
      `You have ${n} of ${goal} stamps — goal not reached`,
    day: (n: number) => `Day ${n}`,
    ofTotal: (total: number) => `of ${total}`,
    ends: "Your journey ends when you land.",
    primary: (verb: string, price: number) => `${verb} · ${euros(price)}`,
    notNow: "Not now",
  },
  // Call home sheet (Story 3.2, FR-12; EXPERIENCE → Copy → call,
  // call.noStamps). The numbers come from callHomeStatus() and the game state
  // (AD-3); the UI only formats them. `{city}` is the most recent stamp.
  call: {
    title: "Call home",
    // "This costs **7 days and one stamp**. No money needed." (mockup CH1b
    // sets the cost in bold, so the sentence is split around it.)
    costLead: "This costs",
    costStrong: callCost,
    costTail: "No money needed.",
    /** The whole sentence, as read (the sheet renders it in three parts). */
    cost: (days: number, stampsLost: number) =>
      `This costs ${callCost(days, stampsLost)}. No money needed.`,
    endsWithoutGoal: "Calling home ends your journey without the goal.",
    day: (day: number) => `Day ${day}`,
    stamps: (n: number) => `Stamps ${n}`,
    removed: (city: string) => `(${city} removed)`,
    // "Slot {n} empties", with "empties" in bold (mockup CH1b).
    slot: (n: number) => `Slot ${n}`,
    empties: "empties",
    // "Fly home to **Bergen**".
    flyHome: "Fly home to",
    notNow: "Not now",
    primary: "Call home",
    close: "Close",
    // callHomeStatus() reasons (approved by Christian 2026-11-28, #116); with
    // callHome.price 0 an offered
    // call home that fits is always available (spec-3-2, Design Notes).
    unavailable: (reason: string | null, money: number) =>
      reason === "NOT_ENOUGH_MONEY"
        ? `Not enough money (you have ${euros(money)})`
        : "Not available",
    // call.noStamps [ASSUMPTION] (EXPERIENCE → Copy).
    noStamps: {
      cost: (days: number) =>
        `This costs ${dayCount(days)}. You have no stamp to lose, and no money is needed.`,
      stamps: "Stamps 0 — nothing to remove",
    },
  },
  // Can't-continue sheet (Story 3.2, FR-13; EXPERIENCE → Copy → end.stranded,
  // end.outOfDays). Left = daysRemaining(), over = callHomeStatus().days −
  // daysRemaining() (display only), last day = daysTotal().
  end: {
    stranded: {
      // D5 [ASSUMPTION]: eyebrow, day-bar labels and the bar's spoken label
      // from mockup CH2.
      eyebrow: "Call home",
      headline: (callHomeDays: number, left: number) =>
        `Calling home takes ${dayCount(callHomeDays)} — you only have ${dayCount(left)} left.`,
      daysLeft: "Days left",
      needs: "Call home needs",
      // "Day {N} is the **last day**".
      lastDayLead: (lastDay: number) => `Day ${lastDay} is the`,
      lastDay: "last day",
      tooMany: (over: number) => `${dayCount(over)} too many`,
      overCell: (n: number) => `+${n}`,
      barLabel: (first: number, lastDay: number, days: number, over: number) =>
        `Days ${first} to ${lastDay} are left. Calling home needs ${dayCount(days)}, ${dayCount(over)} too many.`,
      // 1 day left: not "Days 30 to 30 are left" (#117, Thomas 2026-11-30:
      // must be fixed before delivery).
      barLabelOne: (lastDay: number, days: number, over: number) =>
        `Only Day ${lastDay} is left. Calling home needs ${dayCount(days)}, ${dayCount(over)} too many.`,
      // 0 days left (arrived on the last day): no "Days … to …" (approved by
      // Christian 2026-11-28, #116).
      barLabelNone: (days: number) =>
        `No days are left. Calling home needs ${dayCount(days)}, ${dayCount(days)} too many.`,
    },
    outOfDays: {
      headline: (city: string) => `You're out of days in ${city}.`,
    },
    cantComplete: "This journey can't be completed.",
    seeJourney: "See your journey",
  },
  // Journey summary (Story 3.3; EXPERIENCE → Copy templates → sum.*). The
  // numbers (days, stamps, money, the goal, call-home days) come from the game
  // state and content.config; the UI only formats them.
  sum: {
    eyebrow: {
      home: "Journey complete · home in Bergen",
      failed: (city: string) => `Journey over · in ${city}`,
    },
    reached: {
      headline: (name: string | null) =>
        name === null ? "What an adventure." : `What an adventure, ${name}.`,
      lede: (daysUsed: number, stamps: number, modeWord: string) =>
        `${dayCount(daysUsed)}, ${stampCount(stamps)}, safely home — a true ${modeWord}.`,
      goal: "Goal reached",
    },
    notReached: {
      headline: "Almost there.",
      lede: (stamps: number, toGo: number) =>
        `${stampCount(stamps)}, safely home — next time, ${toGo} more.`,
      // Decision N (#66): no "next time" clause after call home; the tag and
      // the tip carry the lesson. 0 stamps reads "No stamps, safely home." (D9).
      calledHomeLede: (stamps: number) => `${stampCount(stamps)}, safely home.`,
      goal: "Goal not reached",
      calledHome: "Called home",
    },
    failed: {
      headline: "The adventure ends here.",
      lede: (reason: string) =>
        `${reason} Every route teaches something — try again?`,
      stranded: (city: string) => `Stranded in ${city} — no way home in time.`,
      outOfDays: (city: string) => `Out of days in ${city}.`,
    },
    modeWord: { explorer: "explorer", nomad: "nomad" },
    stats: {
      // "{daysUsed} days used" · "of {N}", split as in the J1 mockup ("16
      // days" over "used of 30") so the value fits its tile at 375 px. Read
      // together it is the same sentence.
      daysUsed: (n: number) => dayCount(n),
      ofTotal: (total: number) => `used of ${total}`,
      money: (amount: number) => euros(amount),
      leftOver: "left over",
      // The summary's accessible name (D8; EXPERIENCE → `{name}`): "{name}'s
      // journey" only when a name was given, otherwise "Your journey".
      journey: (name: string | null) =>
        name === null ? "Your journey" : `${name}'s journey`,
    },
    passport: {
      mode: { explorer: "EXPLORER PASSPORT", nomad: "NOMAD PASSPORT" },
      count: (n: number, goal: number) => `${n}/${goal}`,
      // EXPERIENCE → a11y: stamp image "{city} stamp".
      stamp: (city: string) => `${city} stamp`,
    },
    album: "No photos this time. Sights are optional.",
    tip: {
      calledHome:
        "Next time, keep enough for a ticket out before your last city day.",
      stranded: (callHomeDays: number, lastDay: number) =>
        `Calling home takes ${dayCount(callHomeDays)}. If you're low on money, call by Day ${lastDay} so you still make it.`,
    },
    footer: {
      line: (startMoney: number) =>
        `Every journey starts fresh from Bergen with ${euros(startMoney)}.`,
      newJourney: "New journey",
    },
  },
  // Story 5.3 (FR-15, FR-16; EXPERIENCE → Copy templates → work, work.unlock,
  // work.left, work.unavailable, a11y). The numbers come from shiftStatus(),
  // lastAnswer(), shiftUnlock() and the game state; the UI only formats them.
  work: {
    title: "Work a shift",
    meta: (days: number, questions: number, maxPay: number) =>
      `${dayCount(days)} · ${questions} questions · up to ${euros(maxPay)}`,
    noStay: "No stay cost on a work day",
    start: "Start a shift",
    // Story 5.3 Design Notes: a shift that is open when the Map shows the card.
    continue: "Continue the shift",
    planAnother: (price: number) => `Plan another day · ${euros(price)}`,
    correct: (pay: number) => `Correct! +${euros(pay)}`,
    wrong: "Not this time · +€0",
    sawInAlbum: "You saw this in your album",
    next: "Next question",
    // Story 5.3: the button after the shift's last answer (no EXPERIENCE
    // string existed; added there with this story).
    finish: "See the shift result",
    complete: (city: string) => `Shift complete · ${city}`,
    goodDay: "A good day's work.",
    // DESIGN → Question card: the caps caption "QUESTION 2" (caps by CSS).
    question: (n: number) => `Question ${n}`,
    // DESIGN → Progress dots: "1 right so far / 3 to go".
    progress: (right: number, toGo: number) =>
      `${right} right so far / ${toGo} to go`,
    // A resumed shift (6.1 reload) does not know whether its earlier answers
    // were right, so it says only what is left (#167).
    progressResumed: (toGo: number) => `${toGo} to go`,
    progressLabel: "Shift progress",
    dot: {
      correct: (n: number) => `Question ${n}: right`,
      missed: (n: number) => `Question ${n}: missed`,
      current: (n: number) => `Question ${n}: now`,
      pending: (n: number) => `Question ${n}: to come`,
      // Design Notes: a resumed shift does not know earlier answers.
      answered: (n: number) => `Question ${n}: answered`,
    },
    // DESIGN → Earnings pill: "€24 so far".
    soFar: (amount: number) => `${euros(amount)} so far`,
    rightAnswer: "Right answer",
    yourAnswer: "Your answer",
    letters: ["A", "B", "C", "D"],
    // EXPERIENCE → a11y: answer names before and after locking.
    a11y: {
      option: (letter: string, answer: string) => `${letter}, ${answer}`,
      wrongPick: (letter: string, answer: string) =>
        `${letter}, ${answer}, your answer, wrong`,
      right: (letter: string, answer: string) =>
        `${letter}, ${answer}, right answer`,
      rightPick: (letter: string, answer: string) =>
        `${letter}, ${answer}, your answer, right answer`,
    },
    result: (right: number, of: number, pay: number) =>
      `${right} of ${of} correct · +${euros(pay)}`,
    money: "Money",
    day: "Day",
    stay: "Stay",
    amount: (amount: number) => euros(amount),
    dayValue: (n: number) => `Day ${n}`,
    unlock: {
      reached: (target: string, price: number) =>
        `${target} (${euros(price)}) is now within reach.`,
      gap: (gap: number, target: string) => `${euros(gap)} to go for ${target}`,
    },
    left: (city: string, questions: number, shifts: number) =>
      `Work left in ${city}: ${questions} questions, enough for ${
        shifts === 1 ? "1 more shift" : `${shifts} more shifts`
      }.`,
    unavailable: {
      noCityDay: "Spend a city day here first to find work.",
      usedUp: (city: string, total: number) =>
        `No more work in ${city} — you've answered all ${total} questions here.`,
      tooFew: "Not enough questions left for a full shift here.",
      noDays: "No days left for a shift.",
      // Story 5.3, D3 (Christian 2026-12-08): after a city day in a city
      // without a question sequence.
      noWork: (city: string) => `No work in ${city} on this trip.`,
    },
    backToMap: "Back to the map",
  },
  // FR-25 rank title (Story 5.3, D4): a mark next to "Goal reached".
  rank: {
    label: (title: string) => `Rank: ${title}`,
    title: {
      tourist: "Tourist",
      globetrotter: "Globetrotter",
      worldbound: "Worldbound",
    },
  },
  // Before/after boxes (#89): read between the two values instead of "→".
  beforeAfter: {
    to: "to",
  },
  // Story 4.3: `document.title` per screen, "<screen name> — Worldbound"
  // (EXPERIENCE → Focus on change). The names are the screens of EXPERIENCE
  // → IA ("City day", "Journey summary"), not their headlines. Start keeps
  // the game's name (start.title). Sheets set no title.
  titles: {
    intro: "How to play — Worldbound",
    map: "Map — Worldbound",
    cityDay: (city: string) => `City day in ${city} — Worldbound`,
    dayComplete: "Day complete — Worldbound",
    journeySummary: "Journey summary — Worldbound",
    shift: "Shift — Worldbound",
    shiftResult: "Shift result — Worldbound",
    error: "Travel interrupted — Worldbound",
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
    // Story 2.5: opens the Passport on the Album tab (EXPERIENCE → dc.actions).
    viewAlbum: "View album",
    amount: (amount: number) => euros(amount),
    day: (n: number) => `Day ${n}`,
  },
  // Story 2.5: the Passport screen (EXPERIENCE → Passport, Stamp page, Tabs,
  // Empty album, Empty stamps; mockups screens-core P1, P2). "Empty", "Next
  // city day" and "Your next photo goes here" are EXPERIENCE strings.
  // [ASSUMPTION] (spec-2-5 D3, copy from the P1/P2 mockups, pending approval
  // in an issue): the status line, the goal line, "Stamps {n}/{goal}", the
  // tab names, "{k} to go", "{n} photos · one per sight", the rule note, the
  // second line of the empty album and the page title. Also [ASSUMPTION],
  // with no mockup string: the tab list's name and the slot names.
  passport: {
    pageTitle: "Passport — Worldbound",
    back: "Map",
    // #194: opened from Day complete, "‹" returns to Day complete, not the Map.
    backDayComplete: "Back",
    statusLine: (day: number, total: number, money: number) =>
      `Day ${day} of ${total} · ${euros(money)}`,
    // Shown in caps by CSS, so screen readers do not spell it out.
    mode: { explorer: "Explorer passport", nomad: "Nomad passport" },
    count: "Stamps",
    countValue: (n: number, goal: number) => `${n}/${goal}`,
    goal: (stamps: number, home: string, lastDay: number) =>
      `Collect ${stamps} and get home to ${home} by Day\u00a0${lastDay}`,
    tabList: "Passport pages",
    tab: { stamps: "Stamps", album: "Album" },
    stampsTitle: "Stamps",
    toGo: (k: number) => `${Math.max(k, 0)} to go`,
    // EXPERIENCE → a11y: stamp image "{city} stamp".
    stampLabel: (city: string) => `${city} stamp`,
    stampDay: (day: number) => `Day\u00a0${day}`,
    slotLabel: (n: number) => `Slot ${n}`,
    empty: "Empty",
    next: "Next city day",
    rule: "Every new city gives one stamp. Spend a full day there to get it. A second visit to the same city doesn't add one.",
    albumTitle: "Album",
    photos: (n: number) =>
      `${n === 1 ? "1 photo" : `${n} photos`} · one per sight`,
    emptyAlbumHint:
      "Add a sight on a city day, and its photo and fact land in your album.",
  },
} as const;
