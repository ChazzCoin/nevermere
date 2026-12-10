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
  - Ep 4, Kitchen, `13:88-92` — subtle
    - **Content:** she goes down the bank "one step at a time the way she
      comes up and not the way she goes down, which I noticed, and thought
      was the cold, and have thought about since." (Flag: *one at a time,
      going down.*)
    - **POV note:** Dec 2002 Clay: the cold. Nov 2003 flags it. Ep 2
      (`05:138-140`) has the stairs two at a time going down. No payoff
      scheduled: Q56.
  - Ep 4, Kitchen, `13:51-63` — subtle
    - **Content:** "we were *already*. We had skipped the part where you find
      out." "I thought that was luck." Then he declines to finish the
      thought ("I am not going to do it this morning").
    - **POV note:** Nov 2003 reading; Dec 2002 Clay: luck.
  - Ep 4, School, `13:121-131` — medium
    - **Content:** Lamar alone at the trophy cases, "standing still, looking
      at something in a case I could not see ... A girl looks in a trophy
      case." (Flag, lightly: *the trophy case.* "I am going to go and
      look.")
    - **POV note:** Dec 2002 Clay "thought nothing of it". No payoff
      planned for what is in the case (orphan, FS-09).
  - Ep 4, Back room, pickups and boat, `14:252-274`; `16:88-99`;
    `16:166-204` — medium
    - **Content:** three people ask where she is (Vance Mon, Whitney Wed,
      Rachel Wed); seven people at the pickups do not ask; "I think they had
      agreed on something"; "Three, Joel ... I am not going to say what
      three is."
    - **POV note:** Dec 2002 Clay: "two is not a pattern". The ownerless
      "agreed" is Q55.
  - Ep 4, Tech Room, `15:242-334` — heavy
    - **Content:** the folder tabbed *ARTARE*, in Van Buuren's hand, handed
      "in your hand", not opened: thumb under the band, nose to the edge,
      "Paper *about*", into the bag. "I was *fucking afraid* ... of the
      morning after I knew."
    - **POV note:** Dec 2002 Clay knows the tab and not the contents. The
      plot-mandated plant (`plot/part-1-week-spine.md:268-270, 295-297`).
      Chain FS-23 carries when it opens.
  - Ep 4, The Brun house, `16:37-46`; `16:231-250` — subtle
    - **Content:** the dark house, her mug, the chart on its nail, "*she said
      late*", a made bed, nobody in it.
    - **POV note:** "the whole of the arithmetic" (`16:41-42`).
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
  Ep 4 count check: the Dec 4 folder (`15:242-334`) is the one plant added at
  heavy weight, and the spine requires it; the trophy case, the askers and
  the dark house are medium or subtle. Heavy plants by the end of Dec 4: five
  (`02:312-332`, `05:377-438`, `11:255-270`, `12:146-171`, `15:242-334`).
  Dec-2002 Clay still half-knows nothing: the folder is unread. A Dec 5-6
  drafter should add none at heavy weight.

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
  - Ep 4, Back room, `14:160-176` — medium
    - **Content:** Rachel: "My brother's been out every night this week ...
      He comes in at four. He won't say where. He won't say to *me*." Clay
      files it "under his name. Under Vance's name for him. I am building
      his column too and I did not want to be."
    - **POV note:** Clay shares the question; no inference.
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
  - Ep 4, Back room, `14:98-140`; `14:180-200`; `16:67-73` — medium
    - **Content:** Whitney Taylor given properly, "the one everybody likes",
      "kind in the old sense"; "relevant to things that come later";
      Mrs. Taylor and Mrs. Zanaty standing on docks with lights. Clay: "The
      founding families are not a legend in this town. They are the people
      you drink with" (`14:102-104`). Fake (Wittle), Ron (Zanaty), Rachel
      (Snyder) and Evan (Stone) are on the page. The list at `14:100-104`
      names Fisher, who is not a canon founding family: Q54.
    - **POV note:** Nov 2003 forward-hint register; Clay does not say what
      will happen to Whitney.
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
  - Ep 4, School and Basement Table, `13:107-116`; `15:131-137` — subtle
    - **Content:** the hall's word is now *train*; a Zirconia boy swears he
      heard it in the night in the cut above Tuxedo; Clay: "(Flag: *the
      train, heard.* Unverified.)" At the table: "when the Pinkertons get off
      that train they are going to find it."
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
  - Ep 4 additions:
    - `13:130-131` — *the trophy case*: "I do not know what is in that case.
      I am going to go and look." No payoff planned (also FS-01)
    - `13:147-150` — *Page off the gate Wednesday*: no payoff planned
      in `plot/` for the absence itself (Page is in the Dec 17-19 material,
      ruling 26)
    - `13:116` — *the train, heard* (feeds FS-07)
    - `14:62-65` — *the chairs stacked*: "Fear is a thing you can see";
      thematic
    - `14:240-244` — *your parents had chairs*: "Between the dead and the
      *next*"
    - `15:64-67` — *the Radio Room, three nights, the same hour, filed*
      (feeds FS-21)
    - `15:153-154` — "I have thought about what it cost them to let me have
      it. I am still thinking" (feeds FS-14)
    - `16:96-99` — *seven people did not ask*; "I think they had agreed on
      something." Ownerless: the "they" has no canon event behind it (Q55)
    - `16:198-204` — *three*, "Boxed": "I am not going to say what three is"
    - `16:269-270` — *"Thursday I am alone, and I go to a house I have never
      been in"*: the Dec 5 target is the Ep 5 drafter's to choose (Q63)
    - Orphan flags: the trophy case (`13:130-131`), Page off the gate
      (`13:147-150`), "agreed on something" (`16:96-99`), *one at a time,
      going down* (`13:92`, Q56).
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
  - Ep 4, Captive Mind, `15:181-213` — heavy
    - **Content:** Van Buuren is the fifth of the five in Clay's Abyss,
      never met, "asked, at the start, through Huron, not to be met", plans
      on paper in block capitals "in a hand I would know anywhere now and
      have never seen attached to a wrist"; "a man I had not met offered to
      find out who did it, and I said yes."
    - **POV note:** Dec 2002 Clay knows the name and the hand. CANON?-flagged
      (`15:215`); Q53. Still in Flat Rock, as the Board has it.
  - Ep 4, Tech Room, `15:235-254` — heavy
    - **Content:** "From Van Buuren ... He said in your hand"; *ARTARE* on the
      tab "in the hand I know".
    - **POV note:** Van Buuren is not linked to Hark or to anyone.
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
  - Ep 4, Five Points, `14:25-26` — subtle (not a count)
    - **Content:** "the front doors have iron rings beside them instead of
      steps". Clay does not smell or count it; not part of his iron list.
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
  - Ep 4, Basement Table and recall, `15:162-164`; `15:209-211` — subtle
    - **Content:** Evan's "You did well" "the way I had said it to Vance on
      Monday"; "a boy from the Board stood on my boat and said *Van Buuren*".
    - **POV note:** Vance is not on the page Dec 4.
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
  - Ep 4, Basement Table, `15:128-156` — heavy (the payoff site, stated)
    - **Content:** Clay: "Whoever is doing this came onto the water in the
      fall ... the only thing on this water that does not belong." Graham
      does not repeat himself; Ben Lee and Shin look away. "Three of six ...
      On Monday, one. Count it with me as it goes."
    - **POV note:** Q33's "Ep 4 builds" is met as silence, not argument. The
      count is Q59.
- **Notes:** The plot's verdict: "*In the end, both are right*"
  (`plot/part-1-whos-the-girl.md:208`). Stated on Dec 2, ahead of the plot's Dec 4 beat (sheet
  s1e02 open question 4). Lamar is "not from here" by Vance's account
  (`05:396-398`).
  Ep 4: the split is drafted as three silent reps, not three arguing suburbs
  (`15:139-156`); the plot's "some suburbs disagree" is met by silence. The
  payoff ("both are right") is still ahead; no date is fixed in the files read.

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
  - Ep 4: none. The house is not named (ruling 16 allows it from Ep 4 on).
    `13:55` "my dead mother's kitchen" and `15:289` "my father's" school bag
    are the only house-and-parents touches.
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

### FS-21 The Radio Room's shaped static (Week 1 distress-fragment plant)

- **Payoff:** Season 3 archive and the Week 3 spine's golf-ball and
  radio-static plants (ruling 23; ruling 27; `bible/melancholia.md:46-64`) —
  planned
- **Payoff content:** the Machine's long-filed shaped static is a final
  transmission from Melancholia (fragments in `bible/melancholia.md:46-64`,
  incl. "The girl is through").
- **Plants:**
  - Ep 4, Captive Mind, `15:51-69` — medium
    - **Content:** the Radio Room has caught, three nights running at the same
      hour, "a carrier, then a pattern in the static, then nothing"; no
      words; the boy on shift wrote a description; Shin read it; filed "the
      way the Machine has filed shaped static since there was a Radio Room".
      Clay: "I am not going to describe the shape for you ... I do not want
      you hearing a word in a thing that had none."
    - **POV note:** Static only, no fragment, per the lead's note. Flagged
      CANON? (`15:69`); Q52. Clay: "nobody has ever asked who we are
      listening for. I am asking. Not tonight." (`15:64-67`).
- **Notes:** The golf-ball dock ritual (`bible/macro.md:195-198`) is a
  separate plant, owed in Ep 6 or Ep 7 (ruling 27). The static is placed on
  Dec 4 only; the nights are Dec 2, 3 and 4.

### FS-22 The Abyss: "Where did I get the word"

- **Payoff:** Fri Dec 13 (Clay sees Van Buuren once; the Abyss's original
  namesake in BC, `bible/factions.md:120-145`) — planned; the origin of the
  *word* is unscheduled
- **Payoff content:** Clay's present-day Abyss shares its name with BC's
  original Abyss (Andrew Copeland's team); he "reached for a name" and does
  not know why.
- **Plants:**
  - Ep 4, Captive Mind, `15:181-187` — medium
    - **Content:** "I do not know why I called it that. The word was in my
      head ... as though it had been left out for me, and I have wondered
      since where I got it." (Flag: *the Abyss. Where did I get the word.*)
    - **POV note:** Nov 2003 wondering; Dec 2002 Clay has no reading.
  - Ep 4, Captive Mind, `15:189-207` — medium
    - **Content:** the Abyss is five people, paid by a hidden route, "the
      only thing in my life I have ever kept from Lamar".
    - **POV note:** CANON?-flagged (`15:215`); Q53.
- **Notes:** The word's source is unplanned in `plot/`; it needs a payoff, a
  never-confirm ruling, or a cut.

### FS-23 The ARTARE folder: when it opens

- **Payoff:** Week 3, after she is gone (`plot/part-2-week-spine.md:1299-1306`,
  Q-W2 option (a), spine lean) — planned
- **Payoff content:** what Van Buuren's folder on "Artare" holds.
- **Plants:**
  - Ep 4, Tech Room, `15:242-293` — heavy
    - **Content:** manila, soft-edged, half an inch of paper, a doubled grey
      rubber band, *ARTARE*; the thumb stops under the band; the nose to the
      edge: "Paper *about*"; the back pocket of his father's school bag,
      behind the chemistry book.
    - **POV note:** Also FS-01 and FS-10. Clay does not know the contents.
  - Ep 4, Tech Room, `15:297-334` — heavy
    - **Content:** the list of what he did not do; "I did not take it out
      Thursday, when she was gone all day"; "She had told me on Sunday to
      wait until I was ready. I was not ready ... So I waited." Nov 2003:
      eleven months to find a word for himself.
    - **POV note:** states Dec 5 ahead of Ep 5 (`15:304-306`): permitted
      forward hint, `notes/inconsistencies.md § Forward-hint register`.
  - Ep 4, Boat and house, `16:186-190`; `16:242-250` — medium
    - **Content:** the folder between his boots with "the name she was asking
      about on the tab"; "the only person on that boat who knew what was in
      my bag was me, and I did not know either"; the bag on the chair "six
      feet away and her name in it".
- **Notes:** `15:301-302` quotes "*and her family*" with no source on the
  page: Q60. The bag recurs as a physical object each day through Dec 13 (the
  spine, `plot/part-2-week-spine.md:194-198`).

### FS-24 Rachel looks back at the dark cabin door

- **Payoff:** Sun Dec 8, "Rachel Red Bricks Clay" (`plot/part-2-death-of-the-first-crusade.md:49-58`;
  `characters/rachel-snyder.md:27-28`) — planned
- **Payoff content:** Rachel tells Clay; the third asker becomes the first
  teller.
- **Plants:**
  - Ep 4, Back room, `14:218-238` — medium
    - **Content:** "Your parents had chairs, Clay" and "I'm sorry. I'm not
      sorry. Be careful."
    - **POV note:** Clay: she was "right".
  - Ep 4, Boat, `16:166-194`; `16:216-219` — medium
    - **Content:** "Where's Lamar, Clay?" "Okay."; at her dock she stops, turns,
      looks "not at me, at the dark cabin door".
    - **POV note:** Dec 2002 Clay does not read the look.
- **Notes:** The sheet calls this "her Dec 8 red-bricking in miniature".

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
