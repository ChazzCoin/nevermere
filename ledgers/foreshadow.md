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
  - Ep 3, Morning, `09:66-73` — medium
    - **Content:** "I want it before —" (stopped); "Before it gets cold."
      Nov 2003: "I did not hear the gap then. I am writing the gap down
      now. I am not filling it."
    - **POV note:** Dec 2002 Clay lets her have the sentence.
  - Ep 3, Morning, `09:117-129` — subtle
    - **Content:** her finger on the chart four times; "It's the only one
      we've got." Nov 2003 declines to say what he thinks it means; the
      boy "thought it meant *the only day we're skipping*".
  - Ep 3, The Dam, `10:21-44` — medium
    - **Content:** three houses she has him idle at; "she looked a long
      time. Longer than a favorite thing needs. She looked the way you
      look at a thing you are not going to see again. I thought it was the
      light." "I think I know what she was doing now. I am not going to
      write it" (`10:34`).
    - **POV note:** Nov 2003 reading; Dec 2002 Clay: "a girl's favorite
      things". Q41.
  - Ep 3, The Dam, `10:252-262` — medium
    - **Content:** "It told me I was going to sit here with you ... I was
      not in a place in my life where I believed things like that"; the
      age "eighteen", with the pause. Flagged, no inference.
  - Ep 3, The Quarry, `10:306-317` — medium
    - **Content:** "If I could keep one day of all of them, I'd keep this
      one, and I'd keep it here." Clay: "you can keep them all", "the
      kind of thing a boy says who has never had to choose".
  - Ep 3, The Red Hills, `11:142-167, 255-270` — heavy
    - **Content:** "I have some experience with things feeling over. They
      almost never are." "I am a different thing than I was when I tied up
      at your dam ... Something in me that was pointed one way is pointed
      another way, and I didn't do it ... I would not undo it if I could."
    - **POV note:** Dec 2002 Clay reads love; "I did not extrapolate". The
      third plant of this weight in Week 1 (with `02:312-332` and
      `05:377-438`). The Dec 3 plot has no off-page beat to cash it; see
      Notes. Chain FS-19 carries the payoff.
  - Ep 3, The Suite, `12:90-113` — medium
    - **Content:** at the fork her head turns right a quarter turn "toward
      the hall with the one door", "looking at a *time*"; "Your room."
    - **POV note:** "I thought nothing of it. A head goes where a head
      goes."
  - Ep 3, The Suite, `12:146-171` — heavy
    - **Content:** the coda lays the four stopped sentences (*Before.
      Eighteen. Some experience. I am.*) and the turned head side by side:
      "I am not drawing the line. I am looking at where the line would go,
      and I am putting the pen down."
    - **POV note:** structural, Nov 2003 only. Adds no new fact.
- **Notes:** Week 1 continues on Dec 2 (Vance), Dec 4 (papers) and
  Dec 7 (absent at the body). See FS-03 for the ring beat.
  Canon, payoff **not scheduled**: Lamar was among the Bruns' killers
  (`characters/supporting.md:90-91`). No Book 1 plot file reveals it
  (the Dec 13 confession is Arcadia only; the Hark list
  `plot/part-2-death-of-the-first-crusade.md:199-208` omits it; the letter `:155-157` only
  hints). A drafter must not pay it off in Ep 11 or Ep 13.
  Ep 3 count check: the file's own rule (the Dec 1 dock look is "the
  heavy plant ... stop at this weight: a second heavy plant in Week 1 would
  break 'no half-knowing'") was already passed by `05:377-438`; Ep 3 adds
  two more rated heavy (`11:255-270`, `12:146-171`). The Dec-2002 Clay
  still half-knows nothing on the page, because each is read as love; but
  the audience is now carrying four heavy plants by Dec 3. A Dec 4-6
  drafter should add none.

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
  - Ep 3, The Dam / The Suite, `10:242-246`; `12:109-111` — subtle
    - **Content:** her hand flat on the dam stone, "the way she had put it
      over the ring in the dark two nights before — I did not think of
      that on Tuesday; I am thinking of it now"; and "the hand over the
      ring" listed in the coda.
    - **POV note:** back-references only; the ring is not in any Dec 3
      scene. No inference drawn.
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
  - Ep 3, The Dam, `10:53-59` — medium
    - **Content:** at Melancholia Village, "an old woman and a word"; Clay
      does not look at the Mondamin deck and keeps it from Lamar: "the
      first time I kept a thing from her on purpose".
    - **POV note:** the word is not repeated; Hark is not named on Dec 3.
- **Notes:** Next: the Ep 2 "Hark" whisper at Cafe Mondamin. Ep 3 keeps the
  name off the page and plants only the withholding.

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
  - Ep 3, The Dam, `10:87-147` — heavy
    - **Content:** the Park "sits above the rest of the lake ... a shelf",
      held by a dam; "The dam is older than the wall." The dam's granite is
      the dock's and the quarry's; "The wall is not [the same stone]. The
      wall is something else, and I have never heard a man in this town say
      what." "A people who hold a lake up on a shelf before they build the
      wall have *decided where to stand*."
    - **POV note:** Clay's inference, no document (`10:112`);
      CANON?-flagged (`10:131`, Q38). The sheet calls this the day's
      Benchmark 1 passage.
- **Notes:** Thematic spine. It may stay open by design. Ep 3 adds the dam
  as an older cut stone (also FS-17) and moves the question from the wall to
  who held the water up first.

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
  - Ep 3 additions:
    - `09:166-180` — *first is not a year. It is a position in a line*:
      Hillside Manor beside 1895, 1908 and 1914 (feeds FS-16)
    - `09:202-203` — "I am building a column" (*why this house*, under
      *1895*, under *1908*); `12:85-86` adds *the east room in five weeks*
      to it (feeds FS-16)
    - `09:230-231` — the word *happy*: "Hold it for me. I am going to need
      it back."
    - `09:103` — "I am not often right about which ones" (the days he will
      remember)
    - `10:34` — "I think I know what she was doing now" (see FS-01, Q41)
    - `10:225` — "I have never once, until this entry, told anyone what she
      said": what she said on the dam lip
    - `10:259-260` — *the heron* again: "the way I recorded the heron";
      `12:110-111` recalls "the heron in December" (the `01:153-156`
      orphan, still no payoff)
    - `10:298-299` — "one of the thousand things I will never now ask"
    - `11:52-54` — *the passage*: "Somebody cut a slot in a mountain and
      did not sign it, like everything else here"
    - `11:92-94` — the sky's colors, "the one thing in this notebook I have
      given up on"
    - `11:218-220` — *built. engineering. ask the dam.* (feeds FS-17)
    - `12:111-113` — "The column has a name now. I have not written the
      name on it."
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
  - Ep 3, The Dam, `10:151-154` — heavy
    - **Content:** "wet granite and cold and the iron under it, the same
      iron, the Step and the Cup and the door and now the dam, I am not
      going to stop counting"; the iron pin on the lip "that has been there
      longer than either of us" (`10:199-200`).
    - **POV note:** the count is now four; still no line drawn.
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

### FS-16 Hillside Manor: *why this house*

- **Payoff:** none planned in `plot/` — orphan. Canon only gives it
  as "said to be the first home built in Laurel Park" and Clay's parents as
  Hark's placed guardians who restored it (`characters/supporting.md:85-94`).
- **Payoff content:** why the Bruns bought and restored this house.
- **Plants:**
  - Ep 3, Morning, `09:157-203` — heavy
    - **Content:** the plate with no date; "*first* is not a year. It is a
      position in a line"; the Park has 1895, 1908 and 1914 and no year for
      the house; "not one page that says *why this house*".
    - **POV note:** Clay's search since June; CANON?-flagged (`09:164`).
  - Ep 3, Red Hills, `11:119-120` — subtle
    - **Content:** "a house with a brass plate on it and nobody in it".
  - Ep 3, The Suite, `12:71-86` — medium
    - **Content:** the east room given inside five weeks; his father looked
      at Lamar "the way he looked at a well-cut stone"; "I have begun ... to
      wonder whether in my parents' house those were ever two different
      things." "The column is getting long."
    - **POV note:** Nov 2003 wondering only.
- **Notes:** Ties to Q36 (do the Bruns live there; the great-grandfather's
  1908 dock and balcony make the house older than "my parents bought the
  house"). Needs a payoff, a never-confirm ruling, or a cut.

### FS-17 The dam: older than the wall; "it knows something"

- **Payoff:** none planned — orphan pending Q38. Canon gives the dam only
  as the meeting place (`bible/world.md:154`).
- **Payoff content:** who cut the dam and the vault corridor; what the dam
  "knows".
- **Plants:**
  - Ep 3, The Dam, `10:110-135` — heavy
    - **Content:** the dam's tool marks "I have seen in one other place in
      my life ... a corridor under Flat Rock"; "somebody cut a dam before
      somebody built a wall."
    - **POV note:** told to no one; CANON?-flagged.
  - Ep 3, The Dam, `10:204-225, 238-256` — heavy
    - **Content:** "It sounds like it knows something." "It does." "Then
      we'd better stay until it tells us." Years later: "Has it told you
      yet?" "Some of it. ... It told me I was going to sit here with you."
    - **POV note:** Dec 2002 Clay hears it as romance. Nov 2003 "I have
      never once ... told anyone what she said."
  - Ep 3, The Red Hills, `11:213-220` — medium
    - **Content:** "Who made us." "Whoever makes things. Ask the dam."
    - **POV note:** "I am underlining these in November and I did not
      underline them in December."
- **Notes:** Links FS-08 (wall) and FS-12 (iron).

### FS-18 The Artare Suite: "you are going to need this room"

- **Payoff:** the Suite gets weight on Mon Dec 9 ("they sleep in the
  Artare Suite", `characters/lamar-artare.md:234-238`) and in the Dec 7
  letter (`plot/part-1-week-spine.md:250-255`) — planned. Date conflict:
  `notes/inconsistencies.md § Lamar's letter timing` has the letter found
  Thu Dec 12.
- **Payoff content:** Clay sleeps or stays in Lamar's named room; the
  letter.
- **Plants:**
  - Ep 3, The Suite, `12:17-27` — heavy
    - **Content:** "you are going to need this room before the month is
      out, and I would rather you walked into it with me on a good night."
    - **POV note:** Nov 2003 forward-hint in the permitted register
      (`notes/inconsistencies.md § Forward-hint register`).
  - Ep 3, The Suite, `12:90-113` — medium
    - **Content:** the head turn toward the Suite's hall (also FS-01).
- **Notes:** The spine's open call is resolved toward the bedroom
  (`12:117-119`; Q47).

### FS-19 Lamar "chose him" / the turn

- **Payoff:** Fri Dec 13 (the confession; the on-page death) — planned
  (`plot/part-1-week-spine.md:218-226`: "the day she chose him, the day she
  named what love had done to her").
- **Payoff content:** Lamar's allegiance moves from ETA to Clay.
- **Plants:**
  - Ep 3, The Red Hills, `11:238-270` — heavy
    - **Content:** "Yes. It changes what you are ... Something in me that
      was pointed one way is pointed another way, and I didn't do it, and
      you didn't do it on purpose."
    - **POV note:** love, to Dec-2002 Clay.
  - Ep 3, The Quarry, `10:306-317` — medium
    - **Content:** "If I could keep one day of all of them".
- **Notes:** Same lines as FS-01 viewed from the payoff end. A drafter
  paying off Dec 13 should echo "pointed one way ... another way".

### FS-20 Lamar's "before" and her age

- **Payoff:** none planned — orphan pending Q44.
- **Payoff content:** what Lamar's "before" the water was, and her
  stated age. Canon: born 1756 (`characters/lamar-artare.md:4`).
- **Plants:**
  - Ep 2, Fon Brun, `05:396-398` — medium
    - **Content:** Vance: on the water since fourteen with no "before".
  - Ep 3, Morning, `09:66-73` — medium
    - **Content:** "I want it before —" (stopped).
  - Ep 3, The Dam, `10:253-262` — medium
    - **Content:** "I was not in a place in my life where I believed things
      like that"; the age, "eighteen", with a pause.
    - **POV note:** Clay's own dates (fourteen in 1999) make her seventeen
      now (Q44).
- **Notes:** `12:157-158` lists *Before* and *Eighteen* as two of the four
  stopped sentences.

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
