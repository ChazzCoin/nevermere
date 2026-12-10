# Foreshadow

Planted hints and their payoffs. Each chain: where the hint was
planted, where it pays off, and the current status of the chain
(planned / drafted / done / orphan).

For any story with reveals, twists, or layered structure, this
ledger prevents dropped threads and over-planting.

The `/foreshadow-trace` skill writes to it.

---

## How to use

- **One section per chain.** A chain = one payoff, with one or
  more plants pointing at it.
- **Each plant cites file:line.** Specific enough that the
  prose can be located and the plant verified.
- **Status tracking matters.** Orphan plants (no payoff) and
  unprepared payoffs (no plant) are debt.
- **Update at plant time AND at payoff time.**

---

## Per-chain template

```
### <Payoff name / short ID>

- **Payoff:** <unit, scene, file:line> — <status: planned | drafted | done>
- **Payoff content:** <one-line summary of what gets revealed>
- **Plants:**
  - <unit, scene, file:line> — <weight: subtle | medium | heavy>
    - **Content:** "<the actual hint or its kernel>"
    - **POV note:** <does the POV know what they're seeing?>
  - <unit, scene, file:line> — <weight>
    - …
- **Notes:** <freeform>
```

---

## Chains

<!-- Add chain entries as plants and payoffs accumulate. Three
     status categories:

     - **Complete:** plant(s) and payoff both drafted and approved
     - **Planted, payoff pending:** plant(s) live; payoff still
       to draft or yet to come
     - **Payoff planned, plant pending:** payoff is committed in
       plot/beats.md but no plant exists yet
     - **Orphan:** plant exists but no payoff is planned

     Orphans should either get a payoff or be cut in revision.
-->

Paths are `manuscript/part-1-whos-the-girl/`. Ep 1 marks its plants
as "(Flag: …)" in the prose; most chains below start at one.

### FS-01 Lamar is ETA / the betrayal

- **Payoff:** Ep 11 or Ep 13 (Dec 11 Pinker or Dec 13 confession,
  open-questions Q1) — planned
- **Payoff content:** Lamar is ETA and killed Arcadia (the Book 1
  reveal: Dec 13 confession is Arcadia only, `plot/part-2-death-of-the-first-crusade.md:196-198`).
  *Corrected 2026-12-10 per review #13: the earlier text added "and was
  among the Bruns' killers", which no Book 1 plot file reveals; moved to
  Notes.*
- **Plants:**
  - Ep 1, Cold Open, `01:228-261` — medium
    - **Content:** the forehead-to-neck silences, "a kind of
      *inventory*"
    - **POV note:** Dec 2002 Clay read it as charm; the Nov 2003 word
      is "inventory".
  - Ep 1, Dock, `02:75-91` — subtle
    - **Content:** "Lamar saw me first. She always saw me first."
    - **POV note:** flagged in Nov 2003; unread then.
  - Ep 1, Dock, `02:312-332` — heavy
    - **Content:** her look at Clay at the Pinkerton news, "not the
      face of a girl who had just heard new news"
    - **POV note:** Nov 2003 reading only. Stop at this weight: a
      second heavy plant in Week 1 would break "no half-knowing".
  - Ep 1, Channel, `03:112-120` — subtle
    - **Content:** "Not tonight." "she always seemed to know exactly
      which thing I needed to be let out of"
  - Ep 1, Bedroom, `04:134-141` — subtle
    - **Content:** "she told me to wait"
- **Notes:** Week 1 continues on Dec 2 (Vance), Dec 4 (papers) and
  Dec 7 (absent at the body). See FS-03 for the ring beat.
  Canon, payoff **not scheduled**: Lamar was among the Bruns' killers
  (`characters/supporting.md:90-91`). No Book 1 plot file reveals it
  (the Dec 13 confession is Arcadia only; the Hark list
  `plot/part-2-death-of-the-first-crusade.md:199-208` omits it; the letter `:155-157` only
  hints). A drafter must not pay it off in Ep 11 or Ep 13.

### FS-02 Arcadia's death (Sat Dec 7)

- **Payoff:** Ep 7, Dancing in the Dark — planned
- **Payoff content:** the gang finds Arcadia's body; Lamar killed him.
- **Plants:**
  - Ep 1, Cold Open, `01:201-203` — subtle
    - **Content:** "a boy in his sister's coat, with a train coming"
  - Ep 1, Dock, `02:263-264` — medium
    - **Content:** "I should have known then."
  - Ep 1, Dock / Channel, `02:392-397`; `03:13-18` — medium
    - **Content:** Arcadia alone at the fire, holding the look; "I want
      to come back to that"
- **Notes:** —

### FS-03 The ring as key / when Clay wears it

- **Payoff:** Ep 2 (the Captive Mind door does not open without it,
  `plot/part-1-whos-the-girl.md:160-163`); the day he wears it is
  unpinned (open-questions Q3) — planned
- **Payoff content:** the ring opens the vault door and the time
  machine.
- **Plants:**
  - Ep 1, Bedroom, `04:77-81` — subtle
    - **Content:** on the Step he called the ring "the key to it all"
    - **POV note:** rhetoric to Clay
    - **Source note (2026-12-10, review #13):** recounted only; the
      cold open (`01:269-551`) never shows the ring on the Step. The
      line is canon (`bible/jump-speech.md:31-33`); how the ring was
      in his hand on the Step when `04:50-53` has it on the mirror is
      open-questions Q22.
  - Ep 1, Bedroom, `04:149-161` — heavy
    - **Content:** Lamar's hand stops an inch above the ring
    - **POV note:** "I thought nothing of it that night"
  - Ep 1, Bedroom, `04:127-132, 191-192, 201-202` — medium
    - **Content:** "you'll do the clasp without thinking… that's the
      morning"
- **Notes:** The "morning it's ready" line is a payoff promise. Whoever
  drafts the ring-on day should echo it.

### FS-04 The founding families lose someone

- **Payoff:** Ep 7 (Snyder/Arcadia), Ep 11 (Taylor/Whitney; Wittle/Mr.
  Wittle), Ep 20 (Zanaty/Ron) — planned
- **Payoff content:** "Three of the five will lose someone before
  Christmas Eve." Canon makes it four (open-questions Q11).
- **Plants:**
  - Ep 1, Dock, `02:218-221` — heavy
    - **Content:** "Five names… Three of the five will lose someone"
    - **POV note:** a forward hint in the permitted register
      (`notes/inconsistencies.md § Forward-hint register`)
- **Notes:** The count depends on the Q11 ruling.

### FS-05 Hark

- **Payoff:** Ep 13 (Mr. Panorama is Hark; Van Buuren is Hark) — planned
- **Payoff content:** the legend's man is alive and in plain sight.
- **Plants:**
  - Ep 1, Dock, `02:163-191` — medium
    - **Content:** the legend: one man, still on the water, the Gilded
      Age "old man named Hark", the steam engine ahead of its time
    - **POV note:** legend; Clay does not laugh
- **Notes:** Next: the Ep 2 "Hark" whisper at Cafe Mondamin.

### FS-06 Kennedy's father

- **Payoff:** Ep 17 (Votolato revealed ETA) — planned
- **Payoff content:** her father is ETA.
- **Plants:**
  - Ep 1, Dock, `02:336-353` — subtle
    - **Content:** "before my parents notice I am gone", landing "like a
      sentence about her parents not knowing what *was* out"
- **Notes:** A recurring Part I beat (`plot/part-1-whos-the-girl.md:94-95`).

### FS-07 Pinkerton Law / the train

- **Payoff:** Ep 5 (Board: martial law, troop train) and the arrival
  — planned
- **Plants:**
  - Ep 1, Dock, `02:292-293` — medium
    - **Content:** "Train load should arrive in Tuxedo within three to
      five days."
- **Notes:** Three to five days from Dec 1 puts the arrival at Dec 4-6.
  Ep 4-6 should account for it.

### FS-08 The wall: "built against a memory"

- **Payoff:** none confirmed. The stone's origin and the catastrophe are
  never confirmed (`bible/macro.md § Reveal-cadence rules`) — planned
  as a never-confirm
- **Plants:**
  - Ep 1, Cold Open, `01:578-613` — heavy
    - **Content:** the wall around Laurel Park is about a hundred feet
      thick: "a thesis… built against a *memory*"
  - Ep 1, Cold Open, `01:653-666` — heavy
    - **Content:** "The fog is a lie about the water… the city… is a
      lie about the world"
- **Notes:** Thematic spine. It may stay open by design.

### FS-09 Cold-open flags with no payoff yet (orphans for now)

- **Payoff:** none planned in `plot/` — orphan
- **Plants:**
  - `01:153-156` — *the heron in December*
  - `01:166-183` — *1895* (the Machine's founding year)
  - `01:288-305` — *the iron, the blood*: the rock chosen for its smell
  - `01:380-395` — *the rule behind the rule*: a candidate Clay will
    not write
  - `01:373-376` — the chipped-tooth boy, "someone else's problem by
    March", who "sits next to a part of [the chain]"
  - `02:22-24` — *1908*, the dock
  - `01:74` — a "third possibility" Clay is "not yet ready to write
    down"
- **Notes:** Clay's own frame says "there are no false flags in a
  study" (`01:131-133`; `04:160-161`), so some may stay open. Each
  needs a payoff, a deliberate never-confirm ruling, or a cut.

---

## Audit summary

<!-- Optional running summary. Update when running the audit
     mode of /foreshadow-trace.

     | Status                        | Count |
     |-------------------------------|-------|
     | Complete                      |       |
     | Planted, payoff pending       |       |
     | Payoff planned, plant pending |       |
     | Orphan                        |       |
-->

---

## See also

- `plot/beats.md` — beats where payoffs land
- `ledgers/knowledge.md` — who knows / will know what each
  reveal contains
- `ledgers/negative-space.md` — off-page activity is often the
  best source of hint material
- `/foreshadow-trace` skill writes to this file
