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
  - Ep 2, Balcony, `05:98-109` — subtle
    - **Content:** she knows the name of every boat on the Limerock; "I
      thought then that she was watching the way you watch rain. I am
      less sure now"
    - **POV note:** Nov 2003 doubt, stated and left (review #14 softened
      it from "I know that now")
  - Ep 2, Fon Brun, `05:377-438` — heavy
    - **Content:** the Board's list ends on her name: three November
      departures after midnight, an off-calendar meeting, no "before"
    - **POV note:** Dec 2002 Clay shelves it; "the third thing is what I
      have been trying to understand about myself for eleven months"
      (`05:423-425`). Vance's claims, not facts
  - Ep 2, Captive Mind, `08:291-297` — subtle
    - **Content:** he does not ask where she was all day; "The boy in the
      doorway did not think of it"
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
  - Ep 2, Fon Brun, `05:257-267` — medium
    - **Content:** Arcadia on the Board's list: he had the curfew before
      it was signed; "came back onto the water in the fall"; "*So do I*,
      I did not say"
    - **POV note:** Clay shares the question; no inference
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
  - Ep 2, Captive Mind, `08:203-265` — heavy (the payoff site, planted)
    - **Content:** the metal door with no handle, hinge or seam, the
      temperature of a hand; "Nobody builds a wall and calls it a door"
    - **POV note:** the ring is not mentioned on Dec 2 and the door is
      not tied to it. Ep 2 sets up the door; the opening-with-the-ring
      payoff is still ahead (open-questions Q3)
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
  - Ep 2, Cafe Mondamin, `07:94-176` — heavy
    - **Content:** an old woman says "Hark" to the water four times,
      seizes, and goes on breathing it; "more ink around this flag than
      any other in the first week"
    - **POV note:** a sound, not a suspect or a man (`07:217-220`); title
      of the episode, *Oh Hark!*
- **Notes:** Next: the Ep 2 "Hark" whisper at Cafe Mondamin.

### FS-06 Kennedy's father

- **Payoff:** Ep 17 (Votolato revealed ETA) — planned
- **Payoff content:** her father is ETA.
- **Plants:**
  - Ep 1, Dock, `02:336-353` — subtle
    - **Content:** "before my parents notice I am gone", landing "like a
      sentence about her parents not knowing what *was* out"
  - Ep 2, Fon Brun, `05:269-282` — medium
    - **Content:** Kennedy and her father on the Board's list: "He's
      been off the water three nights that nobody can put him anywhere"
    - **POV note:** Clay connects it only to her line at the fire
- **Notes:** A recurring Part I beat (`plot/part-1-whos-the-girl.md:94-95`).

### FS-07 Pinkerton Law / the train

- **Payoff:** Ep 5 (Board: martial law, troop train) and the arrival
  — planned
- **Plants:**
  - Ep 1, Dock, `02:292-293` — medium
    - **Content:** "Train load should arrive in Tuxedo within three to
      five days."
  - Ep 2, School and Basement Table, `06:49-50`; `08:122-125` — subtle
    - **Content:** "the Pinkertons on a train somewhere"; "when the
      Pinkertons get here they are going to find it"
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
  - Ep 2 additions:
    - `05:70-75` — *the water healing* ("I do not know what I am
      flagging"); the sheet ties it to `bible/coherence.md`
    - `05:170-172` — *the Board sends its boy at seven fifty-two*
    - `06:19-20` — "You are going to need the building later"
    - `06:22-24` — *1914*, beside 1895 and 1908 ("inside one man's
      lifetime")
    - `06:60-61` — *fourteen monitors, no change*
    - `06:133-134` — *when you know enough, it looks rigged*
    - `06:346` — *the Board is a Machine*
    - `07:181-183` — "where they take everybody", a place Clay does not
      know
    - `08:182` — *the Machine walks downhill. Why.* (may meet Q3, the
      library)
    - `08:196-197, 280-282` — the warm point in the corridor, "always
      the same place"
- **Notes:** Clay's own frame says "there are no false flags in a
  study" (`01:131-133`; `04:160-161`), so some may stay open. Each
  needs a payoff, a deliberate never-confirm ruling, or a cut.


### FS-10 Van Buuren

- **Payoff:** Ep 13 (Fri Dec 13: Clay sees Van Buuren once and learns
  Van Buuren is Hark, `characters/supporting.md:46-49`) — planned
- **Payoff content:** the name Clay owns inside his Abyss belongs to
  Hark.
- **Plants:**
  - Ep 2, Fon Brun, `05:306-342` — heavy
    - **Content:** "Van Buuren is a name I know… It lives… in exactly
      one place, and the place is mine"; the Board has it "from three
      directions and no face. Flat Rock"
    - **POV note:** Clay withholds the how ("the how is a thing I
      built"); the Abyss is not named
- **Notes:** How the Board has the name is unexplained (sheet s1e02
  open question 3; spine `part-1-week-spine.md:173-175`, Hark may have
  seeded it).

### FS-11 The eleven hours

- **Payoff:** none planned — orphan pending open-questions Q19
- **Payoff content:** who knew McWaters was dead before his house did.
- **Plants:**
  - Ep 2, School, `06:165-180` — heavy
    - **Content:** "Who finds a man dead eleven hours before his house
      does?"
  - Ep 2, Captive Mind, `08:305-306` — subtle
    - **Content:** "A dead man found eleven hours after he was dead"
- **Notes:** Ties to FS-02 (Arcadia had it first) and K-1202-03.

### FS-12 Iron: the Step, the Cup, the door

- **Payoff:** none planned — orphan
- **Plants:**
  - Ep 1, Cold Open, `01:288-305` — the rock chosen for its iron smell
    (listed in FS-09)
  - Ep 2, Captive Mind, `08:227-237` — heavy
    - **Content:** "Iron. The way the Cup smells in December, the way
      the Step smells… Three places I have smelled it now"
    - **POV note:** "I am not yet drawing the line"
- **Notes:** Needs a payoff, a never-confirm ruling, or a cut.

### FS-13 Vance

- **Payoff:** none planned — orphan
- **Plants:**
  - Ep 2, Balcony, `05:178-180` — medium
    - **Content:** "I have changed my mind about him twice since"
  - Ep 2, School, `06:224-226` — subtle
    - **Content:** at the projection booth unbidden: "He had followed me.
      Or he had known where to go… I have asked myself since"
  - Ep 2, School, `06:388-389` — subtle
    - **Content:** the Board launch "that had not been there at three"
- **Notes:** `characters/supporting.md:18-20` gives Vance only the Dec 2
  list. Two changes of mind promised; nothing in `plot/` pays them.

### FS-14 "Not from here" or "always been here"

- **Payoff:** Ep 4 (Wed Dec 4, the Machine split over "someone from outside the waters", `plot/part-1-whos-the-girl.md:206-208`)
  — planned; thematic beyond
- **Plants:**
  - Ep 2, Basement Table, `08:117-142` — heavy
    - **Content:** Clay: "Whoever is doing this is *not from here*";
      Graham: "Or it's always been here"
    - **POV note:** "I want them both on the table for a long time"
- **Notes:** The plot's verdict: "*In the end, both are right*"
  (`plot/part-1-whos-the-girl.md:208`). Stated on Dec 2, ahead of the plot's Dec 4 beat (sheet
  s1e02 open question 4). Lamar is "not from here" by Vance's account
  (`05:396-398`).

### FS-15 The lantern freshman's name

- **Payoff:** none planned — orphan
- **Plants:**
  - Ep 2, Captive Mind, `08:155-157` — medium
    - **Content:** "I did not know his name then. I know it now and I am
      not going to give it to you yet"
- **Notes:** "The second from the right on the Step". Compare the
  chipped-tooth boy who "sits next to a part of [the chain]"
  (`01:375-376`, FS-09).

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
