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

Ep 8 entries (Sun Dec 8; Season 2 opens) cite `manuscript/part-2-death-of-the-first-crusade/` as `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Ep 7 (Sat Dec 7) is not yet drafted; its fold goes before the Ep 8 entries, and anything Ep 8 says happened on Dec 7 is "recounted". (Ep 7 folded 2026-12-10: its plants are the "Ep 7" entries below, and the "recounted" Ep 8 notes carry an Ep 7 check.)
Paths are `manuscript/part-1-whos-the-girl/`. Ep 1 marks its plants
as "(Flag: …)" in the prose; most chains below start at one.

### FS-01 Lamar is ETA / the betrayal

- **Payoff:** Ep 11 or Ep 13 (Dec 11 Pinker or Dec 13 confession,
  open-questions Q1) — planned — **Ep 13 drafted** (Fri Dec 13): Huron's report of the Pinkers' public word (`p2/23:43-62`; ruling 74) and the confession in Lamar's own mouth, Arcadia only (`p2/23:106-122`; ruling 62; ruling 76 cut the boathouse clause and "The ETA killed your parents"). The Bruns' killers are **not** paid (see Notes). Ep 21 fold: Lamar is not on the page in person; Sophie names her in the past tense ("She was sent for me. She found you first and didn't know what she'd found. For a long time.", `p3/27:248-256`; CANON? `p3/27:267`), Clay calls her "a girl who had come up my water to hunt" (`p3/28:103-105`) and on the dock tells her once ("I loved her ... in the ground on a slope inside the wall", `p3/30:158-180`); nothing on the page says she lives (ruling 4).
- **Payoff content:** Lamar is ETA and killed Arcadia (the Book 1
  reveal: Dec 13 confession is Arcadia only, `plot/part-2-death-of-the-first-crusade.md:196-198`).
  *Corrected 2026-12-10 per review #13: the earlier text added "and was
  among the Bruns' killers", which no Book 1 plot file reveals; moved to
  Notes.*
- **Plants:**
  - Ep 1, Cold Open, `01:37-39` — medium
    - **Content:** the forehead-to-neck silences, "a kind of
      *inventory*"
    - **POV note:** Dec 2002 Clay read it as charm; the Nov 2003 word
      is "inventory".
  - Ep 1, Dock, `02:67` — subtle
    - **Content:** "Lamar saw me first. She always saw me first."
    - **POV note:** flagged in Nov 2003; unread then.
  - Ep 1, Dock, `02:277-291` — heavy
    - **Content:** her look at Clay at the Pinkerton news, "not the
      face of a girl who had just heard new news"
    - **POV note:** Nov 2003 reading only. Stop at this weight: a
      second heavy plant in Week 1 would break "no half-knowing".
  - Ep 1, Channel, `03:109` — subtle
    - **Content:** "Not tonight." "she always seemed to know exactly
      which thing I needed to be let out of"
  - Ep 1, Bedroom, `04:120-123` — subtle
    - **Content:** "she told me to wait"
  - Ep 2, Balcony, `05:33-35` — subtle
    - **Content:** she knows the name of every boat on the Limerock; "I
      thought then that she was watching the way you watch rain. I am
      less sure now"
    - **POV note:** Nov 2003 doubt, stated and left (review #14 softened
      it from "I know that now")
  - Ep 2, Fon Brun, `05:155-175` — heavy
    - **Content:** the Board's list ends on her name: three November
      departures after midnight, an off-calendar meeting, no "before"
    - **POV note:** Dec 2002 Clay shelves it; "the third thing is what I
      have been trying to understand about myself for eleven months"
      (`05:175`). Vance's claims, not facts
  - Ep 2, Captive Mind, `08:125` — subtle
    - **Content:** he does not ask where she was all day; "The boy in the
      doorway did not think of it"
  - Ep 3, Morning, `09:51-57` — medium
    - **Content:** "I want it before —" (stopped); "Before it gets cold."
      Nov 2003: "I did not hear the gap then. I am writing the gap down
      now. I am not filling it."
    - **POV note:** Dec 2002 Clay lets her have the sentence.
  - Ep 3, Morning, `09:114-125` — subtle
    - **Content:** her finger on the chart four times; "It's the only one
      we've got." Nov 2003 declines to say what he thinks it means; the
      boy "thought it meant *the only day we're skipping*".
  - Ep 3, The Dam, `10:10-21` — medium
    - **Content:** three houses she has him idle at; "she looked a long
      time. Longer than a favorite thing needs. She looked the way you
      look at a thing you are not going to see again. I thought it was the
      light." "I think I know what she was doing now. I am not going to
      write it" (`10:34 [cut in voice pass]`).
    - *Re-pointed 2026-12-10 (editor's #74 note): the prose was revised;
      "I think I know what she was doing now" no longer exists. The
      passage is now `10:17-23`: "I thought she was doing what I do with
      houses, and I was flattered, and I was wrong. I am not going to
      write what I thought about it later." Weight unchanged.*
    - **POV note:** Nov 2003 reading; Dec 2002 Clay: "a girl's favorite
      things". Q41.
  - Ep 3, The Dam, `10:230-235` — medium
    - **Content:** "It told me I was going to sit here with you ... I was
      not in a place in my life where I believed things like that"; the
      age "eighteen", with the pause. Flagged, no inference.
    - *Re-pointed 2026-12-10: now `10:230-235`; "eighteen" stands as her
      tell (ruling 36: she is seventeen).*
  - Ep 3, The Quarry, `10:276-287` — medium
    - **Content:** "If I could keep one day of all of them, I'd keep this
      one, and I'd keep it here." Clay: "you can keep them all", "the
      kind of thing a boy says who has never had to choose".
  - Ep 3, The Red Hills, `11:146-171, 255-269` — heavy
    - **Content:** "I have some experience with things feeling over. They
      almost never are." "I am a different thing than I was when I tied up
      at your dam ... Something in me that was pointed one way is pointed
      another way, and I didn't do it ... I would not undo it if I could."
    - **POV note:** Dec 2002 Clay reads love; "I did not extrapolate". The
      third plant of this weight in Week 1 (with `02:277-291` and
      `05:155-175`). The Dec 3 plot has no off-page beat to cash it; see
      Notes. Chain FS-19 carries the payoff.
  - Ep 3, The Suite, `12:78-96` — medium
    - **Content:** at the fork her head turns right a quarter turn "toward
      the hall with the one door", "looking at a *time*"; "Your room."
    - **POV note:** "I thought nothing of it. A head goes where a head
      goes."
  - Ep 3, The Suite, `12:140-148` — heavy
    - **Content:** the coda lays the four stopped sentences (*Before.
      Eighteen. Some experience. I am.*) and the turned head side by side:
      "I am not drawing the line. I am looking at where the line would go,
      and I am putting the pen down."
    - **POV note:** structural, Nov 2003 only. Adds no new fact.
  - Ep 4, Kitchen, `13:81` — subtle
    - **Content:** she goes down the bank "one step at a time the way she
      comes up and not the way she goes down, which I noticed, and thought
      was the cold, and have thought about since." (Flag: *one at a time,
      going down.*)
    - **POV note:** Dec 2002 Clay: the cold. Nov 2003 flags it. Ep 2
      (`05:54-55`) has the stairs two at a time going down. No payoff
      scheduled: Q56.
  - Ep 4, Kitchen, `13:46-57` — subtle
    - **Content:** "we were *already*. We had skipped the part where you find
      out." "I thought that was luck." Then he declines to finish the
      thought ("I am not going to do it this morning").
    - **POV note:** Nov 2003 reading; Dec 2002 Clay: luck.
  - Ep 4, School, `13:13-107` — medium
    - **Content:** Lamar alone at the trophy cases, "standing still, looking
      at something in a case I could not see ... A girl looks in a trophy
      case." (Flag, lightly: *the trophy case.* "I am going to go and
      look.")
    - **POV note:** Dec 2002 Clay "thought nothing of it". No payoff
      planned for what is in the case (orphan, FS-09).
  - Ep 4, Back room, pickups and boat, `14:205-227`; `16:80-87`;
    `16:150-186` — medium
    - **Content:** three people ask where she is (Vance Mon, Whitney Wed,
      Rachel Wed); seven people at the pickups do not ask; "I think they had
      agreed on something"; "Three, Joel ... I am not going to say what
      three is."
    - **POV note:** Dec 2002 Clay: "two is not a pattern". The ownerless
      "agreed" is Q55.
  - Ep 4, Tech Room, `15:216-297` — heavy
    - **Content:** the folder tabbed *ARTARE*, in Van Buuren's hand, handed
      "in your hand", not opened: thumb under the band, nose to the edge,
      "Paper *about*", into the bag. "I was *fucking afraid* ... of the
      morning after I knew."
    - **POV note:** Dec 2002 Clay knows the tab and not the contents. The
      plot-mandated plant (`plot/part-1-week-spine.md:268-270, 295-297`).
      Chain FS-23 carries when it opens.
  - Ep 4, The Brun house, `16:31-40`; `16:213-242` — subtle
    - **Content:** the dark house, her mug, the chart on its nail, "*she said
      late*", a made bed, nobody in it.
    - **POV note:** "the whole of the arithmetic" (`16:35-36`).
  - Ep 5, Brun kitchen, Sophie's room, the Brun house, `17:11-14`;
    `19:71-189`; `20:282-296` — medium
    - **Content:** Lamar is not on the page all day. He washes and puts away
      her mug; his attention "went to the window twice ... to the dark down
      there where my own house was with no light in it"; "I did not take my
      phone out. There was nothing on it"; at midnight "The bed was made.
      Nobody in it" and "nobody in my bed".
    - **POV note:** Dec 2002 Clay narrates his own attention and does not name
      the absence (spine, `plot/part-1-week-spine.md:308-310, 317-319`). The
      folder is carried to the Board and the mountain and not opened
      (FS-23).
  - Ep 6, Clay's dock, `22:20-42` — medium
    - **Content:** Lamar comes down the dock "from the dark house" in his old fleece,
      hood up; "You lit it early." "You're here." "Where else."; Clay does not ask where
      she was Thursday; the hood "beside the Sunday flag".
    - **POV note:** "He had been easy to be for two days" (`22:38-40`): Clay chose not to
      ask. No inference drawn.
  - Ep 6, Clay's dock, `22:102-103`; `22:203-214`; `22:245-253` — medium
    - **Content:** her back to Arcadia "the whole time he was on that dock"; her feet set
      "the way my father set his" and "Water" before Pete: "I do not trust what I find
      there"; "Here and there." "Your here or your there?"
    - **POV note:** Dec-2002 Clay: "There was nothing in it that night."
  - Ep 6, the pontoon, `22:277`; `23:40-42` — subtle
    - **Content:** her hand in his coat pocket, then "had gone still" under the Pinker light.
  - Ep 6, the game dock and the island, `23:232-245`; `24:118-155` — heavy
    - **Content:** "We've got the fitting at eight. I'll come to the island after. An hour."
      "Save me the rock." On the far rock: "Here." / "You're good, Clay. You were always
      good." / "You're drunk." / "A little."; her hand over his on the stone; "Go to bed,
      Mr. President," hand flat on his chest; "I did not see her again that night."
    - **POV note:** The spine's unspoken peak (`plot/part-1-week-spine.md:390-393`);
      Dec-2002 Clay reads it as love and "I have it. I keep it where I keep the channel".
      Nov 2003 does not say what it was.
  - Ep 7, Clay's bedroom, `25:112-174` — medium
    - **Content:** Lamar on the end of his bed at five in the plain white dress, shoes off, hands in her lap, "nothing going ... The stillest I ever saw her"; "Zip me" when she is already zipped; his hands left on her back as the canal goes grey. Flag: "I am putting the flag down and I am not writing under it ... the last flag I get to leave alone."
    - **POV note:** Dec-2002 Clay: "*she is nervous about the walk.* That is what I had. That is what I did with it." Writer-side: the killing has happened and she "sits in Clay's room afterward" (`characters/lamar-artare.md:91`).
  - Ep 7, the Club dock, `26:86-93` — subtle
    - **Content:** at the top of the dock she turns, looks back down it, "breathed in once, through her nose, slow, the way you take in a thing you mean to keep", says "Alright" to herself.
    - **POV note:** "I thought it was the shoes." Unread.
  - Ep 7, the walk, `27:56-79` — medium
    - **Content:** Lamar walks alone; "I did not know what stood behind Lamar, or did not. I had never asked"; "a girl in my bed for three years whose family was a name on a boat and a suite in my house"; Eve's half-second look.
    - **POV note:** the Nov-2003 "or did not" is the closest the page comes to the later knowledge.
  - Ep 7, the back of the room, `27:236-245` — medium
    - **Content:** at "*Laswell*" her glass stops at the collarbone; she looks at neither the boy nor Clay; "Dance with me."
    - **POV note:** "I did not put the two together, because I was seventeen and happy."
  - Ep 7, the boathouse stair, `28:41-63` — heavy (the spine's mandated absence at the discovery)
    - **Content:** her face against his neck "the way she does when she is going somewhere on the exhale"; "Then I did not have her ... I cannot find the minute. There is no minute. There is her, and then there is Ron saying my name."
    - **POV note:** the vantage line is Nov 2003; Ep 8 `p2/01:32-41` repeats it.
  - Ep 8, South Cove and the Brun house, `p2/01:32-41`; `p2/01:50-58` — medium
    - **Content:** "I did not look for Lamar ... I do not know when she left ... I have tried since to find the minute she went out of the frame of that night and I cannot find it ... I am recording
      that. I am not reading it. Not this entry."; her side of the bed "Cold"; "Her boat was not at the foot of the bank."
    - **POV note:** Dec-2002 Clay does "nothing" with either fact; Nov-2003 Clay records, does not read. Paths `manuscript/part-2-death-of-the-first-crusade/` (cited `p2/NN:lines`).
  - Ep 8, the Red Bricks, `p2/02:211-251`; `p2/02:286-305` — heavy (the spine's mandated "Rachel's case, heard, refused")
    - **Content:** Lamar's small outboard "catches on the third stroke, every time" going out the Limerock at three, "more times since the fall than I have fingers"; "Project meetings ... Monday mornings. Junior
      Board" the Park Walk committee meets Thursdays; "I am saying she is *hiding* something, and my brother was looking at it"; "you are going to go home tonight and she is going to be in your bed and you are
      not going to look either."
    - **POV note:** a character's accusation, not a narrator plant; Clay hears it "rhyme" with Vance's "hours" and "shut the shelf". Counted as the seventh heavy plant (see Notes).
  - Ep 8, the dock, `p2/03:150-252` — medium
    - **Content:** the engine heard and not counted; "It rearranged itself. Not the people. The *dock*"; hands on Rachel's arms, three or four unheard words, "Thank you"; chicory in his mother's thermos, "so she had
      been in my house that day after all"; "She was calm"; "(Flag: nothing. I have no flag for this. I am leaving the space where it would go.)"
    - **POV note:** "I did not read her." Nov 2003: "all worse" than "calm".
  - Ep 8, the room, `p2/04:54-89`; `p2/04:100-113` — medium
    - **Content:** "How is she." / "Good."; "the kindest voice I have ever heard her use ... steady"; "The column of her small sentences is getting long and I have not drawn a line through any of them"; the boat
      "not ... at the bank at dawn and ... at the bank at dusk" and the thermos: "I did not add them."
    - **POV note:** Dec-2002 Clay refuses the arithmetic; the audience has every number.
  - Ep 9, the wake and the preparation, `p2/05:26-93`; `p2/05:69-78`; `p2/06:17-22` — medium
    - **Content:** "We're not going." at half past four; "Nobody is going to need the President of anything today, Clay. The building stays up."; her side "not warm", two mugs filled, the key off its nail, the chart left on its nail ("she had the whole lake in her head and did not need the paper"); the breakfast "laid ... before four" and "she had timed us to miss [the school boats]. I did not think about that."
    - **POV note:** the spine's "needs to control Clay's location" (`bible/macro.md:430`). Dec-2002 Clay is "proud of her"; Nov 2003 records "I did not think about that" once. No heavy weight.
  - Ep 9, Rabbit Island, `p2/05:190-207`; `p2/05:227-236` — medium
    - **Content:** she looks at "all of it ... slowly, the way you look at a room before you turn off the light in it"; she finishes every sentence "like a clock that has stopped ticking"; Flag: *she looked at all of it. Under the three houses.*
    - **POV note:** Dec-2002 Clay: "I thought she was happy." "Under the three houses" is Ep 3's three long looks from the Limerock, "the way you look at a thing you are not going to see again" (`10:10-23`; K-1203-04). The cataloguing (`characters/lamar-artare.md:97-99`) is writer-side.
  - Ep 9, the Rock Cafe, `p2/06:117-164` — medium
    - **Content:** "Miss Artare" and nothing to Clay; hand flat on the rock: "This was here first. They came and sat down next to it."; "When you come here without me, sit on this side. The wall's warmer."; a bill "that would have bought the table": "He's been here a long time."
    - **POV note:** Clay "took it as a small thing"; Nov 2003: "I have had eleven months with that sentence, Joel. It has not gotten smaller." FS-48.
  - Ep 9, Bridgewater, `p2/07:124-148`; `p2/07:183-203` — medium
    - **Content:** "Don't sell the house ... Whatever happens. Stay in the house ... It was always going to be yours. Stay in it."; the first lamp, "I was waiting for it"; she looks at home "for a long time after there was nothing left to see".
    - **POV note:** Clay: "I was right for the wrong reason." FS-49.
  - Ep 9, Clay's record, `p2/07:153-172` — subtle
    - **Content:** "I looked ... I looked at her as hard as I have ever looked at a wall or a dam or a door ... And what I saw was a girl having the best day of her life ... If it was there, she put it where I could not reach it."
    - **POV note:** answers Rachel's line (`p2/02:302-304`); Nov-2003 vantage, no solution.
  - Ep 9, the landing and the Suite, `p2/08:29-53` — medium
    - **Content:** she goes right with no turn of the head ("as if right were the way we had always gone"); "Here. Tonight. ... It has my name on it ... One night. Before —", the one stopped sentence of the day.
    - **POV note:** Clay lays it beside Tuesday's "Before"; FS-20; FS-18.
  - Ep 9, the ring, `p2/08:134-144` — medium (the day's strongest; see the count check)
    - **Content:** she watches him put on the ring, "her face did not do anything"; "There." Clay: "A word for a thing done, said by the person who has been waiting for it to be done. I heard that in it on Monday and I thought it was love, and I am not telling you it was not."
    - **POV note:** Dec-2002 Clay reads it as love; Nov 2003 adds it to the column of her small sentences (*there he is*, *not tonight*, *how is she*, *there*). FS-03.
  - Ep 10, the dock and the kitchen, `p2/09:34-38`; `p2/09:77-108` — medium
    - **Content:** "It's Matt." at the window before he is up; she ties off the line properly, cuts the engine, puts his coat on him "the way you put a coat on a child", takes Matt's hands; the Week 1 sentence for her "did not hold"; "Where did she learn to do that? ... *that is a thing somebody taught her*" (asked "without a flag"). Later, "as though she had already known what engine it was" (`p2/12:200-203`).
    - **POV note:** Clay refuses to answer his own question; Nov 2003 only. The spine's "the one who always knows what to do" (`characters/lamar-artare.md:157-166`). FS-53.
  - Ep 10, the dock at dusk, `p2/10:138-173` — medium
    - **Content:** coat as a pillow, his hand pressed over Fake's, the Pinkers sent in "a tone I did not know she had", a blanket "from somewhere", Kennedy's arm stripped and bound above the wound, "Look at me"; Clay: "four things in forty seconds that none of the rest of us knew how to do ... the question was *where*".
    - **POV note:** competence on the page, no solution offered. FS-53.
  - Ep 10, the hospital, `p2/11:39-55`; `p2/11:81-83`; `p2/11:191-204` — medium
    - **Content:** she knows where the sink is, "which door the nurse would come out of and how long Fake would be behind his", has a chair for Whitney and water for Matt "before either of them knew they wanted one"; eleven things counted; her nod at "He's going to live" ("recorded, not read"); three hours on the bench: "I could account for every minute of her ... It is the last day I can say that about."
    - **POV note:** the last sentence is a Nov-2003 forward hint to her absence from Dec 11 (ruling 1) and is the nearest to heavy this day; rated medium because it names no content (see the Ep 10 count check). FS-53.
  - Ep 10, the night, `p2/12:200-203`; `p2/12:226-235` — subtle
    - **Content:** "a column of her small sentences with one more line in it from that morning — *it's Matt* ... I am not reading any of them. I am telling you I had them." She sleeps almost at once "as if the day had cost her something too".
    - **POV note:** Dec-2002 Clay draws no line. No new heavy plant.
  - Ep 11, the east room, the dock and the Bend, `p2/13:16-51`; `p2/13:101-108`; `p2/13:161-166` — medium
    - **Content:** the quilt "turned back", the lamp moved a third time, her boat gone; "I counted her ... I did it in my socks, Joel"; "I noticed that nobody asked, and I noticed that I was glad"; *where is she, then, that I would have to*.
    - **POV note:** Dec-2002 Clay records and does not read; Nov 2003 "I have not stopped". FS-57.
  - Ep 11, the vault door, `p2/15:82-86`; `p2/15:155-164` — medium
    - **Content:** "in three years of knowing that the Machine walks downhill she had never once asked me what toward, and I had not noticed either silence until now, a yard from the metal"; flag *she never asked*; "I am not drawing the line ... instead of just not drawing it. That is the eleventh."
    - **POV note:** the first time he says on the page that he is not drawing the line; no line drawn. FS-53; FS-57.
  - Ep 11, the vault corridor, `p2/15:225-276` — heavy (the spine-mandated canon plant, heard)
    - **Content:** "I really don't know how to tell you that your girlfriend murdered Arcadia." The Pinkers followed both on Saturday on Arcadia's order; "Lamar came after him because of it." Clay "set them down" with Ron's *them*; "Where is she."
    - **POV note:** heard, set aside, "kept" (11-A (A), ruling 1). He does not hunt her; Dec 13's confession is the first time he knows. FS-60.
  - Ep 11, the room over the canal, `p2/16:146-217` — medium
    - **Content:** the column on her for the first time, hated, unfinished; the Pinker's sentence "where I keep the papers"; "I slept six hours on the night a man told me she was a murderer ... I have stopped being sure they are two different boys."
    - **POV note:** Nov 2003 only for the last sentence. FS-53.
  - Ep 12, the letter, `p2/17:108-181` — medium
    - **Content:** "I am not coming back to this house"; "Do it, and then stop"; "I am not going to tell you why"; the May 9 account (FS-61); "Fight back ... Kill them all. Avenge them."; *Lamar. Saturday.*
    - **POV note:** Read as farewell (ruling 1; 12-A (A)); Clay "felt *held* ... and I knew what I was feeling was wrong". He does not read it as confession. "Mr. Brun" and "loved you for it" are the register of Ep 3 `12:53-54`.
  - Ep 12, the Mourning and the letter's "them", `p2/17:263-279`; `p2/19:264-270` — subtle
    - **Content:** "Who's *them*, Clay." / "I don't know who *them* is."; "Not her. *Them.*"; Clay's second theory that the man on the sheet "is the man that *them* answers to ... the thing Ron was with and the thing Lamar wrote in capitals".
    - **POV note:** the word is Ron's (Ep 11) and the letter's; Clay ties them and nothing else (FS-62).
  - Ep 13, Huron, `p2/23:44-75` — heavy (the spine-mandated first knowing, heard)
    - **Content:** "Lamar's in danger." ... "She killed Arcadia. They say they saw it." The Pinkers "saying it. Out loud. On the dock, to anybody with a boat." Clay: "I had heard the sentence before ... I had set a thing down three times in three days ... here it was a fourth time in my own front room ... You can set a thing down. You cannot keep it there."
    - **POV note:** Huron has no eyewitness and no place for Lamar (ruling 74; ruling 1). CANON?-flagged `p2/23:64` (Q190).
  - Ep 13, the confession, `p2/23:85-143` — payoff (the plant weight is the payoff)
    - **Content:** Lamar through the front door; Sophie's face does nothing; "I killed him. Arcadia. He saw me go into a house and come out of it and he was going to tell you, and I could not have you told by him ... I am what they are. I have been theirs since before the dam. I was sent here. I was not sent for you ... I can't live with it. I can't live with you knowing it, and now you know it, and so." Her hand closed "the way she holds a thing she is about to give you"; "Don't —"; the needle; she goes down.
    - **POV note:** Dec-2002 Clay now knows (13-A (A)); Nov 2003 "I know now that something did [pass between her and Sophie]" (`p2/23:100-101`). CANON?-flagged `p2/23:145` (Q191). The Bruns are not mentioned (ruling 76; FS-61).
  - Ep 15 count check: the burial and the address are payoff and plant of the second read, not new heavy plants: the closed box, the stone and "I am recording the decision. I am not reading it" are FS-81; Oasii's "She was ours ... I'm sorry about the girl" and the folder's "no before" are FS-83 and FS-23. The one place on the hill "where I cannot find the lie" (`p3/01:203-208`) is a medium plant of her honesty; the second place is Oasii's (`p3/03:294-304`). Clay does not say she lives (ruling 4).
  - Ep 16, the white room and the cell, `p3/06:174-199`; `p3/07:161-171` — medium (the second read's other side; counts with the Ep 15 payoff, not as a new heavy plant)
    - **Content:** the woman: "I knew her longer than you did." "She was sent to find a girl, and she found that the girl was here, and she told us, and that is why we are here"; "she was looking for something else too, and she didn't tell us ... A boy." Simone: "She was good ... the best I ever saw at being two things at once ... I'm sorry." Clay: "Two in two days ... both of them sorry about the girl, both of them sure she was good"; "I did not ask Pete whether, wherever he had been, he had seen Lamar" (`p3/09:225`).
    - **POV note:** the ETA's statement that she told them is the first from that side (Ep 18 `p3/15:206-207` leans on it). Past tense throughout; nothing in Ep 16 says she lives (ruling 4; FS-81). Ep 16 count check: no heavy plant added.
- **Notes:** Week 1 continues on Dec 2 (Vance), Dec 4 (papers) and
  Dec 7 (absent at the body). See FS-03 for the ring beat.
  Canon, payoff **not scheduled**: Lamar was among the Bruns' killers
  (`characters/supporting.md:90-91`). No Book 1 plot file reveals it
  (the Dec 13 confession is Arcadia only; the Hark list
  `plot/part-2-death-of-the-first-crusade.md:199-208` omits it; the letter `:155-157` only
  hints). A drafter must not pay it off in Ep 11 or Ep 13.
  Ep 3 count check: the file's own rule (the Dec 1 dock look is "the
  heavy plant ... stop at this weight: a second heavy plant in Week 1 would
  break 'no half-knowing'") was already passed by `05:155-175`; Ep 3 adds
  two more rated heavy (`11:255-269`, `12:140-148`). The Dec-2002 Clay
  still half-knows nothing on the page, because each is read as love; but
  the audience is now carrying four heavy plants by Dec 3. A Dec 4-6
  drafter should add none.
  Ep 4 count check: the Dec 4 folder (`15:216-297`) is the one plant added at
  heavy weight, and the spine requires it; the trophy case, the askers and
  the dark house are medium or subtle. Heavy plants by the end of Dec 4: five
  (`02:277-291`, `05:155-175`, `11:255-269`, `12:140-148`, `15:216-297`).
  Dec-2002 Clay still half-knows nothing: the folder is unread. A Dec 5-6
  drafter should add none at heavy weight.
  Ep 5 count check: no heavy plant added; the day's Lamar plants are medium
  (the window checked twice, the made bed, "nobody in my bed") and the heavy
  count stays at five. A Dec 6-7 drafter should add none at heavy weight.
  Ep 6 count check: the minute on the rock is the spine's mandated peak and is counted as
  the sixth heavy plant by the end of Dec 6 (`02:277-291`, `05:154-175`, `11:255-269`,
  `12:140-152`, `15:215-297`, `24:118-155`). The other Ep 6 Lamar plants are medium or
  subtle. A Dec 7 drafter should add none at heavy weight. Dec-2002 Clay still half-knows
  nothing on the page: the hood, "Water" and the minute are each read as love or not read.
  Ep 7 count check (2026-12-10, folded after Ep 8): the minute at the foot of the boathouse stair (`28:41-63`) is the spine's mandated absence at the discovery and is counted heavy, the seventh by the end of Dec 7 (`02:277-291`, `05:158-176`, `11:229-243`, `12:127-144`, `15:215-297`, `24:118-155`, `28:41-63`); the Ep 6 count check's "a Dec 7 drafter should add none at heavy weight" is met by that one plant, being mandated. The bed and the zip (`25:112-174`), the walk, the glass and "Alright" are medium or subtle, though the bed carries an explicit flag. Dec-2002 Clay half-knows nothing on the page: nerves, no line drawn, "I did not put the two together". With the minute counted, the Ep 8 count below is the eighth heavy plant, not the seventh.
  Ep 8 count check: Rachel's case on the Bricks (`p2/02:211-305`) is the spine-mandated heavy plant ("Rachel's case against Lamar (heard, refused)", `plot/part-2-week-spine.md:217-228`) and is counted as the
  seventh heavy plant by the end of Dec 8 (`02:277-291`, `05:154-175`, `11:255-269`, `12:140-152`, `15:215-297`, `24:118-155`, `p2/02:211-305`); the dock and room plants are medium. A Dec 9-10 drafter should add none at
  heavy weight. Dec-2002 Clay half-knows nothing on the page: he hears the case and does not answer; "it does not go on the shelf" is about the name, not about her (`p2/04:125-127`).
  Ep 9 count check: no heavy plant added. The day's Lamar plants are medium or subtle: the wake and the school boats, "all of it", the Rock Cafe lines, the sand, "Before —", and "There." The spine asks for a Lamar track of looking "a beat too long" and not stated (`plot/part-2-week-spine.md:338-340`), which the page keeps. "There." (`p2/08:144`) is the nearest to heavy:
  if the lead rates it heavy the count is eight (`02:277-291`, `05:158-176`, `11:229-243`, `12:127-144`, `15:215-297`, `24:118-155`, `p2/02:211-305`, `p2/08:134-144`), above the Ep 8 note's seven; this ledger rates it medium because Clay reads it as love and draws no line. A Dec 10-12 drafter should add none at heavy weight before the Dec 13 confession.
  Ep 10 count check: no heavy plant added. The day's Lamar plants are medium or subtle: "It's Matt", the Week 1 sentence that "did not hold", the eleven things, the nod, Wittle's short look (FS-52) and "It is the last day I can say that about" (`p2/11:204`), which is the nearest to heavy and is rated medium because it names no content and is a Nov-2003 forward hint to her absence (ruling 1: absent Dec 11-12). If the lead rates it heavy the count is eight or nine (see the Ep 9 count check). Dec-2002 Clay half-knows nothing on the page: "I am not reading any of them." A Dec 11-12 drafter should add none at heavy weight before the Dec 13 confession.
  Ep 11 count check: the Pinker's accusation (`p2/15:225-226`; canon lines, `plot/part-2-death-of-the-first-crusade.md:132-143`) is the spine-mandated heavy plant and is counted as the eighth heavy plant by the end of Dec 11 (`02:277-291`, `05:158-176`, `11:229-243`, `12:127-144`, `15:215-297`, `24:118-155`, `p2/02:203-296`, `p2/15:225-226`); "There." (`p2/08:144`) stays medium. *She never asked*, the count in his socks, the empty room and the column are medium. Dec-2002 Clay half-knows nothing on the page: he hears the sentence and does not accept it. A Dec 12 drafter should add none at heavy weight before the Dec 13 confession.
  Ep 12 count check: no heavy plant added at heavy weight. The letter (`p2/17:108-181`) is the spine-mandated beat and is rated medium: the May 9 account (`p2/17:140-156`) is the nearest to heavy and is rated medium because Clay reads it as grief and the narration hints nothing (Q12.5 (a)); "wrong about the one thing she is sure of" is subtle; *them* is subtle. "Fight back ... Kill them all. Avenge them." is addressed to the enemy, not to her. If the lead rates the May 9 account heavy the count is nine. Dec-2002 Clay half-knows nothing on the page: he reads farewell and sets nothing aside. A Dec 13 drafter pays the first knowing (ruling 1).
  Ep 13 count check: the Dec 13 payoff, not a plant. Huron's report (`p2/23:44-75`) and the confession (`p2/23:85-143`) are the spine-mandated payoff and are not counted among the heavy plants (still eight by the end of Dec 11, nine if the Ep 9-12 reads are rated up). **The Bruns' killers are not paid in Book 1:** the confession is Arcadia only (ruling 62); the boathouse clause and "The ETA killed your parents" (`p2/24:84-87`) are cut (ruling 76); Hark's line Four names only Whitney Taylor, the Snyder boy and the girl sent (`p2/24:82-86`). Dec-2002 Clay now knows she killed Arcadia and does not know what else she did; "what killed Whitney Taylor, and the Snyder boy" is the ETA's, not hers by name.


### FS-02 Arcadia's death (Sat Dec 7)

- **Payoff:** Ep 7, Dancing in the Dark — planned — drafted (`28:106-143`) — **Ep 13 drafted** (Fri Dec 13): who, and why, in Lamar's mouth: "I killed him. Arcadia. He saw me go into a house and come out of it and he was going to tell you" (`p2/23:116-117`); where, when and how are never said (ruling 62; ruling 76).
- **Payoff content:** the gang finds Arcadia's body; Lamar killed him. (Ep 7 drafted: the body is found and cold for hours, `28:107-144`; who, when, where and how are not on the page, ruling 1: Dec 13.)
- **Plants:**
  - Ep 1, Cold Open, `01:31` — subtle
    - **Content:** "a boy in his sister's coat, with a train coming"
  - Ep 1, Dock, `02:223` — medium
    - **Content:** "I should have known then."
  - Ep 1, Dock / Channel, `02:340`; `03:7-12` — medium
    - **Content:** Arcadia alone at the fire, holding the look; "I want
      to come back to that"
  - Ep 2, Fon Brun, `05:101-103` — medium
    - **Content:** Arcadia on the Board's list: he had the curfew before
      it was signed; "came back onto the water in the fall"; "*So do I*,
      I did not say"
    - **POV note:** Clay shares the question; no inference
  - Ep 4, Back room, `14:122-133` — medium
    - **Content:** Rachel: "My brother's been out every night this week ...
      He comes in at four. He won't say where. He won't say to *me*." Clay
      files it "under his name. Under Vance's name for him. I am building
      his column too and I did not want to be."
    - **POV note:** Clay shares the question; no inference.
  - Ep 6, Clay's dock, `22:81-105` — medium
    - **Content:** Arcadia and Dev in the cat, tied at the house end "forty feet from the
      fire"; he "looked down the length of my dock at the people on it"; the hand raised
      "to a car"; Lamar's back to him all night. Flag: "I have told you I took it as me.
      I am leaving it as I took it."
    - **POV note:** Dec-2002 Clay takes it as aimed at himself. Nov 2003 holds the line
      and does not say what it was.
  - Ep 6, the island, `24:100-105`; `24:178-182` — subtle
    - **Content:** Arcadia and Dev in the cat, outside the raft, "face turned toward the
      beach"; the cup not seen; Rachel leaves with him at midnight.
  - Ep 7, Clay's dock and the morning, `25:62-92` — medium
    - **Content:** "I did not go ... I would go Sunday ... I put a boy off until Sunday"; Arcadia's face "doing that" on Sunday and on Friday; "I am not going to say the rest of that sentence. You are going to have it in a few pages."
    - **POV note:** Dec-2002 Clay thinks the cost is a conversation; Nov 2003 knows. Pays at `28:130-143`.
  - Ep 7, the Club boathouse, `28:98-144` — payoff, drafted
    - **Content:** Ron's "Don't step"; Fake's lighter; Arcadia on his side at the last slip, in his shirt, no coat, one arm under him; "Not cool. Cold ... a cold that has been in a thing for hours"; "He had been dead for hours. / I had put him off until Sunday for a tank of fuel"; "I danced on him." Flag: "He did not die at the dark. He died in the day."
    - **POV note:** who, when, where and how are not on the page (ruling 1; no wound described). Where the body lay all day is not said, and ruling 62 keeps it unsaid in Book 1 (Q123). The page's "going cold through the walk and the names and the first dance and the second, under the floor I was dancing on" is Clay's inference.
  - Ep 7, the boathouse, `28:170-207` — payoff, drafted (aftermath)
    - **Content:** Rachel understands at sixty feet and hits Clay with her whole weight; Dev in the coat, "he had not come to her dock at six to bring her, and nobody had thought anything of that"; Fisher's "This is unprecedented"; four Pinkers carry him to a grey launch "already there".
    - **POV note:** Dev's missing six o'clock is the second unnoticed absence of the week (FS-35).
  - Ep 8, the Snyder house, `p2/01:75-77`; `p2/01:129-158`; `p2/01:186-195`; `p2/01:252-258` — payoff, recounted (see Notes)
    - **Content:** "a dead boy's house across the water with his sister in it"; Dev in "the coat *he* had worn, too big across the shoulders"; Rachel sleepwalking "looking for his boat"; "Nobody said his name."
    - **POV note:** the death is not narrated (Clay refuses to re-tell Saturday night, `p2/01:15-21`); the page is the morning after.
  - Ep 8, the Red Bricks, `p2/02:275-305` — medium
    - **Content:** Rachel: "He told me Friday. Before the game ... at the house end of your dock ... *I've got something. I'm not telling you. I'm telling him. Saturday, after the ball, I'll find him ...*"; "He didn't find
      you. You were there and he was there and he was going to find you and he didn't."
    - **POV note:** CANON?-flagged (`p2/02:284`, Q101). "He was there" against the spine's earlier-in-the-day killing: Q104.
  - Ep 10, the Brun kitchen and the Smith house, `p2/09:122-140`; `p2/12:243-246` — medium
    - **Content:** "McWaters. Four before him in November. Now a woman ... *adults with chairs. Still holding.*"; "A boy in a white shirt on a boathouse floor three nights before ... I left him out so the theory would hold. I am telling you that I left him out. I am not telling you why, because on the tenth I did not ask." The line at the end of the day: "a dead boy kept out of the count so the chairs would hold."
    - **POV note:** ruling 53: Arcadia is shown as denial, not counted; the omission is marked once in the counting register and named again without re-argument. The prose gives him "seventeen" (`p2/09:137`) against ruling 14 and Ep 7 ("a sophomore", `28:202`): Q150.
  - Ep 11, the kitchen and the vault corridor, `p2/14:180-221`; `p2/15:230-256` — medium
    - **Content:** Dev's October instruction ("*if anything happens to me ... you go to Clay Brun*"); Juztin's account of Saturday ("her following him, and him going down, and her going away").
    - **POV note:** Clay does not ask what Arcadia found; "He was right about that much." FS-59; FS-60. The struck *adults with chairs* flag (`p2/14:92-94`) closes the Ep 4 and Ep 10 theory and names no one in Arcadia's place.
  - Ep 13, the confession, `p2/23:116-117` — payoff
    - **Content:** "I killed him. Arcadia. He saw me go into a house and come out of it and he was going to tell you."
    - **POV note:** no day, no house named, no cause, no body (ruling 62); Hark: "what killed Whitney Taylor, and the Snyder boy" (`p2/24:84-85`).
- **Notes:** —
  Ep 6: Arcadia is silent on the page except one sentence ("he would follow", `22:272-274`).
  Ep 8 (`part-2-death-of-the-first-crusade/02-dec-08-the-red-bricks.md:287-297`) has Rachel
  say he took her by the arm on the school dock after the game and said he had "something"
  to tell Clay "Saturday, after the ball"; nothing in Ep 6 contradicts it and nothing
  shows it (Q92).
  Ep 8 reopen (#27, 2026-12-10): Rachel's aside is now "before the game, before we were on the pontoon ... at the house end of your dock, with everybody going down to the boat and you counting us" (`p2/02:275-282`),
  which fits `22:269-274` (Arcadia at the house end, the one sentence he said on that dock, Clay counting nine aboard); the "school dock after the game" version above is superseded and Q92 is answered in the prose.
  Payoff status: Ep 7 is not drafted. Ep 8 recounts the death as happened and found (K-1208-00); the payoff is drafted only when Ep 7 lands. Status stays planned until then. (Ep 7 folded 2026-12-10, above: the payoff is drafted at `28:107-144`; status now drafted for the finding, planned for the who and the when, Dec 13. Ep 8's Rachel "you were there and he was there" (`p2/02:286-287`) is not contradicted: the page never says where he died, Q104; Q123.)

### FS-03 The ring as key / when Clay wears it

- **Payoff:** Ep 2 (the Captive Mind door does not open without it,
  `plot/part-1-whos-the-girl.md:160-163`); the day he wears it is
  unpinned (open-questions Q3) — planned — drafted (`p2/08:109-130`); the door: Ep 11 drafted (`p2/15:88-124`), the door opens as Clay stops a yard off with his hands in his pockets, the ring "moved. Once. Against me"; nobody says *the ring* and nothing is confirmed to him (11-B (A)) Ep 21 drafted (Sat Dec 21): the ring "moved. Against my chest ... once" at the second face and Sophie's hand "to her own chain through her coat" (`p3/29:141-147`); the ring "warm from the room" (`p3/29:117`); the ring is not called a key on the page; the matching ring: ruling 105 (first page Ep 19 `p3/22:121-124`).
- **Payoff content:** the ring opens the vault door and the time
  machine.
- **Plants:**
  - Ep 1, Bedroom, `04:64-68` — subtle
    - **Content:** on the Step he called the ring "the key to it all"
    - **POV note:** rhetoric to Clay
    - **Source note (2026-12-10, review #13):** recounted only; the
      cold open (`01:43-79`) never shows the ring on the Step. The
      line is canon (`bible/jump-speech.md:31-33`); how the ring was
      in his hand on the Step when `04:39-42` has it on the mirror is
      open-questions Q22.
  - Ep 1, Bedroom, `04:131-141` — heavy
    - **Content:** Lamar's hand stops an inch above the ring
    - **POV note:** "I thought nothing of it that night"
  - Ep 1, Bedroom, `04:113-118, 167-168, 174-175` — medium
    - **Content:** "you'll do the clasp without thinking… that's the
      morning"
  - Ep 2, Captive Mind, `08:87-109` — heavy (the payoff site, planted)
    - **Content:** the metal door with no handle, hinge or seam, the
      temperature of a hand; "Nobody builds a wall and calls it a door"
    - **POV note:** the ring is not mentioned on Dec 2 and the door is
      not tied to it. Ep 2 sets up the door; the opening-with-the-ring
      payoff is still ahead (open-questions Q3)
  - Ep 3, The Dam / The Suite, `10:222-224`; `12:95` — subtle
    - **Content:** her hand flat on the dam stone, "the way she had put it
      over the ring in the dark two nights before — I did not think of
      that on Tuesday; I am thinking of it now"; and "the hand over the
      ring" listed in the coda.
    - **POV note:** back-references only; the ring is not in any Dec 3
      scene. No inference drawn.
  - Ep 7, the boathouse, `28:122` — subtle
    - **Content:** "Cold, the way the ring on my mirror is cold — colder than the air round it"; the ring is on the mirror on Dec 7.
    - **POV note:** present tense, Nov 2003: the ring still "on my mirror" in the vantage against ruling 3 (he wears it from Dec 9): Q124.
  - Ep 8, the room, `p2/04:33-40` — subtle
    - **Content:** "The ring was on the corner of the mirror ... no stripe of light coming off the canal ... to find the ring and leave it out for me. It hung on its chain in the dark ... it had nothing to say to me that
      night, and I had nothing to say to it ... It was where it had been for seven months, and I let it be."
    - **POV note:** the Ep 1 bedroom (`04:39-42`) mirrored and inverted: no moon, no pull. "Seven months" is ruling 40. ECHO `p2/04:42` holds against Ep 1-6 (the ring appears only in Ep 1). Q-W1: he wears it from Dec 9 (ruling 3).
  - Ep 9, the Artare Suite, `p2/08:85-130`; `p2/08:134-144` — payoff, drafted (the day he wears it; "that's the morning" answered)
    - **Content:** the bag with the folder and the ring on the mirror, "two things in [the room] that were about her"; "My hand went to the mirror"; "The ring was cold the way only metal gets cold ... I did not put it to my nose. I did not look at it." The clasp "without thinking"; "I did not cry."; "It was not morning. It was eleven at night in a room with her name on the door. I have decided she was close enough." Lamar, on the bed's edge, "There."
    - **POV note:** ruling 3, R-a (Dec 9). ECHO `p2/08:131` against `04:113-118` holds (the line is quoted verbatim, apart from "with her back to me", `04:19-22`: Q144). The ring is not linked to the door or to her hand over it on Dec 1 (K-1201-06). If the writer prefers a literal morning the beat moves to first light Dec 10 (`p2/08:88-144`; sheet open question 1; Q141). He wears it from here.
  - Ep 10, the east room and the dock, `p2/09:20-32`; `p2/09:103-106`; `p2/12:194`; `p2/12:217` — subtle
    - **Content:** the ring on his chest, "forgotten for the length of a breath", then "my hand flat on it through my shirt"; "the ring cold on my chest" on the dock; "the ring under my shirt" in the Fon Brun; her face "over the ring" at night.
    - **POV note:** second day worn. He does not sniff it or look at it; he does not link it to the door (ruling 3 puts the vault door on Dec 11). K-1210-02, -34.
  - Ep 11, the Basement stairs and the vault corridor, `p2/14:271-272`; `p2/15:81`; `p2/15:92-100`; `p2/15:168-191` — heavy (payoff)
    - **Content:** "my hand flat on my own chest, over my shirt, where the ring was ... It was warm. It had been warm all day"; "the ring under my shirt, warm"; the sound goes "into the ring on my chest, and the ring — what I felt, not what I think — moved. Once. Against me. The way a compass needle moves when you bring the knife near"; "Nobody said *the ring* ... I had a ring my parents handed me the night before they died, that I had worn two days, and a door that had not opened for six boys with their shoulders in it and opened for one boy with his hands in his pockets, and I am putting those two things side by side."
    - **POV note:** third day worn. He suspects, says he is not saying it, and nobody confirms (11-B (A)). ECHO `p2/15:192` against Ep 1 `04:64-68` is a small mismatch (a hundred people on a cliff against seven boys on the Step; Q162). **Not planted (ruling 59):** Juztin's "because you're the one who's wearing the ring ... when the boy with the ring asks, you answer" and "and that it was the ring".
  - Ep 12, the letter, `p2/17:158-162`; `p2/17:283-291` — medium
    - **Content:** "The night before, they gave you the ring. Your mother took it off his neck at the table and closed your hand over it and said something I could not hear from the door ... Wear it. Do the clasp without thinking, and do not wait for a morning; I was wrong to tell you to wait." He carries the letter "in my shirt, against the ring".
    - **POV note:** The letter (Dec 7) pays Ep 1 `04:113-118` ("you'll do the clasp without thinking"; her "Don't wear it for me") two days before he wears it (Dec 9, ruling 3). ECHO `p2/17:183`. "Something I could not hear from the door" is the second reading's mark (FS-61). The ring is not said to open anything.
  - Ep 13, the door and the ring, `p2/24:128-138`; `p2/21:31-32`; `p2/24:273-275` — subtle
    - **Content:** "There is a word for what you felt at the door ... *Alignment*"; the letter "against the ring"; "I have been writing toward the clasp and the line this whole book and I have given you both now".
    - **POV note:** the ring is never named by Hark; the Nov-2003 "clasp" is the ring's (Ep 1, Ep 9, the letter).
  - Ep 14, the door that shut and the ring that did not move, `p2/26:109-126`; `p2/26:142-148`; `p2/28:62-82` — heavy
    - **Content:** Evan: "It opened for you. It shut when you'd gone. I'm not saying anything about that." "Nobody said *the ring*. For the third time in a week nobody in a room said it." The twins: "a way in that doesn't need —" and a look at Clay's chest. At the open door: "the ring did not move ... a door can be opened two ways, and ... the door being made to, and that the door knew the difference, and so did I, and so, I think, did the thing on my chest." (Flag: *it did not move.* Under *Alignment*.)
    - **POV note:** Clay's own inference; he names "the thing on my chest", not the ring's function; the Abyss knows the ring's role from today (rulings 85 Q3, 89 notes 8-9). FS-58; FS-73; FS-124.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), the cellar wall, `p3/13:199-270`
    - **Content:** "'Clay. The *ring*. Your father's wall. He said you'd have the ring.'"; "I got it out from under my shirt on its chain. I put it to the wall. ... it went in ... there was cold behind it and a smell I knew, stone and iron and the dark" (`p3/13:209-227`); "the ring my parents handed me warm in my fist" (`p3/13:293`).
    - **POV note:** The ring opens a wall for the first time on the page (the Ep 11 door: the ring "moved. Once. Against me", no confirmation). Clay does not say how it knew (`p3/13:222`). FS-98.
  - Ep 20, the Fairway, `p3/26:163-166`; `p3/26:200-202`; `p3/26:272` — medium
    - **Content:** Sophie's hand flat on "the chain at my neck through my coat"; "the ring warm against my chest under her flat hand"; "the ring warm" when he wakes.
    - **POV note:** Warm again (Q234 item 3 on the temperature); the matching ring is Dec 21's (ruling 3; Q234 item 2 on the Ep 19 "hers under her coat" line).
  - Ep 21, the second face, `p3/29:141-147` — heavy
    - **Content:** "The ring moved. Against my chest, the way it had on the eleventh, the needle and the knife, once, and her hand came up to her own chain through her coat and stopped there, flat, and I knew hers had moved too."
    - **POV note:** The ring answers a door in company (Ep 11: alone, "no confirmation"); the ring is not called a key. FS-28; FS-125.
- **Notes:** The "morning it's ready" line is a payoff promise. Whoever
  drafts the ring-on day should echo it. *Ep 9 (2026-12-10): echoed and answered in the text, "close enough" (`p2/08:126-130`); the beat is the night of Dec 9, not the morning. Ep 1's "that's the morning" (`04:113-118`) is answered.*

### FS-04 The founding families lose someone

- **Payoff:** Ep 7 (Snyder/Arcadia), Ep 11 (Taylor/Whitney; Wittle/Mr.
  Wittle), Ep 20 (Zanaty/Ron) — planned; Ep 7 drafted (`28:106-143`); Ep 11 drafted: Whitney killed on English Lane (`p2/13:202-281`), Mr. Wittle found dead at four (`p2/14:62-74`); Ron lives (Ep 20 stays planned)
- **Payoff content:** "Three of the five will lose someone before
  Christmas Eve." Canon makes it four (open-questions Q11).
- **Plants:**
  - Ep 1, Dock, `02:185-188` — heavy
    - **Content:** "Five names… Three of the five will lose someone"
    - **POV note:** a forward hint in the permitted register
      (`notes/inconsistencies.md § Forward-hint register`)
  - Ep 4, Back room, `14:85-102`; `14:138-158`; `16:59-65` — medium
    - **Content:** Whitney Taylor given properly, "the one everybody likes",
      "kind in the old sense"; "relevant to things that come later";
      Mrs. Taylor and Mrs. Zanaty standing on docks with lights. Clay: "The
      founding families are not a legend in this town. They are the people
      you drink with" (`14:83-84`). Fake (Wittle), Ron (Zanaty), Rachel
      (Snyder) and Evan (Stone) are on the page. The list at `14:80-84`
      names Fisher, who is not a canon founding family: Q54.
    - **POV note:** Nov 2003 forward-hint register; Clay does not say what
      will happen to Whitney.
  - Ep 7, the walk and the boathouse, `27:36-52`; `28:170-194` — medium
    - **Content:** Rachel walks alone, "a Snyder with no Snyders behind her"; at the lake doors she understands and goes down with Clay on the planks beside her dead brother.
    - **POV note:** the first of the five losses is drafted; the prose does not count the families. Whitney (Taylor) is inducted (`27:118-126`), Ron (Zanaty) takes an earphone out: both on the page the day before the Taylor loss.
  - Ep 8, the Snyder house, `p2/01:162-221`; `p2/01:252-270` — medium
    - **Content:** the Snyders' house in mourning with Mrs. Zanaty (Zanaty) at the stove, Whitney (Taylor) in the Snyders' good cups, Fake (Wittle) hugging and not finding his keys, Ron (Zanaty) listening on the dock;
      "nobody in that room said *Arcadia*" and "We go quiet for all of them."
    - **POV note:** the first of the five losses is on the page as aftermath (recounted; Ep 7 undrafted) (Ep 7 drafted: `28:107-194`). The prose does not count the families.
  - Ep 10, the Smith house and the hospital, `p2/09:165-196`; `p2/11:126-185` — medium
    - **Content:** Mrs. Smith dies (Smith is not one of the five, ruling 34: Snyder, Stone, Zanaty, Wittle, Taylor, so her death is not one of the four); Mr. Wittle is seen alive at his son's bedside, the night before he dies (ruling 43, ruling 51); Mr. Smith in a chair not looking; Ron takes both earphones out to say Pete's name; Whitney (Taylor) takes over the Smith kitchen's coffee.
    - **POV note:** the prose does not count the families. The Wittle loss is Dec 11 (not on the page).
  - Ep 11, Cherokee Bend, English Lane and the table, `p2/13:84-96`; `p2/13:202-281`; `p2/14:44-80` — heavy (payoff)
    - **Content:** Whitney's last day (a coat on Matt, coffee for forty, a hand on people's necks, the singing); killed on English Lane; Mr. Wittle found dead "at four", the Seat Member's chair empty, Evan looking at it; Sam Lovato "and nobody at this table knows".
    - **POV note:** two of the five founding families have now lost one (Snyder Dec 7; Taylor and Wittle Dec 11): the prose does not count the families. Ron (Zanaty) is wounded and lives. Mrs. Smith is not one of the five (ruling 34). FS-52 closed.
  - Ep 12, the school dock and the room, `p2/18:121-171`; `p2/19:120-137` — medium
    - **Content:** the names read in order: Thomas McWaters, Margaret Smith, Whitney Taylor, Stephen Wittle, Samuel Lovato; "A sound from the boat I did not know. One. Her mother"; Matt in Whitney's coat; in the TAYLOR box "Whitney's own folder had one sheet in it, and the sheet had her name at the top in my father's capitals and no date and nothing under the name."
    - **POV note:** CANON? `p2/18:150` (the given names, Q170) and `p2/19:137` (the undated cut; ruling 83, Q174). Clay does not count the families (two of the five have now lost one: Snyder Dec 7; Taylor and Wittle Dec 11). The Zanaty loss stays planned (Mrs. Zanaty alone with bread; Ron in a bed).
  - Ep 13, Hark's line Four, `p2/24:82-88` — medium
    - **Content:** "What he made of what he took is what came onto your water in the fall, and what killed Whitney Taylor, and the Snyder boy, and what sent a girl onto this water three years ago to look for something that was not you."
    - **POV note:** names two of the five families' dead (Taylor, Snyder) as the ETA's; Mr. Wittle, Sam Lovato, Mrs. Smith, McWaters are not named; Ron lives (Ep 20 stays planned). Rachel "made a sound" at the year (`p2/24:79`).
  - Ep 14, the Club, `p2/27:90-101` — heavy
    - **Content:** "No Smith. No Wittle. No Snyder but the one on my arm. No Taylor but the two who had come. No Brun but me. Three of the five." "I underlined five names with you on the first of December ... and wrote *four of the five* beside them, and I stood in the Club at midnight on the fourteenth ... and it was three. Snyder. Taylor. Wittle. Stone was in the room, and Zanaty was in the room, Ron's mother, alone, and I looked at the two of them for longer than I should have."
    - **POV note:** Clay counts and calls it "arithmetic, and I have told you I am done with it"; Ep 1 `02:185-188`'s "Four of the five will lose someone before Christmas Eve"; the fourth is Zanaty (Ron, Dec 20) or Stone, planned.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), deaths, `p3/12:112-171` — not a founding-family death
    - **Content:** Willason Pinker and Mr. Fisher die Dec 17; neither is of the five (Snyder, Stone, Zanaty, Wittle, Taylor, ruling 34). The chain does not move; Mr. Taylor lives (`p3/13:236-239`).
- **Notes:** The count depends on the Q11 ruling.
  Ep 12: **Not planted (ruling 83; rulings 64, 83):** the first draft's Whitney sheet "dated the last week of November 2002 in a hand that is neither parent's" ("somebody had been in my parents' room since May") is cut; Whitney's page is undated and in the father's capitals. Leftover: `p2/19:290` still says "with a date on it" (Q180 item 6).

### FS-05 Hark

- **Payoff:** Ep 13 (Mr. Panorama is Hark; Van Buuren is Hark) — planned — **Ep 13 drafted** (Fri Dec 13): "They call him Hark." / "They do. We can have a beer sometime about why." (`p2/21:199-211`); Mr. Panorama is Hark (`p2/21:185-197`); "I have lived about five thousand years" (`p2/24:93-95`); Van Buuren is Hark: the grey man and the old man are "the same man" by Clay's nose, no alias on the page (`p2/24:210-252`; Q198). — Ep 20 drafted (Fri Dec 20): Hark on the page at Simone's burial, four lines, bare after the third (`p3/23:190-299`; ruling 27, 20-C; ruling 88 Q4). Ep 21 fold: Hark is named ("The second man was Hark. He hid them apart.", `p3/27:216`; "the old man has carried [Howl] since", `p3/27:276-278`) and not met; Clay does not look for him at the Walk (`p3/28:81-83`); *The Book of the Eternal* — Hark is on the coda's shelf (`p3/31:34`).
- **Payoff content:** the legend's man is alive and in plain sight.
- **Plants:**
  - Ep 1, Dock, `02:137-165` — medium
    - **Content:** the legend: one man, still on the water, the Gilded
      Age "old man named Hark", the steam engine ahead of its time
    - **POV note:** legend; Clay does not laugh
  - Ep 2, Cafe Mondamin, `07:27-51` — heavy
    - **Content:** an old woman says "Hark" to the water four times,
      seizes, and goes on breathing it; "more ink around this flag than
      any other in the first week"
    - **POV note:** a sound, not a suspect or a man (`07:47-65`); title
      of the episode, *Oh Hark!*
  - Ep 3, The Dam, `10:30-35` — medium
    - **Content:** at Melancholia Village, "an old woman and a word"; Clay
      does not look at the Mondamin deck and keeps it from Lamar: "the
      first time I kept a thing from her on purpose".
    - **POV note:** the word is not repeated; Hark is not named on Dec 3.
  - Ep 5, Vestavia and the porch, `17:306-333`; `20:85-135` — heavy
    - **Content:** the Board's chairless place carded *Panorama*; Sophie:
      "Nobody sees him ... There's a family. Old ... And there's a man, or
      there isn't, and if there is he's old, and nobody sees him." "Do you?"
      She does not answer. Hark is not named. The chain for Mr. Panorama
      itself is FS-25.
    - **POV note:** Clay links it to nothing. Payoff: Dec 13 (Mr. Panorama is
      Hark).
  - Ep 12, the room behind the wall, `p2/19:235-273` — medium
    - **Content:** a sheet in the father's hand on "a man seen on the water": no deed, boat, dock, birth, school, marriage or death; "Seen, by my father, three times, at a distance, and by my mother once ... *he knew I had seen him, and he let me*"; Clay writes *Hark* on the back (Pete's Dec 1 legend; the stranger saying the name to the water), and a second theory that Hark is "the man that *them* answers to".
    - **POV note:** right on the first, wrong on the second (writer-side); "believed on the twelfth and for some days after ... You will see." CANON?-flagged `p2/19:265-270` (Q176). The mother's note is the drafter's. FS-67.
  - Ep 13, Panorama Cove and the telling, `p2/21:102-219`; `p2/24:91-124` — payoff plus plants
    - **Content:** the old man in the door ("White hair cut short ... Hands folded"); "Clay Brun." / "Sir."; "I am the card on the table"; "They call him Hark." / "They do. We can have a beer sometime about why."; "I have lived about five thousand years" ("Pete's legend has the number right and the reason wrong, and I am not going to give you the reason"); "Time is a god."
    - **POV note:** "I have not been able to hear Pete's legend since without hearing it in this voice" (`p2/21:218-219`). ECHO `p2/21:217` (Ep 1 `02:140-141`). Q185; Q196. The reason for the five thousand years is withheld (ruling 2; unscheduled).
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/10:54-55`; `p3/11:144`
    - **Content:** The iron ring at South Cove "worn to a shine by the old man's hand, whose age I now knew"; "The old man said to." (Clay's reason to Eve).
    - **POV note:** Hark not on the page.
  - Ep 19, the doctrine, `p3/19:249-252` — medium
    - **Content:** "Your old man has been spitting for five thousand years. He has made a religion of it."
    - **POV note:** Bishop's "old man" runs on Pete's "the old man" and Oasii's "the one who sits nearest"; Clay does not say Hark; Hark is not on the page. FS-76; FS-116.
  - Ep 20, the slope, `p3/23:190-299` — heavy (payoff)
    - **Content:** Hark at the ground's wall, unseen by the Park; four lines ("She was new at this."; "I have buried a great many people, Mr. Brun. I have not got good at it."; "You will have to put all of this down one day ... In your own hand ... You will know when you are asked."; "She is standing beside you now." / "Good.").
    - **POV note:** Clay re-reads his face as "a man who had learned how to stand"; he does not ask how Hark knows "the boy on the Lane" or "what the man in your mother's chair said"; FS-129.
- **Notes:** Next: the Ep 2 "Hark" whisper at Cafe Mondamin. Ep 3 keeps the
  name off the page and plants only the withholding.

### FS-06 Kennedy's father

- **Payoff:** Ep 17 (Votolato revealed ETA) — planned — drafted (`p3/12:196-217`): by sight, bareheaded in the bow of the lead cove-side boat, three white letters on his chest, "(Flag: nothing.)"; Kennedy: "Okay." (`p3/12:241-244`); Thu Dec 19 (Votolato says "Kennedy." at the foot of Clay's stairs and is shot by his daughter, `p3/20:93-136`) — drafted
- **Payoff content:** her father is ETA.
- **Plants:**
  - Ep 1, Dock, `02:295-310` — subtle
    - **Content:** "before my parents notice I am gone", landing "like a
      sentence about her parents not knowing what *was* out"
  - Ep 2, Fon Brun, `05:105-111` — medium
    - **Content:** Kennedy and her father on the Board's list: "He's
      been off the water three nights that nobody can put him anywhere"
    - **POV note:** Clay connects it only to her line at the fire
  - Ep 5, Vestavia, `17:134-153`; `17:295-298` — medium
    - **Content:** Votolato at the Board's table, "Whom the Board had on a
      list. Sitting at the Board's table"; Clay: "when two true things do not
      fit, the shelf you put them on is the wrong shelf"; his "father's nod"
      at the close, "I have thought about that nod more than I would like".
    - **POV note:** a forward hint from Nov 2003; Dec 2002 Clay draws no line.
      CANON?-flagged for the roster only (`17:170 [cut in voice pass]`; Q6, ruling 6).
  - Ep 10, the hospital doors, `p2/11:87-122` — medium
    - **Content:** Kennedy's parents "had noticed, and ... it had taken a bullet"; Mr. Votolato "stopped a yard short", gives "the nod he had given me across the Board's table on Thursday. A father's nod", "did not ask what had happened. He did not ask who." Flag: *he did not ask who*, filed under *the Board*: "I do not like how heavy that column is getting. I am putting it there anyway."
    - **POV note:** a Nov-2003 hint; Dec-2002 Clay files it and draws no line. ECHO `p2/11:115` holds against `17:296-298`. Ruling 74: the VOTOLATO box stays as a plant for Dec 17.
  - Ep 12, the Mourning, the dock and the scout, `p2/18:98-108`; `p2/18:142-146`; `p2/19:140-272`; `p2/20:33-197` — medium
    - **Content:** Votolato "at the right-hand end ... with his hands behind him", face "did nothing" at Mr. Wittle's name; Kennedy "looking at the dock and not at her father"; Kennedy's evidence: the Tuesday four hours in the family boat, the lie "He looked at me and said it", the 11:15 p.m. Flat Rock Village clothier's ticket, the brass key; Clay puts Neko on her and scouts Votolato to Vestavia (two hours with Fisher and "the others"); "he looked at the boat, not at her"; "I did not take the real one down off the shelf."
    - **POV note:** nothing confirmed; the mission "went exactly where he had told his daughter he was going" (`p2/20:163-165`). Kennedy: "it's probably the true one". CANON?-flagged `p2/20:181`, `p2/20:181` (Q177, Q178). FS-63.
  - Ep 14, the Ball, `p2/27:79-83` — medium
    - **Content:** Mr. Votolato "at the right-hand end of the room with his hands behind him, where he stands, and his wife beside him, and I looked for Kennedy's face in his and did not find it, and I knew where Kennedy was and he did not, and I held that the way you hold a card."
    - **POV note:** Clay sees "a father who does not know where his daughter is"; the reveal is Dec 17. FS-63; FS-80.
  - Ep 15, the dock and Flat Rock Village, `p3/02:65-83`; `p3/04:36-257` — heavy
    - **Content:** "He goes out Sundays ... Four o'clock. He says it's the Board."; the gas he never needs; "He doesn't drink coffee ... What's he doing, Clay"; the cafe, the figure's four minutes and the hand flat on the table; 5:06 into a men's clothier's; dark at six; nobody out; the alley door cold; "cold wool and the pipe tobacco he had not bought, and under it nothing. No coffee."; Kennedy's hands flat on the glass.
    - **POV note:** Clay suspects a Board man in trouble and does not know; ETA is not said (Dec 17). The clothier's is unnamed and is not tied to the Dec 10 ticket (Q177; Q206). Matt: "He's being fitted." FS-63; FS-86; FS-87.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), the cove-side window, `p3/12:177-257` — heavy
    - **Content:** "A man standing in the bow of it ... in the dark coat with the three white letters on it that I could read from my kitchen, and no hat. No hat." (`p3/12:198-202`); "I knew the stance before I knew the face, because I had watched his daughter put her hands flat on a shop window in Flat Rock on Sunday and hold something off the same way. Mr. Votolato. (Flag: nothing.)" (`p3/12:211-217`); Kennedy takes the hair out of her mouth and does not put it back; "Okay."; "Give me one." (`p3/12:222-257`).
    - **POV note:** Q17.1 (a): by sight, no speech; no "Daddy"; ruling 93 N1 (the hair returns Dec 20, `p3/24:151-154`); knowledge row "Votolato is ETA" now true for Clay (K-1217-41). The VOTOLATO box is not paid (FS-80).
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), the back porch, `p3/16:45-91`; `p3/16:155-181` — heavy
    - **Content:** "He taught me to fish. ... Tuxedo. The swamp side, off a jon boat ... Just him. Mom doesn't fish."; "the fish knew what day it was"; "My mom will have noticed by now. ... She'll have called *his* office. ... I don't know what she knows, Clay."; Clay: she is going into the house "to find her father".
    - **POV note:** CANON? `p3/16:61` (fishing; ruling 94 C accepted; reversible texture). Her drive "Once it's confirmed: kill him" (`characters/kennedy-votolato.md:27-28`) is not on the page. FS-110.
- **Notes:** A recurring Part I beat (`plot/part-1-whos-the-girl.md:94-95`).

### FS-07 Pinkerton Law / the train

- **Payoff:** Ep 5 (Board: martial law, troop train) and the arrival
  — planned — arrival drafted Ep 12 (`p2/18:7-25`; CANON?-flagged `p2/18:40`, Q168): the train came into Tuxedo at three a.m. Thu Dec 12; the Pinkertons are posted at the Board families' docks and stand on the school dock at noon (`p2/18:74-95`)
- **Plants:**
  - Ep 1, Dock, `02:251-252` — medium
    - **Content:** "Train load should arrive in Tuxedo within three to
      five days."
  - Ep 2, School and Basement Table, `06:17`; `08:55` — subtle
    - **Content:** "the Pinkertons on a train somewhere"; "when the
      Pinkertons get here they are going to find it"
  - Ep 4, School and Basement Table, `13:93-101`; `15:117-123` — subtle
    - **Content:** the hall's word is now *train*; a Zirconia boy swears he
      heard it in the night in the cut above Tuxedo; Clay: "(Flag: *the
      train, heard.* Unverified.)" At the table: "when the Pinkertons get off
      that train they are going to find it."
  - Ep 5, Vestavia and the porch, `17:157-189`; `20:185-204` — heavy (the
    payoff in progress: the announcement, not the arrival)
    - **Content:** Wittle: "As of tonight, the Pinkers hold Laurel Park ...
      Martial law is the phrase"; Flat Rock and Plantation Walk "the same
      arrangement with their own people"; the train comes in to Tuxedo
      "Soon. Days ... those men are *ours* ... the Board's hands, lengthened."
      Sophie, before and after: "They'll bring the train in. Tuxedo, in the
      dark, so nobody counts the men ... men at the doors who check
      nothing."
    - **POV note:** Clay is told in a room; no Pinker on the water that
      night (`20:277-279`). The train is not yet here.
  - Ep 6, the Limerock, senior dock, lake, gates, island, `21:36-52`; `23:26-47`;
    `23:104-127`; `24:168-173` — medium (the Pinkers seen, not the train)
    - **Content:** two grey launches in the Limerock, four on foot at the senior dock beside
      the Board's monitors, a launch lighting each boat bow to stern, eight at the gates, a
      launch twice round the island; "They did not check anything" (CANON?-flagged,
      `21:58 [cut in voice pass]`; Q82). Clay: "I took it, Friday, as men off a train learning a town"
      (`23:126-127`).
    - **POV note:** a Dec-2002 simile; the train itself is not on the page.
  - Ep 7, the Club dock and the boathouse, `26:27-34`; `28:211-218` — medium
    - **Content:** "two to a door, the long grey coats, beside the Board's men in the shorter grey, taking nothing, reading faces"; a launch off the point with its light bow to stern; Clay chooses not to count. In the boathouse six Pinkers "did not ask one question".
    - **POV note:** the Pinkers are now at the Ball and at the body; the train is not seen (Q93).
  - Ep 9, the lake and Tuxedo, `p2/05:97-119`; `p2/05:121-132` — subtle
    - **Content:** "There were Board launches somewhere; there were men in grey on docks; there had been, if a Zirconia boy was to be believed, a train"; nobody on the water at five; Tuxedo, "going to the train, and there had not been a train in anybody's lifetime until, if the Zirconia boy was right, that week"; Flag: *the only suburb the track reaches is the one nobody goes to. I am not doing anything with that this morning.*
    - **POV note:** the train is still a rumour on Dec 9; ECHO `p2/05:134 [cut in voice pass]` places its arrival on the page in Ep 12 (lead, #37 reopen). The Board's "no Machine boy on the water after dark" (`17:193`) is not mentioned on a day Clay runs the lake in the dark: Q140.
  - Ep 10, the Smith dock and the corridor, `p2/09:154-173`; `p2/12:189-192` — subtle
    - **Content:** the Board's grey launch, two Pinker boats and Page on the piling at a dead house; "armed Pinkers who had not been able to keep a woman alive in her own kitchen"; at midnight "men on the Park's docks. None of them stopped us." No train is mentioned; Clay recalls Sophie's list including "bring the train in in the dark" (`p2/11:163-166`).
    - **POV note:** the train is still owed, to Ep 12 (lead, #37 reopen; ECHO `p2/05:134 [cut in voice pass]`). Sophie's "by the following Thursday" (Dec 12) holds only if it lands then.
  - Ep 11, the vault corridor, `p2/15:203-207` — subtle
    - **Content:** "a man with a gun under his coat" walks the Machine's corridor unheard; the Board "has us on the Park".
    - **POV note:** no train on the page (owed early in Ep 12).
  - Ep 12, the Brun dock and the school water, `p2/18:7-25`; `p2/18:74-95`; `p2/18:173-182`; `p2/20:12-13`; `p2/20:129-130` — heavy (payoff)
    - **Content:** "The train came in. ... Three this morning. Tuxedo. In the dark. ... Forty men, or sixty. Nobody counted. The Board had the platform cleared and the lamps off ... There's one at the foot of every dock on the Limerock that has a Board family on it. They don't check anything. They stand there."; eleven men in long coats on the school dock, "Not Pinkers"; "the two lines did not look at each other"; Fisher: "There are men on the water now who are not ours and who answer to no one here, and they will stay until it is finished"; a Pinkerton at the foot of the Votolato dock "standing the way a post stands" and "did not check anything".
    - **POV note:** Clay does not see the arrival; he has it from Page and sees one man at the Snyder dock. ECHO `p2/18:39` (Ep 5 `20:193-204`) closes the Ep 9 ECHO at `p2/05:134 [cut in voice pass]` (the arrival "placed on the page in Ep 12"). CANON? `p2/18:40`: forty to sixty, three a.m., onto Board launches, one to a dock (`bible/world.md:189-192` gives the train and Tuxedo only).
  - Ep 14, the Club doors, `p2/27:21-36`; `p2/26:215-218` — medium
    - **Content:** "Pinkertons at the doors. Two to a door, in the long coats, where a week before the Pinkers had stood in theirs. The Pinkers were on the water"; "the Board does not break its rules, it excepts itself from them" (the midnight ball two days after *home before dark*); "The Pinkers watched them go and did not check anything."
    - **POV note:** The third Board curfew exception on the page, named once, dry (ruling 89 (6)). Q239 item 9 (the flag's earlier occurrence).
- **Notes:** Three to five days from Dec 1 puts the arrival at Dec 4-6.
  Ep 4-6 should account for it.
  Ep 5: the Board announces martial law and the train (`17:171-186`); the
  train has not arrived by midnight on Dec 5 and "Soon. Days." leaves its
  arrival to Ep 6 or later. The spine's "major three" is drafted as a
  three-way split (Q77).
  Ep 6: the Pinkers are on the water from Friday morning, which meets the Ep 5 "as of
  tonight" (`17:171-173`). The train is not mentioned on Dec 6; its arrival remains owed
  (Sophie's "Tuxedo, in the dark", `20:190-193`). The curfew and Wittle's "no boy on the
  water after dark" are not mentioned on a night when two hundred boats cross the lake
  (Q93).
  Ep 9: Clay and Lamar cross the whole lake before light and after dark under the curfew and see no Board launch and no Pinker (`p2/05:110-116`; `p2/08:25`); the Pinkers' count (FS-36) is not on the page. The drive-in has "nine boats" (`p2/08:18`). Ruling 55 excepts only Fri Dec 6; Q140.
  Ep 12: the arrival is drafted and the chain's payoff is met. Sophie's "the schools stay open" and "reads no names" (Ep 5 `20:196-197`) are not what Dec 12 shows: the school is closed for the day and five names are read (Q180 item 10); the prose calls the prediction "complete" (`p2/18:35-38`). The Pinkertons (long coats, "not Park", "not a Pinker") are the Board's by Ep 5 (`17:185-188`: "those men are *ours* ... They answer to this table"), while Fisher says "not ours and ... answer to no one here" (`p2/18:178-180`; Q180 item 18); the Pinkers stand "in their own line" (`p2/18:92-94`; FS-36). Q168.

### FS-08 The wall: "built against a memory"

- **Payoff:** none confirmed. The stone's origin and the catastrophe are
  never confirmed (`bible/macro.md § Reveal-cadence rules`) — planned
  as a never-confirm Ep 21 drafted: Clay's Dec 1 thesis is corrected on the page: "I was wrong by a preposition. Not *against*. *For.*" (`p3/29:237-257`); Sophie: "The same stone. The same hundred feet of it through" (`p3/27:106-108`); the shape "Not a circle ... I have still not drawn it for you" (`p3/27:78-79`); the corridor stone "smelled of nothing ... The wall's smell" (`p3/29:40-47`); lanterns up its face (`p3/28:145-151`). The stone's origin and the catastrophe stay unsaid ("It's a loss", `p3/27:340-342`; "the ones who knew are in the ground", `p3/27:344-347`).
- **Plants:**
  - Ep 1, Cold Open, `01:89-93` — heavy
    - **Content:** the wall around Laurel Park is about a hundred feet
      thick: "a thesis… built against a *memory*"
  - Ep 1, Cold Open, `01:55-83` — heavy
    - **Content:** "The fog is a lie about the water… the city… is a
      lie about the world"
  - Ep 3, The Dam, `10:63-115` — heavy
    - **Content:** the Park "sits above the rest of the lake ... a shelf",
      held by a dam; "The dam is older than the wall." The dam's granite is
      the dock's and the quarry's; "The wall is not [the same stone]. The
      wall is something else, and I have never heard a man in this town say
      what." "A people who hold a lake up on a shelf before they build the
      wall have *decided where to stand*."
    - **POV note:** Clay's inference, no document (`10:85`);
      CANON?-flagged (`10:101`, Q38). The sheet calls this the day's
      Benchmark 1 passage.
  - Ep 5, The climb, `18:121-139` — medium
    - **Content:** the wall met from inside in the dark, "the stone was not
      the mountain. It was cut"; it smells of nothing at South Cove, iron at the
      Step and the Cup (also FS-12); the path "used the wall as a rail".
    - **POV note:** "the hundred feet of it, the thesis" (`18:124`).
  - Ep 5, The rock porch, `20:21-37`; `20:208-210` — heavy
    - **Content:** "the *shape* of it, the whole perimeter ... a ring on the
      water with the Park inside it like a thing being kept"; "It is not a
      circle. I had always assumed a circle"; "I am going to draw it for you
      when I can hold a pencil steady; I have tried twice tonight and the line
      will not come out right."
    - **POV note:** an ownerless promise (Q70). Canon cue not shown: Sophie's
      half-beat of stillness at the wall (`characters/sophie-laswell.md:111-120`).
  - Ep 8, the Bricks, `p2/02:90-154` — heavy
    - **Content:** "I have given you the wall as a thesis. A hundred feet of it, built against a memory. I have not taken any of that back. I am now telling you there is one hole in it ... In the whole perimeter";
      the passage two people wide, a hundred feet long, not straight, no name; nose to the stone inside it: "Nothing ... The wall told me nothing. It is the one stone in Nevermere that has decided not to."
    - **POV note:** CANON?-flagged (`p2/02:106`, Q100). Conflicts to log: boats cross the wall by water (Q105); the wall listed as "granite ... Grey with the black fleck" against Ep 3 `10:89-92` (Q106). Also FS-37, FS-12.
  - Ep 9, the Rock Cafe, `p2/06:50-65` — heavy (the day's Benchmark 1)
    - **Content:** "The back wall of the Rock Cafe is the mountain"; "English Rock is the only place in the Park that admits what it was built *against*"; "You go into the rock when the weather is coming, and you want to be inside something that cannot be moved. What weather, Joel."; Flag: *the wall is what they built. English Rock is where they went.* Boxed.
    - **POV note:** CANON?-flagged (`p2/06:78`; Q132). Beside the wall as "a thesis ... built against a memory" (`01:89-93`; `p2/02:90-154`). FS-47.
  - Ep 20, the Fairway, `p3/26:75-82` — medium
    - **Content:** The wall seen from outside with its lights on: "a hundred feet of dark stone with a line of small lights at its foot the way you put candles at the foot of a thing in a church"; "I had never once seen the Park from outside with its lights on, because I had always been inside it, being the light."
    - **POV note:** The image keeps the wall as a thing worshipped at its foot; no origin given. Sophie gives it the half-beat (`p3/26:84-88`); the Dec 20 flotilla gives it "no wall for an hour" (`p3/23:47-48`).
  - Ep 21, the thesis, `p3/29:237-257` — heavy (payoff)
    - **Content:** "I wrote one on the first of December ... *The wall was not built against an enemy. The wall was built against a memory.* ... I was wrong by a preposition. Not *against*. *For.*" "The wall was built *for* a memory. This is the memory."
    - **POV note:** Clay's own gloss (the wall "laid in a ring", `p3/29:248-250`) against "Not a circle" (`p3/27:78-79`): Q251 item 6. The stone's origin stays unsaid. FS-42.
- **Notes:** Thematic spine. It may stay open by design. Ep 3 adds the dam
  as an older cut stone (also FS-17) and moves the question from the wall to
  who held the water up first.

### FS-09 Cold-open flags with no payoff yet (orphans for now)

- **Payoff:** none planned in `plot/` — orphan
- **Plants:**
  - `01:23` — *the heron in December* (paid Ep 19, `p3/21:117-119` — drafted: "A heron, Joel, on the Snyder side, in the shallows, in December, on one leg"; Clay: "I said in the first week I would look it up, and I have not, and there it was")
  - `01:21-33` — *1895* (the Machine's founding year)
  - `01:47` — *the iron, the blood*: the rock chosen for its smell
  - `01:61-93` — *the rule behind the rule*: a candidate Clay will
    not write
  - `01:59` — the chipped-tooth boy, "someone else's problem by
    March", who "sits next to a part of [the chain]"
  - `02:9` — *1908*, the dock
  - `01:61` — a "third possibility" Clay is "not yet ready to write
    down"
  - Ep 2 additions:
    - `05:27-35` — *the water healing* ("I do not know what I am
      flagging"); the sheet ties it to `bible/coherence.md`
    - `05:61` — *the Board sends its boy at seven fifty-two*
    - `06:9` — "You are going to need the building later"
    - `06:9` — *1914*, beside 1895 and 1908 ("inside one man's
      lifetime")
    - `06:60-61 [cut in voice pass]` — *fourteen monitors, no change*
    - `06:17-45` — *when you know enough, it looks rigged*
    - `06:346 [cut in voice pass]` — *the Board is a Machine*
    - `07:51` — "where they take everybody", a place Clay does not
      know
    - `08:184 [cut in voice pass]` — *the Machine walks downhill. Why.* (may meet Q3, the
      library)
    - `08:83, 117` — the warm point in the corridor, "always
      the same place"
  - Ep 3 additions:
    - `09:151-159` — *first is not a year. It is a position in a line*:
      Hillside Manor beside 1895, 1908 and 1914 (feeds FS-16)
    - `09:222-223 [cut in voice pass]` — "I am building a column" (*why this house*, under
      *1895*, under *1908*); `12:85-86 [cut in voice pass]` adds *the east room in five weeks*
      to it (feeds FS-16)
    - `09:203` — the word *happy*: "Hold it for me. I am going to need
      it back."
    - `09:100` — "I am not often right about which ones" (the days he will
      remember)
    - `10:34 [cut in voice pass]` — "I think I know what she was doing now" (see FS-01, Q41)
      *(line removed in revision; see FS-01 `10:17-23`)*
    - `10:203` — "I have never once, until this entry, told anyone what she
      said": what she said on the dam lip
    - `10:275-276 [cut in voice pass]` — *the heron* again: "the way I recorded the heron";
      `12:110-111 [cut in voice pass]` recalls "the heron in December" (the `01:23`
      orphan, still no payoff)
    - `10:269` — "one of the thousand things I will never now ask"
    - `11:52-54 [cut in voice pass]` — *the passage*: "Somebody cut a slot in a mountain and
      did not sign it, like everything else here"
    - `11:81` — the sky's colors, "the one thing in this notebook I have
      given up on"
    - `11:220-221` — *built. engineering. ask the dam.* (feeds FS-17)
    - `12:96` — "The column has a name now. I have not written the
      name on it."
  - Ep 4 additions:
    - `13:13` — *the trophy case*: "I do not know what is in that case.
      I am going to go and look." No payoff planned (also FS-01)
    - `13:132-133` — *Page off the gate Wednesday*: no payoff planned
      in `plot/` for the absence itself (Page is in the Dec 17-19 material,
      ruling 26)
    - `13:101` — *the train, heard* (feeds FS-07)
    - `14:47-49` — *the chairs stacked*: "Fear is a thing you can see";
      thematic
    - `14:194-197` — *your parents had chairs*: "Between the dead and the
      *next*"
    - `15:53-54` — *the Radio Room, three nights, the same hour, filed*
      (feeds FS-21)
    - `15:139` — "I have thought about what it cost them to let me have
      it. I am still thinking" (feeds FS-14)
    - `16:85-87` — *seven people did not ask*; "I think they had agreed on
      something." Ownerless: the "they" has no canon event behind it (Q55)
    - `16:182-186` — *three*, "Boxed": "I am not going to say what three is"
    - `16:261` — *"Thursday I am alone, and I go to a house I have never
      been in"*: the Dec 5 target is the Ep 5 drafter's to choose (Q63)
    - Orphan flags: the trophy case (`13:13`), Page off the gate
      (`13:132-133`), "agreed on something" (`16:85-87`), *one at a time,
      going down* (`13:81`, Q56).
  - Ep 5 additions:
    - `17:270 [cut in voice pass]` — *1913. One death. Underlined until the paper gives* (see
      FS-29)
    - `17:286` — *she knew my answer and asked anyway* (FS-30)
    - `17:333` — *Panorama. A card and no chair.* "Boxed" (FS-25)
    - `18:96-97` — *the ring under the pine, worn*: "Longer than four years.
      Much longer ... a hundred years of hands". No payoff planned; who tied to
      it is unsaid.
    - `18:178-180 [cut in voice pass]` — *the black wall with the marks*, "I would know in ten
      minutes": met at `19:81-109`, content left unpinned (Q66)
    - `18:175` — *the second warm thing in a week* (FS-27)
    - `19:40` — "I've told four people about the pine": the other three are
      not on the page
    - `19:74-77` — *the lavender in the bedroom* (FS-30)
    - `19:185`; `20:255-258 [cut in voice pass]` — *I've seen how things end*; *the cup and the
      Board, the same voice* (FS-26)
    - `20:35-37` — *the shape of the wall from above*, "I am going to draw it
      for you" (FS-08, Q70)
    - `20:154-156 [cut in voice pass]` — *she did not say no* (FS-25)
    - `20:209-214 [cut in voice pass]` — *the aunt tells her everything* (FS-30)
    - `20:226-231` — *the form of the question, on the Step and on the porch*
      (callback to `01:83-99`)
    - `20:270-275` — *the window went out once and came back*
    - `17:104` — "Friday's understanding" (Clay will understand Eve better
      on Friday; Q80)
    - Orphan flags: the window out and back (`20:270-275`), the other three of
      "four people" told about the pine (`19:40`), the drawing of the wall
      (`20:35-37`), the ring under the pine (`18:96-97`).
  - Ep 6 additions:
    - `21:30-31` — *the boats matter*: "I want that on the record in case it matters later
      which boat was where ... this is going to be a story in which the boats matter" (the
      Fon Brun on her lift, the dinghy taken). No payoff planned.
    - `21:145-146` — *the old people know her; "Mornings"*: Sophie "has a life in the Park that
      is not at the school". No payoff planned; Dec 21 may cover it.
    - `21:265-278` — *two old coins*: Sophie pays with "old ones"; the waitress looks at them
      "a half second longer than coins need". No payoff planned.
    - `22:42` — *the hood, Friday* (FS-01).
    - `23:47` — *the launch: "Men who check nothing are not useless"* (FS-36).
    - `23:202` — *the bowl stood up early*: "I have made a new one [drawer]". Sheet:
      coherence layer (`bible/coherence.md`). No payoff planned.
    - `24:22-28` — *four grown men, four names for Honey and the Pot*, "I am not going to give
      you any of them". The island: no chart name, no owner. No payoff planned.
    - `24:94-99` — *Kennedy "about to say a thing she had been not-saying all week"*. The
      sheet says Dec 10 or 12; no plot file read gives it.
    - `24:79-82` — *"something into her hair"* (FS-35).
    - `24:109-110` — *"a boy at the end of my dock I had not gone back to"* (FS-02).
    - Orphan flags: the boats (`21:30-31`), the old coins (`21:265-278`), the early bowl
      (`23:202`), the island's names (`24:22-28`), Kennedy's unsaid thing (`24:94-99`).
  - Ep 7 additions (paths `manuscript/part-1-whos-the-girl/`):
    - `25:49-58` — *Billy's "the last list"; "the Machine's last ordinary day"*: a forward hint with no payoff planned.
    - `25:96-99` — *the Board's "fourth sentence"*: the Captive Mind's slips to be counted and the house dark on Ball night, "that Mr. Wittle had not said and Shin had heard anyway". No payoff planned (Q119).
    - `25:145` — *"the last flag I get to leave alone"*; the bed (FS-01).
    - `26:83-84`; `27:149-153` — *Pete: "He'll be at the dark"* (FS-35).
    - `26:161-180`; `27:252-254` — *the chord and Whitney's note* (FS-43).
    - `26:205-219`; `26:233-243` — *the star in one line; the floor's pattern; "I will draw it. Not tonight."* (FS-42).
    - `27:7-20`; `27:101-132` — *what the old women are looking at; the red thing* (FS-44).
    - `27:75-78` — *Eve's half-second look at Lamar*; new, canon-silent (FS-30; Q116). No payoff planned; ruling 64 cuts it at the final read-through.
    - `27:218` — *"it went somewhere I had not built yet, and I have been building it since"* (FS-39).
    - `28:32-37` — *"I had never once asked myself why the Park needed an hour like that"*: the hour when nobody reads a face. No payoff planned.
    - `28:41-46` — *the Park counts the day until you have slept*: a world rule, undated. No payoff planned.
    - `28:196-207` — *Dev in Arcadia's coat; "sophomores do not come when they say"* (FS-02; FS-35).
    - `28:211-226`; `28:243-248` — *the Board's foreknowledge: "handed a sentence"; the launch "already there"* (FS-45).
    - `28:243-254` — *"where they take everybody"* (FS-46).
    - `28:268-269` — *"a different kind of entry, written by a different kind of boy"*: the register hinge into Week 2. Payoff is the Week 2 register itself.
    - Orphan flags: Billy's last list (`25:49-58`), the Board's fourth sentence (`25:96-99`), Eve's look (`27:75-78`), the hour in the dark (`28:32-37`), the Park's counting rule (`28:41-46`).
  - Ep 8 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/01:120-123` — *the Board's folder*: "I have never known anyone who signed one to tell me" (Q97). Beside FS-33. No payoff planned.
    - `p2/01:99-102` — *"I did not look for the top of the hill"*: Sophie's hill above South Cove, not looked for. No payoff planned (Sophie's hill is the Ep 5 chain; see FS-28 and Q65).
    - `p2/01:252-270` — *"who taught the Park to go quiet"* and "The two of them are starting to touch" (the Board flag and the quiet-Park flag, first at `06:133-135`). No payoff planned.
    - `p2/01:213-221` — *Ron "following a sound none of the rest of us can hear"* (earphones, no music). Tentative link to the Radio Room static (FS-21); the page does not link them. Ron's canon turn is Dec 11.
    - `p2/02:73`; `p2/02:126` — *"the Park's one confession, and it is a path"*; *"the hole has no name"* beside *the Step* (FS-37).
    - `p2/03:112` — *"I have since found out. I am not giving it to you tonight"* (where the Board takes the dead; "second time" in the prose, after `07:51-53`, but Ep 7 `28:253-254` also says "Second time": FS-46, Q126; K-1202-10). A withheld Nov-2003 fact; no payoff planned.
    - `p2/03:271-272 [cut in voice pass]` — *"Flag: nothing. I have no flag for this. I am leaving the space where it would go."* (FS-01).
    - `p2/04:125-127` — *"it goes somewhere I have not built yet"* (FS-39). `p2/04:141-143` — *"any room in this house but one"* (FS-40).
    - Orphan flags: the Board's folder (`p2/01:120-123`), the top of the hill (`p2/01:99-102`), the Park's quiet (`p2/01:252-270`), Ron's sound (`p2/01:213-221`), where they take everybody (`p2/03:112`).
  - Ep 9 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/05:131-132` — *the only suburb the track reaches is the one nobody goes to*: "I am not doing anything with that this morning." Beside FS-07; the arrival is placed in Ep 12 (ECHO `p2/05:134 [cut in voice pass]`).
    - `p2/05:164-166` — *the Rabbit Island man*, "the only adult on the water who never [said *Mr.*], before or after. I have thought about that man more than he would believe." No payoff planned.
    - `p2/05:207` — *she looked at all of it. Under the three houses. Under the way she looked at them.* Beside FS-01; "the three houses" are Ep 3's three long looks from the Limerock (Fisher boathouse, Carrow place, rope-swing house; `10:10-23`; K-1203-04), so Ep 9's "all of it" is that look made large: holds.
    - `p2/06:65` — *the wall is what they built. English Rock is where they went.* Boxed (FS-47; FS-08).
    - `p2/06:95-107` — *warm water out of the rock ... The column has four in it* (FS-27; Q139).
    - `p2/06:117-120` — the proprietor's "Miss Artare" and "nothing to me" (FS-48; Q134). `p2/06:184-185 [cut in voice pass]` — *when you come here without me* (FS-48).
    - `p2/07:60-64` — *the edge nobody built. Under the wall. Under the dam. It is a strange column and it is getting long.* (FS-47; FS-14).
    - `p2/07:89-91` — "a boy I did not know looked at the Fon Brun and then at me and then went back inside" at the Bridgewater dock. No payoff planned.
    - `p2/08:15` — *the drive-in, with no drive. Beside the Step. Beside the hole with no name.* (FS-37; FS-12). No payoff planned.
    - `p2/08:51-53` — *before.* "The same word she stopped on Tuesday morning" (FS-20).
    - `p2/08:100-101` — "any room in this house but one", reused (FS-40).
    - `p2/08:144` — *there.* (FS-01; FS-03).
    - `p2/08:176-183` — "I know what the next entry has in it. You do not." (FS-51).
    - Orphan flags: the Rabbit Island man (`p2/05:164-166`), the Bridgewater dock boy (`p2/07:89-91`), the drive-in flag (`p2/08:15`).
  - Ep 10 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/09:133-134 [cut in voice pass]` — *"(Flag: nothing. Not yet. I am putting the question on the page without a flag, because I do not know what kind of question it is.)"* (FS-53). Beside FS-01; no flag, no payoff planned beyond the Dec 13 confession.
    - `p2/09:232-233 [cut in voice pass]` — *"Mr. Smith does not look ... I had it under the Board on Thursday. I am moving it. I do not know where to."* Mr. Smith's not-looking is re-filed; no payoff planned. Orphan.
    - `p2/10:185-189` — *Matt looks at the water "like his father. I am putting that down. I am not doing anything with it."* Orphan; Matt's cold tolerance and his father (`characters/matt-smith.md:13-16`).
    - `p2/11:55-56` — *"eleven. Under where did she learn it. The two of them are the same flag and I know it."* (FS-53).
    - `p2/11:121-122` — *"he did not ask who ... under the Board. I do not like how heavy that column is getting."* (FS-06; ruling 74's VOTOLATO box). The Board column (Mr. Smith not looking, Votolato not asking, *protected*) is now three deep.
    - `p2/11:237-238 [cut in voice pass]` — *"You know what I do with sentences like that. I am not going to do it tonight."* (FS-53).
    - `p2/12:193-203` — the column of her small sentences adds *it's Matt* (FS-01; FS-53).
    - `p2/12:243-251` — the line, "Everything below the line, I could not" (FS-51).
    - Orphan flags: Mr. Smith not looking (`p2/09:232-233 [cut in voice pass]`), Matt "like his father" (`p2/10:185-189`), the Board column (`p2/11:121-122`), Page's round (`p2/10:92-94`; FS-54), "I think I dropped —" (`p2/10:116-120`; FS-55).
  - Ep 11 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/13:51` — *"the eleventh. Gone before I woke. Beside the eighth. I am not writing anything under them."* (FS-57; FS-01).
    - `p2/13:262-264` — *"they went up the passage ... the Park had Night of the Red Hills by Thursday morning; I did not choose it. We never got there."* Orphan; the title's name (Q11.2 a), no payoff planned.
    - `p2/14:92-94` — *"adults with chairs. Struck through. Not moved. Struck. First flag in this book I have struck."* Closes the Ep 4/Ep 10 chairs flag; no payoff planned.
    - `p2/14:145-147` — *"I was wrong both times."* Orphan; the sentence "every boy believed" and Clay "not sure I did not say it a little for that".
    - `p2/14:230-233` — *"not the Board, not his sister, not her father ... I am not drawing anything between them ... the not-drawing is getting harder, and that this is new."* (FS-59; FS-38).
    - `p2/15:68` — *"oil, under the iron. On the second, iron only. Something had been run."* (FS-58; FS-12).
    - `p2/15:155-164` — *"she never asked"; "I am not drawing the line. For the first time in this book I have had to say that I am not drawing it."* (FS-01; FS-57).
    - `p2/16:142` — *"Rachel's hand on my wrist. Beside Ron's. Beside Kennedy's on top of mine."* Orphan.
    - `p2/16:190`; `p2/16:234` — *"I did not finish the column"*; *"I am going to go and look at what the column says in daylight."* (FS-53).
    - `p2/13:149-150` — Matt looks at Whitney "the way he had looked at the water from the Smith bank" (echoes the Ep 10 orphan, `p2/10:185-189`). Orphan.
    - Orphan flags: the Seat Member's chair "empty most Wednesdays" (`p2/14:44-46`; Mr. Wittle's by canon, not on the page); Ben Lee's hands flat on the oak (`p2/14:41-46`; echoes Ep 2 `08:91`).
    - **Not planted (ruling 59; reopen #38):** Juztin's "somebody told me a long time ago", "because you're the one who's wearing the ring", and "he knew the way down" are cut; no minor-character plant for Dec 13 or Dec 21.
  - Ep 12 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/17:246-247` — *Saturday.* at the top of the column; "I have not drawn the line ... for the second day running ... harder today than yesterday" (FS-57; FS-01).
    - `p2/18:36-39` — *the train. Thursday.* "I am not adding to the flag. There is nothing left to add to it. It is complete." Closes the Ep 5 flag (FS-07; FS-26).
    - `p2/18:94-95` — *two lines of coats that do not look at each other.* "The Board's old hand and the Board's new one. I am going to leave it." Orphan (FS-36; FS-45).
    - `p2/18:163` — *Samuel Lovato.* "a space here the size of a man for whoever does." Orphan (FS-70; Q156).
    - `p2/18:217 [cut in voice pass]` — *I turned round.* "Nothing under it." (FS-26; ruling 46).
    - `p2/19:144-146 [cut in voice pass]` — *Whitney's sheet.* "Her name and nothing." Orphan (FS-04; Q174).
    - `p2/19:163-165` — *no ARTARE.* "Beside *the east room in five weeks*" (Ep 3 `12:85 [cut in voice pass]`). "has two more lines tonight and I am still not writing the name" (FS-23; FS-16).
    - `p2/19:183-185` — *they kept the lake.* Under *why this house* (FS-68; FS-16).
    - `p2/19:229-230` — *the girl.* A box drawn round two words with the inside empty (FS-26; FS-39).
    - `p2/19:297-298 [cut in voice pass]` — *the man on the sheet.* "Under *Hark*, which is a flag I made on the second and have not touched since. I have touched it." (FS-67; FS-05).
    - `p2/20:195-197` — *he looked at the boat, not at her.* "the box is getting heavy" (FS-63; FS-06).
    - `p2/20:249-250` — *Mr. Panorama.* "I have had the card on the page since the fifth. I am turning it face up." (FS-25).
    - Orphan flags: Mrs. Zanaty's bread "for a dock that did not need bread" (`p2/18:112-113`); Matt "did not move" at his mother's name (`p2/18:131-133`; echoes the Ep 10 and Ep 11 Matt orphans); Kennedy "looked at the dock not her father" (`p2/18:107-108`); "He took ours" (the family boat; `p2/20:43-44`); the Votolato boat left at Clay's dock (`p2/20:7-13`; Q180 item 5); the clothier's unnamed shop (FS-63).
    - **Not planted (rulings 59, 83; reopens #39, #101):** the letter's lamp paragraph and sand reference; the father-carried-it inference (`p2/19:152-162`); Whitney's dated sheet in an unknown hand ("somebody had been in my parents' room since May"); Juztin's "when the boy with the ring asks, you answer" (`p2/20:243-245` now "to tell me what they saw, and had said *Yes sir* to a boy"); the dinner jacket at eight in the morning as a fact (now Clay's Saturday image, `p2/18:59-64`). No unowned plant is added for Dec 13 or Dec 21 (ruling 83).
  - Ep 13 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`):
    - `p2/21:50-72` — *Kennedy on the dock as we went up.* "I want you to know she saw where we went." Orphan (FS-63; FS-06).
    - `p2/21:255-258` — *she will. Not today.* "I am putting it where I put *before*, and *there*, and *ask me something else*." (FS-26; FS-31).
    - `p2/22:172-173` — *the fourth man.* "I am going to come back to it tonight." Paid at `p2/24:238-248` (FS-10).
    - `p2/22:240` — *right.* "with the other one from the corridor, the one I called *wanted*." (FS-27; FS-26).
    - `p2/23:216-217` — *where they take everybody.* "The third time ... this time it was my floor." (FS-46; FS-72).
    - `p2/24:56-57` — *Royals and Godricks.* "for once I am going to let them sit." (FS-66).
    - `p2/24:142` — *Alignment.* "On a page by itself." (FS-73).
    - `p2/24:206-208` — *the chair.* "Three now." (FS-27).
    - Orphan plants: Hark's look at Kennedy at "Okay" (`p2/24:98-99`; sheet open question 9); Page's face at Sophie "did a thing I had never seen a Pinker's face do" (`p2/23:10-13`); Lamar's look at Sophie, "I know now that something did" (`p2/23:99-101`; ruling 46); "Pete's legend has the number right and the reason wrong" (`p2/24:104-105`); "I have learned since what it costs the man to be seen" (`p2/22:145-146`); "I have asked since" where they took her and who the partner is (`p2/23:215`; `p2/24:25-27`); the man with the mop (`p2/22:83-85`); Matt's boat at Kennedy's dock "a hundred nights" (`p2/21:59-60`).
    - **Not planted (cut under ruling 76, reopen #40):** "on Saturday night, in the boathouse, under the floor where you were dancing" (`p2/23:115-117`); Hark's "she came to me on Saturday night, after" and what he knows of Lamar (`p2/24:33-36`); "The ETA killed your parents" and "and what killed your parents" (`p2/24:84-87`); the "Then, to me ... Not you ... then it will stop being true, and I will not be the one who tells you" sentence (`p2/24:156-159`); "the old women on the hill" (`p2/24:151-155`, now "Her people"); the Pinker mother (`p2/21:97-101`); the Ep 7 back-slip ECHO (`p2/23:145` was replaced by the Ep 3 ECHO). Verified in the prose (Q200).
  - Ep 14 additions (paths `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; no CANON? comment or ECHO marker remains in the four files):
    - `p2/25:50-52` — *she had the coffee on.* "I am putting it beside *there*, because it is a thing done ... I am tired of columns." (FS-128; FS-26).
    - `p2/26:248-249` — *Go.* "I have begun a column for her." (FS-128).
    - `p2/27:25` — *the Pinkers outside, the Pinkertons at the doors.* "Two lines again. I am adding the second night to the flag." (FS-07; Q239 item 9).
    - `p2/28:62-95` — *it did not move.* "Under *Alignment*." (FS-03; FS-73).
    - Orphan plants: Audrey Stone's older companion, "a man beside her I did not know and who was not young" (`p2/27:82-84`; canon `characters/supporting.md:77-81`, "Dating a parent (revealed later)", not on any page); Whitney's parents "who had come, which I did not understand and have since" (`p2/27:85-86`); Mrs. Zanaty "alone, with no bread" (`p2/27:84-85`); the freshman "who looked at the floor" when the twins say the chalk was marked wrong (`p2/28:75-76`); the boat battery Clay "had once shorted on my own dock and had not told my father about" (`p2/28:43-45`); Kongo speaks and Kango's mouth moves with the words (`p2/26:130-133`); Rachel in stockings on the warm metal, "I am putting it where I put *Rachel's hand on my wrist*" (`p2/28:124-125`); "the way the needle had rung" (`p2/28:118-119`; FS-71); Eve's grey among the black (`p2/27:76-78`); the runner "in the Board's black" who "did not care, because he had a thing to say to the chair" (`p2/27:213-215`); "My parents had had the Board in it once, when I was small, and I had been sent upstairs" (`p2/26:35-37`); Clay's one cuss, on himself (`p2/27:118`).
    - **Not planted (stripped or cut):** the sheet's ten CANON? flags (accepted under ruling 85; stripped at #100) and five ECHO markers (settled at #100); Huron's "you found her instead" (cut, ruling 89 (1)); "a boy had died under its floor" (now "found", ruling 89 (2)); "I did not know where they were" and "never once seen him without them" (cut, ruling 89 (5)); "seven of us" and "seven lanterns" (now six, ruling 89 (7)).
  - Ep 15 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded; Ep 14 folded 2026-12-10, above.):
    - `p3/01:141` — *my eye went past her. Twice.* "She had done something I do not have the mechanism to describe, and then undone it." (FS-26; FS-88).
    - `p3/01:249-250` — *the row.* "Three, and three, and one, and four." (FS-82).
    - `p3/01:267` — *nothing.* "I have left three spaces for her now and I am going to need a page for them." (FS-26).
    - `p3/02:25-26 [cut in voice pass]` — *the fire laid by a Pinker.* "the thing is older than any of us and does not care who tends it." Orphan.
    - `p3/02:133` — *she watched the ring all the way out.* "Nobody watches the ring ... She watched the water heal." Set beside Ep 2 `05:27-35` (the healing water, orphan above) and left; the pair is a plant, no payoff scheduled.
    - `p3/02:124` — the hum: "Something I did not know." Orphan (FS-88).
    - `p3/03:145-146` — *he read it off my face.* "Who else has been reading my face, Joel. I have been so proud of it." Orphan.
    - `p3/03:206 [cut in voice pass]` — *good.* "Boxed. I do not know what box it goes in." (FS-84).
    - `p3/04:112-113` — *he doesn't drink coffee.* Paid on the Ep 5 line (FS-86).
    - `p3/04:153-154` — *the hand flat on the table.* "Four of those now." (FS-87).
    - Orphan plants: "I am not the boy who wrote it, and I am done pretending for your comfort that I can get back into his coat" (`p3/01:16-17`); "I wanted it the way you want water" (`p3/01:306`); the Brook's "still used" (`p3/03:12-13`; Nov-2003 Clay's present tense); "I have hated that room since" (`p3/03:111`); "I should not have gone alone" (`p3/04:357-358`; paid Dec 16).
    - **Not planted (fixed under ruling 94):** "had not said them aloud since" (now "once since, on Saturday"); Ron's "from that bed" (now the stone in English Lane); "by a route I did not understand" (now the battery and the cold square); the funeral hull unnamed (now the Pinkers' launch); "never had anyone in the row".
  - Ep 16 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded):
    - `p3/05:55-56 [cut in voice pass]` — *the first president to move the table.* "I am not proud. I am recording." (Q16.1 (a); the Machine bullet in relationships).
    - `p3/05:92` — *matched me.* "A boat that matches you is not lost." Paid at `p3/05:92-100`.
    - `p3/05:160-162` — *under three Pinkers, at my own dock, since Saturday.* "I am not drawing the line." (FS-93; ruling 60).
    - `p3/05:66-67` — "I am going to leave that paragraph exactly where it is. You will see why." Paid at `p3/05:66-74` (the engine).
    - `p3/06:25-27` — "I have one answer and I am not writing it": the kind of people who build a room with no shadows. Orphan (FS-95).
    - `p3/06:52-54` — the first man's faceless face and Sophie's "the same trick worn two ways". Orphan (FS-26).
    - `p3/06:143-267` — *a boy. Possibly Pete. You don't know that either.* "I am boxing it beside *good*" (FS-92; FS-84).
    - `p3/07:123-124` — *he said you matter.* "I have three boxes now from three mouths in two days and I am not opening any of them" (FS-05; FS-92).
    - `p3/07:210-213` — "one entry in this notebook where Simone Westgrey is alive at the end of it" (FS-89).
    - `p3/08:53-54` — "He had the key." (FS-90).
    - `p3/08:123` — "Juztin said one word that I am not going to write down." Orphan.
    - `p3/08:189-198` — Simone's last words: "I have decided what they were. I am not going to tell you." Orphan (the one decision over a record; Q213 item 6).
    - `p3/08:234-236` — "I have thought about where he learned it, and I am going to let him tell you himself." (FS-91; paid in kind at `p3/09:157-163`, not in full).
    - `p3/09:89-90` — *where you could find her.* "I am not boxing this one. I am leaving it out on the table." (FS-94).
    - `p3/09:120-121 [cut in voice pass]` — *Pete deciding.* "The biggest flag of the day and the smallest thing on the page." (FS-91).
    - `p3/09:210-213` — *so that's the boy.* "I am asking you to look at it for longer than he did." (FS-92).
    - Orphan plants: "I have thought about it" (Page's and Pete's two words, `p3/09:29`); the Pinkers "taught by the same person" (`p3/08:136-137`); Mr. Taylor's hand on Simone's head (`p3/09:34-36`); "the one under Flat Rock goes down, and I am not going to think about that on this page" (`p3/08:83-84`).
    - **Not planted (removed under ruling 60, reopen #62; ruling 94 Ep 16, reopen #54):** the early reveal that Clay is the boy (`06:300 [cut in voice pass]`, `06:113-128`, `09:214`: "a question about my own life", "in my life", "who I was", "I mean it the way she did"); "the fortress the old man built her ... a wall of its own" (now her house on the rock above South Cove, `p3/09:66-67`; ruling 27: the wall line is Dec 21's); "the thing your parents kept" (now "stood in front of", `p3/07:136-138`); "have not said it in this notebook" (now "the way I gave it to you on the thirteenth and am not going to again", `p3/07:147-148`); the guests' beds (stripped, ruling 94, #119).
  - Ep 17 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded):
    - `p3/10:141` — *she washed the wall.* "I have no column for this. I am starting one." (FS-96; paid `p3/27:23-45`).
    - `p3/10:185-186` — the missing half-beat "beside the washed wall in the new column." (FS-96).
    - `p3/10:207-210 [cut in voice pass]` — the plan-sentence: "I have *written* that she would, in the plan I made for this entry ... so you can see what I do when I am tired." Orphan (voice).
    - `p3/10:213-215` — "I've done this before." / "I did not ask. I have told you. You ask once." (FS-96; FS-26).
    - `p3/10:227` — "I had her for twelve hours." (paid `p3/13:290`).
    - `p3/11:42`, `p3/11:288` — "Hold Willason on the bank." (FS-97; paid `p3/12:145-146`).
    - `p3/11:152-153` — *the aunt at my mother's table, unexplained.* "I am boxing nothing." (FS-30; FS-100).
    - `p3/11:225-226` — *she was checking.* "The column has three things in it now and I have not named it." (FS-96).
    - `p3/11:234-236` — Eve's face "*proud*. Not of me. I do not know of whom. I have put it in the column." (FS-100).
    - `p3/11:259-264` — "I understand it now, and I am not telling you." (FS-103).
    - `p3/12:20-22` — *both ways at once. Somebody drew the house.* (FS-101).
    - `p3/12:108` — *three letters on a chest.* "The war has a uniform and I had been counting it as weather." (FS-104).
    - `p3/12:217` — "(Flag: nothing. There is no flag. There was never going to be a flag for this one.)" (FS-06; paid).
    - `p3/12:259-261` — "I am leaving the kitchen exactly as it was." (FS-102).
    - `p3/13:33-35` — *they knew the bank.* "I am not going to say the name I am not thinking." (FS-101).
    - `p3/13:79-80` — "The column has a name now and I am not writing it." (FS-96).
    - `p3/13:264-265` — "I have put it beside *he said you'd have the ring*, and I have not opened either." (FS-98).
    - `p3/13:274-275` — "I went back in by it two days later and you will have it then." (paid Ep 19, `p3/18` — drafted).
    - `p3/13:296-297` — "She did not call my name ... I have not decided what that means. I have put it with the others." (FS-96).
    - Orphan plants: "Matt Smith who had buried his mother on Sunday" (`p3/12:64`); "I let it through my nose once and I knew what it was. It was the smell of a thing being put away." (`p3/10:124-125`; paid in kind by Ep 21 `p3/27:32-34`); "I had been sleeping under that door for seventeen years" (`p3/13:97`); Mr. Taylor "had come down through them, and I have not asked him how" (`p3/13:238-239`); Page's "hand out of her coat at last" and what came out of it (`p3/13:141-143`); "They are all nobody, that is how they do it" (`p3/12:104-106`; Ep 16 `p3/06:48-54`).
    - **Not planted (removed under ruling 68, ruling 94 Ep 17):** the parents' deaths in the vow ("They killed my parents in May for her"); "the boy-king" and the Royals joke; "to the boats" (the taking ends on what Clay saw); "had not once seen the fourth" Pinker; "Page had gone up at four".
  - Ep 18 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded):
    - `p3/14:11-12` — "the day in this notebook with the least in it and the most under it, and I want the shape of that on the page." Orphan (the register's turn toward Dec 21).
    - `p3/14:91-93` — "being taken *into* something" (twice this month, "not since the second ... at the bottom of a tunnel"). Orphan (the Dec 2 echo).
    - `p3/14:230` — "I am going to count them in the morning." Paid at `p3/15:7-39` (the count) — drafted.
    - `p3/14:202-203` — *she knew the house. The column.* (FS-106; FS-30).
    - `p3/15:75-77` — *Your father'd have done the same.* (FS-108).
    - `p3/15:170-175` — "the whole water had been reading the same page I had and had simply not told me they could read." Orphan.
    - `p3/16:181-184` — *don't put yourself between us* "kept in a different place" (FS-110).
    - `p3/17:51-54` — Shin "did not say a word about the other Fisher ... whether that was because there was nothing to say or because there was too much." Orphan by design (ruling 25).
    - `p3/17:92-96` — *he knew what the house was*; Eve and Oasii "did not look at each other once all night" (FS-106).
    - `p3/17:240-243` — *He has wanted to see her for a very long time.* "Not Bishop's face." (FS-109; paid Dec 19 — drafted, `p3/19:154-163`).
    - `p3/17:267-273` — what Clay was President of: "the people who would go back into my house with me", unsaid. Orphan (the brotherhood arc; the Dec 22 dock may echo).
    - `p3/17:295` — "tomorrow I went home" (paid Dec 19 — drafted, `p3/18:250-258`).
    - Orphan plants: "I am not going to list it, because listing it would be the boy" (`p3/14:183-185`; the boy not named, ruling 60); the Hill girls' "sit low" (`p3/14:69`); Mr. Taylor "who had not spoken since the balcony" (`p3/14:19-20`); the hats and coats ("He had kept his hat. Through all of it.", `p3/15:56`); the sunset "like a coin into a slot" and the beach (`p3/16:14-18`); Matt "had learned that in a day" (`p3/14:118`).
    - **Not planted (cut or never drafted):** the fourteenth chair at the long table (ruling 94 C; the paragraph at old `p3/15:94-97`); Oasii's "Not the girl. You, through your own door" and the trap (ruling 75; cut in #56; Dec 19's); "on the boat when Whitney sang" for Pete's "Hear him" (the Dec 9 boat; Pete was gone Dec 6-16; now Dec 4, Ep 4 `14:172`); "you had put her in my life" (now "you were the one who had told them she was here", `p3/15:201-202`); "I do not know what you told them" (now "what else", ruling 94 Ep 18 (1)); "the one that takes the second instead of giving it" for Oasii's look (the grey-haired woman's, Ep 16 `p3/06:151`; ruling 94 Ep 18 (3)); the first-time palms down (now "the second time", ruling 94 Ep 18 (2)); the Snyder-bank-from-the-balcony sentence (ruling 96; no such page).
  - Ep 19 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/18` to `p3/22`); Ep 14 not yet folded):
    - `p3/18:11-13` — "five pieces, because that is how many rooms it had" and "more than the white room and less than the seventeenth ... I have stopped needing" the order. Orphan (the register).
    - `p3/18:165-171` — *one smell.* "Not boxed. I am holding it in my hand." (FS-117; FS-12).
    - `p3/18:231` — "(Flag: nothing. I am leaving the space. You know what goes in it.)" Orphan (the space left for what replaced the fear).
    - `p3/19:53-63` — the chairs put back "the way the photograph has it"; "a man who straightens your mother's chairs has already got it." Orphan (how the ETA knew the room; FS-101).
    - `p3/19:217-220` — "a ring on a chain and a door under a mountain and a word I had not written": the three things Clay thinks "a thing no man should touch" may mean. Orphan (FS-113; FS-98; FS-73).
    - `p3/19:268` — "the places on this water where I cannot find the lie. There were two. There were three." Orphan (the two earlier places are not named).
    - `p3/20:72-73` — "The box has a name now and I am going to let somebody else say it." Paid at `p3/21:193-218` (Juztin: "He's a Godrick, Mr. Brun") — drafted (FS-116).
    - `p3/20:150-152` — "two people in two days in my house who were not surprised by the thing that was happening to them" (Sophie on the landing, Dec 17; Bishop). Orphan (FS-26).
    - `p3/21:95-96` — "The column. It is a page long now and I have stopped pretending I am going to name it before she does." (FS-96; FS-114).
    - `p3/21:117-119` — the heron: pays the Ep 1 `01:23` orphan above — drafted.
    - `p3/21:212-214` — "I have no better authority on this water, and I am not going to look for one." (the Godrick word; FS-116). Orphan.
    - `p3/22:31-39` — *none of ours*, "the only line I have underlined in this week's entries". Orphan (Q19.1).
    - `p3/22:41-46` — *they are the safe ones*; "Hold that sentence" (FS-118).
    - `p3/22:129-133` — "I wanted this at my parents' feet on Sunday" pays the Ep 15 orphan "I wanted it the way you want water" (`p3/01:306`) — drafted.
    - `p3/22:97-100` — "I know what it means and I am not writing it yet." (FS-121).
  - Ep 20 additions (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/23` to `p3/26`)):
    - `p3/23:38-39` — *a Friday.* "I have two of the Board's rules now that turned out to be the Board's habits, and I am starting a column for them, and I know how that goes." Orphan (the Board's habits column; FS-46).
    - `p3/23:86-88` — "I was wrong by one and I will give you the one when I get to it." Paid at Ep 21 `p3/30:19-21` — drafted (FS-82).
    - `p3/23:207-208` — *the Park does not see Mr. Panorama.* "I am not drawing the line. It is drawn." (FS-132). Orphan.
    - `p3/23:312-313` — "Four years, Joel, and that is the first question she has ever asked me about him." Orphan (Sophie and Hark; what she knows of him is Dec 21's).
    - `p3/24:64-66` — "the thing in the first box was Simone's and I had stood for one and not the other and the arithmetic of that is not going to come out for me." Orphan (the register; Clay's guilt over Lamar vs Simone).
    - `p3/24:98-99` — "We will get to it on Sunday." (the seven-iron; FS-34). Paid at the Dec 22 dock (not verified for this fold).
    - `p3/24:118` — "I am recording the bench." Orphan (the mother's bench; the first sit; ruling 97 (e)).
    - `p3/24:131-134` — "Nobody said *it's what they would have wanted*." Orphan (the register; the spine's beat 3 inverted).
    - `p3/25:60-63` — the column "longer than the column for the things they did", "the tray at the bottom of it" (FS-133). Orphan.
    - `p3/25:191-195` — "he was not the one who listened to you. He was the one who heard you." Orphan (the Ron obituary).
    - `p3/26:114-132` — "I am going to try to give you her, once ... and fail differently ... I am not going to try again." (FS-128). Orphan.
    - `p3/26:209-211` — "I had a word ... I am not going to write it. It is a big word and the boy did not earn it." Orphan (the word; ruling 46: Dec 21's telling does not need it said).
    - `p3/26:261-264` — Sophie sleeps with music on: "Something old, with a woman's voice in it and a piano, that I did not know and have not looked for." Orphan (the song; ruling 90 note 7 dropped "from the fifth").
    - `p3/26:273-277` — "the two rooms ... One of them I had been in and one of them I was in." Orphan (the Dec 2 room, Lamar's; FS-01).
    - `p3/26:293-295` — "Tomorrow she told me. I am going to need a day to write it, and you are going to need one to read it, and I am asking you to take it, because I did not get one." (FS-114; the Dec 21 entry). Paid by Ep 21's length and its opening (not verified for this fold).
- **Notes:** Clay's own frame says "there are no false flags in a
  study" (`01:131-133 [cut in voice pass]`; `04:160-161 [cut in voice pass]`), so some may stay open. Each
  needs a payoff, a deliberate never-confirm ruling, or a cut.


### FS-10 Van Buuren

- **Payoff:** Ep 13 (Fri Dec 13: Clay sees Van Buuren once and learns
  Van Buuren is Hark, `characters/supporting.md:46-49`) — planned — **Ep 13 drafted** (Fri Dec 13): Clay sees the grey man once, at the Fairway (`p2/22:121-155`), and at one a.m. draws the line from the grey man to the old man in the door (`p2/24:213-255`); the name Van Buuren and any Abyss link are **not** on the page (Q198).
- **Payoff content:** the name Clay owns inside his Abyss belongs to
  Hark.
- **Plants:**
  - Ep 2, Fon Brun, `05:125-140` — heavy
    - **Content:** "Van Buuren is a name I know… It lives… in exactly
      one place, and the place is mine"; the Board has it "from three
      directions and no face. Flat Rock"
    - **POV note:** Clay withholds the how ("the how is a thing I
      built"); the Abyss is not named
  - Ep 4, Captive Mind, `15:158-188` — heavy
    - **Content:** Van Buuren is the fifth of the five in Clay's Abyss,
      never met, "asked, at the start, through Huron, not to be met", plans
      on paper in block capitals "in a hand I would know anywhere now and
      have never seen attached to a wrist"; "a man I had not met offered to
      find out who did it, and I said yes."
    - **POV note:** Dec 2002 Clay knows the name and the hand. CANON?-flagged
      (`15:190`); Q53. Still in Flat Rock, as the Board has it.
  - Ep 4, Tech Room, `15:208-228` — heavy
    - **Content:** "From Van Buuren ... He said in your hand"; *ARTARE* on the
      tab "in the hand I know".
    - **POV note:** Van Buuren is not linked to Hark or to anyone.
  - Ep 12, the room, `p2/19:155-157` — subtle
    - **Content:** "A boy of fifteen had put it in my hand at the Captive Mind, with the name on the tab in a hand I know and have never seen attached to a wrist."
    - **POV note:** Van Buuren's block capitals, not named (Ep 4 `15:175-182`); the reopen cut the father-carried-it inference. Q60 (whose hand wrote the tab) stays open.
  - Ep 13, the grey man, `p2/22:121-173`; the line, `p2/24:213-255` — payoff (heavy)
    - **Content:** "A fourth man ... the fourth had the third by the hair from behind with a forearm across his throat"; "A man of no age ... a face that could have been fifty and could have been seventy"; "Take her. Go home. Don't stop."; "Woodsmoke and old paper and the stone. The old man's room. The grey man's hand. The same ... The same man."
    - **POV note:** Clay "learned since what it costs the man to be seen" (`p2/22:145-146`). No name; no Abyss link on the page (Q198). The coat-shoulder grip is not planted in scene 22 (Q183 item 9). Canon: "Clay sees him once" (`characters/supporting.md:46-49`; `bible/factions.md:140-144`).
  - Ep 15, Clay's room, `p3/04:291-340` — payoff (heavy)
    - **Content:** "The hand on the tab. The block capitals I would know anywhere and had never seen attached to a wrist. I had seen the wrist on Friday ... The fifth man in the thing I built ... the one whose name a boy from the Board had said on my boat on the second ... I had the face now, and it was old, and it was the face of a man a legend on my dock says cannot leave this water"; the half sheet signed *V.B.*; "a man who turned out to be five thousand years old".
    - **POV note:** Clay states Van Buuren = Hark. Dec 13's page has "the same man" and no alias (Q198); Ep 14 is not yet folded (Q209). Canon: reveal Dec 13 night (`characters/supporting.md:46-49`).
- **Notes:** How the Board has the name is unexplained (sheet s1e02
  open question 3; spine `part-1-week-spine.md:173-175`, Hark may have
  seeded it).

### FS-11 The eleven hours

- **Payoff:** none planned — orphan pending open-questions Q19
- **Payoff content:** who knew McWaters was dead before his house did.
- **Plants:**
  - Ep 2, School, `06:57-59` — heavy
    - **Content:** "Who finds a man dead eleven hours before his house
      does?"
  - Ep 2, Captive Mind, `08:129` — subtle
    - **Content:** "A dead man found eleven hours after he was dead"
- **Notes:** Ties to FS-02 (Arcadia had it first) and K-1202-03.

### FS-12 Iron: the Step, the Cup, the door

- **Payoff:** none planned — orphan Ep 21 fold: the library air has "no iron. Not a trace. The first room under this water I have ever stood in that did not smell of blood" (`p3/29:197-202`); the slip "iron under everything" (`p3/29:269-271`).
- **Plants:**
  - Ep 1, Cold Open, `01:47` — the rock chosen for its iron smell
    (listed in FS-09)
  - Ep 2, Captive Mind, `08:93` — heavy
    - **Content:** "Iron. The way the Cup smells in December, the way
      the Step smells… Three places I have smelled it now"
    - **POV note:** "I am not yet drawing the line"
  - Ep 3, The Dam, `10:119-121` — heavy
    - **Content:** "wet granite and cold and the iron under it, the same
      iron, the Step and the Cup and the door and now the dam, I am not
      going to stop counting"; the iron pin on the lip "that has been there
      longer than either of us" (`10:162-163`).
    - **POV note:** the count is now four; still no line drawn.
  - Ep 4, Five Points, `14:16-17` — subtle (not a count)
    - **Content:** "the front doors have iron rings beside them instead of
      steps". Clay does not smell or count it; not part of his iron list.
  - Ep 5, The climb and the ledge, `18:87-97`; `18:128-133`; `18:163-175` —
    heavy
    - **Content:** the iron ring under the pine, worn smooth; the wall at South
      Cove smells "of nothing", unlike the Step and the Cup: "I think the iron
      is not the stone's. I think the iron is something the stone is *near*"; the
      iron rail up the rock; the glass "warm", "the second warm thing in a week
      that should have been cold" (the door under Flat Rock the first).
    - **POV note:** the count is now four irons and two warms; still no line
      drawn. Also FS-27 for the warms.
  - Ep 6, Mondamin's step, `21:94-99` — medium
    - **Content:** "the iron ring ... worn to a bright on its underside, where a thousand
      lines have gone round it, and nowhere else. Somebody has tied to it every day since
      before my grandfather. I had never looked. I was looking at iron that week."
    - **POV note:** Clay is looking; still no line drawn. Ring (`21:171 [cut in voice pass]`) is also named in a
      back-reference to Ep 5 that does not match its text (Q94). The golf club is iron
      (`22:150-152`); Fake's ball strikes the iron basket and "rang" (`22:187-190`): not
      counts.
  - Ep 8, inside the passage, `p2/02:135-154` — medium
    - **Content:** "Wet rock. Cold. Not iron; not the Step, not the Cup, not the door under Flat Rock that was the temperature of a hand. Not *anything*."
    - **POV note:** the wall inside the hole is silent, as at South Cove (`18:121-133`); no new iron. The count stays four irons and two warms; the nose beat is a test with a null result. FS-08, FS-37.
  - Ep 9, the Rock Cafe, `p2/06:111-115`; `p2/06:93-96` — medium
    - **Content:** the coffee's "taste I have never been able to name ... Iron, maybe. The mountain."; "the Step ... with the Cup breathing iron up at me, and it was all the same thing, Joel, it is all the same water".
    - **POV note:** a taste, not a nose beat; he does not put his nose to the warm water ("because she was watching me and she was happy", `p2/06:98-105`). The iron count stays at four irons; the nose is refused and named. FS-27.
  - Ep 11, the vault corridor, `p2/15:63-68` — medium
    - **Content:** "Iron. The Cup in December, the Step, the door on the second. And under the iron, this time ... Old oil, and something warm." Flag: *oil, under the iron.*
    - **POV note:** the iron list gains a smell that is not iron; Nov 2003 "I smelled a machine before I saw one." FS-58.
  - Ep 13, the slab ring and the coat, `p2/21:76-87`; `p2/24:222-228` — heavy
    - **Content:** the house "the grey-black of the Step and the Cup", the slab dock with an iron ring "The same ring as the one under the leaning pine below her window, iron, worn smooth. I had seen two of them now"; and at one a.m. "the cold mineral smell the stone gives off in December, that I have never smelled anywhere but English Rock and the Step and the Cup and the door".
    - **POV note:** the smell now carries the realization (K-1213-54). The iron ring under the leaning pine is Ep 5 `18:82-96`; Ep 5 `18:129-133` has the iron smell "at the Cup and nothing at South Cove" and "the iron is something the stone is *near*"; Ep 3 `10:117-120` smells it at the dam, which the one-a.m. list omits (Q183 item 9).
  - Ep 14, the corridor, `p2/28:41-48` — subtle
    - **Content:** "Iron, as always. Oil under it, as on Wednesday. And over both of them, new, sharp, the smell a wire gives off when it has been made to carry more than it should, which I knew from the Tech Room and from a boat battery I had once shorted on my own dock and had not told my father about."
    - **POV note:** The iron list's fourth smell (iron, oil, wire); the nose beat in the fixed form ("I let it through my nose once, walking").
  - Ep 16, the cell, `p3/07:14-20` — medium
    - **Content:** "old water, rust, cold rock, and under it, faint, the iron that is under everything here, the Step and the Cup and the door ... let that smell through my nose once, slowly, and was *comforted* by it. By rust. That is what the white room does to a person."
    - **POV note:** the iron list gains a *comfort* (not a warm): the ETA's cell smells of the same iron; the white room has "no smell" (`p3/06:9-10`). The nose beat is rendered, not named (sheet). FS-08.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/13:225-227`; `p3/10:54-55`
    - **Content:** "there was cold behind it and a smell I knew, stone and iron and the dark"; the iron ring at South Cove "worn to a shine by the old man's hand, whose age I now knew". Orphan (the Step, the Cup, the door, the wall); the smell is unexplained.
    - **POV note:** Nose beat rendered ("I let it through my nose once", `p3/10:124`).
  - Ep 19, the passage, `p3/18:165-171` — heavy
    - **Content:** "Stone. Iron. The cold that is under everything here ... I had been smelling one thing my whole life in a dozen places and calling it a dozen things." ("Flag: *one smell.* Not boxed.")
    - **POV note:** Cell on Monday, the Captive Mind "with six boys pushing on a door" (Dec 2), "off the Cup in the steam". FS-117.
- **Notes:** Needs a payoff, a never-confirm ruling, or a cut.

### FS-13 Vance

- **Payoff:** none planned — orphan
- **Plants:**
  - Ep 2, Balcony, `05:63` — medium
    - **Content:** "I have changed my mind about him twice since"
  - Ep 2, School, `06:77` — subtle
    - **Content:** at the projection booth unbidden: "He had followed me.
      Or he had known where to go… I have asked myself since"
  - Ep 2, School, `06:143` — subtle
    - **Content:** the Board launch "that had not been there at three"
  - Ep 4, Basement Table and recall, `15:145-147`; `15:184-186` — subtle
    - **Content:** Evan's "You did well" "the way I had said it to Vance on
      Monday"; "a boy from the Board stood on my boat and said *Van Buuren*".
    - **POV note:** Vance is not on the page Dec 4.
  - Ep 5, Clay's dock, `17:18-44` — subtle
    - **Content:** Vance brings the Board's summons at 7:40 and says "They
      didn't tell the liaison office. They don't, when it's the whole table";
      he looks at the card "and not at me"; silent on the run in.
    - **POV note:** Clay watches him and says nothing of the mind he has
      changed about him; no payoff planned.
  - Ep 11, the vault corridor and the column, `p2/15:262-264`; `p2/16:171` — subtle
    - **Content:** "I heard it the way I heard Vance on the second of December say *Lamar* at the bottom of a list on my boat with the sun not up"; the column: "Vance's list."
    - **POV note:** Vance is recalled as the first telling; he is not on the page.
- **Notes:** `characters/supporting.md:18-20` gives Vance only the Dec 2
  list. Two changes of mind promised; nothing in `plot/` pays them.

### FS-14 "Not from here" or "always been here"

- **Payoff:** Ep 4 (Wed Dec 4, the Machine split over "someone from outside the waters", `plot/part-1-whos-the-girl.md:206-208`)
  — planned; thematic beyond
- **Plants:**
  - Ep 2, Basement Table, `08:55-63` — heavy
    - **Content:** Clay: "Whoever is doing this is *not from here*";
      Graham: "Or it's always been here"
    - **POV note:** "I want them both on the table for a long time"
  - Ep 4, Basement Table, `15:114-139` — heavy (the payoff site, stated)
    - **Content:** Clay: "Whoever is doing this came onto the water in the
      fall ... the only thing on this water that does not belong." Graham
      does not repeat himself; Ben Lee and Shin look away. "Three of six ...
      On Monday, one. Count it with me as it goes."
    - **POV note:** Q33's "Ep 4 builds" is met as silence, not argument. The
      count is Q59.
  - Ep 5, Vestavia, `17:265-286` — medium
    - **Content:** Eve asks who the Machine thinks is doing this; Clay has the
      answer ("Not from here. Came onto the water in the fall. The one thing
      that does not belong"), "had said it twice in two days", and does not
      give it: "The Machine thinks what the Board tells it to think, ma'am."
    - **POV note:** Clay withholds his own theory from the Board; Eve reads it.
  - Ep 6, the stadium, `23:158-173` — medium
    - **Content:** Graham's two fingers to the temple, returned; "*Or it's always been here.*
      He said that on Monday ... I am keeping them in the same drawer."
    - **POV note:** Clay files it; no argument on the page.
  - Ep 7, the Club dock and the back of the room, `26:72-84`; `27:190-220` — heavy (the shape caught)
    - **Content:** "She was not from here. I have told you that." Then the drunk's love story of the girl who "just showed up, in the fall, nobody knew from where": "What I caught was a *shape* ... *Not from here. Showed up in the fall. Nobody knew from where. The one thing that did not belong.* I had said it about men on a train. He said it about a girl." Lamar is "not from here" too (the dam, `10:128-185`).
    - **POV note:** Clay catches his own sentence in another mouth and does not turn it over: "I did not know yet that it was a thing you could turn over." The Dec 4 and Dec 7 uses now point at two girls, Lamar and Sophie.
  - Ep 9, Bridgewater, `p2/07:35-64` — medium
    - **Content:** "I have had a boy from Bridgewater say a true sentence to me across the oak that I could not answer ... *Mine have been across the water watching you for a hundred years.* Bridgewater is the eighth town ... and it has a beach, which none of the seven has"; "Bridgewater is the edge nobody built"; "a boy from across the water told me his people had been watching mine for a hundred years from the only natural shore on the lake ... and I did not think of Graham Canova once until I was writing this page."
    - **POV note:** Clay does not recall "Or it's always been here" on the sand, only the hundred years. CANON?-flagged (`p2/07:66`; Q136); ECHO `p2/07:43` holds (`08:57-61`). FS-47.
- **Notes:** The plot's verdict: "*In the end, both are right*"
  (`plot/part-1-whos-the-girl.md:208`). Stated on Dec 2, ahead of the plot's Dec 4 beat (sheet
  s1e02 open question 4). Lamar is "not from here" by Vance's account
  (`05:163`).
  Ep 4: the split is drafted as three silent reps, not three arguing suburbs
  (`15:125-139`); the plot's "some suburbs disagree" is met by silence. The
  payoff ("both are right") is still ahead; no date is fixed in the files read.

### FS-15 The lantern freshman's name

- **Payoff:** none planned — orphan
- **Plants:**
  - Ep 2, Captive Mind, `08:69` — medium
    - **Content:** "I did not know his name then. I know it now and I am
      not going to give it to you yet"
- **Notes:** "The second from the right on the Step". Compare the
  chipped-tooth boy who "sits next to a part of [the chain]"
  (`01:59`, FS-09).

### FS-16 Hillside Manor: *why this house*

- **Payoff:** none planned in `plot/` — orphan. Canon only gives it
  as "said to be the first home built in Laurel Park" and Clay's parents as
  Hark's placed guardians who restored it (`characters/supporting.md:85-94`). Ep 21 (Dec 21) answers it in part: the house, "a house on a canal with a dock a great-grandfather had built in 1908 so that there would be a dock when the boy got there" (`p3/27:218-221`; CANON? `p3/27:220-223`, ruling 98 (7); ruling 30), was the boy's placing. Not given: who chose the Bruns, why a canal.
- **Payoff content:** why the Bruns bought and restored this house.
- **Plants:**
  - Ep 3, Morning, `09:144-176` — heavy
    - **Content:** the plate with no date; "*first* is not a year. It is a
      position in a line"; the Park has 1895, 1908 and 1914 and no year for
      the house; "not one page that says *why this house*".
    - **POV note:** Clay's search since June; CANON?-flagged (`09:151`).
  - Ep 3, Red Hills, `11:123-124` — subtle
    - **Content:** "a house with a brass plate on it and nobody in it".
  - Ep 3, The Suite, `12:65-74` — medium
    - **Content:** the east room given inside five weeks; his father looked
      at Lamar "the way he looked at a well-cut stone"; "I have begun ... to
      wonder whether in my parents' house those were ever two different
      things." "The column is getting long."
    - **POV note:** Nov 2003 wondering only.
  - Ep 4: none. The house is not named (ruling 16 allows it from Ep 4 on).
    `13:49` "my dead mother's kitchen" and `15:261` "my father's" school bag
    are the only house-and-parents touches.
  - Ep 5: none by name. "The house was the house. Dark, held" (`18:9`); "My
    father sat at this table" (`17:188-189`) and receptions at Vestavia's gate
    as a boy (`17:65-67`) put the Bruns among the Board's circle (Q78).
  - Ep 9, the sand and the Suite, `p2/07:124-148`; `p2/08:68-76` — medium
    - **Content:** "Don't sell the house ... You should be in that house. It's yours. It was always going to be yours. Stay in it." Flag: *stay in the house. Under why this house ... the column under why this house has been waiting for a line in her voice and now it has one.* The Suite's wardrobe "with nothing of hers in it".
    - **POV note:** the first line in Lamar's voice under this column. FS-49; FS-50.
  - Ep 12, the office and the room behind the wall, `p2/19:7-294` — heavy (partial payoff)
    - **Content:** the inside wall drawn two feet thick on the father's plan; the passage; thirteen boxes, twenty ledgers of the lake, ROYAL, the man on the sheet; "they kept the lake ... a little further each year, because somebody before them had, and nobody had written down why." Flag: *they kept the lake.* Under *why this house*.
    - **POV note:** the house's secret is a room and a filing system; the *why* is not given ("nobody had written down why"). CANON? `p2/19:183`, `p2/19:183` (Q172). The first house in Laurel Park is read against "the royals of the Park" joke (`p2/19:196-200`; FS-66).
  - Ep 13, the Godricks, `p2/24:48-54` — medium
    - **Content:** "One hand is sworn to her, and the other hand kept this house. That is as much as I am going to give you of it."
    - **POV note:** the first on-page answer to *why this house* is "kept": Clay's parents were the Godricks who kept it. CANON?-flagged `p2/24:55` (Q194); stops short of what they guard.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), the cellar and the balcony, `p3/13:45-57`, `p3/13:87-95`
    - **Content:** "The Brun cellar is cut stone, our granite, the oldest work in the oldest house in the Park ... a decade of Saturdays restoring joints in it that did not need restoring ... I used to think it was love, and I have begun to think it was *maintenance*." The back wall opens to the ring; the 1908 balcony: "the only vain thing the old man ever built was the way in."
    - **POV note:** The house's reason is now partly on the page: it is built with a way out (and in). Ruling 30 (the family held it for generations; the great-grandfather built the dock in 1908 and hung the balcony). FS-98; FS-99.
  - Ep 19, the passage's end and the hinge, `p3/18:93-117`; `p3/18:200-206` — heavy
    - **Content:** "My family has a quarry."; the iron door under the lip, "a drain, Clay"; "why a man would spend ten years of Saturdays on his knees with a trowel in a cellar that did not need him. He was not restoring joints. He was keeping a hinge."
    - **POV note:** Still no payoff for "why this house"; the cellar, the passage and the quarry are now one built thing. FS-98; FS-115.
  - Ep 21, the porch, `p3/27:216-221` — medium (payoff, in part)
    - **Content:** "He gave the boy to two people he trusted, and they put him in the other city, in the nineties, in a house on a canal with a dock a great-grandfather had built in 1908 so that there would be a dock when the boy got there."
    - **POV note:** CANON? `p3/27:223` (ruling 98 (7)); "in the nineties" against Clay's seventeen years: Q251 item 5. FS-99; FS-09 (1908).
- **Notes:** Ties to Q36 (do the Bruns live there; the great-grandfather's
  1908 dock and balcony make the house older than "my parents bought the
  house"). Needs a payoff, a never-confirm ruling, or a cut.
- *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); `09:160` now reads "My family has held the house" (ruling 30); the tension with the 1908 dock is gone.*
  Ep 12: the chain's first payoff is on the page (the room). **Not planted (reopen #39):** the cut inference that his father "had taken her [Lamar's folder] out of here" and carried it on May 9 (`p2/19:152-162`).

### FS-17 The dam: older than the wall; "it knows something"

- **Payoff:** none planned — orphan pending Q38. Canon gives the dam only
  as the meeting place (`bible/world.md:154`).
- **Payoff content:** who cut the dam and the vault corridor; what the dam
  "knows".
- **Plants:**
  - Ep 3, The Dam, `10:83-103` — heavy
    - **Content:** the dam's tool marks "I have seen in one other place in
      my life ... a corridor under Flat Rock"; "somebody cut a dam before
      somebody built a wall."
    - **POV note:** told to no one; CANON?-flagged.
  - Ep 3, The Dam, `10:168-203, 218-234` — heavy
    - **Content:** "It sounds like it knows something." "It does." "Then
      we'd better stay until it tells us." Years later: "Has it told you
      yet?" "Some of it. ... It told me I was going to sit here with you."
    - **POV note:** Dec 2002 Clay hears it as romance. Nov 2003 "I have
      never once ... told anyone what she said."
  - Ep 3, The Red Hills, `11:215-221` — medium
    - **Content:** "Who made us." "Whoever makes things. Ask the dam."
    - **POV note:** "I am underlining these in November and I did not
      underline them in December."
  - Ep 9, the Rock Cafe, `p2/06:168-184` — heavy (the one-builder claim)
    - **Content:** "They are the dam's ... whoever cut the dam cut the back of the Rock Cafe, and the corridor under Flat Rock, and I have now put my hand on all three inside of eight days, and I did not tell her"; "That is the fucking pattern, brother ... I went."
    - **POV note:** CANON?-flagged per the #28 reopen (`p2/06:184`; Q135): Clay's inference from tool marks (`10:82-99`; `08:115-117`). Told to no one. The "eight days" holds (Dec 2 to Dec 9 is seven). FS-47.
- **Notes:** Links FS-08 (wall) and FS-12 (iron).

### FS-18 The Artare Suite: "you are going to need this room"

- **Payoff:** the Suite gets weight on Mon Dec 9 ("they sleep in the
  Artare Suite", `characters/lamar-artare.md:234-238`) and in the Dec 7
  letter (`plot/part-1-week-spine.md:250-255`) — planned; the Dec 9 night is drafted (`p2/08:29-83`). Date conflict:
  `notes/inconsistencies.md § Lamar's letter timing` has the letter found
  Thu Dec 12. — drafted Ep 12 (`p2/17:66-181`): the letter is found pinned inside the east room's wardrobe door; the date is *Saturday* (ruling 31)
- **Payoff content:** Clay sleeps or stays in Lamar's named room; the
  letter.
- **Plants:**
  - Ep 3, The Suite, `12:13-21` — heavy
    - **Content:** "you are going to need this room before the month is
      out, and I would rather you walked into it with me on a good night."
    - **POV note:** Nov 2003 forward-hint in the permitted register
      (`notes/inconsistencies.md § Forward-hint register`).
  - Ep 3, The Suite, `12:78-96` — medium
    - **Content:** the head turn toward the Suite's hall (also FS-01).
  - Ep 7, the walk, `27:72-76` — subtle
    - **Content:** "a girl in my bed for three years whose family was a name on a boat and a suite in my house."
    - **POV note:** the Suite named in passing as the one thing Lamar has in the house; the letter is written there this night (ruling 31; off-page).
  - Ep 9, the landing and the east room, `p2/08:29-83` — payoff, drafted (the Dec 9 night; "walked into it with me on a good night")
    - **Content:** "She went right"; "It has my name on it ... I want to sleep in the room they made me, Clay. One night. Before —"; "I am going to give it to you once, plainly, because you are going to be in it again and I would rather you knew it on a good night" (echoing `12:13-21`); the east room, the lake-side window, the blue quilt, the writing table and lamp, the empty wardrobe; "The lamp was on the other side of the table from where it had always been ... I moved it back."
    - **POV note:** the Ep 3 promise is kept. The letter is not on the page (ruling 31: written Dec 7, found Dec 12); the moved lamp is residue. FS-50.
  - Ep 10, the east room, `p2/09:20-24`; `p2/12:208-222` — subtle
    - **Content:** "I had never woken in the east room. The sun comes straight in off the open lake on that side and there is nothing to close against it"; at night "We went right. The east room", "the room they made her", the quilt not turned down.
    - **POV note:** the Suite is now where he sleeps; the wardrobe and the lamp (FS-50) are not mentioned. Q143 (compass).
  - Ep 12, the east room, `p2/17:66-99` — payoff, drafted
    - **Content:** "The east room. Grey in the window, the lake flat; the quilt still turned back on one side from the morning before ... The lamp on the wrong side of the table"; Rachel opens the left-hand wardrobe door; an envelope pinned inside at "the height of a tall woman's eye".
    - **POV note:** The room Lamar was given "for a good night" (Ep 3 `12:13-21`) is where the letter waited, unseen on the Dec 9 and Dec 10 nights; Clay, who "walked into it with me on a good night", is the reader. CANON?-flagged `p2/17:89` (Q167). The planting is never shown (ruling 1).
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/11:54-67`; `p3/13:152-158`
    - **Content:** Rachel puts Sophie in the Suite ("You're in the east room. With me."); the room "with Lamar's name painted on the door"; Sophie taken from its door under "the name my mother painted green", her bag left on its floor.
    - **POV note:** "I thought, in words, *of course*" (`p3/11:65-67`). The Suite as Lamar's room; ruling 94 C accepted the rooming. FS-26.
- **Notes:** The spine's open call is resolved toward the bedroom
  (`12:100`; Q47).

### FS-19 Lamar "chose him" / the turn

- **Payoff:** Fri Dec 13 (the confession; the on-page death) — planned
  (`plot/part-1-week-spine.md:218-226`: "the day she chose him, the day she
  named what love had done to her"). — **Ep 13 drafted in part** (Fri Dec 13): "I was sent here. I was not sent for you ... I can't live with you knowing it" (`p2/23:118-124`); the page does not say she chose him, and Hark's line Four ("sent a girl onto this water three years ago to look for something that was not you", `p2/24:84-86`) confirms the sending, not the turn.
- **Payoff content:** Lamar's allegiance moves from ETA to Clay.
- **Plants:**
  - Ep 3, The Red Hills, `11:238-269` — heavy
    - **Content:** "Yes. It changes what you are ... Something in me that
      was pointed one way is pointed another way, and I didn't do it, and
      you didn't do it on purpose."
    - **POV note:** love, to Dec-2002 Clay.
  - Ep 3, The Quarry, `10:276-287` — medium
    - **Content:** "If I could keep one day of all of them".
  - Ep 6, the far rock, `24:118-155` — heavy (same lines as FS-01's Ep 6 plant)
    - **Content:** "You're good, Clay. You were always good." "You're drunk." "A little."
      "Go to bed, Mr. President."
    - **POV note:** the unspoken peak; the "were always" is past tense. A drafter
      paying off Dec 13 should echo "Here" and "always good".
  - Ep 7, the Club dock, `26:86-93`; the bed, `25:112-174` — subtle
    - **Content:** "Alright", to herself, "the way you take in a thing you mean to keep"; "Zip me"; her thumb on the old hem (`25:183-185`): the goodbye without saying it (spine drafting note), continued from Dec 6.
    - **POV note:** unread; Dec-2002 Clay thinks nerves.
  - Ep 13, the confession, `p2/23:118-124`; Hark's line Four, `p2/24:84-86` — payoff in part
    - **Content:** "I was sent here. I was not sent for you." / "I can't live with you knowing it"; Hark: "what sent a girl onto this water three years ago to look for something that was not you."
    - **POV note:** the turn is Lamar's words, not Clay's reading.
- **Notes:** Same lines as FS-01 viewed from the payoff end. A drafter
  paying off Dec 13 should echo "pointed one way ... another way".

### FS-20 Lamar's "before" and her age

- **Payoff:** none planned — orphan pending Q44.
- **Payoff content:** what Lamar's "before" the water was, and her
  stated age. Canon: born 1756 (`characters/lamar-artare.md:4`).
- **Plants:**
  - Ep 2, Fon Brun, `05:163` — medium
    - **Content:** Vance: on the water since fourteen with no "before".
  - Ep 3, Morning, `09:51-57` — medium
    - **Content:** "I want it before —" (stopped).
  - Ep 3, The Dam, `10:231-235` — medium
    - **Content:** "I was not in a place in my life where I believed things
      like that"; the age, "eighteen", with a pause.
    - **POV note:** Clay's own dates (fourteen in 1999) make her seventeen
      now (Q44).
  - Ep 5, Porch, `20:255-260`; `19:13-19` — medium
    - **Content:** Sophie: "Because you're the one who'd find the pine. I needed
      to know if I was right about that. *Before*." "Before what?" "Go home,
      Clay."
    - **POV note:** a second girl's "before" in a week; an echo of Lamar's "I
      want it before —" (`09:51-57`). Clay does not set them side by side on
      the page. Payoff: not scheduled for Sophie's.
  - Ep 9, the dock, the landing, `p2/05:227-236`; `p2/08:41-53` — medium
    - **Content:** "On Tuesday I counted four places where she stopped short ... *Before. Eighteen. Some experience. I am.* ... On Monday ... she did not stop short once"; then at the Suite door, "One night. Before —", "that is the one time all day she did"; Flag: *before. The same word she stopped on Tuesday morning* (`09:53`).
    - **POV note:** "Eighteen" appears only as one of Tuesday's recalled stops (`p2/05:231`); she says eighteen and is seventeen, the pause her tell (ruling 36), and she is not asked her age on Dec 9. Internal tension: `p2/05:232-235` says she did not stop short from half past four "until she slept", `p2/08:47-49` has the one stop before she sleeps; Q142.
- **Notes:** `12:141` lists *Before* and *Eighteen* as two of the four
  stopped sentences.
- *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); the stated age is now *seventeen* (`10:274-278 [cut in voice pass]`), consistent with fourteen in 1999; read "eighteen" above as seventeen.*
- *Corrected again 2026-12-10 per ruling 36: the prose was restored to "the pause before *eighteen*" (`10:274-278 [cut in voice pass]`); she says eighteen, her age is seventeen, and the pause is her tell. The Q81 note above that the prose says seventeen is superseded.*

### FS-21 The Radio Room's shaped static (Week 1 distress-fragment plant)

- **Payoff:** Season 3 archive and the Week 3 spine's golf-ball and
  radio-static plants (ruling 23; ruling 27; `bible/melancholia.md:46-64`) —
  planned
- **Payoff content:** the Machine's long-filed shaped static is a final
  transmission from Melancholia (fragments in `bible/melancholia.md:46-64`,
  incl. "The girl is through").
- **Plants:**
  - Ep 4, Captive Mind, `15:42-56` — medium
    - **Content:** the Radio Room has caught, three nights running at the same
      hour, "a carrier, then a pattern in the static, then nothing"; no
      words; the boy on shift wrote a description; Shin read it; filed "the
      way the Machine has filed shaped static since there was a Radio Room".
      Clay: "I am not going to describe the shape for you ... I do not want
      you hearing a word in a thing that had none."
    - **POV note:** Static only, no fragment, per the lead's note. Flagged
      CANON? (`15:56`); Q52. Clay: "nobody has ever asked who we are
      listening for. I am asking. Not tonight." (`15:53-54`).
- **Notes:** The golf-ball dock ritual (`bible/macro.md:195-198`) is a
  separate plant, owed in Ep 6 or Ep 7 (ruling 27). The static is placed on
  Dec 4 only; the nights are Dec 2, 3 and 4.
  Ep 6: the golf-ball plant is made (`22:135-228`; FS-34).

### FS-22 The Abyss: "Where did I get the word"

- **Payoff:** Fri Dec 13 (Clay sees Van Buuren once; the Abyss's original
  namesake in BC, `bible/factions.md:120-145`) — planned; the origin of the
  *word* is unscheduled — Ep 13 (Fri Dec 13): Hark says "Born Curious" (`p2/24:74-77`) and the grey man is seen once (`p2/22:133-146`); the Abyss is not named on the page and the origin of the *word* (Ep 2) is unpaid.
- **Payoff content:** Clay's present-day Abyss shares its name with BC's
  original Abyss (Andrew Copeland's team); he "reached for a name" and does
  not know why.
- **Plants:**
  - Ep 4, Captive Mind, `15:158-162` — medium
    - **Content:** "I do not know why I called it that. The word was in my
      head ... as though it had been left out for me, and I have wondered
      since where I got it." (Flag: *the Abyss. Where did I get the word.*)
    - **POV note:** Nov 2003 wondering; Dec 2002 Clay has no reading.
  - Ep 4, Captive Mind, `15:164-182` — medium
    - **Content:** the Abyss is five people, paid by a hidden route, "the
      only thing in my life I have ever kept from Lamar".
    - **POV note:** CANON?-flagged (`15:164`); Q53.
  - Ep 11, the agenda, `p2/14:116-117` — subtle
    - **Content:** "Huron out since eleven the night before with three of the Abyss and nothing."
    - **POV note:** the Abyss is searching for Pete; nothing found.
- **Notes:** The word's source is unplanned in `plot/`; it needs a payoff, a
  never-confirm ruling, or a cut.

### FS-23 The ARTARE folder: when it opens

- **Payoff:** Week 3, after she is gone (`plot/part-2-week-spine.md:1299-1306`,
  Q-W2 option (a), spine lean) — planned — **Dec 15 drafted**; **Dec 16 drafted** (`p3/05:189-193`, `p3/09:241-244`): the folder is hidden under the dinghy's stern floorboards and the boat is left adrift (ruling 60 accepted; ruling 98 (1): never recovered) (`p3/04:279-340`; Q15.3 (a); ruling 97 (a)) Ep 21 fold: the folder is "under the floorboards of a boat I never got back, with her name on the tab, that I read on the fifteenth and still do not understand" (`p3/27:45-349`; rulings 97 (a), 98 (1)); its meaning is not given.
- **Payoff content:** what Van Buuren's folder on "Artare" holds.
- **Plants:**
  - Ep 4, Tech Room, `15:216-265` — heavy
    - **Content:** manila, soft-edged, half an inch of paper, a doubled grey
      rubber band, *ARTARE*; the thumb stops under the band; the nose to the
      edge: "Paper *about*"; the back pocket of his father's school bag,
      behind the chemistry book.
    - **POV note:** Also FS-01 and FS-10. Clay does not know the contents.
  - Ep 4, Tech Room, `15:269-297` — heavy
    - **Content:** the list of what he did not do; "I did not take it out
      Thursday, when she was gone all day"; "She had told me on Sunday to
      wait until I was ready. I was not ready ... So I waited." Nov 2003:
      eleven months to find a word for himself.
    - **POV note:** states Dec 5 ahead of Ep 5 (`15:276-278`): permitted
      forward hint, `notes/inconsistencies.md § Forward-hint register`.
  - Ep 4, Boat and house, `16:170-174`; `16:235-242` — medium
    - **Content:** the folder between his boots with "the name she was asking
      about on the tab"; "the only person on that boat who knew what was in
      my bag was me, and I did not know either"; the bag on the chair "six
      feet away and her name in it".
  - Ep 5, Vestavia and the mountain, `17:144-148`; `18:10-19`; `20:284` —
    medium
    - **Content:** "a folder in it that said *ARTARE*, in a room with a man in it
      who was on the same list"; he takes the bag off his shoulder, puts it on
      the table, "looked at it", picks it up and carries it "up a mountain to
      another girl's window, and I did not open it there either"; at the end
      "I put the bag on the chair. I did not open it."
    - **POV note:** the Ep 4 forward hint (`15:276-278`) is kept: not opened on
      Thursday.
  - Ep 6, the kitchen and the island, `21:25-28`; `24:107-109` — medium
    - **Content:** "I put the bag on the kitchen table and did not open it and took it with me
      to school, because the other choice was to leave it in the house and I had stopped
      liking the house with things in it I had not read"; at the island, "a folder in a bag on
      a chair at home that I had not opened".
    - **POV note:** the folder stays shut; the bag goes to school and home.
  - Ep 7, the kitchen and Flat Rock, `25:42-44`; `25:96-102` — subtle
    - **Content:** "The bag on the kitchen chair with the folder still in it, which I looked at and did not touch, for the fourth day"; at Flat Rock "a boy with a bag he will not open and a door under a mountain he will not go back to".
    - **POV note:** the folder stays unopened on the day.
  - Ep 8, the house, `p2/03:7-15`; `p2/04:21-29` — medium
    - **Content:** "the bag was on the chair where it had been since Wednesday with the papers in it I had not opened, and I looked at the bag the way you look at a bag"; that night moved by the strap to the floor under the
      window so her coat can have the chair: "I am recording that. It is a bag on a floor."
    - **POV note:** the folder stays shut; the bag moves because Lamar's coat needs the chair. ECHO `p2/03:16` holds against Ep 4 (`15:215-297`). "Since Wednesday" is loose (Q110).
  - Ep 9, the dark room, `p2/08:85-107` — medium
    - **Content:** "The bag on the floor under the window ... with the folder in the back pocket behind the chemistry book, with her name on the tab, unopened since Wednesday"; "One from a hand I know and have never seen attached to a wrist ... One I had never been able to open"; he chooses the ring.
    - **POV note:** the folder stays shut on the fifth day; ECHO `p2/08:109` holds against `15:215-263`. "A hand I know" echoes `15:175-182` (Van Buuren's block capitals).
  - Ep 11, the vault corridor and the room over the canal, `p2/15:264-266`; `p2/16:183-188` — subtle
    - **Content:** "a folder with her name on the tab in the back pocket of my father's bag for a week and not opened it"; the Pinker's sentence kept "in the back pocket of a bag, behind a chemistry book, with a grey rubber band around it, for a morning when I could hold a pencil steady."
    - **POV note:** still unopened; the sentence and the folder are now filed together.
  - Ep 12, the room behind the wall, `p2/19:144-165` — medium
    - **Content:** "There was no ARTARE. ... A, and then AURTHUR, and then the box after it was CANOVA. ... I knew where it was. It was in a manila folder with a grey rubber band around it in the back pocket of his school bag behind a chemistry book on the floor of my bedroom over the canal, where it had been since the fourth of December, unopened ... the only copy I knew of had come to me from somebody else's hand." "I did not go upstairs and get it."
    - **POV note:** unopened since Dec 4; the father-carried-it inference is cut (reopen #39); ECHO `p2/19:162` holds against Ep 4 `15:216-263`, `15:261-263`. The sheet gives Week 3's Dec 15 as the opening day; Q60 on whose hand wrote the tab stays open.
  - Ep 15, Clay's room, `p3/04:278-340` — payoff (heavy)
    - **Content:** "Eleven days on the chair by my door and on the floor under the window and back on the chair ... this time it came off"; eleven pages (a school record "from a place I will not write because I do not believe it"; the aluminum boat registered "the June before"; the house leased that June "to a name that was not hers and was not anybody's"; "Money ... enough and no more"; the Junior Board's roll; "back to the summer she tied up under my spillway"); the half sheet THERE IS NO BEFORE. — V.B.; "Not this week".
    - **POV note:** Clay says he can open it because he now knows the hand is Hark's (K-1215-53; Q198; Q209). The folder says what Vance said on Dec 2 and adds nothing the confession did not give in kind; not burned (Rule Number One); back in the bag. Ep 21 27 pays with "the folder he has read and still does not understand" (ruling 97 (a)); ruling 98 (1): the folder goes under the dinghy's stern floorboards Dec 16 (Ep 16 `p3/05:189-191`) and the dinghy is lost.
  - Ep 16, the open channel and the night, `p3/05:177-193`; `p3/07:168-171`; `p3/09:241-244` — plant, then loss (heavy)
    - **Content:** "I took the folder out of the bag and I put it under the floorboards at the stern, in the place my father cut for the spare line, flat, with the band on. I put the chemistry book back. I buckled the bag. I do not know why I did that either. It is the only thing in the whole day I did that I am sure was right."; in the cell "a folder under the floorboards of a dead boat that said THERE IS NO BEFORE"; at night "The folder under the floorboards of a boat I will never see again, in the middle of the widest water on the lake".
    - **POV note:** ruling 60: the object is accepted as drafted and logged. The dinghy is left dead in the open channel; the bag and its book go with Clay under the hood and are not placed again. Ruling 98 (1): never recovered; Ep 21 `27:268` reads "a folder under the floorboards of a boat I never got back, with her name on the tab, that I read on the fifteenth and still do not understand".
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/10:22-27`; `p3/11:259-264`
    - **Content:** "the little boat is at the bottom of the lake or in somebody else's boathouse with a folder under her boards" (`p3/10:24-26`); "the open channel, dead, Monday" (`p3/11:262-263`); "the slip where the dinghy should have been" (`p3/12:139`).
    - **POV note:** Clay does not say the folder to Sophie; he does not know whether the dinghy is recovered (ruling 98 (1): never). FS-103.
- **Notes:** `15:273-274` quotes "*and her family*" with no source on the
  page: Q60. The bag recurs as a physical object each day through Dec 13 (the
  spine, `plot/part-2-week-spine.md:194-198`).

### FS-24 Rachel looks back at the dark cabin door

- **Payoff:** Sun Dec 8, "Rachel Red Bricks Clay" (`plot/part-2-death-of-the-first-crusade.md:49-58`;
  `characters/rachel-snyder.md:27-28`) — drafted (Ep 8, `p2/01:282-341`; `p2/02:159-346`)
- **Payoff content:** Rachel tells Clay; the third asker becomes the first
  teller.
- **Plants:**
  - Ep 4, Back room, `14:174-191` — medium
    - **Content:** "Your parents had chairs, Clay" and "I'm sorry. I'm not
      sorry. Be careful."
    - **POV note:** Clay: she was "right".
  - Ep 4, Boat, `16:150-178`; `16:198-201` — medium
    - **Content:** "Where's Lamar, Clay?" "Okay."; at her dock she stops, turns,
      looks "not at me, at the dark cabin door".
    - **POV note:** Dec 2002 Clay does not read the look.
  - Ep 6, the dock and the beach, `22:245-268`; `24:178-182` — medium
    - **Content:** Rachel stops in front of Lamar: "Where were you yesterday?" "Here and
      there." "Your here or your there?" Clay: "Rach"; she: "I'm asking her, Clay"; he steps
      between them. On the island: "Clay. Tell him I went with Arc"; she does not look back.
    - **POV note:** Clay: "I did not do it for Lamar. I did it because I did not want to hear
      her answer in front of Rachel Snyder." (Flag: *Rachel asked. I stepped in.*)
  - Ep 8, the kitchen and the Bricks, `p2/01:282-341`; `p2/02:159-346` — payoff
    - **Content:** "Walk with me." / "The Bricks."; the kitchen goes still; she speaks for two miles and he says nothing at the last brick; "Okay." Rachel does not say *killed* (Q8.1 (a)).
    - **POV note:** "the third asker becomes the first teller" is met; Clay refuses it (K-1208-19).
  - Ep 12, the fork, the Suite and the dock, `p2/17:32-99`; `p2/17:203-279`; `p2/18:209-227` — medium
    - **Content:** Rachel sleepwalks to the wardrobe and wakes standing; "She wrote you goodbye on Saturday ... Twice"; "Who's *them*, Clay"; "Not her. *Them.*"; "Go through your parents' things."
    - **POV note:** the sleepwalk is FS-64; the letter's "right about more than you know and wrong about the one thing she is sure of" (`p2/17:128-131`) is about her.
- **Notes:** The sheet calls this "her Dec 8 red-bricking in miniature".

### FS-25 Mr. Panorama: the card and "a man, or there isn't"

- **Payoff:** Fri Dec 13 (Mr. Panorama is Hark, `plot/part-2-week-spine.md:158`;
  `plot/part-2-death-of-the-first-crusade.md:33, 180`) — planned — **Ep 13 drafted** (Fri Dec 13): "I am the card on the table. Yes." (`p2/21:191`); the house at the head of Panorama Cove (`p2/21:191-199`; Q185). — Ep 20 drafted: "the one man every one of them had heard of all their lives and none of them had seen" (`p3/23:198-204`); the flag *the Park does not see Mr. Panorama.* (`p3/23:207-208`). Ep 21 fold: "I did not look for the old man at the gate. I knew where he was, which was everywhere a thousand people had agreed not to see" (`p3/28:81-83`).
- **Payoff content:** the present-day "Mr. Panorama" is Hark, hiding in plain
  sight (`bible/factions.md:309-313`; `characters/hark.md:88-91`).
- **Plants:**
  - Ep 5, The lawn, `17:306-333` — heavy
    - **Content:** "at the far left, past Mrs. Taylor, where an eighth would have
      gone, the table ran on another yard ... and there was no chair, and there
      was a card ... *Panorama.*" Clay knows the name as land: "the cove, the old
      island nobody lands on, a family ... that nobody has seen in my lifetime".
      "But somebody had set a card for one."
    - **POV note:** CANON?-flagged (`17:332`; Q64). Clay: "I am going to ask
      somebody about that tonight, and I already know who."
  - Ep 5, South Cove, `18:50-52` — subtle
    - **Content:** the dock boys guess the maroon window is "a lighthouse, or a
      Pinker post, or the Panorama place, or a dare".
    - **POV note:** Clay lists the guess without comment; canon: Hark built the
      fortress and is Mr. Panorama (`characters/hark.md:88-91`,
      `characters/sophie-laswell.md:186`).
  - Ep 5, The rock porch, `20:85-135` — heavy
    - **Content:** "Who's Mr. Panorama?" "Where did you hear that name *today*?"
      "There's always been a card ... Since before the Board was the Board." "Nobody
      sees him." "There's a family. Old. Older than the five your friend Pete lists
      at fires. There's land ... And there's a man, or there isn't, and if there is
      he's old, and nobody sees him." "Do you?" She does not answer. "Ask me
      something else."
    - **POV note:** Clay: "she did not say no. Underlined. Boxed." The first use
      of "Mr." is Clay's (`20:87`; Q69).
  - Ep 12, the office, `p2/20:219-250` — medium
    - **Content:** "Two men on this water nobody sees. A card at the Board's table with a place and no chair ... *Mr. Panorama* ... And a sheet in my father's hand about a man who did not exist on paper." "I was going to ask him where Mr. Panorama was [Juztin]. I did not know what I would ask Mr. Panorama when I found him." Flag: *Mr. Panorama.* "I am turning it face up." "Friday I am going to find Mr. Panorama."
    - **POV note:** Q12.6 (b), Clay's own leap; no file points him. The "a cove with his name on it" is Panorama Cove (Ep 1 `02:318`). Ep 5 `17:307-332`, `20:82-130` are the card and the porch. The Mr. Panorama = Hark equation is Dec 13 (writer-side) and is not on this page.
- **Notes:** Two heavy plants in one day, as the plot day asks
  (`plot/part-1-whos-the-girl.md:240`, "who Mr. Panorama is"). No later Week 1
  plant is scheduled; Week 2 asks what sends Clay there (`plot/part-2-week-spine.md:906`).
  Hark is not named on Dec 5 and must not be.

### FS-26 Sophie has "seen how things end"

- **Payoff:** (Ep 7 drafted two of the owed items: the Ball held as a point, `26:101-119`; a death "our age" and "unprecedented", `28:107-144`, `28:226`.) The prediction runs Dec 6-12 ("true by the following Thursday",
  `20:190`): the train, the schools open, the Ball held Sat Dec 7, "somebody
  our age will die", "unprecedented" — planned across Ep 6-12 but not yet tied to
  this line. The source of her seeing is Dec 21 (ruling 2, "Who Clay is, from
  Sophie") — planned, unscheduled for this plant. — Ep 12 drafted: "complete" (`p2/18:27-38`): the train, the men at the doors who check nothing, the Ball, the death and "unprecedented", now the train in; Clay: "There is nothing left to add to it" Ep 21 drafted (Sat Dec 21): "I knew every board before he pulled it. I'd seen the boat go down." (`p3/27:155-157`); "You weren't talking about a television show." / "No, Clay. I was never talking about a television show." (`p3/27:164-166`); the cup's "you could always tell from the small ones" recalled (`p3/27:159-160`).
- **Payoff content:** Sophie sees how things end because she has seen them end
  (Melancholia; time asymmetry, `characters/sophie-laswell.md:58`); Eve is
  her adult self (`characters/eve-laswell.md:1-20`).
- **Plants:**
  - Ep 5, Sophie's room, `19:167-185` — medium
    - **Content:** "In a year, when the two of them are standing on the dock in
      the finale and everybody's crying, it'll be because of this cup, and nobody
      will remember the cup. I'll remember the cup." "Because I've seen how things
      end. You can always tell from the small ones. Nobody ever watches the small
      ones."
    - **POV note:** "She was talking about television. I am recording that she was
      talking about television." A dock finale also closes the book
      (`CLAUDE.md`, Dec 22); the echo is ours, not Clay's.
  - Ep 5, The rock porch, `20:185-219` — heavy
    - **Content:** the prediction of the Board's conduct in full; "How do you
      know all that?" "I don't know it. I've just seen how things end. You can
      always tell from the small ones." The same voice as for the cup.
    - **POV note:** Nov 2003: "every word of it was true by the following
      Thursday ... I have decided twice and changed my mind both times"
      (`20:190-191`). Stacked four times in one day (`19:181`, `20:190`, `20:214`,
      `20:257 [cut in voice pass]`; Q67).
  - Ep 6, the Limerock and the cafe, `21:53-60`; `21:159-175` — medium
    - **Content:** the men at the doors who check nothing, "watched ... come true in under
      twelve hours"; the schools open (`21:65`); "They won't."; "You can stop keeping
      score, Clay. It's not a hard show to watch."
    - **POV note:** "who else guessed it"; "I am going to keep a count of her sentences".
      Two of the prediction's items are paid (`20:193-197`).
  - Ep 6, the cafe, `21:249-271` — medium
    - **Content:** "Tomorrow I am [every senior girl in the Park]"; "I won't be at the island
      after. Don't look for me."; "Go win it anyway."
    - **POV note:** the Ball is held (`20:198`): met by her saying she will go.
  - Ep 6, the stadium and the close, `23:201-202`; `24:226-230` — subtle
    - **Content:** the bowl knew "a half second before there was anything to rise for ...
      because a girl in a cafe had told me I could stop keeping score"; "A girl in a cafe
      told me to stop keeping score and I did not."
  - Ep 7, the Club ballroom, `26:132-157`; the walk, `27:83-97` — medium
    - **Content:** Sophie "placed" at her aunt's right hand at the top table; the chin lift ("*You said every senior girl.*"); she walks last, from the top table, the wrong way, and passes within six feet without looking: "She had told me on Friday not to look for her and I had taken it to mean the island."
    - **POV note:** Clay: "I put them in the drawer with the brazier."
  - Ep 7, the boathouse, `28:211-239` — heavy (payoff of the last owed sentence)
    - **Content:** Fisher: "This is unprecedented." Clay: "*They'll say unprecedented. And it won't be that either.* ... I had kept a count of her sentences for two days as though it were a game, and the last one had just been said ... and the count was finished." Flag: "Her word. The last of them."
    - **POV note:** Ruling 61: Fisher's is the first "unprecedented"; Ep 10's Wittle is the second (`11:157-177`). The "it won't be that either" half is left to Dec 13.
  - Ep 10, the hospital corridor, `p2/11:126-185` — heavy (second payoff of *unprecedented*)
    - **Content:** Mr. Wittle: "This is unprecedented ... On a dock, in the Park, under our hand. The Board will be saying so tonight. I wanted you to hear it from me first." Clay: "Joel, I had heard that word twice before he said it" (Fisher, Dec 7; Sophie, Dec 5); "Fisher had been handed the sentence. Wittle said it to me on purpose, as a thing he had decided"; "I wanted her there. Sophie ... I do not know why I have written *wanted*, and I am looking at it ... and I am leaving it."
    - **POV note:** ruling 61: Fisher says it first (`28:225`), Wittle second, and the prose knows it. Sophie's misquote is fixed: *die*, not *hurt* (`p2/11:161-166`; `20:202-204`). The "it won't be that either" half of her sentence is left to Dec 13. The train is the one item still owed (FS-07).
  - Ep 12, the school water and the room, `p2/18:27-38`; `p2/18:191-199`; `p2/19:218-230`; `p2/20:229-231` — medium
    - **Content:** the prediction "complete"; he does not flag *The old way is the only one anybody remembers how to do* (`20:158`); "I wanted her in the stern of the Fon Brun with the blanket around her so badly that I turned round to look ... I am recording that I turned round" (one Nov-2003 touch, ruling 46); in the ROYAL box he draws a box round *the girl* and does not write the name (rulings 37, 70); "A girl on a porch had said that to me a week ago and had looked at the lake when I asked her if *she* did" (the Mr. Panorama card).
    - **POV note:** Clay records oddness as oddness; the box is the shape that points at her. Sophie is never named in Ep 12. Against Ep 5: "reads no names" and "the schools stay open" (`20:196-197`) vs the closed school and the roll-call (Q180 item 10).
  - Ep 13, the long look and "He said you would", `p2/22:186-218`; `p2/24:250-255` — medium (ruling 46)
    - **Content:** "Not fear. Not relief ... neither of the two things in her face that should have been there, and I could not read what was there instead, and I am not going to pretend on this page that I could." / "You came." / "He said you would." / "Who." / "Ask me something else." (reopen #40). And at one a.m.: "she had known the line before I drew it, and ... she had let me draw it myself."
    - **POV note:** the oddness read as oddness (ruling 46); the one Nov-2003 undertow per scene; Hark's "she has known it every day of her life" (`p2/21:234`) carries the foreknowledge, not Clay.
  - Ep 14, the porch line recalled, "Go" and "Good", `p2/26:172-184`; `p2/26:239-249`; `p2/28:177-191` — heavy (ruling 46; ruling 89 (4))
    - **Content:** "*They'll hold the Ball Saturday. They'll make a point of holding the Ball ... They put on the dresses.* She had said *Saturday* on a Thursday a week before ... I understood that a girl on a porch had not predicted a week. She had described a *habit*. The Board does this. It has always done this. You can always tell from the small ones. I did not flag it." Then "Go." (to Rachel, without looking up); "Yes." "Yes." "Good." at three a.m.
    - **POV note:** Oddness read as habit; the speaker is Sophie but is not named in the scene (Q239 item 13). "Good" to a thing Clay did not do is the one sentence "I have not had to turn over." FS-86; FS-128; FS-125.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), the hill, the house and the landing, `p3/10:76-227`; `p3/11:222-226`; `p3/13:152-176`
    - **Content:** Sophie dressed with the bag packed before he asks (`p3/10:76-106`); the chalk wall washed (`p3/10:113-136`); no half-beat on the path, the half-beat given to her own house from the boat, "I've done this before." (`p3/10:180-213`); "she was *checking*" (`p3/11:225`); "Where's your boat ... The other one." (`p3/11:259-264`); on the landing no fight, no word, "not surprise ... the face of a girl watching a boy see a thing she had already seen" (`p3/13:160-176`).
    - **POV note:** Ruling 46: Clay records oddness as oddness; the Nov-2003 undertow touches it once a scene. FS-96; FS-103.
  - Ep 19, the step, `p3/19:91-94`; `p3/20:150-152`; `p3/21:91-94` — medium
    - **Content:** Sophie looks at the hall door "before I was in it": "*there you are*. Not relief. A girl checking a clock."; Bishop "was not surprised ... two people in two days in my house who were not surprised"; "I understood that she was checking again, and that this time I had passed, and I do not know what the test was."
    - **POV note:** Ruling 46: oddness, not foreknowledge; Clay does not read it. FS-88; FS-114.
  - Ep 20, the water and the Fairway, `p3/23:51-62`; `p3/26:84-88`; `p3/26:214-219` — medium
    - **Content:** The half-beat at the wall twice; once she "turned round and looked at me watching her do it" ("the first time she has ever let me see her see me"); on the Fairway "she did not turn to see me see it"; "She knew I knew. She watched me know it ... and did not help" then "Tomorrow."
    - **POV note:** The column is "a page and a half", then "a heading now" (`p3/26:227`). FS-128; FS-114.
  - Ep 21, the porch, `p3/27:147-166` — heavy (payoff)
    - **Content:** "Because a man wanted it to ... I knew every board before he pulled it. I'd seen the boat go down." / "You weren't talking about a television show." / "No, Clay. I was never talking about a television show."
    - **POV note:** The Dec 5 prediction was foreknowledge of a fall she had watched (ruling 46 holds for the pages before Dec 21).
- **Notes:** (Ep 7 folded 2026-12-10: of the items still owed at the Ep 6 count, "somebody our age will die" and "unprecedented" are paid on the page at `28:107-144`, `28:226` and the Ball is held "as a point" (`26:101-119`); the train "in the dark" and "protected" with no names read remain owed or unrecorded, Q93.) Ep 6-12 must honor: the train in at night through Tuxedo; Pinkers
  hold the Park; "protected" and no names read; men at doors who check nothing;
  the schools stay open; the Ball is held on Sat Dec 7 "as a point"; somebody
  Clay's age dies and the word is "unprecedented" (Arcadia, Dec 7; a sophomore).
  Ep 6: two of the seven prediction items are now paid (men at the doors who check nothing,
  `21:36-52`; the schools open, `21:65`) and one is set (the Ball, "Tomorrow I am"). Still
  owed: the train "in the dark", "protected" and no names, "somebody our age will die",
  "unprecedented" (`20:190-204`). Foreknowledge beats, Ep 6 by this ledger: `21:53-60`,
  `21:75-77 [cut in voice pass]`, `21:166-172`, `21:261-271`, `23:203`, `24:229-230`. The story editor
  (review #18) counts eight across Ep 5-6; ruling 46 trims the stack in the register pass:
  Sophie knows everything and holds back, Clay records oddness as oddness, the Nov-2003
  undertow touches it at most once per scene (Q67).

### FS-27 The warm things: the door, the glass, the floor

- **Payoff:** none planned — orphan. The drafter's sheet offers
  `bible/coherence.md:143` (the fortress as "tuning chamber"; Q73). Ep 21 fold: the machine "hand-warm" (`p3/29:75-77`); the second face "the temperature of a hand" (`p3/29:118-120`); the corridor "warmer" (`p3/29:49-50`).
- **Plants:**
  - Ep 2, The vault corridor, `08:83, 116-117` and the door "the
    temperature of a hand" (K-1202-13) — medium
  - Ep 5, The ledge and Sophie's room, `18:175`; `19:42-45` — heavy
    - **Content:** the glass is warm: "the second warm thing in a week that
      should have been cold. I am counting. (Flag: *the door under Flat Rock was
      the temperature of a hand. The glass on the hill was warm.*)"; "Take your
      boots off. The floor's warm ... Everything on that hill was warm that
      should not have been."
    - **POV note:** Clay is counting, as he counted iron (FS-12); no line drawn.
      The porch door lets in "the cold" (`19:224`).
  - Ep 6, the cafe and the dock, `21:145-146`; `24:213-215` — subtle
    - **Content:** Clay files "the warm floor" among his flags; the coals Pete banked are "still
      warm under their two splits" at twenty past one.
    - **POV note:** an ordinary warm; not counted. No new warm thing in the Ep 5 sense.
  - Ep 9, the Rock Cafe, `p2/06:80-108` — heavy
    - **Content:** the pipe in the back wall; the water "warm. Not hot ... The temperature of a hand"; "I had put my palm flat on a door under Flat Rock eight days before and it had been the same temperature, and I had stood on the Step a week before that with the Cup breathing iron up at me ... it is all the same water, warm, coming out of the rock in a place where water has no business being warm in December." Flag: *warm water out of the rock. The Cup. The door. The Rock. The column has four in it ... where it would go is under the whole Park.*
    - **POV note:** the first warm thing since Sophie's room (the glass, the floor) and the first named water: but the flag names three and says four, the dam was not warm (`10:82-99`), and Sophie's glass and floor (the Ep 5 count of two) are omitted: Q139. The day arithmetic is loose ("eight days" is Dec 1, the door is Dec 2). CANON?-flagged (`p2/06:108`; Q133). FS-47.
  - Ep 11, the Basement stairs and the vault corridor, `p2/14:261-264`; `p2/15:25-54`; `p2/15:137-138` — heavy
    - **Content:** "it isn't hot, it's the same as it always is, hand-warm. It hums"; a hundred chalked squares, all *H*; "hand-warm, Joel, the whole of it; I could feel it on my face from the threshold the way you feel a stove across a kitchen."
    - **POV note:** the door's warmth is the machine's: Dec 11 gives the thing the warm place is. Sophie's glass and floor and the Rock Cafe's pipe (Ep 5, Ep 9) are not recalled. FS-58.
  - Ep 13, the chair, `p2/24:199-208`; the catch *right*, `p2/22:228-240` — medium
    - **Content:** "it was *right*, the way a line is right when the stone sits true"; "the only warm thing in the room besides the fire"; flag *the chair* "with *wanted* and *right*. Three now ... a different kind of not-drawing from the other kind."
    - **POV note:** the catches are Clay's; he draws nothing between them (ruling 46). FS-26.
  - Ep 14, the warm things, `p2/26:119-120`; `p2/28:115-125` — medium
    - **Content:** "It's hand-warm and it's shut and it does not care" (Evan, the door); "The warmth came off it onto the side of my face the way a stove's does"; the floor "the same dark metal as the door ... on the warm metal floor"; Rachel in stockings, "I am putting it where I put *Rachel's hand on my wrist*." And the coffee: "the last ordinary thing in the house" (`p2/25:46-48`).
    - **POV note:** The warms list adds the machine's face and the metal floor; Rachel's stockinged walk joins her wrist (Ep 11) as a thing not understood. FS-58.
  - Ep 19, the ring at the iron, `p3/18:212-214` — medium
    - **Content:** "I got it out from under my shirt on its chain. It was warm. It is always warm now; I have stopped flagging that."
    - **POV note:** Against "cold the way the ring is cold" (`p3/21:63`) and Dec 20 (`p3/26:163`): the ring's temperature is warm at doors, cold against Sophie's hands; Q234.
- **Notes:** The warms are a second counted list beside the iron list. Needs a
  payoff, a never-confirm ruling, or a cut.
  Ep 9: the Rock Cafe's pipe adds a third warm place (the door, Sophie's glass and floor, the Rock) and the Cup's thermal water as a fourth, in a column of *water*; the Ep 5 count of "two warm things" (`18:175`) is not recalled. Q139.

### FS-28 Sophie's chain at her throat

- **Payoff:** Not scheduled in Book 1. Canon: she wears a ring on a chain that
  matches Clay's (`characters/sophie-laswell.md:178`); the nearest ring beat is
  the deepest door, Sat Dec 21 (ruling 3) — planned only by canon. Ep 21 drafted (Dec 21): her hand "came up to her own chain through her coat and stopped there, flat" as the ring moves (`p3/29:143-145`); "I have never once asked her about the ring she wears and I am never going to have to" (`p3/29:145-147`); Sophie's ring was first mentioned at Ep 19 `p3/22:121-124` (ruling 105).
- **Payoff content:** the chain carries the matching ring.
- **Plants:**
  - Ep 5, Sophie's room, `19:27-28` — medium
    - **Content:** "a chain at her throat, thin, gold, going down under the
      sweater to something I could not see."
    - **POV note:** Clay does not set it beside his own chain; the ring is not
      named on the page (FS-03).
  - Ep 5, The porch door, `20:237-238` — subtle
    - **Content:** "the chain at her throat going down under the sweater."
  - Ep 6, the cafe, `21:118-120`; `21:265` — subtle
    - **Content:** "the chain at her throat going down into the sweater"; "buttoned the coat
      to the throat".
    - **POV note:** Clay does not set it beside his own chain.
  - Ep 7, the Club ballroom, `26:141-144` — subtle
    - **Content:** Sophie in white "with the chain at her throat going down into the dress".
    - **POV note:** no ring named; Clay does not connect it.
  - Ep 19, the night hall, `p3/22:122-123` — medium
    - **Content:** "the ring on its chain under my shirt and hers under her coat"
    - **POV note:** First on-page naming of a *ring* on Sophie's chain (earlier plants say only "the chain at her throat"); Q234. The ring beat is Dec 21 (ruling 3).
  - Ep 21, the second face and the dock, `p3/29:141-147`; `p3/30:241-251` — medium
    - **Content:** Her hand to her own chain through her coat; "the ring she wears"; on the dock "she watched the ring go all the way out until the water was glass" (the other ring: the ripple, Ep 15).
    - **POV note:** The page never says what the chain holds beyond "her own chain"; FS-03; FS-32.
- **Notes:** No ring is named on the Dec 5 page; the word occurs only as the
  mooring ring and the wall's shape "like a ring".

### FS-29 1913: "one death"

- **Payoff:** none planned in `plot/` — orphan thread. `notes/inconsistencies.md:836`
  says "keep as a thread, develop later"; the bible gives only a numerology note
  (`bible/alignment-framework/vocabulary.md:124`).
- **Plants:**
  - Ep 5, Vestavia, `17:209-222` — heavy
    - **Content:** "1913," I said ... "The only time outside law ever stood in the
      Park. A few months. One death." "We have done this before."
    - **POV note:** the first appearance of 1913 in the drafted text (Q71).
  - Ep 5, Vestavia, `17:226-241` — heavy
    - **Content:** "Either the Board of 1913 was a different animal ... or 1913
      was not one death. Or this is not five." Flag: *1913. One death.
      Underlined until the paper gives.*
    - **POV note:** held open; "I am not putting a later knowing in the mouth of
      the boy in the one chair" (`17:235-237`).
- **Notes:** The bible's `22-travelers.md:43` gives Lucy Thrash (1913 AD) as a
  traveler; nothing on the page ties it. Needs a payoff, a never-confirm ruling,
  or a cut.

### FS-30 Eve Laswell: the question, the lavender, "two women who knew my answer"

- **Payoff:** Sat Dec 21, the back patio (Sophie tells Clay Eve is her future
  self, `characters/eve-laswell.md:41-44`) — planned (canon) Corrected 2026-12-10 per Ep 21 fold: the Dec 21 line is drafted in part, not as planned: "Eve is my aunt. She's a great many things. That one is true, and the rest is hers to tell you, and I'm not going to" (`p3/27:186-191`; 21-D (B)); Eve is on the Board's dock at the Walk (`p3/28:77-79`). That she is Sophie's future self is not on the page.
- **Payoff content:** Eve is Sophie's adult self, on the Board to steer it.
- **Plants:**
  - Ep 5, Vestavia, `17:104-115` — medium
    - **Content:** "a woman I did not understand on Thursday ... the only person
      at the table who looked *amused*, in the way a person is amused who has read
      the last page"; the lavender.
    - **POV note:** "I am going to try not to put Friday's understanding or
      anybody's on her" (Q80).
  - Ep 5, Vestavia, `17:245-286` — heavy
    - **Content:** "What does the Machine *think*?" "The Machine thinks what the
      Board tells it to think, ma'am." "Of course it does." "she knew my answer
      and asked anyway."
    - **POV note:** no CANON? flag on this passage.
  - Ep 5, Sophie's room, `19:71-77` — medium
    - **Content:** the lavender in the bedroom: "The aunt had been in this room.
      Of course she had; it was her house ... I smelled a Board member in a
      bedroom on a mountain and did not like how the two rooms rhymed."
  - Ep 5, The porch, `20:164-182` — medium
    - **Content:** "She told me. She liked it ... She tells me everything. She's
      my aunt." Clay: "a girl who knew what he'd said at a table".
  - Ep 5, The porch, `20:293-296` — subtle
    - **Content:** "Two women who knew my answer before I gave it."
  - Ep 7, the Club ballroom and the walk, `26:126-130`; `27:75-78`; `27:85-88`; `27:225-229` — medium
    - **Content:** Eve at the center of the top table "in reading glasses ... the only amused person in the room" on Thursday; on the walk she looks at Lamar "a half second longer than the sentence needed, the way she had looked at me on Thursday"; a step behind Sophie "in her reading glasses and her lavender"; her chair is empty and "pushed in" before the drunk's story.
    - **POV note:** no word to Clay. The look at Lamar is new, deniable and not in canon (sheet Q6; Q116). Ruling 64: the look (`27:75-78`) is cut at the final read-through; the page carries it until then.
  - Ep 14, the Ball, `p2/27:76-78`; `p2/27:149-155` — medium
    - **Content:** Eve "beside him in grey, the only person in the room not in black, with one hand at her collar"; she looks at Clay once across the room; "two people in a ballroom who both knew where Sophie Laswell was sleeping did not cross a floor to say so, and ... this was also how it was going to be."
    - **POV note:** Clay's inference from Hark's "Her aunt knows" (`p2/24:152-153`); no word exchanged.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/11:131-153`; `p3/12:165-169`; `p3/13:71-77`, `p3/13:230-232`
    - **Content:** Eve in his mother's chair: "You've brought my niece into a war. I assume you had a reason."; lavender "before I had her face"; "Sit down. You look like a boy who hasn't slept in three days"; proud at the vow, "Not of me"; "He read the names on Sunday."; "Not yet."; into the wall "the way you look at a door in your own house".
    - **POV note:** Q17.2 (a); 21-D (B): Clay does not know she is Sophie's future self. FS-100.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:65-66`; `p3/14:197-203`; `p3/15:266-270`; `p3/17:92-96`, `p3/17:107-109`, `p3/17:287-288`
    - **Content:** "an old woman in a good coat with her glasses folded in her hand" on the shore; glasses on, "the way you look down your own hall at your own lamps", the chair "pulled out furthest"; her face at "Sophie Laswell." "the thing it had done on Tuesday in my mother's chair, and I am not going to name it. I have had a year and I still have not."; "nobody had asked her who she was and nobody did"; up the stairs "without a word to anyone". No line of hers on the page all day.
    - **POV note:** Q18.2 (a); 21-D (B): Clay does not know she is Sophie's future self. FS-106.
  - Ep 19, Valley Hill, `p3/22:21-22` — medium
    - **Content:** "Eve Laswell was at the end of the long table ... and Sophie went to her"
    - **POV note:** Sophie goes to Eve before Clay; no line from Eve. FS-100; FS-106.
  - Ep 21, the porch and the Walk, `p3/27:180-193`; `p3/28:77-79` — heavy
    - **Content:** "a woman at the top of a path who said she was my aunt" / "Eve is my aunt. She's a great many things. That one is true, and the rest is hers to tell you, and I'm not going to ... I'm keeping one thing and it isn't mine to keep." At the Walk Eve nods at the Fon Brun.
    - **POV note:** 21-D (B); "It is the only line in the column with a reason on it" (`p3/27:193`). FS-100; FS-106.
- **Notes:** `characters/eve-laswell.md:40`: "Clay does not register her
  significance." The page keeps him there.
  Ep 6: Eve is not on the page. "Friday's understanding" of her (`17:104`; Q80 item 3) is
  not paid on Dec 6.

### FS-31 "Someone I trust more than the Board"

- **Payoff:** Fri Dec 13 (Hark tells Clay directly, `characters/sophie-laswell.md:201`) —
  planned (canon: she leaves school on Hark's request, `:190`); the day she
  withdrew is Q68's. — **Ep 13 partly drafted** (Fri Dec 13): Hark names the girl and orders her kept (`p2/21:230-237`; `p2/24:145-154`); that he is the "him" Sophie argued with on Thursdays (Ep 6 `21:200-202`) is not said on the page; the only link is Clay's inference at `p2/24:250-255` and Sophie's "He said you would" (`p2/22:205`).
- **Payoff content:** the person is Hark.
- **Plants:**
  - Ep 5, The rock porch, `20:54-81` — heavy
    - **Content:** "I was asked not to be." "By your aunt." "By someone I trust more
      than the Board ... That's not an answer. I know it's not. It's the one I
      have." "Everyone on this lake is in danger. I'm just the one who was told."
    - **POV note:** "By whom, she did not say. I did not ask twice." Q72.
  - Ep 6, the cafe, `21:200-212` — medium
    - **Content:** "And then I was asked not to ... By the same person I told you about. I
      don't argue with him on a Monday. I argued with him on a Thursday." "You came up the
      hill. That answered it."
    - **POV note:** the person is a "him" and unnamed; Clay: "The person she trusts more than
      the Board is a person she can argue with ... I know it narrows something."
- **Notes:** She rejects "your aunt" without a word: Clay does not read it.

### FS-32 Sophie leads the Poinsettias (The Howl)

- **Payoff:** none in Book 1. Canon: Sophie (The Howl) sits at the apex; "Clay
  does not know this in Season 1" (`bible/factions.md:76-92, 312`) — planned for
  Season 3. Ep 21 drafted (Dec 21): "Hers. His, after. The Machine after that, when mine fell and he needed another wall round this one that wasn't stone" (`p3/27:283-288`); "That's why they call me by her name. Not because I'm anything. Because I'm the only one still breathing who heard her do it." (`p3/27:278-281`).
- **Payoff content:** Sophie is the Poinsettias' leader.
- **Plants:**
  - Ep 5, The rock porch, `20:138-170` — medium
    - **Content:** Clay asks "what the Poinsettias thought about the water the way
      I would have asked Rachel" and she answers in the third person: "They think
      what they always think. That it's been handled before ... They think the old
      way is the only one anybody remembers how to do."
    - **POV note:** "He does not know Sophie leads them." Clay's own
      understanding: senior girls, the Ball, "two or five of the fifty"
      (`20:140-150`); "She would walk, or she would not" (`20:147-149`).
  - Ep 7, the Club ballroom and the walk, `26:132-157`; `27:83-132` — medium
    - **Content:** Sophie at the center of the top table, "placed", among eleven old women who "knew to the inch where she was"; she walks last, from the top table, toward the doors and back, Eve behind her; the oldest woman, "known by sight at Mondamin", reads four names "off the air"; Whitney is the second.
    - **POV note:** "He does not know Sophie leads them": Clay puts "the top table" and "the brazier" in one drawer and does not name the Poinsettias on the page. CANON?-flagged (`27:8 [cut in voice pass]`, `27:119`; Q115, Q117, Q128).
  - Ep 21, the porch, `p3/27:271-288` — heavy (payoff)
    - **Content:** Howl drew the city and died in 1807; Sophie "heard her do it" (the humming); the Poinsettias "Hers. His, after"; the Machine built to keep him.
    - **POV note:** CANON? `p3/27:307` (the prophecy, Howl); FS-134 (the mark); Sophie's hum at the dock (`p3/30:241-243`).
- **Notes:** The Poinsettia Ball is Sat Dec 7 (Ep 7). (Ep 7 drafted: `26:101-249`.)

### FS-33 Who watches Clay's boat (the Board's eyes)

- **Payoff:** none planned — orphan.
- **Plants:**
  - Ep 5, Vestavia, `17:191-197` — medium
    - **Content:** Wittle's first ask names "sitting down in his hull past the
      mouth of the Limerock with his running light off"; Clay "did not move".
    - **POV note:** on Wed night "Nobody on the water ... a Board launch grey and
      silent" was not there (`16:109-116`; Q75). How the Board knows is not on
      the page.
  - Ep 5, Vestavia, `17:259-263` — subtle
    - **Content:** Eve knows "six suburbs' worth of boys at a table under a house
      in Flat Rock every Wednesday", "you sit at the end of it and listen".
  - Ep 8, the Snyder dock, `p2/01:112-123` — subtle
    - **Content:** a grey Board launch backing off the end of the dock; "One of them looked at the dinghy, and at me in it, and looked away."
    - **POV note:** the Board sees Clay's boat on the morning after; no inference drawn.
  - Ep 10, the midnight run, `p2/12:189-192` — subtle
    - **Content:** "on the water after dark against a Board president's word to my face ... There were men on the Park's docks. None of them stopped us."
    - **POV note:** the Board sees and does not stop the President of the Machine; no inference drawn. Q140.
  - Ep 11, the docks, `p2/15:282-285`; `p2/16:7-10` — medium
    - **Content:** "The Board's had men on the Park's docks since last night"; a Board man saw the small boat at 4:45; "the Park had men on every dock I passed and not one of them stopped us, and I knew now why they did not."
    - **POV note:** Clay is escorted by Pinkers; the Board's eyes are on the water and are not on Clay's boat.
  - Ep 12, the docks, `p2/18:16-25`; `p2/20:12-13`; `p2/20:129-130` — subtle
    - **Content:** a man in a long coat at the foot of the Snyder dock, a Pinkerton at every Board dock, "standing the way a post stands"; Page behind the Fon Brun "not asked, not refused".
    - **POV note:** the Board's eyes on Clay's boat are now everywhere; they "did not check anything".
- **Notes:** Ties to the Board's "eyes" ask (`17:199-202`) and the grey launches
  on the Flat Rock shore (K-1204-14).

### FS-34 The golf-ball ritual (ruling 27)

- **Payoff:** Sun Dec 15, the dock (first reprise, `plot/part-3-week-spine.md:213-216`,
  `:314-316`) and Sun Dec 22, the closing dock (`bible/macro.md:195-198`;
  `plot/part-3-forever-in-time.md:146-150`) — planned — **Dec 15 drafted** (`p3/02:87-135`; ruling 72) Sun Dec 22 drafted (Ep 21 `p3/30:185-282`): the bucket, the seven-iron, "Who's hit the school?", "Rule is", Rachel three, Matt, Kennedy "Absolutely not", Page one-handed, Billy "Water" ("He'll do"), Fake rings the basket, Sophie hums and watches the ring go out, Pete "Still here ... Load up", Clay hears his splash; Ep 20's "We will get to it on Sunday" is paid. Corrected 2026-12-10 per Ep 21 fold: "planned" for Dec 22 is drafted.
- **Payoff content:** the rule from Dec 6, carried with grief: balls hit at the school
  that nobody has ever hit.
- **Plants:**
  - Ep 6, Clay's dock, `22:135-228` — heavy (the plant ruling 27 required)
    - **Content:** Pete's rule "every game night since we were fourteen": a green Fairway
      range bucket (Flat Rock), sixty-odd scuffed balls, Pete's late father's wooden-shafted
      seven-iron; "nobody leaves this dock on a game night till somebody's hit the school. We've
      never left. We're still here. Who's up."; Whitney "Water. Next."; Ron "That one's in the
      end zone"; Fake off the iron basket, rang; Kennedy "Absolutely not"; Matt clean and bored;
      Rachel three fast; Lamar "Water" before Pete; Pete "Still here. Alright. Load up."; Clay
      last, unwatched, "I have never once in four years heard the splash".
    - **POV note:** "Nobody had hit the school. Nobody ever has" (`22:142`). CANON?-flagged
      (`22:158`; Q84). Dec-2002 Clay treats it as habit.
  - Ep 15, the dock, `p3/02:87-135` — payoff (heavy), the first reprise
    - **Content:** "Pete's father's seven-iron had been in my boathouse since the sixth, laid across the green range bucket from the Fairway ... every game night since we were fourteen"; the seaward end, "the last hundred yards of our canal and out across a mile and a quarter of black water at the school on its hill, and nobody has ever hit the school"; "It was not a game night. There was no rule that said we had to. Pete was not there to say *who's up*."; Matt forty yards, Rachel "like she meant to kill something", Kennedy no, Clay two, Sophie last: humming, a hundred yards, "watched the ring go all the way out until the water was glass again".
    - **POV note:** Ruling 72 held (Ep 6 `22:137-231`; "Clay's father's irons" is gone). **Not carried:** "Water. Next.", "That one's in the end zone", "Still here ... Load up", Clay last and unwatched, the iron basket, the splash he has never heard (his two balls: "I am not going to tell you where they went"). Sophie, who was not at any earlier fire, hits; she is last. Dec 22 is still open: the splash, Pete on the dock.
  - Ep 20, the boathouse and the Fairway, `p3/24:96-99`; `p3/26:55-60` — medium
    - **Content:** "Pete's father's seven-iron across the bucket where it has been since the sixth. I did not touch it. We will get to it on Sunday."; the Fairway "with a range at the near end where the Park's boys have stolen their buckets for a hundred years".
    - **POV note:** The Dec 22 reprise is promised ("Sunday"); the range is where Ep 6's "green Fairway range bucket" belongs.
  - Ep 21, the Dec 22 dock, `p3/30:185-282` — heavy (payoff)
    - **Content:** The round is played as planted; "On the twenty-second nobody turned toward the boats ... I set my feet the way my father set his, which I have never once done, and I hit it. I watched it ... And then I did the thing I have not done in four years of this. I listened. I heard it."
    - **POV note:** Ep 6's "I have never once in four years heard the splash" (`22:225-227`) is paid; the school stays unhit. FS-130.
- **Notes:** Items the reprises must carry or deliberately drop: the bucket and the seven-iron;
  "Water" and "That one's in the end zone" and "Still here ... Load up"; Clay last after "load
  up"; the splash he has never heard (a payoff on Dec 22 is open: he hears it, or hits the
  school, or neither); the iron basket. Dec 15 is without Pete (missing until Dec 16, ruling 42)
  and without Lamar (closed casket), so "Water" first and "Load up" have no owner; the Week 3
  spine has "everyone ... the empty places counted" (`part-3-week-spine.md:213-216`). Dec 22 has
  Pete on the dock (`characters/pete-mart.md`).

### FS-35 Pete is taken (Fri Dec 6, off-page; unnoticed until Tue Dec 10)

- **Payoff:** Tue Dec 10, the gang realizes (`notes/inconsistencies.md § Pete Mart's kidnapping`;
  `characters/pete-mart.md:43-48`) — drafted (`p2/11:208-224`; `p2/12:12-108`; Q10.2 both). Return Mon Dec 16 (ruling 42); the name Andrew
  arrives with him (ruling 39); never on the page (ruling 10) — **drafted** (Pete's account, `p3/09:114-176`; the cell door, `p3/08:12-34`; the name at `p3/09:149`).
- **Payoff content:** Pete Mart was taken at Honey and the Pot by Andrew Copeland, "a man in
  a white suit and bright green tie" per `characters/pete-mart.md:21-23`; the page of Dec 6 has
  nobody notice.
- **Plants:**
  - Ep 6, Clay's dock, `22:231-245`; `22:271-279` — subtle
    - **Content:** Pete banks the fire, two splits across the coals "for the morning"; "He was
      satisfied with the fire ... Pete Mart, on the sixth of December, satisfied with the fire";
      nine counted aboard the pontoon, Pete one.
    - **POV note:** the last complete count (`21:231-244` roll call; `22:271-279`).
  - Ep 6, the stadium, `23:209-216`; `23:255` — medium
    - **Content:** "Pete, on the rail, had both arms up to the towers ... and was not shouting";
      "I do not know why I have that picture so clean. I did not know Friday that I was taking
      it"; "I did not count us going aboard. You do not count at a win."
    - **POV note:** the vantage line is Nov 2003; Dec-2002 Clay does not know.
  - Ep 6, the island, `24:56-82` — heavy
    - **Content:** Pete holds the center fire; "Drink that. Don't ask what's in it"; his hand on
      the back of Clay's neck; "something into her hair that made her stop walking, which is the
      only thing I have ever seen do that".
    - **POV note:** the last on-page sight of Pete. Nothing on the page marks it as one.
  - Ep 6, the island and the pontoon, `24:178-189`; `24:193-204` — heavy
    - **Content:** "Pete stays ... until it is down to a bed ... you do not wait for Pete ... So
      nobody waited for Pete. Nobody ever does"; five home, "Whitney was gone ... Lamar was
      gone", the big fire still going "taller than a man"; Rachel with Arcadia, "Tell him I went
      with Arc".
    - **POV note:** a counting second-watch reader gets nine out, five home plus Rachel plus two
      with the girls' boat, one short (Q86).
  - Ep 6, Clay's dock, `24:213-215` — medium
    - **Content:** "The coals Pete had banked were still warm under their two splits; I put my
      hand over the basket and felt it."
  - Ep 7, the lantern dock and the back of the room, `26:83-84`; `27:149-153` — subtle
    - **Content:** "the way the lantern path makes room for Pete, without looking to see who it was making room for"; Rachel: "He'll be at the dark" / Clay: "He's always at the dark," "because Pete has never once in his life done the Ball and has never once missed what comes after it, and that was the whole of what anyone said about Pete that night."
    - **POV note:** Dec-2002 Clay does not miss him; nobody looks for him in the boathouse crowd (`28:148-207`), where nobody can see anyone's face. Hand-off to Ep 8: assumed gone to a boat (`p2/01:268-273`).
  - Ep 8, the kitchen, the Bricks and the dock, `p2/01:274-278`; `p2/02:260-265`; `p2/03:86-98`; `p2/03:290` — medium
    - **Content:** "I thought he had probably been here at dawn and gone again, the way Pete goes when a thing is too big for his hands ... That is what I thought. I am putting down what I thought."; Rachel: "Pete's giving me
      room. He does that. He knows I can't — he knows me."; Clay: "*he'll be at the dock tonight with grease to the elbow*"; no Pete at the fire, no count ("the four of us"); "I banked the fire the way Pete would have wanted."
    - **POV note:** two mis-explanations, one Clay's and one Rachel's; the dock scene does not count the absence (Q-W3 (a); Q86). Dec-2002 Clay does not know; the vantage line is Rule One ("I am putting down what I thought").
  - Ep 9, Bridgewater, `p2/07:51-52` — subtle
    - **Content:** "I have told you Pete's legend says the whole place is man-made. I have told you I did not laugh."
    - **POV note:** the only mention of Pete on Dec 9, as the legend's teller (`02:120`). Nobody asks for him all day; Clay does not remember Sunday's "at the dock tonight" (`p2/02:265`). Day four of the absence by the calendar (the spine says "day three").
  - Ep 10, the corridor and the count, `p2/11:208-224`; `p2/12:12-82`; `p2/12:86-108` — payoff, drafted (the gang realizes)
    - **Content:** "Where's Pete?" / "Where is Pete."; Matt's "isn't he with —"; Ron's "I haven't seen Pete since Friday" (earphones out); Clay's count Fri-Tue, "Four days"; "Pete has nobody at his house"; "That is the fucking arithmetic"; Rachel's walked lines; Whitney and Ron at the Mart house (dark, boat gone, Friday's coffee in the pot); Clay to Huron, "Pete Mart. Since Friday"; Matt: "the first one up the bank".
    - **POV note:** Q10.2 both. The page says *missing*, never *taken*, never Andrew; Rachel's "Tell him I went with Arc" (`24:178-181`) is not recalled. CANON? for *lives alone* (`p2/12:98`; Q148). Ron's earphones claim: Q149.
  - Ep 11, the Bend and the agenda, `p2/13:98-99`; `p2/14:116-117`; `p2/16:102-103` — subtle
    - **Content:** "Pete was not anywhere"; "Pete Mart, since Friday"; Rachel: "Pete's gone".
    - **POV note:** no new plant; held.
  - Ep 12, the Mourning and the room, `p2/18:115`; `p2/18:219`; `p2/20:108`; `p2/19:103`; `p2/19:260-264` — subtle
    - **Content:** "Pete not anywhere"; "Pete's gone"; "Billy and Dash were on the Pete work with Huron"; the MART box on the shelf; "Pete's legend at my fire on the first".
    - **POV note:** no sighting; the sixth day missing.
  - Ep 13, Huron on Pete and Hark's legend, `p2/23:57`; `p2/21:203-219` — subtle
    - **Content:** "I've been looking for Pete for three days"; Pete's legend line in Hark's mouth, "word for word".
    - **POV note:** nothing found; Pete is not mentioned at the telling. Andrew is not named (ruling 39).
  - Ep 14, Pete at the table, `p2/26:199-211` — medium
    - **Content:** "Pete Mart has been gone eight days and what you brought me on Friday was the Pinkers' word about her, and I'm not sorry you brought it, and I want him found. That's the whole of the Abyss's work until he is. Not her. Not the man on the sheet. Pete." / "Yes sir."
    - **POV note:** The Ep 13 "you found her instead" is cut (ruling 89 (1)); Huron found nobody.
  - Ep 15, the dock and the slope, `p3/01:83-86`; `p3/02:88-92`; `p3/02:148-157` — medium
    - **Content:** "Pete was somewhere. I have told you that and I am going to keep telling you that until it is not true"; his father's seven-iron "had not come back for it"; his stick on the bench since the first, Rachel's two fingers every circuit; "I had him back before the next sunset. I did not know that on the fifteenth."
    - **POV note:** The forward hint states Pete's return as fact (Dec 16; ruling 42); Pete has no funeral. Nobody says his name at the fire "since the tenth".
  - Ep 16, the cell door, the shore and the kitchen, `p3/08:12-34`; `p3/08:221-236`; `p3/09:94-176` — payoff (heavy)
    - **Content:** "You're late, Mr. President." without the smile; "bigger than I remembered him ... thinner in the face ... ten days of beard", eyes that "*check the corners*"; "Socks is walking"; at the tiller "I did not know him"; "Then she did her job"; at the table the island, "White suit ... Bright green tie", "Pete, I need you to come with me ... I'm sorry about the party", "Like the brave ones off the Step", "Where." / "No.", "His name is Andrew Copeland", "the ways of a traveler", ten days, the shore "last night", "*Protect Clay and Sophie.*"
    - **POV note:** 16-A (ruling 10): Andrew never on the page; the name arrives with Pete (ruling 39). Clay reads "Protect Clay and Sophie" as a guard roster and the boy as Pete (FS-91; FS-92). Pete's "last night" (Dec 15) against a Dec 16 breakout (the sheet's Q5): stands (ruling 69). The Ep 15 forward line "before the next sunset" (`p3/02:157`) against a shore "in the dark" and a dock "a little after ten": Q215.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:120-124`; `p3/15:100-111` — medium
    - **Content:** Pete turns every forty steps: "a man who has been walked somewhere before, and is checking whether this is the same"; the jovial face "gone": "a man who had put a thing down somewhere ten days ago and come back for it and found the place empty" (Dec 6-16, Ep 16 `p3/09:130`).
    - **POV note:** "Andrew" is not named (ruling 10); "walked somewhere before" is Clay's reading. FS-91.
- **Notes:** The man in the white suit and green tie is not on the page. Clay must not know until
  Dec 10; Nov-2003 Clay writes what he saw (Rule Number One, `22:122-126 [cut in voice pass]`). Q86 is the volume
  question; Q91 owns what Pete said into Rachel's hair.

### FS-36 The Pinkers count: "they are counting" (Ep 6)

- **Payoff:** none scheduled — orphan. What the Board's men count, and for whom, is not in the
  files read.
- **Payoff content:** the Pinkers on the water and at the gates are counting, not checking.
- **Plants:**
  - Ep 6, the Limerock and the senior dock, `21:36-52` — medium
    - **Content:** two launches, four men on foot; "They did not check anything. Not a bag. Not a
      face."
  - Ep 6, the lake, `23:26-47` — heavy
    - **Content:** a launch's light across every boat "bow to stern" for a count of three;
      "*they are not checking anything. They are counting.* I did not say it. I am saying it
      now." (Flag: "Men who check nothing are not useless. They are doing a different job.")
  - Ep 6, the gates, `23:104-127` — medium
    - **Content:** eight Pinkers read faces "the way a man reads the numbers on houses on a
      street he has been given an address on"; "men off a train learning a town".
  - Ep 6, the island, `24:168-173` — medium
    - **Content:** a launch twice round the island, "bow to stern", the music down; "men who are
      counting a football game had come out to count a party".
    - **POV note:** nobody says it; Pete goes uncounted on the page (FS-35). The link is the
      reader's, not the page's.
  - Ep 7, the Club dock, `26:27-34` — medium
    - **Content:** the Pinkers "two to a door ... taking nothing, reading faces"; a launch off the point with its light "going bow to stern down the line of boats coming in"; "I did not count the men ... I am recording that I chose not to." Flag: "The only night I made that choice."
    - **POV note:** Clay stops counting on the night they are most visible.
  - Ep 10, the Smith dock and the dusk dock, `p2/09:154-173`; `p2/10:47-103` — medium
    - **Content:** Page Pinker on the end piling with her back to the house "the way she had stood on the Snyder dock two days before"; she comes off it before Clay understands the engine; four shots, her brothers after, one hit "something that was not water".
    - **POV note:** "nobody had followed it; there was nothing to follow it in": the Pinkers cannot pursue, Clay does not draw the inference. FS-54.
  - Ep 11, the vault corridor and the dock, `p2/15:201-226`; `p2/15:299-308`; `p2/16:7-30` — medium
    - **Content:** Juztin walks the corridor unheard "with a gun under his coat"; Page on Clay's dock where she can see the way in; the brothers in the boathouse; the Pinkers' launch with no light.
    - **POV note:** the Pinkers now take Clay's order ("Yes sir"). FS-60.
  - Ep 12, the school dock, `p2/18:92-95` — subtle
    - **Content:** "Men in long coats on the school dock. Eleven. I counted. Not Pinkers; the Pinkers stood apart, in their own line, with Page at the end of it, and the two lines did not look at each other." Flag: *two lines of coats that do not look at each other.* "The Board's old hand and the Board's new one."
    - **POV note:** Clay counts the Pinkertons (eleven) and not the Pinkers; "I am going to leave it." Orphan with FS-45.
- **Notes:** FS-07 (the Pinkers), FS-26 (the prediction), FS-33 (the Board's eyes). Needs a
  payoff, a never-confirm ruling, or a cut.

### FS-37 The Red Bricks and the one hole in the wall (Ep 8)

- **Payoff:** none scheduled in the files read — orphan (the custom, the passage and the landing may recur; the Red Bricks appear only on Dec 8 in `plot/part-2-week-spine.md`).
- **Payoff content:** how a footpath crosses a hundred-foot wall; what "red bricked" is for.
- **Plants:**
  - Ep 8, the Bricks, `p2/02:14-73`; `p2/02:90-154` — heavy
    - **Content:** "Everything in Laurel Park is granite ... And then there is one path. And it is brick." "Granite is *found* ... Brick is *made*." "The only thing inside the wall that admits it was built by people." The rules
      (caller on the left; silence until the last brick; nobody stops or turns; what is said stays), "self-enforcing"; the unnamed passage, "one hole" in the whole perimeter.
    - **POV note:** CANON?-flagged (rules `p2/02:71`, verb `p2/02:73`, passage `p2/02:106`; Q98, Q99, Q100). Clay's flags: "the Park's one confession, and it is a path"; "the hole has no name".
  - Ep 8, the last brick, `p2/02:309-360` — medium
    - **Content:** "They end in a line ... as though somebody had said *this far*"; "the path does not make you honest. It only makes you walk."
- **Notes:** FS-08 (the wall), FS-12 (the nose beat). The passage is the largest new world fact in Ep 8 (sheet open question 5); boats cross the wall (Q105) and the wall's stone (Q106) are unreconciled. Needs a payoff, a
  never-confirm ruling, or a cut.

### FS-38 Rachel's "other thing" and Arcadia's "something" (Ep 8)

- **Payoff:** Wed Dec 11 (Dev tells Clay, `characters/supporting.md:13`; the Pinker's accusation, ruling 1: heard and set aside) and Fri Dec 13 (the confession) — planned.
- **Payoff content:** what Arcadia had; the word Rachel will not say.
- **Plants:**
  - Ep 7, the morning and the boathouse, `25:77-85`; `28:134-138`; `28:284-285` — medium
    - **Content:** Arcadia "had looked at me on Sunday as though he knew a thing about me I did not, and had looked down my dock on Friday the same way"; "a boy who had looked at me on my own dock twice like he had a thing to tell me"; "a boy on a floor who had a thing to tell me and told the planks instead."
    - **POV note:** Clay does not yet have Rachel's account (the "something", Friday's words, Dec 8).
  - Ep 8, the Bricks, `p2/02:275-305` — heavy
    - **Content:** Arcadia on Friday: "I've got something. I'm not telling you. I'm telling him. Saturday, after the ball, I'll find him ... he has to hear it from somebody who isn't us"; Rachel: "I am not saying the other thing, I
      will never say the other thing, I am saying she is *hiding* something."
    - **POV note:** CANON?-flagged (`p2/02:301`, Q101). Clay hears it and "shut the shelf" (`p2/02:242-251`).
  - Ep 8, the dock, `p2/03:209-224` — medium
    - **Content:** Lamar's hands on Rachel's arms, three or four unheard words; Rachel's "Thank you" in a voice "I have never heard Rachel Snyder use before or since".
    - **POV note:** the unheard words are a withheld Nov-2003 detail; Clay "did not hear and am not going to guess at" them.
  - Ep 9, the sand, `p2/07:155-172` — subtle
    - **Content:** "Rachel had said, on the last stair of the Bricks, *you are going to go home tonight and she is going to be in your bed and you are not going to look either.* I looked."
    - **POV note:** Clay answers the case without opening it ("There is nothing to flag"); the line is quoted accurately but "last stair" is loose (`p2/02:271-273`, `p2/02:302-304`; Q144).
  - Ep 10, the Smith bank and the corridor, `p2/09:221-226`; `p2/12:137-145` — subtle
    - **Content:** Rachel "did not look at me and she did not look at Lamar" on arriving; "I *told* Clay he was giving me room"; "Okay" "for the third time in three days".
    - **POV note:** her "other thing" is not spoken on the page; the third *okay* is not borne out on the page (Q151 item 4).
  - Ep 11, the kitchen and Clay's table, `p2/14:188-194`; `p2/16:97-106` — medium
    - **Content:** Arcadia "started looking at things" in October; Rachel: "I don't care what she did or didn't do."
    - **POV note:** Rachel does not repeat her case; Dev's words do not say what Arcadia found. FS-59.
  - Ep 12, the SNYDER box, `p2/19:109-118` — subtle
    - **Content:** "Arcadia's birth, with a date, in my mother's hand ... The year the parents — and I am stopping there ... because Rachel has not read it and it is not mine to give you before it is hers."
    - **POV note:** FS-65; Q15 untouched.
- **Notes:** FS-02, FS-24, FS-01. Q8.1 (a) taken (Q102). "He was there" (`p2/02:286-287`) against the spine's earlier-in-the-day killing: Q104.

### FS-39 The name Clay will not write, and "who else in that room caught it" (Ep 8)

- **Payoff:** Fri Dec 13 ("the shape is there, the click is held for Dec 13", `plot/part-2-week-spine.md:822-826`; knowledge.md End of Fri Dec 13: spine) and Sat Dec 21 (who she is, from Sophie) — planned Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21 (who she is, from Sophie) — planned" is drafted (`p3/27:90-385`; K-1221-05 to -20).
- **Payoff content:** Clay learns what "the girl" is and who else knew.
- **Plants:**
  - Ep 7, the back of the room, `27:160-220` — heavy (the spine-mandated source scene)
    - **Content:** the drunk's story ("Eighth grade ... in the fall, nobody knew from where ... one day in ninth she just — fit ... Parties. Nothing. Never once. ... *Laswell*. Sophie Laswell. The one up the hill."); Clay catches "a *shape*", not a fact; "who else in that room caught it"; Eve's and Sophie's chairs empty; Lamar's glass stops.
    - **POV note:** Clay knew the name already (Ep 2 `07:21`); what he catches is his own theory in another mouth (FS-14). Mismatch: "a name in me ... that I have written once tonight" (`28:281-283`) against `26:155`, `27:197` and Ep 8's "I am not writing the name" (Q118).
  - Ep 8, the room, `p2/04:118-128` — medium
    - **Content:** "A name. A drunk had said it Saturday, in the back of a room, in a story about a girl in middle school who never came to parties, and I had caught it the way you catch a dropped glass ... the question ... *who
      else in that room caught it*. I am not writing the name tonight ... It is not hers, and it does not go on the shelf; it goes somewhere I have not built yet."
    - **POV note:** recounted; Ep 7 undrafted (ECHO `p2/04:150 [cut in voice pass]`). Ruling 37: the name is "Sophie Laswell" and he does not yet know what she is. The page withholds the name. (Ep 7 drafted, `27:160-220`; mismatch Q118.)
  - Ep 12, the ROYAL box, `p2/19:218-230` — medium
    - **Content:** "I did not write a name under *the girl*. I had a name. I had had it since Saturday night, when a drunk said it on a walk and I caught it as a shape ... until I do [know what kind of page this is], she is a girl I have known for four years who lets the rest of us talk, and I am going to keep her that." "You will know when I fill it. I will tell you the day."
    - **POV note:** ruling 37 and ruling 70 hold; the name is not written; "I will tell you the day" promises Dec 13.
- **Notes:** Ties to FS-26 (Sophie's foreknowledge), FS-32 (the Ball, the Poinsettias). The spine says Lamar "catches it differently" (`plot/part-1-week-spine.md:410-411`); the page holds only Clay's question.

### FS-40 "Any room in this house but one" (Ep 8)

- **Payoff:** none scheduled — an owed Nov-2003 reveal.
- **Plants:**
  - Ep 8, the room, `p2/04:141-143` — medium
    - **Content:** "I have gone back to that ceiling more than I have gone back to any room in this house but one, and I am not going to tell you which one yet."
    - **POV note:** Nov-2003 Clay. Candidates, my guess and not canon: the Artare Suite (FS-18; the letter is found there Dec 12, ruling 31) or his parents' room. The page does not say.
  - Ep 9, the dark room, `p2/08:100-102` — medium
    - **Content:** "I have gone back into it more than I have gone back into any room in this house but one."
    - **POV note:** the formula of Ep 8 (`p2/04:141-143`) reused for Clay's own room on the ring night; the "one" is still unnamed. The Suite is described once and "you are going to be in it again" (`p2/08:63`), which makes it a candidate for the "one", my guess and not canon.
- **Notes:** Needs a payoff, a never-confirm ruling, or a cut. FS-18.

### FS-41 "The third stroke": Lamar's engine (Ep 8)

- **Payoff:** none scheduled — the drafter's sheet suggests Dec 10 or 11 for Clay to count the strokes; not committed (sheet s2e01 open question 6).
- **Payoff content:** Clay finally counts; what the engine says.
- **Plants:**
  - Ep 8, the Bricks, `p2/02:211-223` — medium
    - **Content:** "Small outboard. She keeps it lean. It catches on the third stroke, every time ... going *out* the mouth of the Limerock ... Not coming home."
  - Ep 8, the dock, `p2/03:150-171` — medium
    - **Content:** "I did not once ... let myself count the strokes. I shut my ears to the third one the way I had shut the shelf on the Bricks." Rachel stops walking to listen.
    - **POV note:** Clay refuses to test Rachel's claim.
- **Notes:** FS-01, FS-24. Needs a payoff, a never-confirm ruling, or a cut. Also in Q108.

### FS-42 The star in one line and the floor's pattern: "I will draw it. Not tonight." (Ep 7)

- **Payoff:** none scheduled in the files read — owed. Clay "will draw it"; the coherence layer pairs it with the wall's shape (FS-08; the drawing promised and not made at `20:35-37`, Q70). Ep 21 fold: not paid: "Not a circle. I have still not drawn it for you." (`p3/27:78-79`); the drawing stays owed to the end of the series (Q70; Q253).
- **Payoff content:** what the figure and the floor's pattern are; Clay draws them.
- **Plants:**
  - Ep 7, the Club ballroom, `26:103-119` — subtle
    - **Content:** "a figure in gilt that I had been looking up at since I was six and never once asked about"; the pale-wood floor "laid in a pattern you do not see when it is full of people and do see when it is not".
  - Ep 7, the first dance, `26:205-219` — heavy
    - **Content:** the gilt square over the center of the floor holds "a star — five points, worked into the coffer in a line that goes in and over and under itself without a break"; "*that is one line*"; Lamar: "Look at me, not the ceiling."
    - **POV note:** CANON?-flagged (`26:210`; `bible/alignment-framework/motifs-visual.md:221`; Q114). Clay reads a figure, not a name; he does not say pentagram.
  - Ep 7, the stopped floor, `26:233-243` — medium
    - **Content:** the dancers still, the pattern "going out from the center under the star in a shape I am not going to try to draw for you tonight. I will draw it. Not tonight." Flag: "Boxed, and the box underlined."
- **Notes:** FS-08, FS-27 (the warm floor); Q70. The floor's pattern is not drawn in Ep 8. Needs a payoff, a never-confirm ruling, or a cut.

### FS-43 The opening chord and Whitney's resting note (Ep 7)

- **Payoff:** none scheduled in the files read — orphan. Whitney's Dec 11 death may carry it; no file says so.
- **Payoff content:** what the chord is and why a room stops for it; why Whitney "always lands there".
- **Plants:**
  - Ep 7, the chord, `26:161-180` — medium
    - **Content:** "one chord, held, on the piano alone ... and the room stops"; Whitney's mouth goes "to the shape of it, the way your hand goes to a rail ... *she always lands there*"; "the note she comes to rest on" when she sings on the canal, known "for ten years without knowing I knew it". Flag: "the drawer for things a room knows before it is told."
    - **POV note:** unflagged texture beyond the flag; `bible/alignment-framework/motifs-visual.md:238` (528 Hz) and `manifestations-in-nevermere.md:386` are not on the page.
  - Ep 7, the chord again, `26:233-235`; `27:252-254` — subtle
    - **Content:** the chord stops the dance, and at midnight a third time ends the Ball.
  - Ep 11, English Lane, `p2/13:196-198`; `p2/13:366-378` — medium
    - **Content:** Whitney sings "the low thing with no words, the thing she does coming up a canal, not for anyone"; "the only thing I have is the singing ... it does not go on a page. It was hers."
    - **POV note:** Whitney's death is on the page; the chord and the resting note (Ep 7) are not named; the singing is the nearest thing to a payoff. Status stays orphan (no ruling).
- **Notes:** The bowl "standing up early" (Ep 6 `23:176-183`; FS-09) is the other entry in the drawer. Needs a payoff, a never-confirm ruling, or a cut.
  Ep 12: Whitney's TAYLOR folder is the one sheet with her name and nothing (`p2/19:120-137`; rulings 64, 83): it is the page the file keeps for her, not a payoff of the resting note. FS-04.

### FS-44 The walk: what the old women look at, and the red thing (Ep 7)

- **Payoff:** none scheduled in the files read for the red thing or what the old women look at. Whitney's death is Dec 11 (FS-04); Sophie's place is Sat Dec 21 (FS-32). Ep 21 fold: "Sophie's place is Sat Dec 21 (FS-32)" is drafted at `p3/27:271-288`; the red thing and what the old women look at are not paid (grep `p3/27`-`p3/31`).
- **Payoff content:** what the induction is; what Whitney was given; what the old women see in each girl.
- **Plants:**
  - Ep 7, the walk, `27:7-20` — medium
    - **Content:** "nobody in Laurel Park has ever explained the walk to anybody"; fifty girls, a woman of the family a step behind, the old women "look at her, and she turns, and walks back"; "I have never, until I sat down to write this page, asked myself what the old women are looking *at*."
    - **POV note:** CANON?-flagged (`27:18`; Q115).
  - Ep 7, the names, `27:101-132` — heavy
    - **Content:** the oldest woman reads four names "off the air"; the four come up alone and are given "small, red, held low"; no clapping; Whitney is the second (flagged `27:119`); "the Park's secret society inducting its daughters in front of four hundred people ... and I had watched it every year of my life and thought it was a dance"; Whitney looks at Ron and Ron takes one earphone out; "I do not know what drawer."
    - **POV note:** Q117. The three other names are withheld ("they have their own volumes").
  - Ep 7, the walk, `27:24-29`, `27:36-52`, `27:56-79` — medium
    - **Content:** Whitney fourth with Mrs. Taylor, the old women looking "longer"; Rachel alone, "a Snyder with no Snyders behind her"; Lamar alone.
- **Notes:** FS-04, FS-32. Needs a payoff, a never-confirm ruling, or a cut for the red thing.

### FS-45 The Board's foreknowledge at the boathouse: "handed a sentence" and the launch "already there" (Ep 7)

- **Payoff:** none scheduled — orphan. Dec 13's confession (ruling 1) does not name the Board.
- **Payoff content:** the Board and the Pinkers knew a body was in the boathouse before the lights.
- **Plants:**
  - Ep 7, the Club dock, `26:27-34` — subtle
    - **Content:** the Pinkers two to a door, a launch off the point, Clay chooses not to count.
  - Ep 7, the boathouse, `28:211-226` — medium
    - **Content:** six Pinkers and two Board men "did not ask one question"; Fisher says "This is unprecedented" "in the voice a man uses when he has been handed a sentence and told to say it".
  - Ep 7, the lake doors, `28:243-252` — medium
    - **Content:** "a grey launch with no name on it that was already there, that had been there, I think now, since before anyone turned on the lights."
    - **POV note:** Nov-2003 inference ("I think now"), not a fact on the page.
  - Ep 10, the Smith house and the hospital, `p2/09:156`; `p2/11:126-155` — medium
    - **Content:** the Board's grey launch and Pinkers at the Smith house by seven; the Board's launch brings Mr. Wittle at seven; "The Board will be saying so tonight."
    - **POV note:** the Board arrives at each death first (Dec 7 `28:242-252`; Dec 10) and the Board's word is a sentence it has chosen to say. No inference drawn on the page.
- **Notes:** FS-26, FS-33, FS-36, FS-46. Needs a payoff, a never-confirm ruling, or a cut.

### FS-46 Where the Board takes the dead: "where they take everybody" (Ep 2, Ep 7, Ep 8, Ep 15)

- **Payoff:** Ep 15, the burying ground (`p3/01:25-45`) — drafted, per ruling 58 (nobody on the page is told before Dec 15; "I have since found out" at `p2/03:112` is the Nov-2003 withheld fact). Fri Dec 20 (Ep 20): the Board buries three on a Friday, "unless it has a reason, and then it buries when it likes" (`p3/23:27-39`; Q202) — drafted. Ep 21: Ron is buried on the Board's Sunday: "The Board buries on Sundays. It buried on Sunday." (`p3/30:12`).
- **Payoff content:** where Nevermere's dead go.
- **Plants:**
  - Ep 2, Cafe Mondamin, `07:51-53` — medium
    - **Content:** the launch takes an old woman; "where they take everybody"; "I had lived in Laurel Park seventeen years and I did not know where that was."
  - Ep 7, the lake doors, `28:243-254` — medium
    - **Content:** four Pinkers carry Arcadia to a grey launch; "Where are you taking him" is unanswered; "nobody in that room knew, and nobody in that room asked again, and I have asked since and I have not been told." Flag: "*where they take everybody.* Second time. The first was a Monday, on a deck."
  - Ep 8, the fire, `p2/03:100-112` — medium
    - **Content:** Matt: "They took him where they take everybody." "Where is that." "I don't know. I thought you'd know." "I have since found out. I am not giving it to you tonight." Flag: "Second time."
    - **POV note:** both Ep 7 and Ep 8 flag "Second time"; one is the third (Q126).
  - Ep 10, the Smith house and the corridor, `p2/09:228-229`; `p2/10:20`; `p2/11:7-22` — subtle
    - **Content:** Rachel's brother "still wherever they take everybody"; the medical launch and "the sheet gone with it" (Mrs. Smith); the hospital as "a grey thing on the shore that handles what you would rather not".
    - **POV note:** Mrs. Smith's destination is not stated; the hospital is where the living go (CANON?, Q147), not the burying ground (Ep 15).
  - Ep 11, English Lane and the table, `p2/13:346-351`; `p2/14:62-63` — medium
    - **Content:** Whitney taken after Ron, "A different way. I am not going to give you the different way."; Mr. Wittle and Sam Lovato "found ... by the Board's men".
    - **POV note:** where they are taken is not stated.
  - Ep 13, the front room, `p2/23:163-217` — heavy (the third time)
    - **Content:** "Men in no coats I knew, four of them, who had come up the path through the pine and not the water ... *where they take everybody.* The third time. I have put it under the other two and I have put my name beside it, because this time it was my floor." "I have asked since. I have not been told."
    - **POV note:** Clay files it under the Board's; the men are "not Pinkers. Not Pinkertons"; the page does not say they are the Board's. Payoff stays Ep 15 (`p3/01:25-43`). FS-72.
  - Ep 14, "I don't know where they took her", `p2/26:49-52` — subtle
    - **Content:** "Lamar Artare is dead. She died in this room yesterday afternoon ... and I don't know where they took her." Dec 14 is silent on the Sunday rule, the casket and the burying ground (ruling 95; Ep 15 `p3/01:21-32` has him learn it from Page on the fifteenth).
    - **POV note:** The fourth time he does not know "where they take everybody"; Clay does not mention a funeral because he has not heard of one.
  - Ep 15, the burying ground, `p3/01:21-47`, `p3/01:219-264` — payoff (heavy), after the fix
    - **Content:** "I asked you on the second where they take everybody, and on the seventh, and again on the eighth. Here it is. You go up the Limerock past the school water ... the Park's ground comes up on the right in a long grass slope with a stone wall around it that is not *the* wall"; "You pass the answer a thousand times and call it a field."; the Board buries on Sundays "or when it likes"; Clay learned the field on the morning of Dec 15 from Page Pinker.
    - **POV note:** Ruling 58 (nobody knows where the dead go) paid; CANON?-flagged `p3/01:37` (Q202). The Notes' "omits the seventh (Q126)" is now fixed in the prose ("I asked you on the second where they take everybody, and on the seventh, and again on the eighth"); keeper-3's B. SMALL: the third ask is Dec 13 (`p2/23:223`), "the eighth" is Dec 8, left for the read-through (Q208).
- **Notes:** Ep 15 `p3/01:37` has "I asked you on the second where they take everybody, and again on the eighth" and omits the seventh (Q126). Ruling 58.

### FS-47 English Rock: "what it was built against" and what was here first (Ep 9)

- **Payoff:** none scheduled — never-confirm candidate (`bible/macro.md § Reveal-cadence rules`; the wall's origin) or cut; the sheet offers the pipe paragraph as a one-cut removal (sheet open questions 3 and 4).
- **Payoff content:** who cut the Rock Cafe's back wall and what "weather" the people went into the rock for; whether Bridgewater's sand is the lake's own; whether one hand cut the dam, the Rock and the corridor.
- **Plants:**
  - Ep 9, the Rock Cafe, `p2/06:50-65` — heavy (Benchmark 1)
    - **Content:** the back wall is "the living rock ... not finished, with the tool marks still in it"; "the only place in the Park that admits what it was built *against*"; "What weather, Joel."; Flag: *the wall is what they built. English Rock is where they went.* CANON?-flagged (`p2/06:78`; Q132).
    - **POV note:** Clay's speculation: "I do not have the answer. I have the back wall."
  - Ep 9, the Rock Cafe, `p2/06:80-108` — heavy
    - **Content:** the warm pipe; "it is all the same water"; Flag: *under the whole Park*. CANON?-flagged (`p2/06:108`; Q133). FS-27.
  - Ep 9, the Rock Cafe, `p2/06:130-137` — medium
    - **Content:** Lamar: "Everything else in this town, somebody put there. The dock. The wall. Your house. Somebody decided, and then there it was. This was here first. They came and sat down next to it."
    - **POV note:** the page does not show she means more than a regular's liking.
  - Ep 9, the Rock Cafe, `p2/06:168-184` — heavy
    - **Content:** "They are the dam's ... whoever cut the dam cut the back of the Rock Cafe, and the corridor under Flat Rock." CANON?-flagged (`p2/06:175`; Q135). FS-17.
  - Ep 9, Bridgewater, `p2/07:35-64` — medium
    - **Content:** "if you build a lake, you build its edges ... Bridgewater is the edge nobody built." CANON?-flagged (`p2/07:54`; Q136). FS-14.
- **Notes:** All four CANON? flags are Clay's inference, reversible, and lean on the man-made-lake legend (`02:120`). The Ep 3 dam plants (FS-17) and the Ep 8 wall plants (FS-08) are the same family. Needs a payoff, a never-confirm ruling, or a cut.

### FS-48 Lamar at the Rock Cafe: "sit on this side" and "He's been here a long time" (Ep 9)

- **Payoff:** none scheduled — an owed line: a later scene with Clay alone at the Rock Cafe sitting "on this side" (not in `plot/`); otherwise never-confirm. Dec 13-15 (the confession and the staged death) frame it in Nov-2003 retrospect.
- **Payoff content:** what "without me" meant; who "he" is who "has been here a long time" (the page says the proprietor).
- **Plants:**
  - Ep 9, the Rock Cafe, `p2/06:117-121` — subtle
    - **Content:** "he said 'Miss Artare' and nothing to me, which I have thought about, and which I am going to let be a man knowing a regular customer."
    - **POV note:** CANON?-flagged (`p2/06:117`; Q134); against Ep 2's Rock Cafe on Fri Nov 29 (`05:47`; Q46).
  - Ep 9, the Rock Cafe, `p2/06:141-152` — medium
    - **Content:** "When you come here without me, sit on this side. The wall's warmer." Clay: "I thought she meant *when you skip school alone* ... I have had eleven months with that sentence, Joel. It has not gotten smaller." Flag boxed.
    - **POV note:** the spine's sign-off ("reads as small now and will not later").
  - Ep 9, the Rock Cafe, `p2/06:155-164` — medium
    - **Content:** a bill under the cup "that would have bought the table": "He's been here a long time."
    - **POV note:** "I noticed it on the day and did nothing with it, which is the pattern of the day."
- **Notes:** FS-01. Needs a payoff, a never-confirm ruling, or a cut.

### FS-49 "Don't sell the house. Stay in it." (Ep 9)

- **Payoff:** Thu Dec 12, the letter (ruling 31; `plot/part-1-week-spine.md:250-255`) — planned. Another lane's Ep 12 prose already echoes it ("I said that to you on the sand", `p2/17:130-132`); checked at the Ep 12 fold. — drafted Ep 12 (`p2/17:130-135`): "Do not sell the house. Stay in it. I mean that the way I mean the rest of this page, not the way a girl says a thing." The beach reference is cut (reopen #39, ruling 31); Monday on the sand (`p2/07:126-142`) is her second saying
- **Payoff content:** Lamar's instruction to Clay to keep the house, and the reason it is "the safest place on this water" (Ep 12).
- **Plants:**
  - Ep 9, Bridgewater, `p2/07:124-148` — medium
    - **Content:** "Don't sell the house ... Whatever happens. Stay in the house ... You should be in that house. It's yours. It was always going to be yours. Stay in it." Flag under *why this house*.
    - **POV note:** Clay: "I said all right ... the way you say all right to a thing that does not need saying." The one Lamar line of the day that points at plot (sheet open question 5); the writer may want it softer.
  - Ep 12, the letter, `p2/17:130-135` — payoff, drafted
    - **Content:** "Do not sell the house. Stay in it. I mean that the way I mean the rest of this page, not the way a girl says a thing. Stay in it. It is the safest place on this water and your parents knew that, and so does everyone who matters, which is why none of them have ever come through the door."
    - **POV note:** Clay does not remark the repeat (Q12.5 (a)); a re-reader has it. "None of them have ever come through the door" is pointed at the Dec 17 fight in the house (writer-side) and at the room behind the wall.
- **Notes:** FS-16; FS-01; FS-19; FS-50.

### FS-50 The Suite's wardrobe and the moved lamp (Ep 9)

- **Payoff:** Thu Dec 12, Clay and Rachel find the letter (ruling 31) — planned. Another lane's Ep 12 prose pins it inside the wardrobe door and has "the lamp on the wrong side of the table" (`p2/17:66-89`); checked at the Ep 12 fold. — drafted Ep 12 (`p2/17:66-99`): the letter is pinned inside the left-hand wardrobe door; the lamp is "on the wrong side of the table"; "Then I put the lamp back" (`p2/17:291`)
- **Payoff content:** where the letter was and what Lamar left in her own room.
- **Plants:**
  - Ep 9, the east room, `p2/08:64-76` — medium
    - **Content:** "A wardrobe with nothing of hers in it; I want that on the page, because it is strange and I did not think it was strange on Monday ... She kept nothing there. She had never kept anything there."; "The lamp was on the other side of the table from where it had always been. I noticed it the way you notice furniture. I moved it back."
    - **POV note:** the lamp is residue of the Dec 7 letter-writing (ruling 31), unremarked; the wardrobe is "strange" in Nov-2003 retrospect. Ep 12's "I had thought that strange on Monday night for the first time" (`p2/17:73-75`) disagrees with "I did not think it was strange on Monday": Q145.
  - Ep 11, the east room, `p2/13:25-27` — subtle
    - **Content:** the lamp "on the far side again, the side it had not been on for three years until Monday, and I had moved it back Monday night, and it had moved again."
    - **POV note:** the third move (Dec 9 found moved and put back; Dec 11 moved again); FS-57.
  - Ep 12, the east room, `p2/17:66-99`; `p2/17:283-291` — payoff, drafted
    - **Content:** "The wardrobe with nothing of hers in it. I have told you that about this room ... I had thought that strange on Monday night for the first time and had thought nothing more about it." The envelope is pinned inside the door; Rachel opens it asleep; "Then I put the lamp back."
    - **POV note:** The lamp on the wrong side on Dec 12 is residue of the Dec 7 writing (ruling 31) and of Dec 11 ("moved again"); the reopen made the lamp-back Clay's own act. **Mismatch:** "I had thought that strange on Monday night for the first time" (`p2/17:73-75`) against Ep 9 "I did not think it was strange on Monday" (`p2/08:68-71`): still open at the Ep 12 fold (Q145 item 4; Q180 item 2).
- **Notes:** FS-18; FS-01. Sheet open question 6.
  Ep 12: **Not planted (reopen #39):** the letter's lamp paragraph ("I moved the lamp. You noticed and you moved it back and I moved it again ... Put it back") is cut (a Saturday letter cannot cite Dec 9 or Dec 11). The lamp on the wrong side is what Clay finds, not an instruction.

### FS-51 "The last good day" and "the next entry has in it" (Ep 9)

- **Payoff:** Tue Dec 10, the entry after (`plot/part-2-week-spine.md` Tuesday Dec 10: Mrs. Smith dies, Fake and Kennedy shot, Pete's absence noticed) — drafted (`p2/09:7-244`; `p2/10`; `p2/11`; `p2/12:226-253`).
- **Payoff content:** what the next entry has in it.
- **Plants:**
  - Ep 9, cold open, `p2/05:9-22` — medium
    - **Content:** "I know what it was and I know what it was the last of"; "It was the last good day. There. Now let me give it to you as if I did not know that."
    - **POV note:** the allowed forward hint, once, at the top; the reason is never given.
  - Ep 9, Bridgewater, `p2/07:212-213` — subtle
    - **Content:** "the tenth is not on the list and is the one I have been writing toward all week."
  - Ep 9, the Suite, `p2/08:169-183` — medium
    - **Content:** "I let it be the last good day for as long as it would hold, and it held until the light." "I know what the next entry has in it. You do not. I am going to let you have one more night of not knowing, the way I had one."
    - **POV note:** closes on dread without content; nothing states a solution.
  - Ep 10, the line, `p2/12:226-253` — medium
    - **Content:** "That is the tenth, Joel." The day as a list; "Everything above the line, I could still have told myself a story about ... Everything below the line, I could not." "Turn the page slowly. I did not get to."
    - **POV note:** the act-break (the halfway point), formal; the Dec 11 drafter opens past it.
  - Ep 11, the frame, `p2/13:11-12`; `p2/16:231-236` — subtle
    - **Content:** "I drew a line at the bottom of the last page and told you to turn it slowly. You have turned it."; "Thursday has the dead in it. All of them, in a row, the way the Park does it."
    - **POV note:** the Ep 10 act-break line is answered; Dec 12 is promised the roll-call.
- **Notes:** FS-01; FS-35 (Pete). The Dec 10 drafter owns the opening in the Suite or Clay's room (Q145).

### FS-52 Mr. Wittle's short look at Lamar (Ep 10)

- **Payoff:** none owed in Book 1. Ruling 51 (`files/R1-rulings.md`): kept as a plant, "a Sacred Society man seeing her for what she is, the night before he dies (ruling 43). No further owner needed in Book 1." Status: accepted plant. — closed: Mr. Wittle found dead at four on Dec 11 (`p2/14:62-74`); Fake's learning is off the page the night of Dec 11 (ruling 43; ruling 59)
- **Payoff content:** Mr. Wittle (Sacred Society, ruling 43) recognises Lamar; Fake learns on Dec 11, when his father dies, what his father was.
- **Plants:**
  - Ep 10, the hospital corridor, `p2/11:146-151` — medium
    - **Content:** "My son tells me you kept your hand on him." / "Lamar told me where to put it." / "He looked at Lamar. It was a short look. I am not going to tell you what was in it, because I did not know then and I have only guesses now, and you have had enough of my guesses for one day."
    - **POV note:** Dec-2002 Clay does not read it; Nov-2003 Clay has "only guesses" and says so once. It joins the column of what people do around her (FS-53).
  - Ep 11, the table, `p2/14:77-80` — subtle
    - **Content:** "Stephen Wittle had stood in a corridor the color of milk at seven o'clock the night before and told me that his son had told him I kept my hand on him, and had said *unprecedented* in a girl's word ... and he was dead, and I was not."
    - **POV note:** Clay recalls the corridor and the word; he does not recall the look at Lamar.
- **Notes:** FS-01 (the column), FS-04 (the Wittle loss, Dec 11), FS-45. No open question (ruling 51); the sheet's open question 7 (cut or keep) is decided: keep.

### FS-53 "Where did she learn it": the eleven things and the last accounted day (Ep 10)

- **Payoff:** not scheduled as a line. The answer is canon-side (what Lamar is, `characters/lamar-artare.md`); the earliest it can be given is Dec 13, the first time Clay knows (ruling 1). Status: planned, unscheduled.
- **Payoff content:** where Lamar learned to be the person who knows what to do when someone is shot, and why Clay can account for every hour of Dec 10 and not Dec 11.
- **Plants:**
  - Ep 10, the Brun dock, `p2/09:89-108` — medium
    - **Content:** "Where did she learn to do that? ... *that is a thing somebody taught her*, and I did not know who, and I did not ask, and I have not stopped asking since." "(Flag: nothing. Not yet. I am putting the question on the page without a flag.)"
    - **POV note:** the register's failure and the question asked in place of the sentence (register arc, Week 2).
  - Ep 10, the dusk dock, `p2/10:165-173` — medium
    - **Content:** "I do not know where Lamar learned any of that, Joel. I am asking the page again ... the question was *where*. I did not ask it. I am asking it here."
  - Ep 10, the hospital sink, `p2/11:39-55` — medium
    - **Content:** "She had never been in the building either. She knew where the sink was and which door the nurse would come out of ... I got to eleven." Flag: "*eleven.* Under *where did she learn it*. The two of them are the same flag and I know it."
  - Ep 10, the bench, `p2/11:191-204` — medium
    - **Content:** "I could account for every minute of her ... There is no gap ... It is the last day I can say that about."
    - **POV note:** Nov-2003 forward hint to Dec 11-12 (ruling 1: she is absent). "You know what I do with sentences like that. I am not going to do it tonight."
  - Ep 10, the night, `p2/12:200-203` — subtle
    - **Content:** "*it's Matt*, from the window, before I had my eyes open, as though she had already known what engine it was."
  - Ep 11, the vault door and the room over the canal, `p2/15:82-86`; `p2/16:76-89`; `p2/16:146-190` — medium
    - **Content:** "she never asked"; "every one of them was a place she had taken *me* ... I had called that love, and I had been proud of it"; the column with *Eleven things* and *Knew where to put my hand* in it; "I did not finish the column."
    - **POV note:** the Dec 10 counting becomes a column; "where did she learn it" is not asked again but "Knew where the sink was. Knew where to put my hand" is in the row. FS-01; FS-57.
- **Notes:** FS-01; FS-52. The flag is the same as Ep 3's "she knows where the dock is" register but with no content. No heavy weight.

### FS-54 The shooter's boat and Page's round that "hit something that was not water" (Ep 10)

- **Payoff:** none scheduled — orphan. The sheet (open question 5) offers a wounded man or a boat found, or a drop; nothing depends on it. Canon-side: who shoots, and at whom, is the spine's THIN item; no ruling.
- **Payoff content:** who stood up in the boat, and whether he was hit.
- **Plants:**
  - Ep 10, the dusk dock, `p2/10:41-56`; `p2/10:89-103` — medium
    - **Content:** an engine "with no light on it, in the grey, so that it was a sound and a pale shape and a wake before it was a boat"; "I saw a shape stand up in it"; two shots; Page fires four times, "I heard at least one of hers hit something that was not water"; "The boat did not turn. It went on down the Limerock toward the mouth of the Park water with no light."
    - **POV note:** Clay: "I am going to give you only what I saw" (`p2/10:62-63`); he draws nothing, and the page does not say whom the shot was meant for (Q10.1 a). Andrew is not named.
- **Notes:** FS-36; FS-35 (do not link on the page). Needs a payoff (a hit man, a boat found), a never-confirm ruling, or a cut.

### FS-55 Fake's unfinished sentences: "I think I dropped —", "where's my —", and Clay's "Fake, you —" (Ep 10)

- **Payoff:** none scheduled — orphan on the page; Fake's Dec 11 beat (ruling 43: he learns what his father was) is writer-side and does not answer them. — Ep 20: "'Where's my —' he said, and stopped, because it was the thing he says and he heard it" (`p3/25:155-157`); what Fake thinks he dropped is still unanswered. Ep 21: "'Where's my —'" (`p3/28:36`) again; what Fake thinks he dropped is still unanswered.
- **Payoff content:** what Fake thinks he dropped; what Clay was going to say.
- **Plants:**
  - Ep 10, the dusk dock, `p2/10:107-125`; `p2/10:209-211` — medium
    - **Content:** "Clay. I think I dropped —" (his face "the expression Fake's face has when he has lost something and is about to pat himself down for it"); on the board, "Clay, where's my —"; Clay: "I do not know what he was going to say he dropped."
    - **POV note:** Fake loses things (keys, lighter, hat, dock); on the page the joke is carried to the end of his sentence. Nothing is found.
  - Ep 10, the dock, `p2/10:223-232` — subtle
    - **Content:** "I said, 'Fake, you —' I did not finish it ... There are sentences you do not get to finish, and that is one."
  - Ep 11, the Bend and the Lane, `p2/13:118-119`; `p2/13:366-368` — subtle
    - **Content:** Kennedy: "He said *where's Clay* and then *where's my*, and he never says what"; Clay: "Fake's *where's my*".
    - **POV note:** unfinished sentence recalled; Fake is asleep and untold.
  - Ep 12, Page's account, `p2/18:50-65` — subtle
    - **Content:** "he had sat an hour, and Fake had asked him where his keys were."
    - **POV note:** the lost-things quirk, now at his father's death; Fake is not on the page.
  - Ep 14, "Where's my —", `p2/25:122-131` — medium
    - **Content:** "Clay. Where's my —" / "I don't know, Fake." / "No." He almost laughed. It cost him. "Nobody does." And: his hand "kept finding my sleeve"; "I have put *I did not go* ... three days running."
    - **POV note:** The sentence is spoken at his bedside and answered by Clay; the lost thing is still unnamed and unpaid.
- **Notes:** FS-09 (orphan). The loss is a plant for a returned object (the keys?) only if the lead chooses; not canon.

### FS-56 Ron's earphones with nothing in them (Ep 2 to Ep 11)

- **Payoff:** Ep 11, English Lane, `p2/13:310-331` — drafted (rulings 13, 38: Ron tells Clay himself, wounded, after Whitney dies) — Ep 20 reprise drafted (`p3/25:106-138`: the earphones in Clay's coat nine days "the way you move a key", taken out at the bed, put on the table by the cup, picked up again, "in the drawer of this desk"; `p3/26:264-267` in the pocket of the coat on Sophie's one chair; rulings 87, 90). Ep 21 fold: "The earphones were not in the box. They were in my coat on a chair on a mountain, and they are in the drawer of this desk, and I have said all I am going to say about them." (`p3/30:17-20`; ruling 87).
- **Payoff content:** The earphones "worn dead since the eighth grade so that people will say things near him they would not say near a boy who could hear" are how Ron listened: "I had them in the whole time. I heard everything anybody said. All of you. For years. I was going to tell you what I heard." He was "with them" since the summer; "Not this. Not her."
- **Plants:**
  - Ep 2, the school stairs, `06:27` — medium
    - **Content:** "There was no music in them. There never is. He has worn dead earphones since the eighth grade so that people will say things near him they would not say near a boy who could hear. I have never told him I know."
    - **POV note:** Clay has known for years that the earphones carry nothing and that Ron listens; he reads it as Ron's way of being among people, not as an agent's habit.
  - Ep 4, Five Points and the night run, `14:73`; `14:98`; `13:125`; `16:60`; `16:124`; `16:137` — subtle
    - **Content:** Ron in his corner, earphones in, "watching all of us"; "Ron listening with his earphones in" at the dock; Ron's only sentence in the back room, "Mine too." (`14:156`).
    - **POV note:** unflagged texture; "Mine too" is a one-off line that Ep 11 later calls a habit (Q163).
  - Ep 6, the dock and the game, `22:60`; `22:76`; `22:181`; `23:152`; `24:89`; `24:199` — subtle
    - **Content:** "I had known for a year what was on Ron's earphones, which is nothing, and had never said so to him and never will"; Ron takes one earphone out when someone stands close; with one earphone out at the game.
    - **POV note:** "for a year" (`22:60`) against "since the eighth" (ruling 73) is Q94's family; the habit is old.
  - Ep 7, the walk and the boathouse, `27:126`; `27:148`; `28:70-94` — medium
    - **Content:** Ron "at the edge, one earphone out", then both out at the boathouse with "the cord of the earphones hanging down out of his fist".
    - **POV note:** Ep 10 says Clay "never once seen him take them out in company" (`p2/12:33-34`): Q149.
  - Ep 8, South Cove, `p2/01:213-216` — subtle
    - **Content:** Ron "on his heels with his hands in his pockets and his earphones in. No music in them." turned toward the fog; "following a sound none of the rest of us can hear" (FS-09).
    - **POV note:** tentative link to the Radio Room static (FS-21); the page does not draw it.
  - Ep 10, the Smith dock and the corridor, `p2/09:216-219`; `p2/10:195`; `p2/12:27-36` — medium
    - **Content:** "with his earphones in and nothing in them"; he takes both out to say "I haven't seen Pete since Friday"; held "in his fist".
    - **POV note:** Dec-2002 Clay reads it as the kindest voice in the Park (K-1210-25).
  - Ep 11, English Lane, `p2/13:90-91`; `p2/13:233-243`; `p2/13:356-360` — payoff
    - **Content:** Ron, earphones in, "standing where he could see the water"; goes at three men "with nothing in his hands and his earphones still in"; they come out and lie "on the stone with the cord between them"; Clay pockets them; "They are in the drawer of this desk. There has never been anything in them." Clay carries them in his fist at the door (`p2/15:81`, `p2/15:319-320`).
    - **POV note:** the payoff is Ron's own words; Clay does not read it and does not say he already knew what the earphones were for (`p2/13:333`). Nov 2003 holds the earphones.
  - Ep 14, the bedside table, `p2/25:143-150` — medium
    - **Content:** "his earphones were not on the table beside him, because they were in my coat, where I had put them on English Lane on Wednesday and where they still were, so that the table was empty because of me."
    - **POV note:** Ruling 89 (5), ruling 87: the earphones are in Clay's coat from Dec 11 to Dec 20; Clay knows where they are.
  - Ep 20, the hospital and Sophie's room, `p3/25:106-138`; `p3/26:264-267` — heavy
    - **Content:** The earphones carried nine days "the way you move a key", held at the bed with "the cord hanging down the way it had hung down out of his fist", put on the table, picked up, back in the coat; on Sophie's chair in his coat; "in the drawer of this desk" (ruling 87).
    - **POV note:** "He was listening to us. That is what was in them." The chain's last stop is Nov 2003 (the drawer).
  - Ep 21, the burial, `p3/30:17-20` — medium
    - **Content:** "The earphones were not in the box. They were in my coat on a chair on a mountain, and they are in the drawer of this desk."
    - **POV note:** The chain's last stop; ruling 87.
- **Notes:** FS-04 (Zanaty loss Ep 20 stays planned; Ron lives through Dec 11). FS-21's static is an unlinked cousin. Ron's "who allows everything ... puts his mother to bed before he sneaks out" (`p2/13:231-232`) has no earlier plant (Q163). The ETA is never named on the page (ruling 38).

### FS-57 The empty east room: the quilt, the lamp, the boat, and the count (Ep 11)

- **Payoff:** Dec 12 (the letter, "farewell, not confession", ruling 1) and Dec 13 (the confession) — planned; the absence itself is drafted on Dec 11 (`p2/13:16-51`) — Dec 12 drafted (`p2/17:108-181`; `p2/17:185-247`): the letter, dated *Saturday*; the column gains the day; the absence is not explained, Clay reads farewell; Dec 13 stays planned
- **Payoff content:** Where Lamar went before first light on Dec 11 and why (writer-side: Hark arranging her exit; ruling 1; never shown); that the lamp "moved again" and the quilt "turned back" are her leaving, not her hiding.
- **Plants:**
  - Ep 9, the Suite, `p2/08:75-76` — subtle
    - **Content:** "The lamp was on the other side of the table from where it had always been. I noticed it the way you notice furniture. I moved it back."
    - **POV note:** FS-50; the third move is Ep 11's.
  - Ep 11, the east room, `p2/13:16-35` — medium
    - **Content:** the quilt on her side "turned back, not thrown back ... the way you turn a quilt when you are leaving a bed and mean the bed to be all right about it"; boots and coat gone; the lamp on the far side "again ... and it had moved again"; "The house was holding its breath ... for nobody."
    - **POV note:** Clay records it and does not read it.
  - Ep 11, the dock, `p2/13:37-51` — medium
    - **Content:** her boat gone from inside the dinghy; "*the eighth, gone before I woke. The ninth, there all day. The tenth, there all day. The eleventh, gone before I woke.* I counted her ... I did it in my socks, Joel. I had not decided to."
    - **POV note:** a count of days, a new habit; Nov 2003 "I have not stopped".
  - Ep 11, the Bend and the passage, `p2/13:101-108`; `p2/13:161-166` — medium
    - **Content:** "I noticed that nobody asked, and I noticed that I was glad"; *where is she, then, that I would have to*.
    - **POV note:** "glad" is the first time he has been glad not to be asked about her.
  - Ep 11, the door, `p2/15:289-292`; Rachel, `p2/16:97-106` — medium
    - **Content:** "A quarter to five" from Juztin ("a man I did not know had the number"); Rachel: "She left here. At a quarter to five ... in the dark, with no light."
    - **POV note:** a time with no place.
  - Ep 11, the room over the canal, `p2/16:76-89`; `p2/16:158-173` — medium
    - **Content:** "I did not have a where" and the column's line *The eleventh. Gone at a quarter to five, by a man who saw. No light. Out the mouth of the Limerock, where Rachel hears her go.*
    - **POV note:** the first time he has done the flags on her.
  - Ep 12, the letter and the column, `p2/17:110-116`; `p2/17:215-247` — payoff, drafted
    - **Content:** "I have gone, and I have gone the way I came, by water, before light, and I am not coming back to this house"; the column: *Saturday. Wrote this. / Sunday. Gone before I woke. Back by dusk. / Monday. Nine places. There. / Tuesday. Eleven things. / Wednesday. Gone at a quarter to five.*; "I felt *held*"; "I have not drawn the line ... for the second day running".
    - **POV note:** The eleventh's count now runs from *Saturday*; the leaving was planned from Dec 7 (Rachel: "she stayed four days"). Clay sends nobody (12-B (A) as rendered).
- **Notes:** FS-01; FS-50; FS-53. Dec 12's letter is found by Clay and Rachel (spine); the lamp and the quilt are not given a reason on Dec 11.

### FS-58 The open vault door and what was run (Ep 11)

- **Payoff:** Dec 14 ("the Abyss getting into the vault by other means", ruling 3) and Week 3 (the deeper threshold, the library, Oasii at the tunnel's end) — planned; the first door and the room are drafted on Dec 11 (`p2/15:88-153`) — Dec 14 drafted (`p2/28:52-80`, the Abyss in by a boat battery across one cold square; `p2/28:100-149`, Clay, Rachel and Evan inside to the dark); Week 3 planned Ep 21 drafted (Dec 21): the deeper threshold and the library (`p3/29:94-231`); "Oasii at the tunnel's end" is not on the page.
- **Payoff content:** What the machine in the room is (the time machine, writer-side, `bible/objects.md:124-134`); what "run" means; why "oil, and something warm" appears under the iron on the eleventh and not on the second; what the vent leads to.
- **Plants:**
  - Ep 2, the vault door, `08:76-109` — heavy
    - **Content:** metal, floor to ceiling, "no handle ... no hinge ... no seam"; "the temperature of a hand"; iron "almost the way blood smells"; the knock "went *in*, and did not come out".
    - **POV note:** FS-12; FS-27.
  - Ep 11, the corridor, `p2/15:25-68` — medium
    - **Content:** the chalk grid of *H*s; "old oil, and something warm. The smell a boat engine leaves in a closed boathouse an hour after it has been run"; flag: *oil, under the iron. On the second, iron only. Something had been run.* "It's quieter" (the stethoscope).
    - **POV note:** Clay: "I smelled a machine before I saw one. I did not know it then."
  - Ep 11, the opening, `p2/15:88-124` — heavy
    - **Content:** "a sound that *came back*", the ring moved, grey seams, the face going in and parting into man-sized pieces that go back into the mountain.
    - **POV note:** CANON?-flagged (Q158); nobody says why.
  - Ep 11, the room, `p2/15:126-153` — heavy
    - **Content:** a church-sized room, "one dark warm thing", pipes thick as a body, a round hole high on the far side "going away into the mountain. Air was moving in it."
    - **POV note:** nothing named, nothing entered; ruling 3 held; Evan stays at the open door (ruling 59).
  - Ep 13, *Alignment* at the door, `p2/24:128-142` — medium
    - **Content:** "You walked up to a thing that had not opened for anyone and it opened for you, and you did not go in ... The word is *Alignment*."
    - **POV note:** Hark knows the Dec 11 event without being told ("I had stopped being surprised by that around *two*", `p2/24:130-131`). FS-73.
  - Ep 14, the shut door, the open door, the room, `p2/26:109-122`; `p2/28:52-80`; `p2/28:100-149` — heavy
    - **Content:** Shut: "Twenty minutes after you went up on Wednesday ... the pieces came out of the mountain and went together along the grey lines and the lines went dark and it was a door again." Open: no sound that came back; the pieces went into the mountain "slowly ... unwillingly ... with a sound like a boat dragging its keel"; the grey light did not come on; a boat battery, two leads, a coil. Inside: lanterns do not find the top; stove-warmth; the floor turns to dark metal ten paces in and rings; the pipes under the vent; past them dark.
    - **POV note:** The payoff for "the Abyss getting into the vault by other means" (ruling 3). Q4 (ruling 85): whether it closes when the current stops is not on the page.
  - Ep 21, the chamber, `p3/29:54-164` — heavy (payoff)
    - **Content:** The first door open, the machine hand-warm, the second face between two pipes, the library behind it.
    - **POV note:** FS-124; FS-125; FS-134; FS-135.
- **Notes:** FS-03; FS-27; FS-12. The door is left open with Evan, Shin and two freshmen at it; Dec 12-14 must say what the Machine does with an open vault (Q166).

### FS-59 Dev's October instruction: "not the Board, not my sister, not your father" (Ep 11)

- **Payoff:** Dev's father is Mr. Bruce (a traveler, `characters/supporting.md:74-76`; ruling 60, Dec 16: Mr. Bruce "had the key") — planned; Arcadia's *something* (FS-38) — planned (Dec 13 confession and after)
- **Payoff content:** Why Arcadia excluded the Board, his sister and Dev's father; what Arcadia "started looking at" in October.
- **Plants:**
  - Ep 11, the kitchen, `p2/14:180-233` — medium
    - **Content:** "*if anything happens to me, Dev, you don't go to the Board and you don't go to my sister and you don't go to your father.* He said that about my *father*, Clay." / "*you go to Clay Brun. Only Clay.*" Flag: *not the Board, not his sister, not her father*, laid beside "the three men on the Lane who were not Park".
    - **POV note:** CANON?-flagged (Q157): canon gives "trust only Clay" only (`characters/supporting.md:13-14`); the exclusions are the drafter's. The review's note 10 reads the father as the Dec 16 Mr. Bruce plant.
  - Ep 11, the door, `p2/15:193-197`; `p2/15:313-328` — subtle
    - **Content:** "He'd have wanted to see this."; "You didn't ask him if it was true."; "I think he thought it was [a good thing]."
    - **POV note:** Dev's trust is open.
- **Notes:** FS-38; FS-02. Dev's father is not named on the page.

### FS-60 The Pinkers watched Arcadia die and stood down on his order (Ep 11)

- **Payoff:** Dec 13 (Hark and the Pinkers at Mr. Panorama's; the Pinkers' reason) — planned; Juztin's account is drafted on Dec 11 (`p2/15:230-255`) — **Ep 13 partly drafted** (Fri Dec 13): the Pinkers on Hark's slab, laughing at the answer (`p2/21:91-100`, `p2/21:147-160`); "They have known since before you were born" (`p2/21:157-158`); their reason for standing down on Arcadia's order is **not** given.
- **Payoff content:** "Arcadia believed something bigger than his life or her life was worth it"; why a Snyder boy "asked right" and the Pinkers obeyed; whose bigger thing.
- **Plants:**
  - Ep 11, the corridor, `p2/15:230-256`; `p2/15:276-292` — heavy
    - **Content:** "He had us follow not only him, but her as well. Leading them to the same place on Saturday. ... We were told not to intervene." / "By the boy who asked. He was a Snyder, and he asked right ... He'd rather be dead and have it known than alive and have it kept. I don't know what *it* is." / "the last time one of us followed her a boy died."
    - **POV note:** Clay hears it and sets it down (11-A (A)); Dev is six feet away. CANON?-flagged (Q159; decided by ruling 59).
  - Ep 11, the open door, `p2/15:299-308` — subtle
    - **Content:** "Yes sir," "the way Huron says it"; the Pinkers take an order from a boy; "I did not ask why."
    - **POV note:** unexplained on purpose (ruling 59).
  - Ep 13, the slab, `p2/21:91-100`, `p2/21:147-160` — medium
    - **Content:** "Five Pinkers on a stone, with their coats open, not looking at us. Looking at the house." / "They knew. They have known since before you were born."
    - **POV note:** the Pinkers' tie to Hark is shown, not explained. The mother is cut (ruling 76).
- **Notes:** **Not planted (ruling 59; reopen #38):** Juztin's "because you're the one who's wearing the ring ... when the boy with the ring asks, you answer", "somebody told me a long time ago", and "he knew the way down" ("I am not going to say who else knew it") are cut; Dec 13 and Dec 21 stay clean of minor-character foreshadowing. FS-02; FS-05; FS-36.
  Ep 12: `p2/20:242-246` Clay will ask Juztin ("whose oldest had come down a quarter mile of corridor to tell me what they saw, and had said *Yes sir* to a boy") where Mr. Panorama is. **Not planted (ruling 59; reopen #39):** the first draft's "had come down ... without asking the way and said *when the boy with the ring asks, you answer*" is cut.

### FS-61 Lamar's May 9 account and its second reading (Ep 12)

- **Payoff:** none scheduled in Book 1 — orphan. `plot/part-2-week-spine.md` Q12.5 says the files never say whether Clay learns in Book 1 that Lamar was in the room; FS-01 and ruling 68 (11:228-229 cut) keep Lamar out of the Bruns' killers in Book 1; ruling 76 cut "The ETA killed your parents" (24:95-96); the Dec 13 confession is Arcadia only (ruling 62). Week 3 (Dec 21, rulings 2 and 4) may pay it.
- **Payoff content:** Lamar was at the dock at six, in the house, or in the room on May 9, and knew the chair and the coat because she had been there (writer-side only).
- **Plants:**
  - Ep 12, the letter, `p2/17:140-156` — medium
    - **Content:** "I was at your dock at six because I always was, and the house was wrong before I had tied up. The kitchen light was off and the hall light was on ... I sat in the boat and knew, and I did not come up ... You had your mother's chair pushed back from the table in your face ... Your father had his coat on ... I have thought about that coat every day since."
    - **POV note:** Clay reads it as a girl remembering his worst morning from beside him; the second reading (the chair and the coat are what someone who had seen the kitchen would know; "something I could not hear from the door") is in the details and not in the narration (Q12.5 (a)). CANON?-flagged `p2/17:191 [cut in voice pass]` (Q167). Ep 1 refuses the morning (`01:13`, "the morning I found them"); Clay told Lamar the ring story on Dec 1 as "the true thing" he had never said to another living person (`04:79-104`), and the letter has her at the door that night.
  - Ep 12, the ring, `p2/17:158-160` — subtle
    - **Content:** "said something I could not hear from the door."
    - **POV note:** FS-03.
- **Notes:** The reopen cut the sand line and the lamp paragraph (Dec 9 and Dec 11 events in a Dec 7 letter; ruling 31). FS-01; FS-03.

### FS-62 *Them*: Ron's word, the letter's word, Clay's second theory (Ep 11 to Ep 12)

- **Payoff:** Dec 13 (Lamar and Hark name the ETA; ruling 1, 13-A (A)) and Dec 14 (what Clay gives the Machine, ruling 85 Q2) — planned. — Dec 14 drafted (`p2/26:59-67`)
- **Payoff content:** *Them* is the ETA; the thing Ron "was with" and the thing the letter says to kill are the same enemy; the man on the sheet does not lead it (Hark is on the other side).
- **Plants:**
  - Ep 11, English Lane, `p2/13:310-331` — heavy (payoff of FS-56; FS-01)
    - **Content:** "I was with them ... *Them.* ... The ones. Doing this. Since the summer."
    - **POV note:** Clay sets it down (K-1211-14).
  - Ep 12, the letter and Rachel, `p2/17:252-279` — medium
    - **Content:** "*Kill them all*" / "Who's *them*, Clay." / "I don't know who *them* is." / "Then that's the first thing. Not her. *Them.*" Clay: "I had been handed the word twice in a day and did not have the first idea what it was the name of."
    - **POV note:** "a boy in a gutter had said the same word sixteen hours before": holds against the Dec 11 clock if the reading runs to about eight (Q180 item 3). Clay does not tell Rachel Ron said it.
  - Ep 12, the sheet, `p2/19:264-270` — medium
    - **Content:** "the man that *them* answers to ... the thing Ron was with and the thing Lamar wrote in capitals had a man at the top of it."
    - **POV note:** his wrong theory; "believed ... for some days after." "in capitals" does not match the letter (Q180 item 14).
  - Ep 14, the ETA to the Machine, `p2/26:59-67` — heavy (ruling 85 Q2)
    - **Content:** "I gave them the name: *the ETA*. I gave them that it had been something else once, a long way from here, and had been taken over by a man called Bishop, and that the taking was called the Oust ... that Mr. Panorama was a man, and that I had met him, and that the Pinkers knew him and always had. I gave them that my parents had kept a room."
    - **POV note:** Ep 11-12's *them* is now named to the six boys, the Abyss and the room. Checked: Ep 15-21 has no line with the Machine ignorant of these.
- **Notes:** FS-01; FS-05; FS-56. The ETA is never named on the page in Ep 11-12 (ruling 38).

### FS-63 The VOTOLATO box, Kennedy's ticket and key, and the scout that confirmed nothing (Ep 12)

- **Payoff:** Dec 15 (Votolato vanishes; the Flat Rock Village clothier, `plot/part-3-forever-in-time.md:31-34`) and Dec 17 (Votolato revealed ETA; the VOTOLATO box "stays as a plant for Dec 17", ruling 77; ruling 85 Q14: Week 3 opens it or Clay says by Dec 21 he never did) — planned — Dec 17: the reveal is drafted (`p3/12:196-217`); the box is not paid on the page (FS-80). Ep 21 drafted (ruling 85 Q14: Clay says by Dec 21 he never did): "I never did. It is where it was, and I never put a hand on it." (`p3/30:286-290`).
- **Payoff content:** what the clothier's ticket and the brass boat key were (writer-side: the Votolato side of the ETA); what the Bruns kept on the Votolatos "years deep".
- **Plants:**
  - Ep 12, the room, `p2/19:140-272`; `p2/20:195-215` — medium
    - **Content:** "I did not take down VOTOLATO ... I am going to tell you tonight why I wish I had"; "the box is getting heavy and ... I did not take the real one down off the shelf ... if I had I might not have had to write this flag"; "I will open the box tomorrow. I am writing that so that you can hold me to it."
    - **POV note:** a Nov-2003 forward hint (permitted register); the box is unopened.
  - Ep 12, the dock, `p2/20:33-82` — medium
    - **Content:** Tuesday four hours; "He said the Board. He looked at me and said it."; a cream clothier's ticket, Flat Rock Village, the tenth, 11:15 p.m., cedar and "the cold lake smell"; "a key on his ring for a boat we don't have. Brass."
    - **POV note:** CANON?-flagged `p2/20:79` (Q177); the shop is unnamed.
  - Ep 12, the scout, `p2/20:119-197` — medium
    - **Content:** under the willow forty minutes; Vestavia, two hours with Fisher and "the others"; the kitchen door: he "looked past her at the Fon Brun on the water, and at me, and did not check anything, and shut the door."
    - **POV note:** "Probably the true one"; the mission does not confirm.
  - Ep 12, the guard, `p2/20:89-113` — subtle
    - **Content:** "There'll be a boy on you. You won't see him." Neko; Billy and Dash "on the Pete work with Huron".
    - **POV note:** CANON?-flagged `p2/20:111` (Q178).
  - Ep 13, Kennedy's father, `p2/21:68-71`; `p2/23:19-21`; `p2/24:174-175` — subtle
    - **Content:** "her father's boat in the slip"; Kennedy "told her father she was going to Rachel's"; "*then she's at Rachel's*".
    - **POV note:** nothing of the VOTOLATO box on the page (FS-80); Neko on the dock behind her. Ruling 77: the box stays a plant for Dec 17.
  - Ep 21, the last Sunday, `p3/30:286-290` — medium (payoff, held)
    - **Content:** "The box with the Votolatos' name on it ... I never did. It is where it was ... I am not going to tell you why, because I do not know."
    - **POV note:** Ruling 85 Q14; ruling 97 (b). FS-80.
- **Notes:** FS-06. The key and the ticket are plants for a Dec 15-17 payoff the sheet leaves to Week 3 (sheet open question 9).

### FS-64 Rachel's sleepwalk, first seen: the fork, the Suite, the wardrobe (Ep 8 to Ep 12)

- **Payoff:** recurring scene material (`characters/rachel-snyder.md:14`); Ep 8 tells it, Ep 12 shows it — drafted (`p2/01:144-154`; `p2/17:32-99`); Week 3 echoes it (`p3/14:31`, `p3/15:94-98`) — drafted (Ep 18: Pete's one line to the dark; folded here).
- **Payoff content:** Rachel walks in her sleep, worse when something is wrong, eyes open; she goes "to the wardrobe" and finds the letter.
- **Plants:**
  - Ep 8, South Cove, `p2/01:144-154` — medium
    - **Content:** "Rachel walks in her sleep. She has done it since she was small, and she does it worse when something is wrong, and when something is very wrong she does it with her eyes open and will answer you if you speak to her and will not remember in the morning that you did." Page: "She walked last night" / "Dev found her at four. On the end of the dock."
    - **POV note:** Clay "knew what she meant" (Dec 8).
  - Ep 12, the fork, `p2/17:32-62` — medium
    - **Content:** arms at her sides, eyes open, face turned right "toward the one door with the painted sign on it"; "She did not hear me. I know that now and I did not know it then"; "She was going to the wardrobe."
    - **POV note:** "the first time I saw it and I did not know what I was seeing" against Ep 8 (Q180 item 1). The SNYDER file notes it in the mother's hand with *kitchen* (FS-65).
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:29-34`; `p3/15:94-98` — payoff (medium)
    - **Content:** "She'll be sleepwalking," said "very low, not to me" to the dark, "the first thing he had said about Rachel since the landing"; "he did not say Rachel".
    - **POV note:** Pete's line is the sleepwalk's one Week 3 echo; Rachel is held and not on the page (K-1218-04, -28).
- **Notes:** ECHO `p2/17:59`; ruling 59 held the sleepwalk "to Dec 12" as the Ep 11 drafter understood; Ep 8's told version is earlier. FS-24; FS-38.

### FS-65 The SNYDER file: Rachel's sleepwalking, *kitchen*, and "the year the parents —" (Ep 12)

- **Payoff:** none scheduled — orphan. Q15 (the Snyder parents) is unanswered and ruling 58 holds that nothing on the page settles their fate and nobody knows where the dead go.
- **Payoff content:** what the Bruns' file says of the Snyder parents; the year; *kitchen*.
- **Plants:**
  - Ep 12, the room, `p2/19:109-118` — medium
    - **Content:** "my parents had kept a file on Rachel's family since before Rachel was born. Deeds. Boats. Who married whom and when. Arcadia's birth, with a date, in my mother's hand. Rachel's sleepwalking, in my mother's hand, with a year beside it and the word *kitchen*. The year the parents — and I am stopping there ... because Rachel has not read it and it is not mine to give you before it is hers."
    - **POV note:** CANON?-flagged `p2/19:119` (Q173): "The file exists; Clay refuses to read it to Joel. Nothing is decided here." Joel is told it exists.
- **Notes:** FS-64; FS-38; FS-24. A reader inference ("the parents died or went in a year, in a kitchen") is not on the page and must not be made by a later drafter without a ruling (Q15).

### FS-66 ROYAL: *Sworn to the girl* and the mother's list of names (Ep 12)

- **Payoff:** Dec 13 (Hark: "Royals and Godricks"; ruling 2; `plot/part-2-week-spine.md` Dec 13) and Dec 21 (the girl is Sophie; who Clay is, from Sophie) — planned. — **Ep 13 drafted** (Fri Dec 13): "Your parents were Godricks ... Royals and Godricks. One order. Two hands. One hand is sworn to her, and the other hand kept this house." (`p2/24:40-54`; Q194); Hark names Sophie (`p2/21:226`); Dec 21 (who Clay is) planned; Thu Dec 19: Juztin says "He's a Godrick, Mr. Brun. Like your father was." aloud on the Brun dock (`p3/21:193-198`) — drafted. Corrected 2026-12-10 per Ep 21 fold: "Dec 21 (the girl is Sophie; who Clay is, from Sophie) — planned" is drafted: "Royals, the way the box in your father's room says Royal" (`p3/27:170-178`); "You're the boy, Clay." (`p3/27:225-227`).
- **Payoff content:** the order's name and side; who is on the list ("a list of names on it that I knew and names that I did not"); who "the girl" is; whose hand wrote the old papers.
- **Plants:**
  - Ep 12, the room, `p2/19:190-230` — heavy
    - **Content:** a box "alone, not alphabetical, not labelled with a family. One word on the spine in his capitals. ROYAL."; the Park's joke about "the royal family" he thought modesty; "Papers in a hand I did not know, old, and a sheet on top in my mother's hand, newer, with a list of names ... *Sworn to the girl. Until she is grown or until it is finished, whichever is first.*"; "An organization. Not a family."
    - **POV note:** CANON?-flagged `p2/19:210` (Q175): bible/factions.md:232-238 is the canon beat; the line and the list are the drafter's. No name on the list is given; "Melancholia" is not in the room. Clay carries the box to the drafting table and does not open it again (`p2/20:221-223`).
  - Ep 21, the porch, `p3/27:170-178` — medium (payoff, in part)
    - **Content:** "Aretha. Alicia. Royals, the way the box in your father's room says Royal. They were my mother, between them ... They died on the last day of it so that I could get to the door."
    - **POV note:** "Sworn to the girl" is the girl's two mothers; the safe question stays unwritten (FS-75).
- **Notes:** FS-26; FS-16; FS-01. The ROYAL line is a Dec 13 plant for "the day" Clay says he will tell Joel.

### FS-67 The man on the sheet: "he knew I had seen him, and he let me" (Ep 12)

- **Payoff:** Dec 13 (Mr. Panorama is Hark; Van Buuren is Hark; Hark "leads" nothing the ETA does) — planned. FS-05; FS-25. — **Ep 13 drafted** (Fri Dec 13): "I am the card on the table. Yes." / "And you're the man on the sheet." / "Yes." (`p2/21:189-195`); "I let your father see me four times, and he wrote it down each time" (`p2/21:182-185`; Q184); Hark does not lead the ETA (`p2/24:62-87`).
- **Payoff content:** the man his parents could not find is Hark; he "let" the mother see him because he placed them (Godricks).
- **Plants:**
  - Ep 12, the room, `p2/19:235-273` — medium
    - **Content:** "Seen, by my father, three times, at a distance, and by my mother once, and a note beside her once in her hand ...: *he knew I had seen him, and he let me.*" "Dead-ends, all the way down the sheet, in his capitals, each one with a date, going back years."
    - **POV note:** CANON?-flagged `p2/19:270` (Q176); the note is the drafter's. Clay's *Hark* is right; his "leads *them*" is wrong (FS-62).
  - Ep 12, the office at eleven, `p2/20:219-250` — medium
    - **Content:** "Two men on this water nobody sees ... the same shape"; "I was done with [not drawing the line]."
    - **POV note:** FS-25.
  - Ep 13, "four times ... eleven years", `p2/21:182-187` — medium
    - **Content:** "I let your father see me four times, and he wrote it down each time ... He looked for me for eleven years, Clay ... He looked after you."
    - **POV note:** Ep 12's sheet has three by the father and one by the mother (Q184). "Eleven years" matches the 1992 arrival (`characters/hark.md:88-89`).
- **Notes:** The sheet goes back on its shelf with Clay's two theories on its back (`p2/19:254-278`); the page has a loose sheet and no name.

### FS-68 The ledgers: the lake in twenty volumes and the last entry (Ep 12)

- **Payoff:** none scheduled — orphan. No file says what the ledgers are for or who reads them.
- **Payoff content:** why the Bruns kept the lake; whose hands copied the first pages; the last entry, "a boat bought in Flat Rock in the first week of May".
- **Plants:**
  - Ep 12, the room, `p2/19:169-185` — medium
    - **Content:** "Ledgers, tall, bound in the green cloth the Board uses, twenty of them ... Every dock in Nevermere, by suburb, by canal, with the house and the family and the boats and the year the dock was built and the year the boat was bought, in two hands, his and hers ... the first pages were in hands I did not know, copied ... the last entry in the last ledger was a boat bought in Flat Rock in the first week of May." "They had been keeping it the way the Machine keeps the tunnels, a little further each year, because somebody before them had, and nobody had written down why."
    - **POV note:** Flag *they kept the lake* under *why this house*. The "boat bought in Flat Rock" is an unmarked orphan; Flat Rock Village is Kennedy's clothier's place (FS-63) and no file links them; the page does not.
- **Notes:** FS-16. The ledgers are the Bruns' file of the Park's boats; the ARTARE box's absence is the one gap.

### FS-69 Fisher as president, and who tells Fake (Ep 12)

- **Payoff:** Dec 17 (Fisher dies, "Willason first, Fisher second", ruling 90; he is "the Board's vice president" at `p3/11:121`) — planned; drift against Ep 12 logged (Q180 item 11). FS-52 closed on Dec 11; ruling 43 (Fake learns what his father was on Dec 11) is the other half (Q171).
- **Payoff content:** the Board's succession (writer-side: Fisher is the Board's hand after Mr. Wittle); who tells Fake and what he is told.
- **Plants:**
  - Ep 12, Page's account, `p2/18:43-65` — medium
    - **Content:** "He's president as of six this morning. He went to the hospital at eight and told Fake himself ... he had done it right ... sat an hour, and Fake had asked him where his keys were."
    - **POV note:** CANON?-flagged `p2/18:71` (Q169): ruling 6 had Fisher vice president and Wittle president; the page promotes him. Clay: "a Board vice president had done it for me at eight o'clock" and "in my head he was still in the dinner jacket he had worn on Saturday" (ruling 83).
  - Ep 12, the school dock, `p2/18:98-101`; `p2/18:173-182` — medium
    - **Content:** Fisher "in front, in the dinner jacket's daytime brother", reads nothing himself (Eve reads); "The Board has done this before ... Go home before dark."
    - **POV note:** says what he is handed, now as president (sheet).
  - Ep 14, the Ball, `p2/27:141-147` — medium
    - **Content:** "The Board is glad you came." / "The chair came." / "Yes. I see that it did." "that was the Board's whole conversation with the Machine on the fourteenth of December."
    - **POV note:** Fisher as the Board's president, hosting; the callback to Ep 12's look at the water has the order reversed (Q239 item 8). FS-52.
- **Notes:** FS-52; FS-45; FS-55.

### FS-70 The Day of Mourning's order: who is read, who is not; Samuel Lovato "a space the size of a man" (Ep 12)

- **Payoff:** Sam Lovato: the Dec 18 count includes him (ruling 75) — planned (not an identity); the order and the omissions: none scheduled — orphan.
- **Payoff content:** why Arcadia ("read on Saturday ... the Board did not read a name twice") and "the four from November" are not read; who Sam Lovato was.
- **Plants:**
  - Ep 12, the school dock, `p2/18:121-171` — medium
    - **Content:** Thomas McWaters, Margaret Smith, Whitney Taylor, Stephen Wittle, Samuel Lovato; "She did not read Arcadia ... She did not read the four from November. I noticed that too." Flag: *Samuel Lovato.* "I am leaving a space here the size of a man for whoever does."
    - **POV note:** CANON?-flagged `p2/18:150` (Q170); Arcadia "read ... by Fisher, in one word" does not match Ep 7 `28:225-226` (Q180 item 10).
- **Notes:** FS-04; FS-46; Q156.

### FS-71 The needle: an object, never the word for her death (Ep 13)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/21` to `p2/24` for Ep 13); Week 1 files are cited bare `NN:lines`. FS-71 to FS-80 are new at the Ep 13 fold; Ep 13 plants on earlier chains (FS-01 to FS-67) are appended to those chains.

- **Payoff:** none scheduled in Book 1 — orphan (ruling 77: "The needle is an object on the page, never the word for her death"). Writer-side (spine, `plot/part-2-week-spine.md:63, 206, 958, 1059`): Hark's needle; the staging; Andrew on the other side.
- **Payoff content:** what the needle held and did; that the death is staged (writer-side only; Clay must not know, ruling 4).
- **Plants:**
  - Ep 13, the fall, `p2/23:139-143` — heavy
    - **Content:** "Something fell out of it onto my mother's floor, small, bright, and rang once on the boards, the way a pin rings. I am going to tell you what I saw and no more than what I saw. A needle. Not a sewing needle. The other kind."
    - **POV note:** seen and named as what it is, not what it does; Clay does not call it a suicide or a poison; "the other kind" is the page's one word. CANON?-flagged `p2/23:145` (Q191).
  - Ep 13, the empty room, `p2/23:209-213` — subtle
    - **Content:** "my mother's needle-tin was on the mantel where it had been since May and the needle that had rung on the floor was not anywhere."
    - **POV note:** the sewing needle and the other kind sit in the same room (the mother's tin; the confessor's needle); no tie drawn.
- **Notes:** Sheet open question 6: whether the word "needle" is withheld entirely; kept (ruling 77). FS-01; FS-72; FS-46.

### FS-72 The four men in no coats and the path through the pine (Ep 13)

- **Payoff:** none scheduled in Book 1 — orphan. Writer-side: Hark's arrangement of the staged death; Pinkers' tie (Page lets them, Juztin: "Let them. Come away."). Ep 14's opening may carry Clay's "I have asked since" (ruling 76 and `p2/23:213-214`). — Ep 14 carries it: Clay tells the Machine "I don't know where they took her" (`p2/26:51-52`), drafted
- **Payoff content:** who the four men are and where they took her (never on the page).
- **Plants:**
  - Ep 13, the front room, `p2/23:163-213` — heavy
    - **Content:** "Men in no coats I knew, four of them ... as if they had been sent for and knew the house, and Page did not stop them and her hand came out of her coat empty." Juztin: "Let them." ... "I saw her hand once, on the boards, open, and then ... four backs." "I did not ask where they had taken her. I have asked since. I have not been told."
    - **POV note:** "Not Pinkers. Not Pinkertons"; Clay files it under FS-46, "where they take everybody", which is his and may be wrong. CANON?-flagged `p2/23:216` (Q192).
  - Ep 13, the telling, `p2/24:158-163` — subtle
    - **Content:** Hark leaves "by the front door. The men in no coats had gone by it; he went by it; the path through the pine, not the water."
    - **POV note:** the only link between Hark and the men is the door.
  - Ep 14, "four men in no coats", `p2/25:171-173` — subtle
    - **Content:** "My house had been walked into on Friday by a girl through a door nobody uses and then by four men in no coats whom I knew by face and could not have stopped."
    - **POV note:** "whom I knew by face" reads against Ep 13's "Men in no coats I knew ... Not Pinkers. Not Pinkertons." (Q239 item 2).
- **Notes:** Ruling 4, 13-C (A). FS-46; FS-71; FS-60.

### FS-73 *Alignment*: the word, the door, "you have felt it once" (Ep 13)

- **Payoff:** Dec 20 (the Fairway; "Sophie is more than he thought, felt at the Fairway", `plot/part-3-week-spine.md:192`) and Dec 21 (Sophie tells him who he is, ruling 2) — planned; the tie to this line is unscheduled. Corrected 2026-12-10 per Ep 21 fold: "Dec 21 (Sophie tells him who he is) — planned" is drafted: "The door opened on Alignment. It is not a thing you have. It is a thing two people are" (`p3/29:158-160`); the Dec 20 felt beat is paid in the telling (`p3/27:52-385`).
- **Payoff content:** what *Alignment* is (the book's own title word, `bible/book-of-alignment.md`); what it was at the door; "felt it twice".
- **Plants:**
  - Ep 13, line Seven, `p2/24:126-142` — heavy
    - **Content:** "There is a word for what you felt at the door ... The word is *Alignment*. I am going to give you the word and nothing else tonight, because the word is the whole of it and you will not believe that until you have felt it twice, and you have felt it once." Clay writes it on the back of his hand; flag *Alignment.* "On a page by itself."
    - **POV note:** Hark knows the Dec 11 door without being told. The ring is not said (K-1213-56). No CANON? flag of its own; the neighbouring flags are `p2/24:90` (Q195) and `p2/24:126` (Q196).
  - Ep 14, the flag, `p2/28:62-95` — medium
    - **Content:** "(Flag: *it did not move.* Under *Alignment*, which I said I would not put anything under. I have put one thing under it. I am stopping there.)"
    - **POV note:** The first entry under the Ep 13 flag; Clay does not say what the thing on his chest is.
  - Ep 16, the cell, `p3/07:127-153` — medium (the word withheld)
    - **Content:** Simone: "Over the one word ... The thing your parents stood in front of, that the girl has, that this whole place is built around. The old man thought it was a *gift* ... Bishop thought it was a weapon." Clay: "The word she had not said had been said to me on Friday by the old man himself ... I had carried it since like a stone in a pocket ... the way I gave it to you on the thirteenth and am not going to again."
    - **POV note:** *Alignment* is written once, Ep 13 `p2/24:139-141` (ruling 94 Ep 16 (1); ruling 98 (4), after keeper-3 and #121); not written in Ep 16. The Bruns "stood in front of" it (ruling 94 (3); `bible/factions.md:217-223`: they protect, they do not hold).
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/11:106-112`
    - **Content:** "on the thirteenth the old man had used it in his house ... and had used another word beside it that was my parents', and had not said much more." Alignment is not written ("the other word beside it"); ruling 94 Ep 17 (3): the Park-joke clause is cut.
    - **POV note:** The word Royal is given "half" and the other word is held.
  - Ep 21, the second face, `p3/29:149-160` — heavy (payoff)
    - **Content:** "Then the sound ... it did not come through the floor. It came through *her*, and through me ... he gave me the word on the thirteenth and I wrote it on my hand. I am going to use the word once and put it away. The door opened on Alignment."
    - **POV note:** `bible/alignment.md:66-74`; the word used once (ruling 28 keeps *Book of Alignment* unwritten).
- **Notes:** FS-58; FS-03; FS-27. The sheet's "felt it twice" is a forward hint (the second time is the Fairway, planned).

### FS-74 "Time is a god": "the ones who learn to stand where it is going to be" (Ep 13)

- **Payoff:** none scheduled — orphan; canon asks the show to "let it land without irony and without rebuttal" (`characters/hark.md:106-116`). The Dec 13 sign-off option "Time is a god, or what Clay did with it" (`plot/part-2-week-spine.md:1098`) is not taken: the page's sign-off is "Turn the page." Ep 21 fold: "The thing Hark told you was a god." (`p3/27:299`) names Time, in Sophie's account of what the unchosen would end; no irony, no rebuttal on the page.
- **Payoff content:** what Clay did with it (the book's frame).
- **Plants:**
  - Ep 13, line Six, `p2/24:107-124` — heavy
    - **Content:** "Time is a god ... the mother nature of the universe, Clay. It is the only thing I have ever met that always wins ... You have had a week in which it won six times in your sight ... The ones who last are the ones who learn to stand where it is going to be."
    - **POV note:** "I have turned it over for eleven months and I have not got to the bottom of it ... the only thing anyone said to me in December that has got larger instead of smaller." CANON?-flagged `p2/24:126` (Q196).
- **Notes:** FS-05.

### FS-75 The safe question: refused on the page (Ep 13)

- **Payoff:** none scheduled — orphan (the content of the question is "in no file", `plot/part-2-week-spine.md:929`); Q13.1 (b): Clay will not write it.
- **Payoff content:** what the question is and what it is for.
- **Plants:**
  - Ep 13, Hark's door, `p2/21:120-160` — heavy
    - **Content:** "Your father asked me a question once ... a thing he had been taught to say to a man he was not sure of"; "My mother taught it to me in the kitchen when I was seven ... and my father made me say it back to him on the dock until I had it, and they never once told me what it was for"; "It is the one thing of theirs I have that nobody else has read. You will forgive me one."
    - **POV note:** the first half is Hark's (in the mother's words), the second Clay's (in the father's); the Pinkers laugh: "They have known since before you were born." CANON?-flagged `p2/21:147-157` (Q187).
- **Notes:** FS-66; FS-60; FS-16.

### FS-76 Born Curious, the year 2,829, Bishop and the Oust (Ep 13)

- **Payoff:** Dec 19 (Bishop's parents line, ruling 32: "Your parents did not save the world, Clay. They prolonged the crime that destroyed it.", said kindly and heard as a riddle, `p3/19:273-298`) — drafted; Dec 21 (Sophie: who Clay is, Melancholia, the ark, ruling 2) — planned. The founder is not named (ruling 39). Corrected 2026-12-10 per Ep 21 fold: "Dec 21 (Sophie: who Clay is, Melancholia, the ark, ruling 2) — planned" is drafted in part (`p3/27:95-305`): the Oust's front half (`p3/27:199-217`), Melancholia and 1889 (`p3/27:129-140`); the word *ark* is not on the page.
- **Payoff content:** what BC was, who "the people who made it" were, what the ETA wants ("You would build a house on it").
- **Plants:**
  - Ep 13, line Four, `p2/24:72-90` — heavy
    - **Content:** "There was a company once, a long way from here, in a year I am going to give you and you are not going to believe ... It was called Born Curious. It was founded in the year two thousand eight hundred and twenty-nine ... A man named Bishop took it from the people who made it. The taking has a name too. They call it the Oust ... I am not going to tell you tonight what they wanted."
    - **POV note:** Clay says nothing of a future year; Rachel "made a sound"; Kennedy's hair goes in. CANON?-flagged `p2/24:90` (Q195). Ruling 85: Clay gives the Machine "the ETA, Bishop in the Oust" on Dec 14.
  - Ep 19, the seventh line, `p3/19:273-298` — heavy
    - **Content:** "Your parents did not save the world, Clay. They prolonged the crime that destroyed it."; Clay: "a riddle, the kind a man sets you before he kills you so that you die working it. A threat with a shape in it I could not read. I have read it since. I am not going to tell you what it says."
    - **POV note:** Ruling 32: threat or riddle, not history; no Born Curious, no 2,829, no Oust, no Melancholia or ark in Bishop's mouth (ruling 27, 19-C). Ruling 76: nobody names the killer. FS-113.
  - Ep 21, the porch, `p3/27:199-217` — heavy (payoff, in part)
    - **Content:** "Hark told you about the Oust. He stopped there. I'm going back further than he did ... Five thousand years. Pete's number. There was a village on a hill ... Two of them were two years old. A boy and a girl."
    - **POV note:** Born Curious and 2,829 are not repeated; the second man is Hark; the first man is not named.
- **Notes:** FS-22; FS-04; FS-05.

### FS-77 The Fon Brun can run: "what that says about my father" (Ep 13)

- **Payoff:** none scheduled — orphan. Sheet forward hint: the stop below the Fairway (Dec 20, `plot/part-3-week-spine.md:164, 1024`).
- **Payoff content:** why the Bruns built a quiet boat that can catch a boat built to run.
- **Plants:**
  - Ep 13, Flat Rock, `p2/22:46-56` — medium
    - **Content:** "It can run flat out. It can run flat out with its lower hull flooded ... It was built so that a boy could get home quiet ... my father's quiet boat caught a boat built to run inside four minutes, and that I do not know what that says about my father, and that I have put it in the column."
    - **POV note:** ECHO `p2/22:56` (Ep 2 `05`; Ep 8 `p2/01`). The speed is the drafter's.
- **Notes:** FS-16; FS-68.

### FS-78 "He said you would": who, and "this afternoon" (Ep 13)

- **Payoff:** none scheduled — orphan on the page; writer-side: Hark ("You are going to find out this afternoon", `p2/21:236-237`). Clay's inference at `p2/24:250-255` is the only link.
- **Payoff content:** who "he" is (Hark), and how Sophie knew Clay would come.
- **Plants:**
  - Ep 13, Hark's room, `p2/21:236-237` — medium
    - **Content:** "Protect her. At all costs. I am not going to tell you what that means yet. You are going to find out this afternoon."
  - Ep 13, the stern, `p2/22:201-207` — medium
    - **Content:** "You came." / "Yes." / "He said you would." / "Who." She did not answer.
    - **POV note:** CANON?-flagged `p2/21:239` (Q188). Ruling 46.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/13:209`
    - **Content:** "He said you'd have the ring." Another "He said" with a "he" Clay does not name: "*He said.* I did not ask who." (`p3/13:211`). Writer-side: Andrew via Pete (ruling 10); the Dec 13 "He said you would" is Hark. FS-98.
- **Notes:** FS-26; FS-31; Q199 item 6.

### FS-79 Hark's partner (Ep 13)

- **Payoff:** Dec 16 (Pete returns; Andrew's name arrives, rulings 10, 39, 42) — **drafted** (`p3/09:149`: "His name is Andrew Copeland"; "I had never heard it ... it was only a name", `p3/09:151-155`); the partner is never named on the page before then (Q13.3 (a)).
- **Payoff content:** who the partner is (writer-side: Andrew Copeland).
- **Plants:**
  - Ep 13, the telling, `p2/24:22-27`, `p2/24:161-163` — medium
    - **Content:** "a second man, behind him, by the window where the light was not, whom I am not going to describe ... I have been told *a partner*, in the voice that does not take a second question"; "The second man went with him and I did not see him go."
    - **POV note:** no white suit, no green tie. CANON?-flagged `p2/24:32 [cut in voice pass]` (Q193).
  - Ep 16, the kitchen, `p3/09:149-155` — payoff (medium)
    - **Content:** "His name is Andrew Copeland." / "I had never heard it. I want that plain. I had sat across from the old man on Friday in my own front room and he had talked of a company and a founder and had not once said the founder's name, and I had not asked,, and on the sixteenth my best friend said it across a table and it was only a name. Two words. A man in a white suit."
    - **POV note:** the page does not say Hark's partner is Andrew (the "second man", `p2/24:22-27`, is still unnamed and undescribed); the link is the reader's. Ruling 39 held the name off Dec 13; the spine's Q13.5 (a) line ("the connection lands") is not taken. The doubled comma at `p3/09:154` is a typo (Q215).
  - Ep 19, Bishop on the page, `p3/19:133-182` — medium
    - **Content:** Bishop in Clay's mother's chair; "Mr. Brun. Sit down."
    - **POV note:** Bishop says nothing of a partner or of Hark by name; Simone's Dec 16 telling stands. FS-05.
- **Notes:** FS-35; FS-05.

### FS-80 The broken "tomorrow": the VOTOLATO box on Dec 13 (Ep 12 to Ep 13)

- **Payoff:** Dec 17 (Votolato revealed ETA; ruling 77: the box "stays as a plant for Dec 17"; ruling 85 Q14: Week 3 opens it or Clay says by Dec 21 he never did) — planned — **Dec 17 drafted without the box** (not mentioned in `p3/10`-`p3/13`; the only "box" word is `p3/11:165 [cut in voice pass]`, "I am boxing nothing"); ruling 93 N3 puts one clause in Ep 21's not-asked list. FS-63. Ep 21 drafted: answered, not opened: "I never did." (`p3/30:286-290`).
- **Payoff content:** what the Bruns kept on the Votolatos; why Clay did not keep his promise on Dec 13. Settled by ruling 97 (b): Clay never handled the box (Ep 12 `p2/19:137-139`, `p2/20:204-207`); "ten tomorrows" is counted from the Nov-2003 desk, not from Dec 22.
- **Plants:**
  - Ep 12, `p2/20:213-215` — the promise: "I will open the box tomorrow. I am writing that so that you can hold me to it."
  - Ep 13, `p2/21` to `p2/24` — absence: the box is not mentioned on Dec 13 (sheet open question 12: "no room in the day"). Kennedy is in his kitchen at three and his bed at midnight and he does not tell her.
    - **POV note:** Nov-2003 Clay does not say he failed. Q183 item 2.
  - Ep 14, absence, `p2/25`-`p2/28` — absence
    - **Content:** The VOTOLATO box is not mentioned on Dec 14 ("I will open the box tomorrow", `p2/20:214-220`, now two days broken); the ARTARE folder and the ROYAL box likewise.
    - **POV note:** Ruling 85 Q14; ruling 77: the plant stays for Dec 17 (Ep 17 drafted without it). Q183 item 2.
  - Ep 15, the day, `p3/01`-`p3/04` — absence
    - **Content:** The VOTOLATO box is not mentioned on Dec 15; Clay sees Votolato at the burial, the cafe and the clothier's and does not think of the box; Kennedy is under his roof tonight. Ruling 97 (b): Clay never handled the box.
    - **POV note:** The "tomorrow" stays unspoken; the plant stays for Dec 17. Q183 item 2.
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), absence, `p3/10`-`p3/13`
    - **Content:** The box is not mentioned on Dec 17; Clay sees Votolato in the bow and does not think of it; "I am boxing nothing" (`p3/11:165 [cut in voice pass]`) is about Eve, not the box. Ruling 77: "stays as a plant for Dec 17"; ruling 85 Q14 and ruling 93 N3: Week 3 opens it or Ep 21's not-asked list says he never did (`p3/27:332-345`).
    - **POV note:** The "tomorrow" stays unspoken. Q183 item 2; FS-63.
- **Notes:** FS-63; FS-06.

### FS-81 The closed box, the stone and "I am recording the decision. I am not reading it" (Ep 15)

Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/01` to `p3/04` for Ep 15); Week 2 files `p2/NN:lines`; Week 1 files bare. FS-81 to FS-88 are new at the Ep 15 fold; Ep 15 plants on earlier chains are appended to those chains (FS-01, FS-06, FS-10, FS-23, FS-34, FS-35, FS-46, FS-80, FS-09 "Ep 15 additions"). Ep 14 (Sat Dec 14) not yet folded; its fold goes before this block. (Ep 14 folded 2026-12-10, above.)

- **Payoff:** none scheduled in Book 1 — orphan (ruling 4: "Closed casket Dec 15. Nov-2003 Clay does not know she lives"). Writer-side: the staged death (rulings 4, 13-C (A)); Lamar alive with Andrew (`characters/lamar-artare.md:93-103`; Book 2's Lamar-perspective season). Never a wink on the page.
- **Payoff content:** why the lid was down; that the stone was cut "Saturday" (the staging's work).
- **Plants:**
  - Ep 15, the burial, `p3/01:113-125` — heavy
    - **Content:** "The box was closed ... the lid was down, and nobody said why, and I did not ask ... I thought, in words, *I am not going to ask*, the way you decide not to open a door you have been told is unlocked ... I am recording the decision. I am not reading it."
    - **POV note:** Q15.1b (a), CHOSEN: the first read sees grief, the second the staging. A Nov-2003 line; Clay does not say what the "door" is.
  - Ep 15, the stone, `p3/01:157-177` — medium
    - **Content:** "Her stone was already up ... The Board does not wait for stone ... LAMAR ARTARE. Two dates under it ... I do not *know* that it is a lie. I know that I do not know that it is true."
    - **POV note:** CANON?-flagged `p3/01:176 [cut in voice pass]` (Q203, accepted as part of the staging, ruling 94 C). Read as her false biography ("no before"), not a doubt that she died; the last sentence sits on the edge of a wink (Q209 item 3).
  - Ep 15, the address, `p3/01:182-215`; the second place, `p3/03:294-304` — medium
    - **Content:** "You held my face on the hill ... it is the one place in three years I cannot find [the lie]"; Oasii's "I'm sorry about the girl, Mr. Brun" "like a man at a graveside".
    - **POV note:** two places where Lamar's love cannot be unfound: the second read is that it was true (Book 2).
  - Ep 15, Clay's room, `p3/04:352-354` — subtle
    - **Content:** "the only person who could tell me what the water said to her is in the ground up the Limerock under a stone I would not read."
    - **POV note:** Nov-2003 Clay says "in the ground".
- **Notes:** FS-01; FS-71; FS-72; FS-46; Q192; Q203; Q209 item 3.

### FS-82 The fourth cut "for nobody yet", the wall and the count of the row (Ep 15)

- **Payoff:** Sun Dec 22, Ron's burial in the Board's day, off the page (ruling 87); the wall (Dec 21, `bible/macro.md:314-315`) — planned; the open cut is the "next". — Ep 20: the row at the end of the slope has "three new holes ... and a fourth, beyond those, with its cloth on" (`p3/23:76-88`, `p3/23:319-322`); "I was wrong by one" is paid in Ep 21 `p3/30:19-21` (ruling 100 (7)); Ron's burial "the twenty-second" is Clay's inference (`p3/25:186-189`; ruling 87). Ep 21 fold: re-read: the fourth cut and "I looked at that cloth on Friday and put her under it, and it was him" (`p3/30:11-23`).
- **Payoff content:** who goes into the fourth cut; what Sophie's half-beat at the wall past Arcadia's stone is.
- **Plants:**
  - Ep 15, the row, `p3/01:249-267` — medium
    - **Content:** "(Flag: *the row.* Three, and three, and one, and four.)" Three buried today; three earlier-in-the-week stones (Wittle, Lovato, Arcadia); one old (a name "from the second day of this notebook": McWaters); four from November. "A fourth cut, for nobody yet, with its cloth on"; "I took the whole of it in once and held it and let it go." "(Flag: nothing. I am leaving the space again. I have left three spaces for her now and I am going to need a page for them.)"
    - **POV note:** the clay smell is the Ep 1 nose form. "The wall was over us the whole time ... She did. Once. A half-beat, going past Arcadia's stone, her head turning toward it and stopping and coming back, the way a boat checks on a line." (`p3/01:260-264`; FS-08; FS-26).
  - Ep 20, the row, `p3/23:76-88`; `p3/23:319-322` — heavy
    - **Content:** "On Friday the fourth cut had a name. And there were two more beside it ... and a fourth, beyond those, with its cloth on." "I was wrong by one and I will give you the one when I get to it."
    - **POV note:** Paid at Ep 21 `p3/30:19-21` ("I looked at that cloth on Friday and put her under it, and it was him"; ruling 100 (7)); Ron's burial is the Board's Sunday (ruling 87).
  - Ep 21, the burial, `p3/30:11-23` — heavy (payoff)
    - **Content:** "The fourth cut at the end of the row had its cloth off at ten in the morning and Ron Zanaty went into it ... I looked at that cloth on Friday and put her under it, and it was him."
    - **POV note:** "her" is unnamed on both pages (Q251 item 4).
- **Notes:** The fourth cut: no name on the page; Ron dies Dec 20 and is buried Dec 22 (ruling 87). The five legend families: Snyder, Wittle, Taylor with stones; Stone and Zanaty without (FS-85).

### FS-83 "Mr. Brun": Oasii knew Clay's father; "I did not understand it then" (Ep 15)

- **Payoff:** Week 3 / Book 2 (Oasii a Godrick doubling as Bishop's right hand; `characters/supporting.md:41-45`; `bible/factions.md:188-189, 217-230`) — planned; **Dec 19 drafted in part**: Oasii at Bishop's right hand (`p3/19:117-133`), "I told him the cellar" and "I wanted to be *brought*" (`p3/21:159-183`), Juztin's "He's a Godrick, Mr. Brun. Like your father was." (`p3/21:193-198`; ruling 33); how Oasii knew the Bruns stays withheld; the page withholds ("I am leaving it there").
- **Payoff content:** how Oasii knew the Bruns; why the capture was easy ("captured" is Bishop's read).
- **Plants:**
  - Ep 15, the door, `p3/03:36-57` — heavy
    - **Content:** A man at the threshold "with both his hands flat on the metal"; "He didn't run ... looked round at them like they were late"; "Take me to your president"; "walked in front of them and didn't look back once"; "I did not understand it then. I am leaving it there."
    - **POV note:** Nov-2003 Clay has a second read and withholds it. Hark's hand in the easy capture is the spine's second read.
  - Ep 15, the chair, `p3/03:94-100`, `p3/03:117-118` — medium
    - **Content:** "'Mr. Brun,' he said ... My father was Mr. Brun ... he had known there was a Mr. Brun before me, and that he was not going to tell me how." "*Mister*, if you were raised that way. I hear you were."
    - **POV note:** the sheet's flag 6; consistent with `bible/factions.md:217-230`; a plant, not a reveal.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/17:70-96`; `p3/17:233-239` — medium
    - **Content:** "Mr. Brun." / "Mr. Oasii." / "You've a lot of lanterns for a house nobody keeps."; hands tied, "palms up", turned palms down "the second time"; "I have put that beside the hands up at the door at the bottom of the mountain, and I have put the two of them beside *I am the one who sits nearest*, and I have not opened any of it."
    - **POV note:** The Godrick side stays unread. FS-109; ruling 75.
  - Ep 19, the iron door and the dock, `p3/18:123-127`; `p3/18:236-248`; `p3/21:147-218` — heavy
    - **Content:** Oasii "stopped at the iron door and looked at it the way he had looked at the other door with his palms flat on the metal, and did not touch this one"; "They'll be waiting, Mr. Brun"; "I have been doing this for longer than you have been alive, son"; "*Mister*, if you were raised that way."
    - **POV note:** How he knew the Bruns is still withheld; "Like your father was" (Juztin) says only that Clay's father was a Godrick. FS-116.
- **Notes:** FS-05; FS-58 (the open door); FS-84; Q207 item 6.

### FS-84 "Where is she?" / "Good." (Ep 15)

- **Payoff:** none scheduled — orphan until ruled; the page boxes it ("I do not know what box it goes in", `p3/03:206 [cut in voice pass]`).
- **Payoff content:** why Oasii is glad Clay does not know where "she" is; what the ETA knows of Sophie's location.
- **Plants:**
  - Ep 15, the chair, `p3/03:174-190` — heavy
    - **Content:** "Where is she?" (the only question he asked) / Clay "nothing with my face" / "No. I didn't think so. Good." "the way my father said it when I tied a knot right."
    - **POV note:** Clay reads that the ETA does not have the location (K-1215-36); Oasii's side (a Godrick) is the second read.
  - Ep 16, the white room, `p3/06:95-99`; `p3/06:238-240` — payoff, first reading (medium)
    - **Content:** "I understood for the first time what he had meant by *good*, and I would have given a great deal to be able to tell him so"; the woman's "No. You don't." "did not sound pleased ... with Oasii the *good* had sounded pleased and I have boxed it and not known the box".
    - **POV note:** the *good* box gets a first reading (he is glad Clay does not know a name) and stays boxed (`p3/06:143-267`). Oasii's Godrick side is still the second read.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/17:188-239` — payoff, second reading (heavy)
    - **Content:** On Dec 15 Oasii asked "Where is she?" and said "Good" when Clay had nothing; on Dec 18 he says where the girls are held and that "He'll want to see her. He has wanted to see her for a very long time"; "he did not ask ... where the girl was being kept beyond what he had told us".
    - **POV note:** The *good* box stays boxed; Clay's flag: "Not Bishop's face." FS-109.
- **Notes:** FS-83; FS-26; FS-05.

### FS-85 The dock legend is the list: reading, not shopping (Ep 15)

- **Payoff:** Dec 21 (what the list is for; the node list, `bible/coherence.md:163-174`) — planned; the page: "That's above the chair I'm in." Ep 21 fold: not paid on the page: the lanterns' column counts the month's dead (`p3/28:145-169`), not the legend's five; grep `p3/27`-`p3/31` for "list" finds no use.
- **Payoff content:** the five families (Snyder, Stone, Zanaty, Wittle, Taylor) as the ETA's nodes; why.
- **Plants:**
  - Ep 1, the dock fire, `02:129-172` — medium
    - **Content:** Pete's legend of the man who "built this water"; the five families; "Hark".
    - **POV note:** Oasii: "your friend's legend has been telling it wrong at fires."
  - Ep 4, the table, Dec 4 (as Clay tells it in Ep 15, `p3/03:220-224`) — medium
    - **Content:** "they are not shopping for us", said "at the end of the oak, with twenty-five frightened boys along the wall".
    - **POV note:** Clay quotes himself; Ep 4 `15` is the page (not re-read at this fold).
  - Ep 15, the Brook, `p3/03:218-251` — heavy
    - **Content:** "Nobody on this water died by accident ... Not the man at your school. Not the woman with the bread. Not the girl who sang on your boat with the sound down ... You've got the list, son. You say it at your fires ... Who do you think wrote it down first? ... They were never shopping. They were *reading*." "I had been counting the dead by the week for six weeks and they had been counting them by *name*." "That's above the chair I'm in."
    - **POV note:** ruling 52 (accepted as plants): Ron as the source of "the girl who sang on your boat with the sound down" (second read); the legend's five said aloud as "the list". Keeper-3 B. SMALL: "woman with the bread" is Mrs. Zanaty's bread (alive), "six weeks" is "seven" (Q208). Two names without a stone: Stone and Zanaty (canon; Evan is in the room, Ron in a bed).
- **Notes:** FS-04; FS-62 (*them*); FS-53; Q207 items 2-3.

### FS-86 "You can always tell from the small ones" (Ep 5 to Ep 15)

- **Payoff:** Sun Dec 15, the doorway (`p3/04:113-115`) — drafted: "You can always tell from the small ones. Somebody told me that on a mountain, and I did not hear it until a girl said it to me in a doorway." (Kennedy's "He doesn't drink coffee".) Ep 21: recalled: "You said you could always tell from the small ones." (`p3/27:159-160`).
- **Payoff content:** the small tell (the unneeded gas, the coffee never drunk, the paper unturned) is how a man gives himself away; Sophie's line is the second read of how things end (FS-26).
- **Plants:**
  - Ep 5, the maroon window and the porch, `19:182-183`; `20:215`; `20:287` — heavy
    - **Content:** Sophie: "You can always tell from the small ones. Nobody ever watches the small ones." (a line about how things end); Clay carries it down.
    - **POV note:** Ep 7 `28:179` ("small ones") is a third use (not re-read).
  - Ep 14, the small ones, `p2/26:180-182` — medium
    - **Content:** "The Board does this. It has always done this. You can always tell from the small ones." (Clay's paraphrase of Sophie's porch line, after "habit".)
    - **POV note:** The plant for the Dec 15 doorway payoff (`p3/04:113-115`); "small ones" is the Ep 5 line (`20:215`), the Ep 7 third use (`28:179`), and this fourth.
- **Notes:** FS-26; FS-06; Q15.4 (a).

### FS-87 The flat hand and "I know the walk" (Ep 2 to Ep 15)

- **Payoff:** Tue Dec 17 (Votolato revealed ETA) — planned for his side — drafted for his side (`p3/12:196-217`: Votolato's own hand "flat, palm out ... holding the boats behind him *off*", `p3/12:207-211`); Thu Dec 19 (the flat hand again, held against his own men at the foot of Clay's stairs and then open, `p3/20:45-57`, `p3/20:108-113`) — drafted; the figure's identity is not scheduled (`plot/part-3-forever-in-time.md:32-33`: unnamed).
- **Payoff content:** who the man in the long coat and hat is; what a Pinker's eye knows of the walk.
- **Plants:**
  - Ep 15, the cafe, `p3/04:118-154` — heavy
    - **Content:** One hand flat on the table, lifted, four minutes beside Votolato's table; "(Flag: *the hand flat on the table.* Four of those now. Mondamin. The door. Sophie on Whitney's stone. A man in a hat.)"; Page: "I know the walk." / "Whose." / "I don't know whose."
    - **POV note:** ruling 52: Page's line an accepted plant; the figure is unseen in face, height, age. The flat hand recurs: the old woman on the deck (Ep 2 `07`), Clay on the door (Ep 2 `08`), Oasii's own hands flat on the metal (`p3/03:39-40`), Sophie's hand on Whitney's stone (`p3/01:229-231`).
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), the bow, `p3/12:207-213`
    - **Content:** Votolato's own "hand up, flat, palm out, the way you hold a boat off a dock"; "his daughter put her hands flat on a shop window in Flat Rock on Sunday and hold something off the same way"; Clay: "the stance before ... the face". The flat hand (Mondamin, the door, Sophie on Whitney's stone, the man in a hat, Oasii's hands on the door) recurs as the ETA man's gesture at the head of the boats.
    - **POV note:** The figure in the long coat and hat on Dec 15 is not identified on Dec 17 (the page does not say whether it was the same man who stood beside him; Votolato's hat is "in his hands" on the slope, `p3/12:204-205`). Notes: FS-06.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/17:170-172`; `p3/17:222-233` — medium
    - **Content:** Ben Lee's hands "flat on the table, both, palms down" at "the Hill"; Oasii's tied hands palms up on the wood, turned down once ("the second time I had seen him do that") and back "Nothing in them."
    - **POV note:** Two flat-hand beats that are not Votolato's; FS-83.
- **Notes:** FS-06; FS-26 (Sophie's hand); FS-83 (Oasii's hands on the door); Q207 item 4.

### FS-88 Sophie's "Yes" and the quiet air (Ep 15)

- **Payoff:** Dec 21 (who Sophie is; the library) — planned; ruling 46: oddness, not foreknowledge. Fri Dec 20 (Ep 20): "the air did the thing" again, on the Fairway (`p3/26:100-110`) — drafted; the explanation stays Dec 21's (ruling 46). Corrected 2026-12-10 per Ep 21 fold: "Dec 21 (who Sophie is; the library) — planned" is drafted: "the air did the thing. I am not going to flag the air anymore. I know what it is." (`p3/27:84-86`); the front hall "did the thing, which it had never done there, because she had never been in it" (`p3/29:22-23`).
- **Payoff content:** how Sophie answers "He's gone" before she is told; the quiet "when it is the two of us".
- **Plants:**
  - Ep 15, the graves, `p3/01:283-290`; the front room, `p3/04:267-270` — medium
    - **Content:** "the air did the thing it does when it is the two of us ... *quieter*, the way a room is quieter when somebody has turned off a thing you did not know was running"; "He's gone." / "Yes," "as if I had told her the time."
    - **POV note:** `bible/alignment.md:89-99`: the air "slightly *off*". Sophie's hum (`p3/02:122-125`) is a tune "I did not know"; her hand on Whitney's stone and her half-beat at the wall are the same family (FS-26; FS-82).
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:126-130` — medium
    - **Content:** "It was air. ... it did not do the thing, and I had not known until it did not that I had been counting on it to ... She was in my house and I was in a wood and the wood was a wood."
    - **POV note:** `bible/alignment.md:89-99`, inverted: the air that behaved differently near her behaves like air; no theory (ruling 46). FS-96.
  - Ep 19, the hand and the air, `p3/19:311-320`; `p3/20:182-184`; `p3/22:112-127` — heavy
    - **Content:** "the air did the thing ... the way it had at my parents' feet, the way it has only ever gone for the two of us, and I did not know what it was and I knew that he did"; Sophie's left hand in his right "the way you put a thing down where it goes".
    - **POV note:** Bishop is the first outsider to speak of "the two of you"; Dec 21 pays the library. FS-114.
  - Ep 20, the Fairway, `p3/26:100-110` — medium
    - **Content:** "the air did the thing" after the others leave; "on Friday night I knew what it was and did not have the word, and the not having the word was the last thing between us."
    - **POV note:** Ruling 46: feeling, not foreknowledge; the explanation is Dec 21's.
  - Ep 21, the porch and the hall, `p3/27:84-86`; `p3/29:22-23` — medium (payoff)
    - **Content:** "the air did the thing. I am not going to flag the air anymore. I know what it is." / the Machine's front hall "did the thing, which it had never done there, because she had never been in it."
    - **POV note:** Ruling 46 (feeling, not foreknowledge) holds to the telling. FS-125.
- **Notes:** FS-26; FS-27; FS-28; Q207 item 5.


Ep 16 entries (Mon Dec 16) cite `manuscript/part-3-forever-in-time/` as `p3/05` to `p3/09`; Week 2 files `p2/NN:lines`; Week 1 files bare. FS-89 to FS-95 are new at the Ep 16 fold; Ep 16 plants and payoffs on earlier chains are appended to those chains (FS-01, FS-12, FS-23, FS-35, FS-73, FS-79, FS-84, FS-09 "Ep 16 additions"). Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Line numbers are the current text after the #62 and #54 reopens, the #119 read-through and ruling 98 (4).

### FS-89 Simone Westgrey: "a stone ... in its day" and the one entry where she is alive (Ep 16)

- **Payoff:** Dec 16, the shore (`p3/08:150-203`) — drafted (the death); Fri Dec 20, her burial with Hark on the page (ruling 27, 20-C; `plot/part-3-week-spine.md` Dec 20) — planned. Fri Dec 20 drafted (Ep 20 `p3/23:130-185`: the first box with nobody at its front until Clay walks to it, Sophie beside him, Clay carries a corner, "She did not weigh anything"; Hark on the page at the ground's wall, `p3/23:178-299`; ruling 27, 20-C).
- **Payoff content:** Hark's agent dies diving onto Clay; the stone and the burial; what her unheard last words were (decided by Clay, never written).
- **Plants:**
  - Ep 16, the cell's opening, `p3/07:7-9` — medium
    - **Content:** "I have to give you Simone Westgrey ... nobody else is going to. She has no people on this water that I have ever found. She has a stone now, and I will come to the stone in its day."
    - **POV note:** Nov-2003 Clay writes the death before the scene: the first line of the cell says she has a stone.
  - Ep 16, the cell, `p3/07:82-91`, `p3/07:191-213` — heavy
    - **Content:** "He's going to be very dry about this with me, if there's a later"; "you do exactly what I say and you don't look back for me. Say yes." / "Say yes, Mr. President. I outrank you down here." / "Yes."; "I want one entry in this notebook where Simone Westgrey is alive at the end of it."
    - **POV note:** Clay's "Yes" is the promise he keeps on the shore (she hits him down); the hum "to tell the dark you are still in it" (`p3/07:215-216`).
  - Ep 16, the corridor, `p3/08:58-77` — medium
    - **Content:** "I am going to give you her face once and then I am not going to describe it again, because of what the face did an hour later."
  - Ep 16, the shore, `p3/08:150-203` — payoff (heavy)
    - **Content:** "She hit me ... I thought *she's knocked me down to get me down*, and I was grateful ... She did not get up"; one minute: "the face did not know yet"; "I have decided what they were. I am not going to tell you. It is the one thing in this notebook I have decided instead of recorded"; "her hand ... closed on my sleeve. Once. Hard ... And let go."
    - **POV note:** The unheard words are a deliberate voice move (the sheet's Open question 6; Q213 item 6): the journal admits a decision over a record.
  - Ep 16, the dock, `p3/09:33-37` — medium
    - **Content:** "Mr. Taylor put his hand on the top of her head once before they lifted her ... I will come to her stone. I have said that. I am holding to it."
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/13:182-184`, `p3/13:194-195`
    - **Content:** "Simone had said so in the dark" (the ETA do not know her face); "a man's boot on Page's hand where it had gone open on the floor of the right-hand hall, the way Simone's had gone open on the shore".
    - **POV note:** Simone's intel is "paid" on the landing (K-1217-53).
- **Notes:** FS-35; FS-05; FS-91; Q213. The Dec 20 payoff is Ep 20's; nothing in Ep 16 places her body.

### FS-90 Mr. Bruce "had the key" (Ep 16)

- **Payoff:** none scheduled — accepted as drafted and logged (ruling 60). Writer-side: Mr. Bruce is a traveler (`characters/supporting.md:74-77`); not on any page.
- **Payoff content:** why the superintendent of Clay's schools can open the ETA's cells; what he is.
- **Plants:**
  - Ep 16, the corridor, `p3/08:42-54` — medium
    - **Content:** "Mr. Bruce, the superintendent of our schools, the man who signs the thing that says you have graduated, with a ring of keys in one hand and a pistol in the other held the way a man holds a thing he knows how to hold, and his face was the face he wears at assemblies"; "Pete did not ask who. Mr. Bruce had the key. I have thought about that. He had the key."
    - **POV note:** Clay "has thought about that" and does not say what he concluded; the page does not pursue.
  - Ep 16, the shore, `p3/08:138-140`, `p3/08:213-214` — subtle
    - **Content:** Mr. Bruce "at the water with the boat's line in his fist, hauling it in, not looking back, because that was his job and he did it".
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/11:125`; `p3/12:152-154`
    - **Content:** "Mr. Bruce, with the assembly face, who had had the key" (`p3/11:125`); proposes the Captive Mind's Bunker (`p3/11:125-130`); tells Clay of Fisher's death "with the assembly face gone off him at last" (`p3/12:152-154`); through the wall (`p3/13:230`).
    - **POV note:** "the key" in Clay's list is still unexplained; Ep 17 does not pay it.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:43-75` — subtle
    - **Content:** Mr. Bruce "with his assembly face back on" takes Mr. Fisher's death to the Board with the two unknown Royals "in one of the Hill's boats, now"; "Mr. Brun. The Board will want to know where you are." / "Tell them the Hill." (ruling 77: stays); hat kept "through all of it".
    - **POV note:** The key (`p3/08:53-54`) is not mentioned. Writer-side: a traveler (`characters/supporting.md:74-77`).
- **Notes:** FS-35; FS-91; Q213 item 3.

### FS-91 "Protect Clay and Sophie," "the ways of a traveler," and Pete changed (Ep 16)

- **Payoff:** Dec 21 (Sophie puts it together, spine 16-A "Implies"; ruling 2) — planned for the tie; Pete's ten days (where, what he learned, what he can do) are his own volume's (`bible/book-of-alignment.md:116-122`) — never on the page in Book 1. Ep 21 fold: not paid on the page: Sophie's telling does not mention "Protect Clay and Sophie" or "the ways of a traveler"; grep "traveler" in `p3/27`-`p3/31` finds nothing; the coda's *The Book of Return* — Mart (`p3/31:38`) is the only trace.
- **Payoff content:** what Andrew's order means; what "traveler" means; what Pete can do now.
- **Plants:**
  - Ep 16, the cell door, `p3/08:12-34` — heavy
    - **Content:** "You're late, Mr. President" without the smile; "ten days of beard", "*check the corners*"; "Socks is walking."
    - **POV note:** the jovial baseline is shown by its absence (the sheet's quirk row).
  - Ep 16, the tiller, `p3/08:221-236` — heavy
    - **Content:** "I did not know him, Joel."; "'Then she did her job,' he said, and that is a sentence Pete Mart would not have known how to say on the first of December, and I have thought about where he learned it, and I am going to let him tell you himself."
  - Ep 16, the table, `p3/09:94-106`, `p3/09:136-176` — heavy
    - **Content:** "I had never once seen Pete Mart decide whether to say a thing"; "Where." / "No."; "the ways of a traveler. I don't know what that means either. I know what I can do now that I couldn't do on the sixth ... I know how to hold a tiller with a dead girl in the boat"; "*Protect Clay and Sophie.*"; "(Flag: *Pete deciding.* The biggest flag of the day and the smallest thing on the page.)"
    - **POV note:** Clay hears "a job", "a guard roster" with his name on it, "my house" (`p3/09:185-192`), the Dec 13 order "protect her at all costs" with his own name added (Ep 13). The reader is left to hold it with the boy (FS-92).
  - Ep 17 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`), `p3/11:239-242`; `p3/13:205-265`
    - **Content:** "Pete had given everyone a place ... I did not ask him where he had learned it, because he had said no." (`p3/11:239-242`); "He said you'd have the ring." (`p3/13:209`); "You get her from the other side. That's what this is for." (`p3/13:261-262`); Clay had "never told him I wore it. Nobody had." (`p3/13:215-216`).
    - **POV note:** "he" is Andrew, writer-side (ruling 10, never named on the page); Clay shelves both lines unopened. FS-98.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:83-111`; `p3/17:177-184`, `p3/17:277-283` — heavy
    - **Content:** Pete walks the house (three floors, cellar, attic, porch), finds "a third door I would not have found, in the pantry", sets one chair facing the door and sits nine hours; says *corner*, *door*, *who's that*, *Clay*, *eat something* and never Rachel; "Hear him." and "Four."
    - **POV note:** **Not planted:** the fourteenth chair (ruling 94 C). Pete's three doors and the pantry's third door return in the night's order (`p3/17:286`).
- **Notes:** FS-35; FS-79; FS-92; FS-89; Q213 items 5 and 11; ruling 69 (Pete's "last night" stands).

### FS-92 "A boy" and "*so that's the boy*": the early reveal removed (Ep 16)

- **Payoff:** Dec 21 (Sophie tells Clay who he is: the boy, Andrew's alternate self; ruling 2, 21-B) — planned. Corrected 2026-12-10 per Ep 21 fold: "Dec 21 (Sophie tells Clay who he is) — planned" is drafted: "You're the boy, Clay." (`p3/27:225-227`); "a woman with grey hair against a pole saying *a boy*" and "so that's the boy" reread (`p3/27:239-246`).
- **Payoff content:** the boy Lamar looked for and did not report is Clay; the woman's "Possibly Pete" and Clay's "so that's the boy" are both wrong readings that look right.
- **Plants:**
  - Ep 16, the white room, `p3/06:190-234` — heavy
    - **Content:** "she was looking for something else too, and she didn't tell us ... A boy."; "I did not know what she meant. I want you to have that absolutely plain, with no later me laid over it ... The boy against the pole heard *a boy* and had nothing."; "There was me and her and the dam. There was no boy anywhere."; "'I don't know what you're talking about' ... 'No,' she said. 'You don't.'"
    - **POV note:** the page keeps the second read withheld by the "later me ... is not allowed to put what he has in the mouth of the boy" (`p3/06:207-209`). "for years, under the dam and the hill and the eggs" (`p3/06:212-213`) is Clay's gloss.
  - Ep 16, the white room, `p3/06:243-260`, `p3/06:143-267` — medium
    - **Content:** "Did she ever look at him?" / "Pete." / "Possibly. It fits some of it. He's the right age and he was taken, and we didn't take him, and someone did ... You don't know that either. All right."; "(Flag: *a boy. Possibly Pete. You don't know that either.* I am boxing it. I am boxing it beside *good*"
  - Ep 16, the white room, `p3/06:71-285` — heavy
    - **Content:** "a woman with grey hair asked me about a boy, and about Pete, and I had *nothing* ... the thing was somewhere on this water and I could not see it ... that room is where the ground was. I did not know what was in my own life."
    - **POV note:** ruling 60: "in my own life" is the one clause left as reader doubt; the "I mean it the way she did" sentence is cut.
  - Ep 16, the kitchen, `p3/09:194-213` — heavy
    - **Content:** "*so that's the boy* ... Pete. The boy was Pete ... the question was closed. I closed it. I put it on the shelf"; "I am writing it exactly as big as the boy wrote it in his head, which was small, and closed, and certain, and I am asking you to look at it for longer than he did."
    - **POV note:** written once (spine 16-A); the doubt stands alone.
  - **Not planted (ruling 60, reopen #62):** `06:300 [cut in voice pass]` "a question about my own life"; `06:113-128` "in my life" and "I mean it the way she did"; `09:214` "who I was".
  - Ep 21, the porch, `p3/27:225-246` — heavy (payoff)
    - **Content:** "You're the boy, Clay." / "What went through me was a woman with grey hair against a pole saying *a boy* ... And then Pete at my mother's table with a cup, and me thinking *so that's the boy*."
    - **POV note:** The early reveal removed in Ep 16 (ruling 60) is paid at the planned place.
- **Notes:** FS-91; FS-84; FS-01; ruling 2; ruling 16-A; Q213.

### FS-93 The sabotaged dinghy: "under three Pinkers" (Ep 16)

- **Payoff:** none scheduled — the line is left undrawn (ruling 60). The Dec 17 reveal (Votolato) may be read against it by a reader; no page connects them.
- **Payoff content:** who cut or loosened the line and when; the boat is lost (ruling 98 (1)).
- **Plants:**
  - Ep 16, the dock and the channel, `p3/05:51-67`, `p3/05:135-162` — heavy
    - **Content:** "She had sat at my dock since Saturday ... three Pinkers on the bank above her for the whole of Sunday ... she started on the first pull"; "A line that should have been whole was not whole. A thing that should have been tight was not tight. Somebody who knew engines had been into mine and had done to it exactly as much as would let it run hard for ten minutes and then stop."; "(Flag: *under three Pinkers, at my own dock, since Saturday.* I am not drawing the line. I am looking at where it would go, and I do not like one end of it.)"
    - **POV note:** Clay does not name a saboteur; "I do not like one end of it" has an end he does not name.
  - Ep 16, the white room, `p3/06:103-121` — medium
    - **Content:** "in a boat that had sat for two days where anyone could get at her."
- **Notes:** FS-33; FS-23; FS-06; Q213 item 2. Ruling 98 (1): the dinghy never recovered.

### FS-94 "Where you could find her" and "I should have left her there" (Ep 16 into Ep 17)

- **Payoff:** Tue Dec 17 (Clay fetches Sophie from the hill; Ep 17) — drafted (`p3/10:9-227`; "Here is the fetching", `p3/10:9-11`; "I had her for twelve hours", `p3/10:227`, `p3/13:290`); the Ep 16 page: "Tomorrow I went and found her ... I should have left her there." (`p3/09:254-255`).
- **Payoff content:** why he should have left her there; what the fetch costs.
- **Plants:**
  - Ep 16, the kitchen, `p3/09:57-90` — heavy
    - **Content:** Page: "They moved her ... Noon ... Juztin took her up the hill ... She said to tell you she'd be where you could find her."; "I wanted her there so badly that I had to put my hand on the back of a chair. I did not know what that was. I am still saying that. I am saying it less often."; "(Flag: *where you could find her.* I am not boxing this one. I am leaving it out on the table.)"
    - **POV note:** 15-B (B): Sophie at her house on the rock above South Cove (ruling 94 (2)); the CANON? at `p3/09:77` is stripped (ruling 33). The only flag of the day Clay does not box.
  - Ep 16, the close, `p3/09:248-256` — heavy
    - **Content:** "And the one I had kept my mouth shut for all day, up a hill, where I could find her. / Tomorrow I went and found her. I am going to tell you now, from where I sit, that I should have left her there."
- **Notes:** FS-26; FS-88; FS-92; ruling 27 (the wall line is Dec 21's).

### FS-95 The white room, the woman, and "I ask who" (Ep 16)

- **Payoff:** none scheduled — Q16.2 (a) (the room unplaced) and Q16.3 (a) (the woman never returns) mean a dropped menace by ruling; orphan until a later page picks it up.
- **Payoff content:** where the white room is; who the woman is; what kind of people build a room with no shadows.
- **Plants:**
  - Ep 16, the white room, `p3/06:7-11` — heavy
    - **Content:** "This room defeats the method. It had no smell, and the light was *all of it*"; panels, no shadows; "I have thought since about what kind of people build a room with no shadows and I have one answer and I am not writing it."
    - **POV note:** `bible/world.md:92-94` (technology ahead of 2002); the CANON? comment is stripped (ruling 33).
  - Ep 16, the woman, `p3/06:136-143` — heavy
    - **Content:** "Grey hair worn long and pinned up hard ... A face that had been handsome and had let it go without regret"; wipes his chin with her thumb; "I ask who. Who doesn't move."; "I never saw her again, Joel, not that day and not any day, and I do not know her name and I am not going to give her one."
    - **POV note:** unnamed in every file. Ep 18 `p3/15` has "the look from the chair" re-attributed to her or cut (ruling 94, Ep 18 (3)).
  - Ep 16, the cell, `p3/07:104-110` — medium
    - **Content:** "This is theirs. Not a place they're using. *Theirs.* They've had it longer than you'd think and they'll have it after tonight whatever happens, so don't learn the corridors."
- **Notes:** FS-05; FS-83; FS-09 "Ep 16 additions"; Q212.

Ep 17 entries (Tue Dec 17) cite `manuscript/part-3-forever-in-time/` as `p3/10` to `p3/13`; Week 2 files `p2/NN:lines`; Week 1 files bare. FS-96 to FS-105 are new at the Ep 17 fold; Ep 17 plants and payoffs on earlier chains are appended to those chains (FS-03, FS-04, FS-05, FS-06, FS-12, FS-16, FS-18, FS-23, FS-26, FS-30, FS-63, FS-73, FS-78, FS-80, FS-87, FS-89, FS-90, FS-91, FS-94, FS-09 "Ep 17 additions"). Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Line numbers are the current text after the #55 reopen (ruling 94 Ep 17), the ruling 96 rider, ruling 93 N1 and the #119 read-through.

### FS-96 The washed wall and Sophie's new column (Ep 17)

- **Payoff:** Sat Dec 21 (Clay corrects the page: Ep 21 `p3/27:23-45`, "She gave me the wall out loud instead"; ruling 93 N2) — drafted for the wall; the rest of the column (the missing half-beat, "I've done this before", *checking*, "not surprise") — planned for Dec 21 (Sophie's telling, ruling 2; `characters/sophie-laswell.md:111-113`). Fri Dec 20 (Ep 20): the chalk wall "unread", "the last night I did not" (`p3/26:254-261`) — drafted; stands (ruling 93 N2); Clay's corrected page is Ep 21 `p3/27:23-45`. Corrected 2026-12-10 per Ep 21 fold: of the rest of the column, "the missing half-beat" is paid ("Sophie did not give the wall the half-beat ... the half-beat is gone", `p3/28:165-169`); "I've done this before", *checking* and "not surprise" are not glossed (grep `p3/27`-`p3/31`: none); the wall is washed because "if they took you they'd come here next" (Ep 17 `p3/10:126-129`), not retold by Sophie.
- **Payoff content:** what Sophie knew and when; why she washed four years of chalk and left no wall "to read".
- **Plants:**
  - Ep 17, the room, `p3/10:110-141` — heavy
    - **Content:** "The chalk wall was gone. Not gone. *Washed.* ... the chalk was in a bucket by the door ... the room smelled of wet slate and nothing else"; "Because if they took you they'd come here next, and I wasn't going to leave them a wall to read. Most of it was about the show anyway."; "(Flag: *she washed the wall.* I have no column for this. I am starting one.)"
    - **POV note:** CANON? `p3/10:143` remains (ruling 94 C: stands; ruling 93 N2). Ruling 48: the wall holds words, dates and marks; the Dec 20 "wall of chalk" page (`p3/26:257-259`) is Clay's wrong page and Ep 21 corrects it.
  - Ep 17, the path and the boat, `p3/10:174-227` — heavy
    - **Content:** Her hand back for his; no half-beat at the wall ("I do not know what that means, and I am putting it beside the washed wall in the new column"); the half-beat "given to her own house"; "I've done this before." / "You ask once."
  - Ep 17, the vow and the landing, `p3/11:222-226`; `p3/13:152-176` — heavy
    - **Content:** "she was *checking*"; on the landing "not surprise ... the face of a girl watching a boy see a thing she had already seen"; "She did not call my name ... I have not decided what that means."
    - **POV note:** The #64 reopen keeps one Sophie reading ("a girl watching a boy see a thing she had already seen"); "as though she had known" is cut.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:126-130` — subtle
    - **Content:** "She was in my house and I was in a wood and the wood was a wood." (the air; FS-88). No new column entry; Clay writes of the column once, for Eve (`p3/14:130-131`).
  - Ep 20, Sophie's room, `p3/26:254-261` — medium
    - **Content:** "the chalk wall. I did not try to read the wall ... a wall of chalk I could have read in ten minutes ... and it was the last night I did not."
    - **POV note:** Ep 17 had Sophie wash four years of chalk off (`p3/10:113-136`); the Dec 20 page has a chalk wall again; ruling 93 N2: Ep 21 `p3/27:23-45` is Clay's corrected page ("She gave me the wall out loud instead"). See Q244 A.1.
  - Ep 21, the cold open, `p3/27:25-48` — heavy (payoff)
    - **Content:** "There was no chalk on that wall. She washed it on the sixteenth ... She gave me the wall out loud instead. That is what the twenty-first is."
    - **POV note:** Ep 20 `p3/26:254-261` is Clay's wrong page, corrected (ruling 93 N2; Q244 A.1).
- **Notes:** FS-26; FS-88; FS-94; FS-100; FS-09 "Ep 17 additions"; Q217; K-1217-09 to -13, -28, -52, -63.

### FS-97 "Hold Willason on the bank" (Ep 17)

- **Payoff:** Tue Dec 17, the second wave (`p3/12:112-146`) — drafted: "I had held him on the bank for you, Joel. With the weather face. That is where he went." (`p3/12:145-146`); Thu Dec 19 (Willason carried out of the slip, "I had asked you to hold him on the bank with the weather face, and you did, and I am releasing you", `p3/21:123-133`) — drafted; Page's "Willason laid this fire on the fifteenth. Badly." (`p3/30:130`, Dec 22) is the return. Fri Dec 20 (Ep 20): the third box, in the Board's order, "Tuesday, on my dock, in the same wave as Mr. Fisher and before him" (`p3/23:92-107`); Juztin carries Simone's corner "when his brother was in the next box" (`p3/23:174-176`) — drafted. Ep 21 fold: Page's "Willason laid this fire on the fifteenth. Badly." (`p3/30:130-132`).
- **Payoff content:** the fourth Pinker brother, seen once on the Dec 13 slab, dies on Dec 17 (ruling 26; ruling 90: first).
- **Plants:**
  - Ep 17, the bank, `p3/11:30-42` — heavy
    - **Content:** "I want you to hold Willason on the bank, Joel. With the weather face. I am going to need you to have him there."; closes the scene "Goodnight, Joel. Hold Willason on the bank." (`p3/11:288`); "Hold Willason on the bank" (`p3/11:42`).
    - **POV note:** Ruling 94 Ep 17 (1): seen once before, on the Dec 13 slab (Ep 13 `p2/21:90-98`); the look ("most like their father") is the CANON? at `p3/11:40` (unruled; Q218).
  - Ep 17, the first wave, `p3/12:29-33` — medium
    - **Content:** "He stood on the end of my dock with his coat open ... and Juztin was beside him ... like the men in the dock-fire legend who built the thing."
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:228-232` — medium
    - **Content:** "Willason Pinker." said by Juztin after Clay; Roytoy "lifted his chin, and that is a Pinker saying a name"; "Willason Pinker, in the slip" on the count (`p3/15:23`). FS-112.
  - Ep 19, Willason carried out, `p3/21:123-133` — heavy
    - **Content:** "I had asked you to hold him on the bank with the weather face, and you did, and I am releasing you." His brothers carry him out of the slip "one at each corner and Page at the fourth with her good hand"; Juztin "sat on the boards beside him with his coat open and his face to the mouth of the water."
    - **POV note:** The payoff of Ep 17's "hold Willason on the bank" in the same voice; Dec 22 has Page's "Willason laid this fire on the fifteenth" (`p3/30:130`). FS-105.
- **Notes:** FS-04 (does not move); Q218; K-1217-17, -18, -38, -39; scene-state Willason, Juztin.

### FS-98 The cellar wall, the ring, "He said you'd have the ring" and "That's what this is for" (Ep 17)

- **Payoff:** Tue Dec 17 (the wall opens to the ring, `p3/13:220-227`) — drafted; Wed Dec 18 (the night under stone in one paragraph, route withheld, `p3/14:17-34`) — drafted; Thu Dec 19 (Clay goes back in by the passage, `p3/18:153-258`) — drafted (the quarry end under the lip, `p3/18:105-117`, CANON? ruling 90); Pete's "He said" and "the other side" (`p3/13:209`, `p3/13:261-262`) — planned for Dec 21 (shelved unopened); "he" is Andrew, never named on the page (ruling 10; ruling 68). Ep 21: the ring answers the second door (`p3/29:141-160`); "That's what this is for" is not said on the page.
- **Payoff content:** what the ring opens; why Pete knew it would; who "he" is; what "the other side" is.
- **Plants:**
  - Ep 3, `09:165-166` and the Dec 3 cellar line — subtle
    - **Content:** "Ten years of my father on his knees in the cellar with a trowel." Restated as *maintenance* (`p3/13:46-53`).
  - Ep 12, `p2/19:24-88` — the hidden room behind another wall — medium (Q172: the "archive" is not joined to the cellar wall).
  - Ep 17, the cellar, `p3/13:45-57` — heavy
    - **Content:** "At the back of the cellar, behind the racks my mother kept the preserves on, there is a wall. There has always been a wall. I had run my hand over it a hundred times as a boy and it was a wall."
  - Ep 17, the ring, `p3/13:199-270` — heavy
    - **Content:** "'Ring,' Pete said ... 'Your father's wall. He said you'd have the ring.'"; "I had never told him I wore it. Nobody had."; "I put it to the wall ... it went in"; "You can't get her from the stairs, Clay. You get her from the other side. That's what this is for."; "I have put it beside *he said you'd have the ring*, and I have not opened either."
    - **POV note:** Ruling 68: stands, "he" unnamed. Q219. The wall as the way in and out (ruling 27, 17-B).
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/14:9-25`; `p3/17:7-12` — medium
    - **Content:** The passage kept: "I said I would keep the passage and I am keeping it. The night I will give you in one paragraph"; thirteen in the dark under stone, water heard, "a place I am not naming"; Huron out at four, back at five: "Hill"; Mr. Taylor: "you'll want your legs tomorrow".
    - **POV note:** Ruling 97 (d): the Dec 17 night stays under stone and unnamed (`p3/14:16-18`, `p3/14:35-44`). The plan is withheld to Dec 19 (`p3/17:8-10`). "tomorrow I went home" (`p3/17:295`) is Dec 19.
  - Ep 19, the passage and the wall from behind, `p3/18:153-258` — heavy
    - **Content:** "Cut stone. Not laid, *cut*, out of the hill itself ... straight as a rule from my quarry to my cellar"; "He was not restoring joints. He was keeping a hinge."; the ring "warm. It is always warm now"; "I put the ring to the iron. I am not going to tell you where. It went in with no sound, the way it had on Tuesday."
    - **POV note:** CANON? `p3/18:117` (the mouth, an iron door under the quarry lip; ruling 90, 97 (f)). Ruling 97 (d): the Dec 17 night stays unnamed (`p3/18:111-115`). Pete's "He said" and "the other side" stay planned for Dec 21 (shelved unopened). FS-115.
- **Notes:** FS-03; FS-16; FS-35; FS-78; FS-91; FS-99; Q219; K-1217-55, -56, -58.

### FS-99 The 1908 balcony: "the only vain thing the old man ever built was the way in" (Ep 17)

- **Payoff:** Tue Dec 17 (the ETA come up the balcony and through Clay's bedroom door, `p3/13:87-95`) — drafted; reused Dec 19 (`p3/19:339`, "great-grandfather's balcony"; `p3/20:13`, `p3/20:169`; Mr. Taylor "on my balcony again", `p3/21:115`) — drafted (current lines `p3/19:337-339`, `p3/20:13-26`, `p3/21:114-116`).
- **Payoff content:** the balcony is the house's one weakness and Clay's great-grandfather's one vanity.
- **Plants:**
  - Ep 17, the balcony, `p3/13:87-95`; `p3/11:252-254` — heavy
    - **Content:** "a stone shelf hung off the second floor with an iron rail and a door into my room, and my great-grandfather built it in 1908 for no purpose but to stand on and look at his own canal"; Mr. Taylor "on my balcony with the shotgun across his knees in my father's chair".
    - **POV note:** Ruling 30 (the family; the great-grandfather built the dock in 1908 and hung the balcony). The balcony's height above the bank is not given anywhere (the sheet's open question 9); it is kept climbable.
- **Notes:** FS-16; FS-98; Q220 item 9.

### FS-100 Eve's "Not yet" and the pride "of whom I do not know" (Ep 17)

- **Payoff:** Sat Dec 21, the back patio (Sophie tells Clay Eve is her future self; 21-D (B); `characters/eve-laswell.md:41-44`) — planned; the lines are not paid on the page by Dec 20 (grep of `p3/14`-`p3/26`). Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21 (Sophie tells Clay Eve is her future self) — planned" is not drafted: Eve is "my aunt" (`p3/27:186-191`); Eve's "Not yet" and the pride "of whom I do not know" are not answered on the page.
- **Payoff content:** why Eve is "proud" at the vow; what "Not yet" is said to; why she goes into the wall looking at it "the way you look at a door in your own house".
- **Plants:**
  - Ep 17, the vow, `p3/11:231-236` — medium
    - **Content:** Eve "said nothing at all, and her face did a thing I am going to describe once and not read: it was *proud*. Not of me. I do not know of whom. I have put it in the column."
  - Ep 17, the hall, `p3/13:71-80` — heavy
    - **Content:** "Eve Laswell last, walking, not hurrying, with her glasses in her hand, who stopped in the hall as she passed me and looked up the stairs toward the right-hand hall and said one thing, quiet, to nobody: 'Not yet.'"
    - **POV note:** Spine THIN: "who the Royals are beyond Eve". Cuttable if Dec 21 cannot pay it (the sheet's open question 8). Q220 item 8.
  - Ep 17, the wall, `p3/13:230-232` — medium
    - **Content:** "looked at the opened wall as she went into it the way you look at a door in your own house, and did not look at me."
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:266-270`; `p3/17:287-288` — subtle
    - **Content:** Eve's face at Sophie's name left unnamed ("I have had a year and I still have not"); she goes up the stairs "without a word to anyone". "Not yet." and "proud, of whom I do not know" are not re-touched; still unpaid by Dec 20.
    - **POV note:** FS-106.
  - Ep 19, Eve at the porch and the table, `p3/18:20-22`; `p3/22:21-22` — medium
    - **Content:** "Eve Laswell not on the porch, which I noticed and did not ask about"; "Eve Laswell was at the end of the long table, where she had been, with her glasses on, and Sophie went to her, and I did not follow."
    - **POV note:** Clay asks nothing of either; "Not yet" and the pride "of whom I do not know" remain unpaid. FS-106; FS-30.
- **Notes:** FS-30; FS-96; Q17.2 (a); K-1217-24, -25, -29, -46, -57.

### FS-101 "Somebody drew the house" and "they knew the bank" (Ep 17)

- **Payoff:** none scheduled — orphan by design (spine negative-space track: "Who gave the house away, if anyone. No source says.").
- **Payoff content:** who told the ETA the house could be taken from both ways at once, and that the Snyder bank is climbable.
- **Plants:**
  - Ep 17, the boats, `p3/12:13-22` — heavy
    - **Content:** "somebody had drawn my house on a piece of paper and that this was the drawing"; "(Flag: *both ways at once. Somebody drew the house.* I am not drawing the line to who. Nobody has told me and I am not going to guess at it on this page.)"
  - Ep 17, the bank, `p3/13:22-35` — heavy
    - **Content:** "nobody comes at Hillside Manor from the Snyder side; you come at it from the water ... (Flag: *they knew the bank.* ... Somebody told them you could. I am not going to say the name I am not thinking.)"
    - **POV note:** Clay thinks of a name; the page withholds it; nobody on the page names anyone. FS-93 (the sabotage "under three Pinkers") is not tied to it.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:179-209`; `p3/17:190-198` — heavy
    - **Content:** The name Clay was "not thinking" on Dec 17 is said: "You knew the bank, Lamar."; "I do not know what else you told them"; "you were the one who had told them she was here"; at the table "so that is what it is to be on the other side of the drawing. It is not better. It is the same house."
    - **POV note:** Suspicion only; Ep 16 `p3/06:186-189` sources the second half; FS-101 stays unsourced for who drew the house and who gave the bank. FS-111.
  - Ep 19, the cellar passage side; the front room, `p3/18:187-191`; `p3/19:53-63` — heavy
    - **Content:** "I believe they came up the bank because you told them you could. I have no paper. I have stopped needing paper for you."; the ETA put "my mother's front room back the way the photograph has it".
    - **POV note:** Clay's belief, not a fact (ruling 94 Ep 18 (1) stands: "I do not know what else you told them"). The photograph's source (how the ETA knew the room) is not on the page; the chairs are an orphan (FS-09 "Ep 19 additions"). FS-111; Q234.
- **Notes:** FS-93; FS-33; Q220 item 13; negative-space Unit 17.

### FS-102 Kennedy's hair out of her mouth, "Okay" and the arming (Ep 17)

- **Payoff:** Fri Dec 20, the dock (the hair back in her mouth, Ep 20 `p3/24:151-154`) — drafted by another lane; the arming's payoff is Dec 19 (Ep 19 `p3/20:77-163`: she comes down with Pete's gun and shoots her father and Bishop) — drafted; Pete's permission (`p3/12:254-257`) — judgment withheld ("I am leaving the kitchen exactly as it was", `p3/12:261`). — Ep 20 fold: drafted and re-read (`p3/24:151-157`: "it did not stop halfway this time; it got there, and took a piece, and put it in her mouth"; ruling 93 N1). Ep 21: hair in her mouth at the Walk and on the dock (`p3/28:115`, `p3/30:80`); "Okay," to the wall (`p3/28:233-234`); "Absolutely not." (`p3/30:211-215`).
- **Payoff content:** Kennedy's turn against her father; whether a sophomore should be armed (Clay does not say).
- **Plants:**
  - Ep 14, hair in and out, `p2/25:101-106`; `p2/25:138-140`; `p2/28:193-194` — subtle
    - **Content:** "Kennedy's hair went into her mouth ... 'Fine.'"; Fake: "She didn't put her hair in her mouth once."; asleep in Clay's bed "with her hair out of her mouth."
    - **POV note:** The quirk read on the day she is overruled and the night she sleeps; the Ep 17 stairs and the Ep 18 arming are its payoff chain.
  - Ep 17, the stairs and the window, `p3/11:190-192`; `p3/12:181` — medium
    - **Content:** Kennedy on the stairs at noon "with the front of her hair in her mouth"; at the window the front of her hair in her mouth.
  - Ep 17, the window, `p3/12:222-257` — heavy
    - **Content:** "She took the front piece of her hair out of her mouth with two fingers, slowly ... and she did not put it back for two days, not once, and when it went back on my dock on the twentieth I was glad of it" (ruling 93 N1); "Okay."; "Give me one."; Pete "did not say no. He gave her one."
    - **POV note:** The "two days" against "the twentieth" is Dec 17 to Dec 20 (three days, counted either way): Q222 item 1. Ep 18 has the hair "down by her mouth" (`p3/16:33`, `p3/17:114`; keeper-3: not a break, the Ep 18 beat is hair against her cheek, `p3/16:97-116`).
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/16:30-39`; `p3/16:97-123`; `p3/17:113-115`, `p3/17:289-291` — heavy
    - **Content:** The hair "down by her mouth where it always is. It was not in her mouth."; her left hand lifts the piece "toward her mouth. And stopped. An inch off. Held there." and puts it back "against her cheek ... the second one taking the first one's hand away from her face, gently, the way you would with a child"; "She did not put it back. I watched for it the rest of the night and she did not."; hair "on her cheek and not in her mouth" at midnight.
    - **POV note:** Keeper-3: not a break from Ep 17 (the beat is hair against her cheek); the Dec 20 dock return ("on the twentieth", `p3/24:151-154`) holds. FS-110.
  - Ep 19, Kennedy on the boat, the stairs and the back stair, `p3/18:129-133`; `p3/20:77-213`; `p3/22:50-82` — heavy
    - **Content:** The hand to her hair "stopped halfway and came down" at the boat, after the second shot, and on the pantry stair; "She had said it on Tuesday ... *Okay.*"; "Don't." / "I wasn't going to." / "I know. Don't anyway."
    - **POV note:** Pete's gun in both hands "the way he had shown her"; her father and Bishop; Matt's flat hand. Ruling 93 N1: the hair returns Dec 20 (`p3/24:151-154`). The gun's last whereabouts is unseen (`p3/21:229-230`).
  - Ep 20, the dock, `p3/24:151-157` — payoff (heavy)
    - **Content:** "Her hand came up toward her hair ... it did not stop halfway this time; it got there, and took a piece, and put it in her mouth ... chewing her hair the way she does when she is somewhere else, looking at Panorama Cove."
    - **POV note:** Ruling 93 N1 (one clause in Ep 17 `p3/12:225-230` lets the Ep 20 and Ep 21 returns stand).
- **Notes:** FS-06; `characters/kennedy-votolato.md:27-28, 48-53`; Q220 item 6; K-1217-42, -43.

### FS-103 "Where's your boat ... The other one." and "I understand it now, and I am not telling you" (Ep 17)

- **Payoff:** none scheduled — Sophie's reason for asking is never given (the sheet: "the dinghy and the folder, lead's call when"); the folder's end is ruling 98 (1) (Ep 21 `p3/27:45-351`, "a folder under the floorboards of a boat I never got back"). Ep 21 fold: re-read at the current lines: `p3/27:45-349` (ruling 98 (1)).
- **Payoff content:** why Sophie asks about the dinghy; what "I understand it now" is.
- **Plants:**
  - Ep 17, the kitchen door, `p3/11:259-264` — heavy
    - **Content:** "Sophie came down once. Three o'clock ... 'Clay. Where's your boat,' ... 'The other one,' and I told her, the open channel, dead, Monday, and she nodded, and went back up, and I did not understand the question, and I understand it now, and I am not telling you."
    - **POV note:** Clay answers with where the dinghy is, not what is in it. FS-23; FS-26.
- **Notes:** FS-23; FS-26; Q220 item 12.

### FS-104 The three letters, seen written and not written (Ep 17)

- **Payoff:** none — the voice rule: the ETA's letters are never written in Clay's prose ("I am not going to write them here either. You know them.", `p3/12:101`); Hark Ep 13 and Oasii Ep 15 gave the name aloud, Clay says "the letters".
- **Payoff content:** the uniform: "three white letters on a dark coat. The kind of thing you would put on a uniform if you wanted the people you were killing to know whose idea it was." (`p3/12:97-99`).
- **Plants:**
  - Ep 17, the gravel, `p3/12:82-108` — heavy
    - **Content:** "Dark clothes ... three letters. White. Stitched, not painted. The size of a hand."; "I had never once seen them *written*"; "(Flag: *three letters on a chest.* Plain. The war has a uniform and I had been counting it as weather.)"
    - **POV note:** Monday's boats had no letters (Ep 16 `p3/05:197-202`); the landing men are "Dark, with the letters" (`p3/13:138-139`).
  - Ep 19, the room, `p3/19:68`; `p3/20:51-52` — subtle
    - **Content:** "Dark coats. The letters."; Votolato "with his hat off and the letters on his chest".
    - **POV note:** The voice rule holds: the three letters are "the letters" and are never written in Clay's prose today.
- **Notes:** FS-01; FS-05; FS-73; K-1217-36.

### FS-105 Page's silence on Willason's name (Ep 17)

- **Payoff:** Sun Dec 22, the closing dock (Ep 21 `p3/30:130`: "Willason laid this fire on the fifteenth. Badly. Nothing else about her brother") — drafted by another lane; Thu Dec 19 (Page says "Willason" to Juztin, `p3/21:40`) — drafted. Fri Dec 20 (Ep 20): Page "at the front of [the line] with her right hand in a sling now, a proper one" (`p3/23:122-124`) and "We'll walk the bank." (`p3/24:159`); she does not say his name on the page — drafted. Ep 21 fold: re-read: Page says "Willason" at `p3/30:130`; see Q222's "has not said his name since" seam (Q251 item 7) and Q245 item 1 (the layer of the fire).
- **Payoff content:** Page's grief, said once, in a Pinker's way.
- **Plants:**
  - Ep 17, the slip, `p3/12:140-143` — heavy
    - **Content:** "Page stood up, and went back out to the bank, and her hand went into her coat, and she did not say one word, and she has not said his name to me since, and I have not asked her to."
    - **POV note:** "to me": Page says it to Juztin on Dec 19 and to the table on Dec 22; Clay's "since" is the Nov-2003 vantage. Q222 item 3.
  - Ep 18 (paths `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines`; Ep 14 not yet folded), `p3/15:127-150`; `p3/15:243-245` — medium
    - **Content:** Billy: "Where's Page?"; Clay tells him she went down "*fighting*" and withholds the boot on her hand; "Page Pinker." said by Billy and Juztin together.
    - **POV note:** Page is held in Clay's house (Oasii). Billy and Page are a pair (`characters/supporting.md:59`).
  - Ep 19, Page and Juztin, `p3/21:39-43` — heavy
    - **Content:** "'Where's Juztin' ... Juztin said 'Here' from the cove door, and she said, 'Willason,' and he said, 'I know,' and she went to him. She did not run."
    - **POV note:** The name said to Juztin on Dec 19; she still has not said it to Clay on the page. Q222 item 3.
  - Ep 21, the dock, `p3/30:130-132` — medium (payoff)
    - **Content:** "Willason laid this fire on the fifteenth. Badly." / "Nothing else about her brother, and Billy did not touch her, and that was a Pinker's story."
    - **POV note:** Page says his first name aloud; Q245 item 1 (the layer of the Dec 15 fire); Q222 ("has not said his name since", `p3/12:140-143`).
- **Notes:** FS-97; scene-state Page; K-1217-39.

Ep 18 entries (Wed Dec 18) cite `manuscript/part-3-forever-in-time/` as `p3/14` to `p3/17`; Week 2 files `p2/NN:lines`; Week 1 files bare. (`p3/14` is Ep 18's cold open; Ep 14 of Dec 14 is `p2/25` to `p2/28`.) FS-106 to FS-112 are new at the Ep 18 fold; Ep 18 plants and payoffs on earlier chains are appended to those chains (FS-06, FS-30, FS-35, FS-64, FS-83, FS-84, FS-87, FS-88, FS-90, FS-91, FS-96, FS-97, FS-98, FS-100, FS-101, FS-102, FS-105, FS-09 "Ep 18 additions"). Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Line numbers are the current text after the #56 reopens (ruling 75; ruling 94 Ep 18 (1)-(3), 94 C), the #119 read-through (ruling 96) and the freeze (ruling 102). **Not planted (ruling 94 C):** the fourteenth chair at the long table ("He did not take the chair beside it ... the fourteenth ... nobody sat in it all day") is cut; Ep 21 does not pay it (grep of `p3/27`-`p3/31`: the only chairs line, `p3/29:31` "the chairs pushed in", is the Captive Mind basement); the fourteen beds (`p3/14:187-190`) stay (FS-107).

### FS-106 The Valley Hill house nobody keeps: Eve at the table, "a house nobody keeps", "a wall too" (Ep 18)

- **Payoff:** none scheduled — orphan by design (Q18.2 (a): unstated; "Hark's hand is felt, never named", spine); nothing in `p3/18`-`p3/31` says who keeps it (grep: "kept" at `p3/22`-`p3/31` finds only the Dec 21 dock "thing being kept", unrelated). Dec 21 (Sophie's telling, 21-D (B)) may recast Eve's ease; not paid on the page. Ep 21 fold: not recast: Eve is "my aunt" (`p3/27:186`); who keeps the Valley Hill house stays unsaid (grep `p3/27`-`p3/31`: none).
- **Payoff content:** who made the house ready, why Eve sits as in her own house, what Oasii's "a lot of lanterns for a house nobody keeps" means, what "a wall too ... you just can't see ours" is.
- **Plants:**
  - Ep 18, the arrival, `p3/14:134-230` — heavy
    - **Content:** "dead from the outside for fifty years" inside "a house my mother would have let me into without wiping my feet"; the six lit lamps, fires, bread, the table for twenty; Laila: "It's kept ... and it's yours while you need it, and the Hill doesn't ask." / "We've got a wall too, Mr. Brun. You just can't see ours."; "the lock went over by itself, the way locks do in houses that are kept".
    - **POV note:** CANON? `p3/14:71` (Illene and Laila; ruling 94 C accepted). Q18.2 (a): Clay asks "Who keeps it" and is told "Mr. Brun", which is an address.
  - Ep 18, Eve, `p3/14:197-203`; `p3/15:266-270`; `p3/17:107-109`, `p3/17:287-288` — heavy
    - **Content:** "looked down the hall at the lamps the way you look down your own hall at your own lamps ... sat down at the end of the long table in the chair that was pulled out furthest"; "(Flag: *she knew the house.* The column.)"; at the names her face does "the thing it had done on Tuesday" and Clay "still" will not name it; "nobody had asked her who she was and nobody did"; she goes upstairs "and I did not see which room".
  - Ep 18, Oasii, `p3/17:70-96` — heavy
    - **Content:** "You've a lot of lanterns for a house nobody keeps."; "(Flag: *he knew what the house was.* ... I am putting it beside Eve at the end of the table, and I am noticing that the two of them did not look at each other once all night.)"
    - **POV note:** two Eve readings in the episode, not three (the sheet; the third, Eve's name at the count, is left unnamed under the #56 reopen).
  - Ep 19, the return, `p3/22:12-27` — heavy
    - **Content:** "We went back to the house that was ready for us"; "somebody had lit every lamp in it"; "it was a house somebody had been keeping for a day like this one, and I did not ask whose, and I am not asking now."
    - **POV note:** Q18.2 (a) holds: no keeper named; the flag is the page's own refusal. Laila finds "something clean" for Sophie's wrists (`p3/22:109-110`).
- **Notes:** FS-30; FS-100; FS-05; Q18.2 (a); Q224; Q227; K-1218-17, -18, -53; negative-space Unit 18.

### FS-107 Fourteen beds for thirteen (Ep 18; the fourteenth chair not planted)

- **Payoff:** none — orphan by design (ruling 94 C: Ep 21 does not pay the plant, so the chair goes unremarked; "the beds stay"). Ep 21 fold: confirmed: "fourteen" appears in no Ep 21 file (grep); the chair goes unremarked (ruling 94 C).
- **Payoff content:** why the house was made up for fourteen when Ben's word was "more than thirteen" and the count at the shore was thirteen; at most the Hill's own margin of one.
- **Plants:**
  - Ep 18, the shore and the house, `p3/14:58-69`; `p3/14:187-190`; `p3/17:285-286` — subtle
    - **Content:** "Ben said you'd be more than this." / "We were."; "Beds made up, Laila said, upstairs, fourteen. Fourteen. ... someone in this house had already made the fourteenth bed."; at night "The boys went up to the fourteen beds and the floor around them."
    - **POV note:** the fourteenth is Clay's own count, not an unnamed missing person; Ep 18 draws no line. **Not planted:** the fourteenth chair (old `p3/15:94-97`) and its emptiness "all day" are cut.
- **Notes:** FS-106; ruling 94 C; Q18.2 (a); K-1218-16, -66.

### FS-108 "Your father'd have done the same" (Ep 18)

- **Payoff:** none scheduled — orphan; the sheet routed it to Dec 21 and `p3/27`-`p3/31` carry no line answering it (grep: "father'd" finds only this page). Ep 21 fold: confirmed: no line answers it (grep "father'd", `p3/27`-`p3/31`: none).
- **Payoff content:** what the Flat Rock man means by "the same": opening the wall, leaving the house, "the Hill", standing there; a Royal's knowledge of Clay's father.
- **Plants:**
  - Ep 18, the hall, `p3/15:67-77` — medium
    - **Content:** "'Your father'd have done the same.' ... I did not ask him what he meant. You ask once, and I had not asked him anything."; "(Flag: ... Same as what. Opening the wall. Leaving the house. Saying *the Hill*. Standing there. I do not know. I am boxing nothing. I have stopped boxing.)"
    - **POV note:** the only line the Flat Rock man says in two days (`p3/15:69-70`); Ep 17's two unknown Royals remain unnamed.
- **Notes:** FS-90; FS-98; FS-100; Q226 item 1; K-1218-26.

### FS-109 "He has wanted to see her for a very long time" and "You know a way into your own house they don't. Use it." (Ep 18)

- **Payoff:** Thu Dec 19, the front room (Bishop, in Clay's mother's chair, looks at Sophie first: "*He has wanted to see her for a very long time*, Oasii had said at a table on the Hill", `p3/19:154-163`) — drafted; the trap and Oasii's turn (Bishop: "you told me they would come by the cellar" / "I did." / "You did not tell me they would come with so few." / "No," said Oasii. "I didn't.", `p3/19:324-333`) — drafted: the reader's Dec 19 discovery, not Clay's knowledge on Dec 18 (ruling 27, 19-D).
- **Payoff content:** where the girls are, who "he" is and what he wants; why the "way they don't know" is a way they do (the cellar passage); whose side Oasii is.
- **Plants:**
  - Ep 18, the long room, `p3/17:188-243` — heavy
    - **Content:** "Where are they." / "In it." / "In your house, Mr. Brun. He doesn't move what he takes. It's a principle with him ... He took them in your house and he'll keep them in your house." / "He'll be there himself. He'll want to see her. He has wanted to see her for a very long time." / "Which door." (the look; palms down, the second time) / "You know a way into your own house they don't. Use it." / "How do you know there is one." / "Because you're sitting here."; "(Flag: ... Not Bishop's face. I do not have Bishop's face.)"
    - **POV note:** ruling 75: Oasii gives the location and the presence and nothing of the trap (no "Not the girl. You, through your own door"; **not planted**, cut in #56). "he" is never named on the page by Oasii; Clay reads Bishop. Oasii asks nothing and says nothing else all night (`p3/17:233-239`).
- **Notes:** FS-83; FS-84; FS-26; FS-94; FS-110; K-1218-58 to -61; Q18.1 (a); negative-space Unit 18.

### FS-110 Kennedy's second way: "I'm going in by the other way" and "Don't put yourself between us" (Ep 18)

- **Payoff:** Thu Dec 19: "She had asked me one thing on a porch on the Hill. *Don't put yourself between us.* I was on my face on my mother's floor under my best friend's arm, and I kept it" (`p3/20:33-36`) — drafted; the second route (`p3/20:19-33`, ruling 97 (g): accepted as drafted, flag stripped under ruling 100 (5)) — drafted; "She did not call my name" and Kennedy's father: Dec 19 (`characters/kennedy-votolato.md:46-48`).
- **Payoff content:** where Kennedy's way runs; what "us" means (Kennedy and her father, or the girls); what Clay's keeping the sentence costs.
- **Plants:**
  - Ep 18, the back porch, `p3/16:127-151`; `p3/17:254-256` — heavy
    - **Content:** "I'm going in by the other way. Not where they'll be looking ... there's going to be a way they're not watching, and that's mine."; "I'm not asking."; "Don't put yourself between us."; Clay: "I did not ask who *us* was."; at the table "when Kongo's pencil went to the second way she watched it go".
    - **POV note:** `characters/kennedy-votolato.md:46-48` canon: the second route; the page keeps the route withheld. Clay: the sentence is "kept in a different place, with *Hear him*, and *Then she did her job*" (`p3/16:181-184`).
  - Ep 19, the second route and the kept ask, `p3/20:19-36` — heavy
    - **Content:** "They had gone up the Snyder bank ... Up the iron rail my great-grandfather hung in 1908. Through my bedroom door ... Onto the landing"; "*Don't put yourself between us.* I was on my face on my mother's floor ... and I kept it, and I would like to tell you I kept it on purpose."
    - **POV note:** The route is the Dec 17 breach run backward (accepted, ruling 97 (g)); "us" is Kennedy and her father.
- **Notes:** FS-06; FS-102; FS-109; Q226 item 3; K-1218-44 to -47, -63.

### FS-111 "You knew the bank, Lamar" (Ep 18)

- **Payoff:** Sat Dec 21 (Lamar lives; the death was staged; Clay's page about what she told them and when) — planned (ruling 4; FS-01; FS-19; FS-61); the Dec 17-18 pair ("they knew the bank" and the address) is Clay's own suspicion only, never confirmed or corrected on the page by Dec 20 (grep of `p3/18`-`p3/26`). Ep 21 fold: not answered on the page: Lamar's life and "the bank" are unsaid; Sophie's "She found you first and didn't know what she'd found" (`p3/27:251-253`) is the nearest. Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21 (Lamar lives ...) — planned" is held back (ruling 4).
- **Payoff content:** what Lamar told the ETA and when; who drew the house (FS-101 stays unsourced by the page).
- **Plants:**
  - Ep 18, the count, `p3/15:179-209` — heavy
    - **Content:** "You knew the bank, Lamar. You knew every way into my house ... you slept under that roof more nights than I am going to count, with your name on a door my mother painted, and you knew where every board in it gave."; "I am not saying you told them the boards. I do not know what else you told them. I have a notebook full of not knowing what you told them."; "you were the one who had told them she was here, and that you were in the ground" (Ep 16 `p3/06:186-189`); "You slept in my house. You fucking *slept* in it." (the day's cuss, for her).
    - **POV note:** ruling 94 Ep 18 (1) (the "what else" fix); the "Snyder bank from the balcony" sentence is cut (ruling 96). Clay writes "in the ground"; the staged death is not his knowledge.
  - Ep 19, the passage and the landing, `p3/18:175-194`; `p3/20:24-26` — heavy
    - **Content:** "*she knew the steps*" (English Rock, Ep 3 `11:36-53`); "You fucking knew every step on this water, Lamar. You knew the Snyder bank ... I believe they came up the bank because you told them you could. I have no paper."; the fork "where Lamar had turned her head a quarter turn on the third of December".
    - **POV note:** The day's one cuss, for her (ruling 69). Stated as belief; the Dec 21 page does not correct it on any page checked.
- **Notes:** FS-01; FS-101; FS-19; FS-61; Q226 item 2; K-1218-33 to -35.

### FS-112 The names said once, and "I am not saying them again until it is done" (Ep 18)

- **Payoff:** none closing — the promise "Then we don't say them again until it's done" (`p3/15:223-224`) has no matching "it is done" line by name; the nearest are Dec 20's three boxes "in the order the Board said them" (`p3/23:88-99`, drafted by another lane) and the dock at Dec 22 (`p3/30`; names not re-said as a list). Ep 21 fold: the dock's stories say Arcadia, Simone, Willason and Ron aloud (`p3/30:110`, `p3/30:124`, `p3/30:130`, `p3/30:134-137`); "until it is done" is not marked.
- **Payoff content:** the dead and held as a roll; who has the standing to say Sophie's name (Clay alone, twice).
- **Plants:**
  - Ep 18, the long room at noon, `p3/15:213-275` — heavy
    - **Content:** Willason (Juztin; Roytoy's chin), Mr. Fisher (Mr. Taylor), Page (Billy and Juztin), Rachel (nobody; then Kennedy from the stairs; Pete's eyes off the door once), Sophie (Clay twice; Eve silent); "I have said them. I am not saying them again until it is done."
    - **POV note:** the list in the morning count (`p3/15:13-34`) carries Simone Westgrey "with my own hand" (ruling 75).
- **Notes:** FS-97; FS-105; FS-89; Q227; K-1218-36 to -38.


Ep 19 entries (Thu Dec 19) cite `manuscript/part-3-forever-in-time/` as `p3/18` to `p3/22`; Week 2 files `p2/NN:lines`; Week 1 files bare. (`p3/18` is Ep 19's cold open.) FS-113 to FS-121 are new at the Ep 19 fold; Ep 19 plants and payoffs on earlier chains are appended to those chains (FS-05, FS-06, FS-12, FS-16, FS-26, FS-27, FS-28, FS-30, FS-66, FS-76, FS-79, FS-83, FS-87, FS-88, FS-97, FS-98, FS-99, FS-100, FS-101, FS-102, FS-104, FS-105, FS-106, FS-109, FS-110, FS-111, FS-09 "Ep 19 additions"). Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Line numbers are the current text after the #86 reopen (ruling 81), the #88 finale pass (ruling 97 (d), (f), (g)), the #119 read-through (ruling 96), #129 (ruling 100 (5)) and the freeze (ruling 102). **Not planted (cut or stripped):** "He was wrong." (Sophie, cut under ruling 81; her only word on Bishop is "Not today"); the two children in a contract and the court, "raised you inside it", "I have been to it" (rulings 2, 81); "and not that night" (ruling 97 (d)); the Dec 17 night's quarry and stars (ruling 97 (d)). Oasii's "the trap" is planted only on the page of Dec 19 (ruling 27, 19-D).

### FS-113 Bishop's seven lines: "the two of you", "a thing no man should touch", "a verdict", "loopholes" (Ep 19)

- **Payoff:** Sat Dec 21 (Sophie's telling: who Clay is, why the two of them, Melancholia, the ark, the verdict and the crime; rulings 2, 27) — planned; nothing in `p3/18`-`p3/22` gives their content. Bishop never says the ark, Melancholia, the library, 1889, "humanity already ended" or "illegal appeal" (ruling 27, 19-C; grep of `p3/18`-`p3/22`: none). Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21 (Sophie's telling ...) — planned" is drafted in part: "loophole" (`p3/27:301-305`) is glossed; "the two of you", "a thing no man should touch", "a verdict" and "the crime" are not.
- **Payoff content:** why "the two of you"; what the thing "no man should touch" is; what the verdict and the crime are; why they are "loopholes".
- **Plants:**
  - Ep 19, the front room, `p3/19:198-281` — heavy
    - **Content:** (1) "There is no future with the two of you in it." (2) "You would put your hands on a thing no man should touch. Not because you are wicked. Because you are young, and it is beautiful, and it is *there*." (3) "The destiny of men is not to live forever, Mr. Brun. It is not a miracle for life ... your people were children about it." (4) "There was a verdict. It was earned. I did not give it. I have only read it." (5) "Every man who goes back along the line to mend what was judged is spitting at the one who judged it ... This is playing God, Clay, and you are the piece he plays with." (6) "You are not saviors ... You are *loopholes*." (7) "Your parents did not save the world ... They prolonged the crime that destroyed it."
    - **POV note:** Clay refuses to rebut ("I am not putting the man with the pen in the room to win an argument the boy in the door lost"), has no lie to find, hears the church in line 4 and "nothing else", and leaves "the space under it empty for eleven months". "I have read it since. I am not going to tell you what it says." (`p3/19:291-292`).
- **Notes:** FS-76; FS-98; FS-05; FS-114; K-1219-35 to -41; Q232.

### FS-114 Sophie's silence, "Not today", and "it was not to answer him" (Ep 19)

- **Payoff:** Sat Dec 21, the back patio (Sophie answers; 19-D, ruling 81: her silence holds to Dec 21) — planned; not paid on `p3/18`-`p3/22`. "Not today" on the step (`p3/21:83-89`) announces the silence rather than breaking it. Fri Dec 20 (Ep 20): "Tomorrow." (`p3/26:219`) is said under "Not today" and not yet a telling (`p3/26:226-227`) — drafted; the telling is Dec 21's. Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21, the back patio (Sophie answers) — planned" is drafted on the porch and loveseat (`p3/27:52-385`); her Dec 19 silence's reason is not given; "Tomorrow" is paid by the day.
- **Payoff content:** what Sophie says about Bishop's lines and why she waited; what the "test" Clay passed was.
- **Plants:**
  - Ep 19, the front room, `p3/19:302-320` — heavy
    - **Content:** "she did not say one word back, not then and not the next day, and when she did say it, it was not to answer him."; the long look; "the air did the thing ... and I wanted her hand."
    - **POV note:** the Nov-2003 clause (K-1219-42); "and not that night" dropped under ruling 97 (d).
  - Ep 19, the step, `p3/21:83-94` — heavy
    - **Content:** "Clay. I heard him." / "I know." / "I'm not going to say anything about it. Not today." / "I know that too."; the nod: "checking again, and this time I had passed, and I do not know what the test was."; "(Flag: *not today.* The column.)"
    - **POV note:** ruling 81 left it standing (it is not an answer to Bishop). FS-26; FS-96.
  - Ep 19, Valley Hill, `p3/22:104-137` — heavy
    - **Content:** Sophie sits beside him, coat unbuttoned, puts her hand in his; says nothing of Bishop.
    - **POV note:** "I don't know what this is. I am writing it down anyway." (`p3/22:136`).
  - Ep 20, the Fairway, `p3/26:214-227` — heavy
    - **Content:** "'Tomorrow.' ... (Flag: *tomorrow.* Under *not today*. The column has a heading now. It is the first one of hers I have been given and I did not take it.)"
    - **POV note:** Ruling 88 Q10 ("Tomorrow" stays).
  - Ep 21, the porch, `p3/27:52-385` — heavy (payoff)
    - **Content:** The telling, in her own lines; "I'm telling you everything of mine this morning."
    - **POV note:** Her silence on Dec 19 and "Not today" are answered by the day; "Tomorrow" is paid. FS-128.
- **Notes:** FS-26; FS-88; FS-96; K-1219-42, -58, -75.

### FS-115 "A drain, Clay" and "He was keeping a hinge" (Ep 19)

- **Payoff:** none scheduled — orphan by design (CANON? `p3/18:117`, ruling 90: the mouth only). What the passage is for, who cut it, and why Clay's father kept the hinge are not given on `p3/18`-`p3/31` (the Dec 21 telling is Sophie's, not the father's). Ep 21 fold: not paid: grep "hinge" and "drain" in `p3/27`-`p3/31` finds nothing.
- **Payoff content:** why the family quarry has a door that opens to the Brun cellar; what Clay's father knew; who "cut it".
- **Plants:**
  - Ep 19, the quarry, `p3/18:105-109` — heavy
    - **Content:** "Under the lip of the cut, on the side away from the steps, there is a door. Iron. The size of a man stooping. I had seen it from the top at nine and asked my father what it was, and he had said *a drain, Clay*, and gone on walking."
    - **POV note:** "you pass the answer a thousand times and call it a field" (`p3/18:102-103`).
  - Ep 19, the wall from behind, `p3/18:200-206` — heavy
    - **Content:** "why a man would spend ten years of Saturdays on his knees with a trowel in a cellar that did not need him. He was not restoring joints. He was keeping a hinge."
    - **POV note:** pays Ep 17's "*maintenance*" (`p3/13:45-57`) — drafted. FS-98; FS-16.
- **Notes:** FS-98; FS-16; FS-12; K-1219-09, -17; Q231.

### FS-116 Oasii: "brought", "the one who sits nearest", "Godrick" (Ep 19)

- **Payoff:** Dec 21 may touch the second read (the sheet's forward hint; the page of Dec 21 not re-read for this fold); "He's a Godrick, Mr. Brun. Like your father was." is said at `p3/21:198` — drafted (Q19.2 (a), ruling 33); what "the one who sits nearest" means for two men (Bishop; the old man) is not answered on `p3/18`-`p3/22`. Ep 21 fold: Oasii is not on the page; "Godrick" is not said.
- **Payoff content:** whose side Oasii is and for whom; what a Godrick is beyond Dec 13; what "a man who never sends just one of anything" means.
- **Plants:**
  - Ep 19, the boat, `p3/18:44-66` — heavy
    - **Content:** "he got into a Pinker hull beside me with his hands *not* tied ... and nobody stopped him"; Pete: "I believe the old man does. That's not the same."; "(Flag: *his hands were not tied.* Somebody untied them and I did not ask who. Boxed.)"
    - **POV note:** who untied him: not on the page (Q234).
  - Ep 19, the front room and the stairs, `p3/19:117-129`, `p3/19:324-337`, `p3/20:59-73` — heavy
    - **Content:** he crosses to the dining-room door; "you told me they would come by the cellar." / "I did."; then he clears the stairs; "(Flag: *he cleared the stairs.* Boxed ... The box has a name now and I am going to let somebody else say it.)"
  - Ep 19, the dock, `p3/21:147-218` — heavy
    - **Content:** "I wanted to be *brought*. There's a man who never sends just one of anything ... I'm the one who sits nearest, and I have sat there a long time, and this morning I got up."; "(Flag: *I'm the one who sits nearest.* In the chair, about Bishop. On my dock, about the old man. Same sentence.)"; Juztin: "He's a Godrick, Mr. Brun. Like your father was."; Oasii: "*Mister*, if you were raised that way."
    - **POV note:** Clay writes the word "a second time" (the first Dec 13, Ep 13 `p2/24:46-62`); the Ep 15 line is `p3/03:210`.
- **Notes:** FS-83; FS-84; FS-109; FS-05; K-1219-05, -43, -48, -64 to -66.

### FS-117 One smell: stone, iron, cold (Ep 19)

- **Payoff:** none scheduled — orphan (FS-12; FS-27). Clay does not say what the one thing is.
- **Payoff content:** what "one thing" the stone, iron and cold are.
- **Plants:**
  - Ep 19, the passage, `p3/18:165-171` — heavy
    - **Content:** "Stone. Iron. The cold that is under everything here. The same three I had in the cell on Monday, and under the Captive Mind on the second with six boys pushing on a door, and off the Cup in the steam"; "(Flag: *one smell.* Not boxed. I am holding it in my hand.)"
    - **POV note:** the Dec 2 door is Ep 2 `08:99`, `08:314 [cut in voice pass]`; the cell is Dec 16 (Ep 16).
- **Notes:** FS-12; FS-27; FS-98; K-1219-14.

### FS-118 "They are the safe ones. Hold that sentence." (Ep 19)

- **Payoff:** Fri Dec 20, Ron Zanaty dies (`p3/25-dec-20-ron.md`; `plot/part-3-week-spine.md:1007-`) — drafted by another lane (not re-read for this fold). Ep 20 fold: drafted and re-read (`p3/24:216-238` Matt's sentence; `p3/25:53-84` the room; `p3/25:191-201`).
- **Payoff content:** why Fake and Ron are "the safe ones" and what holding the sentence costs.
- **Plants:**
  - Ep 19, Valley Hill, `p3/22:41-46` — heavy
    - **Content:** "two across the water in beds, Fake with a hole in him from the tenth and Ron with a hole in him from the eleventh, and I thought ... *they are the safe ones*. Hold that sentence, Joel. I am going to need you to have held it."
    - **POV note:** the Nov-2003 undertow: the Dec-19 Clay does not know Ron will die.
- **Notes:** FS-55; FS-56; Q18.3 (a); K-1219-72.

### FS-119 "The dead are tomorrow. I will be on the slope." (Ep 19)

- **Payoff:** Fri Dec 20, the slope (`p3/23-dec-20-the-slope.md`; three boxes "in the order the Board said them", `p3/23:88-99`) — drafted by another lane. Ep 20 fold: drafted and re-read (`p3/23:92-126`, `p3/23:169-185`).
- **Payoff content:** the burials of Simone Westgrey, Mr. Fisher and Willason Pinker.
- **Plants:**
  - Ep 19, Valley Hill, `p3/22:32-34`; `p3/22:153` — medium
    - **Content:** "two dead on a coat and a door, going somewhere I was not told, that the Board will stand on a slope for tomorrow, and I will be on the slope"; "The dead are tomorrow. I will be on the slope."
- **Notes:** FS-97; FS-112; K-1219-71, -77.

### FS-120 "I am going to have to burn every chair in that room ... and the Trust owns the outside" (Ep 19)

- **Payoff:** Fri Dec 20 (`p3/24:76`, "Men on my house. The Board's men, or the Trust's") — drafted by another lane (partial); Sat Dec 21 "house still being repaired" (`plot/part-3-forever-in-time.md:132-133`) — planned. Ep 20 fold: partial, re-read (`p3/24:76-94`: the Board's or the Trust's men carry the chairs out under a sheet; Clay "did not want to watch a stranger do the one thing I had promised myself, and I did not want to stop him either"; nothing burned by him). Ep 21: "The house behind it with its windows boarded and no men on it, because it was Sunday. I did not go up." (`p3/30:43-44`); "Sat Dec 21 'house still being repaired'" is not on the Dec 21 page.
- **Payoff content:** who repairs Clay's house; why he cannot burn the chairs.
- **Plants:**
  - Ep 19, the dock, `p3/21:140-143` — medium
    - **Content:** "I thought, in words, *I am going to have to burn every chair in that room*, and I have not, and the Trust owns the outside."
    - **POV note:** the Trust owns "the outside" of the monument (Ep 3 `09:167`).
- **Notes:** FS-16; K-1219-63.

### FS-121 The first night without anger: "I know what it means and I am not writing it yet" (Ep 19)

- **Payoff:** Dec 21-22 (the Lamar page; register settling) — planned; not verified on the Dec 21-22 pages for this fold. Fri Dec 20 drafted (the anger returns, "harder on the twentieth", `p3/24:54-66`); Dec 21-22 (the register settling) planned. Corrected 2026-12-10 per Ep 21 fold: "Dec 21-22 (the Lamar page; register settling) — planned" is drafted: the anger "a fact about a room I had been in" (`p3/27:258-265`); "I loved her" once (`p3/30:169-171`).
- **Payoff content:** what the tiredness means and why anger returns "tomorrow".
- **Plants:**
  - Ep 19, Valley Hill, `p3/22:86-100` — heavy
    - **Content:** "he was not angry, Joel. For the first time since Sunday ... *tired*, and the tiredness was worse, because anger is a thing you can stand on and this was not."; "I am going to be angry again tomorrow ... it was the first night since the fifteenth, and ... I know what it means and I am not writing it yet."
    - **POV note:** "since Sunday" and "since the fifteenth" agree (the sheet's note 8). FS-111.
  - Ep 21, the porch and the dock, `p3/27:258-265`; `p3/30:158-180` — medium (payoff)
    - **Content:** The anger "a fact about a room I had been in"; "I loved her ... I'm leaving it on the dock."
    - **POV note:** The register settles; the love named once, past tense.
- **Notes:** FS-01; FS-111; K-1219-74.

Ep 14 entries (Sat Dec 14) cite `manuscript/part-2-death-of-the-first-crusade/` as `p2/25` to `p2/28`; Week 3 files `p3/NN:lines`; Week 1 files bare. FS-122 to FS-128 are new at the Ep 14 fold (this keeper's late fold, after the Ep 15 to Ep 19 folds, so the later payoffs are already on the page); Ep 14 plants and payoffs on earlier chains are appended to those chains (FS-03, FS-04, FS-06, FS-07, FS-12, FS-26, FS-27, FS-30, FS-35, FS-46, FS-55, FS-56, FS-58, FS-62, FS-69, FS-72, FS-73, FS-80, FS-86, FS-102, FS-09 "Ep 14 additions"). Line numbers are the current text after the #97 reopen (ruling 89) and the freeze (ruling 102); no CANON? comment and no ECHO marker remains in the four files.

### FS-122 The Midnight Ball: "closing ranks", midnight, and "I have not been back to the Club since" (Ep 5 to Ep 14)

- **Payoff:** Sat Dec 14, the Club (`p2/27:7-244`) — drafted (14-A (A), ruling 7): the Board hosts a midnight ball two days after its own "home before dark"; the old families in black; Fisher's "I see that it did". The Nov-2003 lines "which I did not understand and have since" (Whitney's parents, `p2/27:85-86`) and "I have not been back to the Club since, and I do not think I am going to be asked" (`p2/27:244`): none scheduled (orphans).
- **Payoff content:** the old families refuse to stop; the third Board exception; the families look once and dance on.
- **Plants:**
  - Ep 5, the rock porch, `20:193-204` — heavy
    - **Content:** "They'll hold the Ball Saturday ... because the Ball is what the old families do when they're frightened, they put on the dresses."
    - **POV note:** FS-26; FS-86. Dec 14 reads it as "a habit" (`p2/26:172-184`).
  - Ep 7, the Poinsettia Ball, `26`-`28` — heavy
    - **Content:** the long white building on its point, four hundred people in white and black (`26:117`; `27:262`).
    - **POV note:** the Dec 14 ball "was the same building" (`p2/27:9-10`); only the differences are given.
  - Ep 12, the Day of Mourning, `p2/18:173-199` — medium
    - **Content:** "Go home before dark. Stay there. That is the whole of what the Board asks of you, and the Board has never asked it before."; "I did not flag it"; two lines of coats that do not look at each other (`p2/18:94`).
    - **POV note:** the curfew clause at `p2/27:28-33` names the exception.
  - Ep 14, the Club, `p2/27:7-244` — heavy
    - **Content:** black, boats in with lights, Pinkertons two to a door, five launches off the point, about two hundred, "Three of the five", "I counted the fucking dresses", nobody dances, Fisher, Eve, the runner.
    - **POV note:** Clay stands at the window "in my father's jacket"; the room looks once each; the Machine's chair stands in the room.
- **Notes:** FS-04; FS-07; FS-30; FS-69; FS-06; K-1214-26 to -37; Q236; Q239 items 8, 9, 10.

### FS-123 "I'm going to tell them you're done" and the Pinkerton at Ron's door (Ep 11 to Ep 20)

- **Payoff:** Fri Dec 20, Ron's room and the dock (`p3/25:196-198`: "went past me up the middle of a street at three men with nothing in his hands when they shot her, and told them he was done, through me, and they heard him.") — drafted (the Dec 11 telling is the thing carried; the Dec 14 sentence is Clay's promise to carry it). The Pinkerton at Ron's door: owned (ruling 85 Q11; "the Board watches the wounded boy"), no payoff owed. Ep 20 fold: drafted and re-read (`p3/25:196-201`; the Pinkerton at Ron's door is absent from the page, ruling 85 Q11).
- **Payoff content:** Ron's "I'm done" reaches "them" through Clay; the door.
- **Plants:**
  - Ep 11, English Lane, `p2/13:310-331` — heavy
    - **Content:** "I'm done. Tell them I'm done." (Ron, K-1211-13).
    - **POV note:** FS-56.
  - Ep 14, the hospital, `p2/25:141-158` — heavy
    - **Content:** "I'm going to tell them you're done," I said to a boy who could not hear me. "I don't know who they are yet. When I do." A Pinkerton outside Ron's door, "which I noted and did not understand".
    - **POV note:** Clay does not yet know "they" by name; he gave the Machine the name the same noon (`p2/26:61-65`).
  - Ep 15, the burying ground, `p3/01:72-79` — subtle
    - **Content:** "Ron was in a bed in a hospital with a hole in him ... He had told me a thing on Wednesday, flat on the stone in English Lane with his hand on my wrist, that I am not going to write twice."
    - **POV note:** the sentence is carried to the slope.
  - Ep 20, Ron's room, `p3/25:43-56`; `p3/25:186-201` — payoff (heavy)
    - **Content:** "I stood in [the door]"; "told them he was done, through me, and they heard him. They always hear."
    - **POV note:** ruling 90 corrects the unvisited count to this day.
  - Ep 20, Ron's room, `p3/25:196-201` — payoff
    - **Content:** "went past me up the middle of a street at three men with nothing in his hands when they shot her, and told them he was done, through me, and they heard him. They always hear."
    - **POV note:** The Dec 14 promise to carry the sentence is read as carried (`p3/25:64-68`).
- **Notes:** FS-56; FS-62; FS-04; K-1214-09; Q237 item 11.

### FS-124 The one cold square, the battery and "Finally" (Ep 11 to Ep 21)

- **Payoff:** Sun Dec 15, the twins at the open door and Oasii's hands on the metal (`p3/03:30-44`) — drafted (the method recounted; one mismatch, the twins "gone down at seven", Q239 item 1); Sat Dec 21 (`p3/29:54-59`: "The twins had left it the way they had made it open on the fourteenth, a boat battery across the one cold square") — drafted. Who else can open the door by current: not on any page. Ep 21 fold: re-read at the current lines (`p3/29:54-59`): holds.
- **Payoff content:** the door has a weak point; a current across it answers; the ring does not move for it.
- **Plants:**
  - Ep 11, the corridor, `p2/15:25-68` — heavy
    - **Content:** the freshmen's chalk grid of *H*s; "I would have chalked it too."
    - **POV note:** FS-58.
  - Ep 14, the table, `p2/26:135-150` — medium
    - **Content:** "A hundred squares, all *H*. Hand-warm. Except they're not ... There's one that isn't." "We think we can open it. Not the way you did."
    - **POV note:** the twins will not say it "in a room".
  - Ep 14, the door, `p2/28:52-80` — heavy
    - **Content:** "a boat battery ... two leads ... two of the seams in the door's frame where the freshmen's chalk had stopped, and a coil, and a thing I did not have a name for"; "*C*. Cold. The only cold square on the whole door"; "You put a current across cold and it answers. It took us all night to find how much." "Finally ... We've been at these tunnels since we were twelve."
    - **POV note:** the freshman who knocked on Dec 2 and marked it *H* looks at the floor; no word of blame. The twins sit by the battery "and let the Machine go into the thing they had opened".
  - Ep 15, the Brook, `p3/03:30-44` — payoff, second reading
    - **Content:** "the door open the way they had left it and the dark of the room beyond, a man ... with both his hands flat on the metal".
    - **POV note:** Ep 15 has the twins go "back down before church"; Ep 14 never has them leave.
  - Ep 21, the door, `p3/29:54-59` — payoff (heavy)
- **Notes:** FS-58; FS-03; FS-73; K-1214-40, -41; Q239 item 1; ruling 85 Q3, Q4.

### FS-125 "Not yet": the dark past the machine and Sophie's "Good" (Ep 11 to Ep 21)

- **Payoff:** Sat Dec 21, the back of the room (`p3/29:94-111`: "Past the machine, where the pipes go into the rock, I had stood on the fourteenth at the edge of six lanterns' light and seen dark, and the dark had said *not yet*"; the face of dark metal between two pipes) — drafted. Sophie's "Good" has no on-page explanation before Dec 21; `p3/29:85` "I came out of this one" is the nearest. Ep 21 fold: re-read at the current lines (`p3/29:94-107`): holds.
- **Payoff content:** what the dark is (the deeper threshold, the library, `bible/objects.md:168-180`); why "not yet"; why Sophie says "Good".
- **Plants:**
  - Ep 11, the first room, `p2/15:126-153` — medium
    - **Content:** "a round hole high on the far side going away into the mountain. Air was moving in it."
    - **POV note:** FS-58.
  - Ep 14, the dark, `p2/28:129-149` — heavy
    - **Content:** "past the pipes, past where the lanterns reached, there was dark. Not a wall. Not a door ... I did not go to see what the dark was ... a *not yet*, plain, in no words, the way the door had said *not you* to a battery and *yes* to a boy with his hands in his pockets."
    - **POV note:** Q14.2 (a): the threshold is neither seen nor named; Clay "know[s] what you want me to have seen and I did not see it".
  - Ep 14, the couch, `p2/28:177-191` — heavy
    - **Content:** "There's a dark past it. I didn't go." / the long look / "Good." ("the only thing anyone said to me in two weeks that I have not had to turn over").
    - **POV note:** FS-26; FS-128.
  - Ep 21, the door, `p3/29:54-111` — payoff (heavy)
- **Notes:** FS-58; FS-27; FS-12; FS-124; K-1214-45, -47; Q239 item 11.

### FS-126 The Machine's new shape: the assignments, the bunk rooms and "a house people live in now" (Ep 14 to Ep 18)

- **Payoff:** Tue Dec 17 (the Bunker opens, 17-B, ruling 27) and Wed Dec 18 (Shin reports the Bunker; the Machine meets at the Hill) — drafted; the Machine as a "survival network" (`bible/macro.md:271-272`). The "ours" watch on the docks and the Board watch (Graham): no page pays them. Fri Dec 20 (Ep 20 `p3/26:22-49`: Shin opens the Bunker on Clay's word, "It's done. Go home. Your people are on the dock."; the eleven go up past Tinanthony) — drafted (ruling 88; ruling 90 (5)).
- **Payoff content:** the Machine stops being a social institution and becomes a place people live.
- **Plants:**
  - Ep 14, the call and the table, `p2/25:162-194`; `p2/26:86-107` — heavy
    - **Content:** "the Captive Mind is a house people live in now, not a house people meet in"; Shin the bunk rooms, Ben and Matt Aurthur the docks for *ours*, Graham the Board, Evan the door, Huron Pete; "the Machine stopped being one kind of thing and started being another on that telephone call."
    - **POV note:** "the shape the Machine took on the fourteenth of December and has had since" (`p2/26:89`).
  - Ep 16, the Hill, `p3/05:55-56 [cut in voice pass]` — medium
    - **Content:** "the first president to move the table" (Q16.1 (a)).
    - **POV note:** Ep 14 had already moved the table to Clay's front room on Dec 14 (`p2/26:18-19`: "It had moved"); "the first president to move the table" and "unthinkable to every president before me" (`p3/05:40-46`) do not know it (Q239 item 14).
- **Notes:** FS-58; K-1214-10, -16; K-1217 (the Bunker); Q230 item 9.

### FS-127 "A boy things happened to": the line at the bottom of a part (Ep 13 to Ep 14)

- **Payoff:** Sat Dec 21 ("I knew it by the next Saturday", `p2/28:226-227`) — unlocated: grep of `p3/27`-`p3/30` for "boy who did" and "things happened to" returns nothing; the Dec 21 turn (the Park Walk, the door) is the nearest. Ep 21 fold: still unlocated by phrase (grep "things happened to", "boy who did": none); Dec 21 is "the next Saturday" of Ep 14 `p2/28:226-227`, and the nearest lines are "by noon I knew who I was" (`p3/27:17-19`) and "We were the *keeping*" (`p3/29:253-254`).
- **Payoff content:** the day Clay becomes a boy who does things; what he did.
- **Plants:**
  - Ep 13, the midpoint, `p2/21:11-15` — heavy
    - **Content:** "Everything before it I have given you as a boy who did not know. Everything after it I am going to have to give you as a boy who did."
    - **POV note:** K-1213-01.
  - Ep 14, the close, `p2/28:205-237` — heavy
    - **Content:** "Everything above it, I was a boy things happened to ... Everything below it, I am going to have to give you as a boy who did things. I did not know that on the fourteenth. I knew it by the next Saturday ... a letter against a ring, a word on the back of a hand, a line drawn once in the dark, and a girl asleep on my mother's couch who said *good* to a thing I did not do."
    - **POV note:** a second midpoint-style line one episode after the first; "the end of the second part".
- **Notes:** K-1214-49; Q239 item 15.

### FS-128 Clay's column for Sophie: *she had the coffee on*, *Go*, "Good" and the hand (Ep 1 to Ep 21)

- **Payoff:** Fri Dec 20 (the first kiss, Ep 20, ruling 88 Q7) and Sat Dec 21 (Sophie tells him who he is, ruling 2) — planned; neither fold is made here. The unnamed hand on his head (`p2/28:196-201`): "I have written it three times this week under three names and I am not giving it a fourth." — Fri Dec 20 drafted (Ep 20 `p3/26:146-178`: "Clay.", the kiss, "Okay." / "Okay.", "(Flag: nothing. There is no flag.)"; the "big word" felt and withheld, `p3/26:209-211`); Dec 21 planned. Corrected 2026-12-10 per Ep 21 fold: "Sat Dec 21 (Sophie tells him who he is, ruling 2) — planned" is drafted: "What's my name." / "Clay Brun" (`p3/27:373-381`); "so that I would have it in a column. I have it." (`p3/29:131-132`); the dock's "she was beside me with her coat buttoned to the chin" (`p3/30:322-323`).
- **Payoff content:** what Clay feels for Sophie and what she is to him; the "column" resolves in a name.
- **Plants:**
  - Ep 1 to Ep 8, the column of small sentences, `01:` to `08:` — medium
    - **Content:** *there he is*, *not tonight*, *how is she*, *there* (K-1201-03; K-1208-31).
    - **POV note:** FS-03; FS-26.
  - Ep 13, `p2/22:228-240`; `p2/24:196-206` — heavy
    - **Content:** *wanted*, *right*, *the chair* ("Three now").
    - **POV note:** FS-27.
  - Ep 14, the kitchen, `p2/25:24-52` — medium
    - **Content:** the coffee on, two mugs, the pushed mug, "I always do, after"; "*she had the coffee on* ... beside *there* ... I am tired of columns."
    - **POV note:** "a thing done"; whose column it goes in unsaid.
  - Ep 14, the table, `p2/26:239-249` — medium
    - **Content:** "Go." "I have begun a column for her ... I did not decide to."
    - **POV note:** the first thing she says since "after".
  - Ep 14, the couch, `p2/28:177-201` — heavy
    - **Content:** "Good." and the hand: "the way you put a hand on a thing to see that it is there ... I am not giving it a fourth."
    - **POV note:** Q239 item 12 (the count of names).
  - Ep 20, the Fairway, `p3/26:117-132`; `p3/26:146-227` — heavy (payoff)
    - **Content:** The attempt to give her ("what was in it was *me*"), the nose, "Clay.", the kiss, "Okay." / "Okay.", "the largest thing on this water ... *waiting*", the word withheld; "the column has a heading now".
    - **POV note:** "I am not going to try again ... the trying again was the cowardice" (`p3/26:131`).
  - Ep 21, the loveseat and the chamber, `p3/27:369-381`; `p3/29:122-132` — heavy (payoff)
    - **Content:** "What's my name." / "Clay Brun ... The rest is where you've been."; "so that I would have it in a column. I have it."
    - **POV note:** The column resolves in the telling, not in a word he writes; the Fairway's big word is still unwritten.
- **Notes:** FS-26; FS-27; FS-96; FS-88; K-1214-02, -03, -25, -47, -48.

Ep 20 entries (Fri Dec 20) cite `manuscript/part-3-forever-in-time/` as `p3/23` to `p3/26`; Week 2 files `p2/NN:lines`; Week 1 files bare. (`p3/23` is Ep 20's cold open.) FS-129 to FS-133 are new at the Ep 20 fold; Ep 20 plants and payoffs on earlier chains are appended to those chains (FS-03, FS-05, FS-08, FS-25, FS-26, FS-34, FS-46, FS-55, FS-56, FS-82, FS-88, FS-89, FS-96, FS-97, FS-102, FS-105, FS-114, FS-118, FS-119, FS-120, FS-121, FS-123, FS-126, FS-128, FS-09 "Ep 20 additions"). Line numbers are the current text after the #87 / #91 reopen (rulings 88 and 90), the #88 finale pass (ruling 97 (e)), the #119 read-through (ruling 96; review #126), #129 (ruling 100 (6)-(7)), ruling 101 (1) and the freeze (ruling 102); no CANON? comment and no ECHO marker remains. **Not planted (cut):** Clay's Nov-2003 paragraph after Hark's third line ("you know that I was asked, and by whom ... what you are holding is the answer") and the flag "You are the flag" (ruling 88 Q4, ruling 90 (1)); the nine-days-unvisited count and "Neither have you" (ruling 90 (2)); "fourth on the left; I had never known" and "through the wall" (ruling 97 (e)); "about the same hour" for Willason and Fisher; Sophie's music "from the fifth" (ruling 90 note 7); the Bunker's longer passage (ruling 90 (5): boat list, Evan's look, the lanterned town).

### FS-129 Hark's commission: "You will have to put all of this down one day ... You will know when you are asked" (Ep 13 to the coda)

- **Payoff:** The coda (Nov 2003, ruling 28: the frame waits for the coda) — planned; not paid on `p3/23`-`p3/26`: Clay's paragraph "what you are holding is the answer" was cut (ruling 88 Q4; ruling 90 (1)). Whether Ep 21's coda says by whom or where: not verified for this fold. Corrected 2026-12-10 per Ep 21 fold: "The coda (Nov 2003, ruling 28) — planned" is drafted: "I was asked to put all of this down, in my own hand, in order, and I have." (`p3/30:301-302`); the coda shows a student reading *The Book of Coherence — Clay Brun* (`p3/31:18-27`); who asked and where it goes are not said; the phrase *Book of Alignment* is never written.
- **Payoff content:** why Clay writes the journal "in my own hand" and who asked.
- **Plants:**
  - Ep 13, the telling, `p2/24:99-107` — medium
    - **Content:** "You count" / "it will not help you with me" (the line Ep 20 quotes back: "I told you it would not help you with me. It will help with this.").
    - **POV note:** Ep 20's ECHO label read "Hark in his door"; the lines are in Clay's front room (keeper-3 B; Q244).
  - Ep 20, the slope, `p3/23:268-283` — heavy
    - **Content:** "You will have to put all of this down one day. All of it. Her, and the boy on the Lane, and what the man in your mother's chair said to you, and the order it came in. In your own hand." / "Why." / "Because you count ... The ones who do not count will be gone, and the ones who do will be asked." / "Asked by who." / "You will know when you are asked."
    - **POV note:** Nothing follows it (ruling 88 Q4); the phrase *Book of Alignment* is not said (20-C). Clay's Nov-2003 vantage ("what you are holding is the answer") is cut; the reader meets the line bare.
  - Ep 21, the last page and the coda, `p3/30:301-306`; `p3/31:18-27` — heavy (payoff)
    - **Content:** "I was asked to put all of this down, in my own hand, in order, and I have." / "***The Book of Coherence — Clay Brun.***"
    - **POV note:** Passive; no asker named; *Book of Alignment* never written (ruling 28; ruling 88 Q4).
- **Notes:** FS-05; K-1220-21, -69; Q241 item 3; ruling 28.

### FS-130 "Then carry me": Fake at the Walk (Ep 20 to Ep 21)

- **Payoff:** Sat Dec 21 (Ep 21 `p3/28:119-122`: "Fake in the chair. Pete and Matt carried him up every set of dock steps, chair and all, and he reached for every person who came near him and got most of them by the wrist") — drafted (re-read at the line only for this fold; ruling 88 Q8: how it is done is the drafter's); Dec 22 the dock (Fake; `plot/part-3-week-spine.md`, Q18.3 (a)) — planned. Corrected 2026-12-10 per Ep 21 fold: "Dec 22 the dock (Fake) — planned" is drafted (`p3/30:48-52`, `p3/30:90-91`, `p3/30:134-141`, `p3/30:223-231`); Dec 21 re-read at `p3/28:17-49` and `p3/28:119-123`.
- **Payoff content:** Clay's yes: "one of the few promises in this notebook I know the end of".
- **Plants:**
  - Ep 20, Ron's room, `p3/25:170-180` — heavy
    - **Content:** "'Tomorrow. Take me tomorrow. I'm not missing the Walk for a hole.' / 'You're not walking anywhere, Fake.' / 'Then carry me.' ... I said yes ... it is one of the few promises in this notebook I know the end of."
    - **POV note:** Nov-2003 vantage for "the end"; on the day Clay has "no idea how to do" it.
  - Ep 20, Ron's room, `p3/25:148-153` — medium
    - **Content:** "his hand ... reached ... across six feet of hospital air ... I went and let him have my wrist. That is three on the eleventh and one on the twentieth, and the fourth was Fake."
    - **POV note:** Fake stands too close (FS-55); Ep 21 pays the wrist (`p3/28:119-122`).
  - Ep 21, the hospital, the Walk and the dock, `p3/28:17-49`; `p3/28:119-123`; `p3/30:134-141`; `p3/30:223-231` — heavy (payoff)
    - **Content:** "'You came.' / 'I said I would.'"; the wrist; the blanket twice; carried up every step; his story of Ron without reaching; the basket's ring.
    - **POV note:** The promise "I know the end of" is kept.
- **Notes:** FS-55; K-1220-49 to -51; Q242.

### FS-131 The Walk's theme: never known (Ep 2 to Ep 21)

- **Payoff:** Sat Dec 21 (Ep 21 `p3/28:87-93`: "I said I would not look up and I did not") — drafted (re-read at the lines only); ruling 88 Q5 holds the theme unknown through Ep 21 (ruling 93 (3)). Ep 21 fold: held to the last page: Rachel "kept whatever the four words were" (`p3/28:100-103`); Clay never learns the theme.
- **Payoff content:** Clay never learns what Lamar planned.
- **Plants:**
  - Ep 2, the balcony, `05:43` — medium
    - **Content:** "*Project meeting. Junior Board. We're doing the Park Walk theme*".
    - **POV note:** Dec 2, seven in the morning, the mug over the rail.
  - Ep 4, `13:69` — medium
    - **Content:** "*Park Walk is due tomorrow and we have nothing*", with her boat key in her teeth.
    - **POV note:** Dec 4.
  - Ep 20, the dock, `p3/24:39-54` — heavy
    - **Content:** "I did not know what the theme was. I do not know now. It is going up on every dock in the Park and I am going to walk under it tomorrow with a girl beside me and I am not going to look up."
    - **POV note:** Addressed to Lamar; "You went to that meeting, Lamar. The morning after McWaters ... you planned a fucking party" (`p3/24:54-57`; the one cuss; rulings 69, 90 (4)).
  - Ep 21, the Walk, `p3/28:87-107` — heavy (payoff, held)
    - **Content:** "I said I would not look up and I did not ... Rachel told me ... 'I'm telling you anyway.' And she did not."
    - **POV note:** Ruling 88 Q5; ruling 93 (3).
- **Notes:** FS-01; FS-19; K-1220-27; Q242 item 5.

### FS-132 The Park does not see: Mr. Panorama and Sophie (Ep 15 to Ep 20)

- **Payoff:** none scheduled — Clay: "I am not drawing the line. It is drawn. I am telling you I can see it." (`p3/23:207-208`); whether Dec 21's telling touches why the Park does not see Hark or Sophie: not verified for this fold. Ep 21: "I watched the Park not see her ... I knew what the trick was called and who had taught it to her and in what city" (`p3/28:131-138`); "everywhere a thousand people had agreed not to see" (`p3/28:81-83`); why the Park does not see Hark is unsaid.
- **Payoff content:** what the arrangement is, and who made it ("the Park has arranged, over a hundred years, not to").
- **Plants:**
  - Ep 15, the slope, `p3/01:139-145` — medium
    - **Content:** "my eye went past her. Twice." (Sophie on the slope, a step behind).
    - **POV note:** FS-26; FS-27.
  - Ep 20, the slope, `p3/23:190-208` — heavy
    - **Content:** "Nobody looked at him ... a thousand people on a slope, and the one man every one of them had heard of all their lives and none of them had seen, standing in plain sight ... Because the Park has arranged, over a hundred years, not to. I have told you what Sophie can do in a crowd. I watched a thousand people do it to him instead."
    - **POV note:** The "hundred years" is the Park's habit; canon has Hark "embedded as Mr. Panorama" from 1992 (`characters/hark.md:88-89`): low-stakes (Q245).
  - Ep 21, the Walk, `p3/28:81-83`; `p3/28:129-139` — medium
    - **Content:** "I did not look for the old man at the gate ... I watched the Park not see her ... I knew what the trick was called and who had taught it to her and in what city."
    - **POV note:** The trick's name is unsaid; "in what city" is Clay's inference from the telling.
- **Notes:** FS-05; FS-25; FS-26; K-1220-16.

### FS-133 The woman with the tray, and "the column for the things nobody saw" (Ep 11 to Ep 20)

- **Payoff:** none scheduled — a declared orphan: "A tray ... I put the tray at the bottom of it and I am not going to read it for you, because there is nothing under it to read." (`p3/25:60-63`); how Ron was killed is in no file (spine THIN; ruling 88: accepted). Ep 21 fold: the tray is not returned to (grep "tray" in `p3/27`-`p3/31`: none).
- **Payoff content:** how the ETA gets into a room: quietly, unseen, unnamed.
- **Plants:**
  - Ep 11, English Lane, `p2/13:310-331` — medium
    - **Content:** Ron's "I'm done. Tell them I'm done."
    - **POV note:** FS-62.
  - Ep 14, the corridor, `p2/25:141-145` — medium
    - **Content:** Ron "at the far end of the corridor with a Pinkerton outside the door, which I noted and did not understand".
    - **POV note:** The Pinkerton is absent on Dec 20 (ruling 85 Q11).
  - Ep 20, the hospital, `p3/25:44-68` — heavy
    - **Content:** "a woman in white went in with a tray at four, the nurse said, and came out without it, and nobody knew her, and nobody knows her now ... they came quietly, the way they do, and that is what the ETA is, Joel."
    - **POV note:** Clay: "I have a column for the things nobody on this water saw, and it is longer than the column for the things they did." Reversible (ruling 88).
- **Notes:** FS-118; FS-123; K-1220-42, -43; Q241 item 7.

### FS-134 The bird's-foot mark: Howl's, "still here" (Ep 5 to the coda)

- **Payoff:** Sat Dec 21 (Ep 21 `p3/29:208-220`: "a thing like a bird's foot, three lines from a point ... 'Hers. The woman who drew this ... Something like *still here*.'") — drafted; the coda's door frame (`p3/31:44-46`) — drafted.
- **Payoff content:** the mark on Sophie's chalk wall is Howl's, cut round the first door's frame; "still here" is what it says; Pete's "Still here" (Ep 6 `22:220`; Ep 21 `p3/28:223`, `p3/30:254`) is the same words by another road, in the sheet's reading; the page does not say so.
- **Plants:**
  - Ep 5, the maroon window, `19:91-96` — medium
    - **Content:** "a shape like a bird's foot that came back and back" on the black wall's chalk.
    - **POV note:** FS-09 (`18:178-180 [cut in voice pass]`); the wall is read "in ten minutes" (Ep 20 `p3/26:252-255`).
  - Ep 17, the washed wall, `p3/10:116-117` — medium
    - **Content:** "the bird's foot that came back and back, was black. Wet black."
    - **POV note:** FS-96.
  - Ep 6, the dock, `22:219-220` — light
    - **Content:** Pete's "Still here. Alright. Load up."
    - **POV note:** Repeated at the Walk (`p3/28:223`) and on the Dec 22 dock (`p3/30:254`). The page does not connect Pete's phrase to the mark aloud; the sheet calls it "the strongest second-watch tie". Reversible to "marks I could not read" (sheet open question 7).
- **Notes:** FS-32; FS-96; K-1221-41; ruling 93 (the flag stripped); Q248 item 7.

### FS-135 The one word on the plate, and the not-asked list (Ep 21 to the coda)

- **Payoff:** none, by design: "a plate on it in a hand I could read, one word, and the word was the one she had said to me on the loveseat that morning, and I am not writing it here" (`p3/29:222-231`); the coda's "one word on a plate" (`p3/31:15-16`) is unwritten again.
- **Payoff content:** what the word is (not on the page), and why Sophie stands at that shelf with her hand on the stone.
- **Plants:**
  - Ep 21, the porch, `p3/27:45-334` — heavy (the held list)
    - **Content:** What ended ("Nobody who knows says it"); where Melancholia was ("It's a loss"); the train; the stone ("the ones who knew are in the ground"); whether the two people Hark trusted "were the two in the ground up the Limerock"; "(Flag: nothing. I have put the last flag on the last space. There is no space.)".
    - **POV note:** Each is unsaid by design; the telling's own wall: "It was the wall itself" (`p3/27:345-347`).
  - Ep 21, the library, `p3/29:222-231` — heavy
    - **Content:** "I did not read what was on the shelf. I am never going to. Some things in that room are hers."
    - **POV note:** The word is "the one she had said to me on the loveseat that morning"; which word is not on the page.
- **Notes:** FS-08; FS-42; K-1221-19, -42; Q253.

### FS-136 Park Walk, the lanterns "one each", the bell and Sunset Arrival (Ep 20 to Ep 21)

- **Payoff:** Sat Dec 21 (Ep 21 `p3/28:53-256`): the Park walks past itself; the lanterns up the water gate's face, "one each"; the bell at a quarter past five, five, eight, thirteen; the boats' bow lanterns; "Nobody said it was over." — drafted. What Sunset Arrival is for is withheld (`p3/28:175-177`); the number of lanterns is withheld (`p3/28:156-161`); the bell's sequence has no source on the page (ruling 98 (6)).
- **Payoff content:** the Park's own form of mourning and of "still here".
- **Plants:**
  - Ep 20, the dock and the Fairway, `p3/24:13-35`; `p3/26:75-82` — medium
    - **Content:** Lanterns and line on every Limerock dock, "green on the gates", the Board's men on a scaffold at the water gate "doing a thing to the stone"; "They light them tonight. All of them. To find the dead ones."; the wall seen from outside "with a line of small lights at its foot".
    - **POV note:** FS-131; FS-08.
  - Ep 21, the water gate, `p3/28:145-169` — heavy
    - **Content:** "they had set lanterns up the face of it. Not at the foot ... *Up* it ... a column of light going up the grey" (CANON? `p3/28:163`); "One each ... One of Page's brothers was on the scaffold."
    - **POV note:** "the Board's number and mine were not the same number and had not been since the first" (`p3/28:158-160`).
  - Ep 21, the water, `p3/28:179-212` — heavy
    - **Content:** "the Pinkers' bell rings on the wall ... Five. A silence. Eight. A silence. Thirteen. And again." Boats in on the thirteenth stroke; docks light "post by post". CANON? `p3/28:205`.
    - **POV note:** "older than the Board. I think it is older than the wall." The coda's "docks pass from a boat at a walking pace" (`p3/31:29-30`) echoes it.
- **Notes:** FS-46; FS-82; FS-132; K-1221-27 to -31; Q247 items 5-7.

### FS-137 The coda's four spines: Entropy, the Eternal, Silence, Return (Ep 21 coda)

- **Payoff:** The coda (`p3/31:32-38`): *The Book of Entropy* — Artare; *The Book of the Eternal* — Hark; *The Book of Silence* — Laswell; *The Book of Return* — Mart; "Others, further along, in hands harder to read. Some with no name. Some with a name half worn off by other hands." — drafted (ruling 28; Q22.2 / ruling 27: the Artare slip).
- **Payoff content:** the spines name Artare, Hark, Laswell and Mart; which characters Laswell and Mart are is not stated on the page (Artare read Lamar per ruling 27); the Coherence spine is Clay's; the shelf continues past them.
- **Plants:**
  - none on the page before the coda. Canon-side: `notes/inconsistencies.md § Closing image`; ruling 27 ("(Mar)" on the Book of Entropy is the Artare slip, read Lamar Artare).
- **Notes:** FS-129; FS-135; K-1222-14; Q253.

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
