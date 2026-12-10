# Scene state

End-of-scene state per character. Location, emotional state,
physical state, last-known knowledge, decisions pending. The next
scene's opening reads this to start in continuity.

The `continuity-discipline.md` rule reads this file. The
`/scene-state` skill writes to it. The `continuity-checker`
agent audits prose against it.

---

## How to use

- **Append after every drafted scene.** State accumulates;
  don't overwrite — the trajectory matters.
- **One entry per character present in the scene.** Even silent
  characters get an entry — silence is a state.
- **Reflects on-page reality.** State is what the prose
  established, not what the writer or Claude infers.
- **Cross-reference knowledge ledger.** Knowledge state changes
  log to `ledgers/knowledge.md`; here, link to those entries.

---

## Per-character end-of-scene template

```
### <Character> — as of <Unit/Beat / scene reference>

- **Location:** <where>
- **Emotional state:** <register; use language matching their voice>
- **Physical state:** <constraints — injured, drunk, exhausted,
  etc.>
- **Knowledge update:** see ledgers/knowledge.md — <event ID>
- **Pending decision:** <what they've committed to>
- **Plans:** <what they intend to do next, per their POV>
- **Open with:** <other character> — <pair status note>
- **Notes:** <freeform>
```

---

## State log

<!-- Append entries after each scene. Recommended grouping:

     ## Scene <ref>
     ### <Character A>
     - …
     ### <Character B>
     - …

     Or by character (with timestamps):

     ## <Character>
     ### As of Scene <ref>
     - …
     ### As of Scene <next ref>
     - …

     Pick a shape and stay consistent. Don't mix.
-->

Shape chosen: **by scene**, one block per episode at the end of the
day. Each character gets their state as of their last scene that day.
Paths are `manuscript/part-1-whos-the-girl/`.

## Ep 1 — Sun Dec 1 (end of day; last scene 04-dec-01-bedroom)

### Clay Brun — as of Ep 1 / Scene 4 (bedroom, dawn Mon Dec 2)

- **Location:** His bedroom at the top of the stairs, Brun house,
  Laurel Park. The dinghy is tied at his dock; the Fon Brun is at the
  house (`02:387`; `03:137-151`).
- **Emotional state:** In love and held. He has said the true thing
  about the ring aloud for the first time (`04:117-119`). He put the
  McWaters news down "for the length of the Limerock" (`03:128-133`).
- **Physical state:** Asleep at sunrise (`04:183-187`), subject to
  open-questions Q17. *Corrected 2026-12-10 per review #13: "up since
  Sunday morning" is not shown, and "little or no sleep into Mon Dec 2"
  projected into an undrafted day; both removed.*
- **Knowledge update:** see ledgers/knowledge.md — K-1201-00 to
  K-1201-06
- **Pending decision:** The ring stays on the mirror; he is "in the
  middle of the sentence" (`04:191-192`).
- **Plans:** None stated. The Nov-2003 self-reproach: the "correct
  thing" was to sit with his father's maps (`03:58-62`).
- **Open with:** Lamar — closest it gets. Arcadia — the two-finger
  goodbye at the fire (`03:15-18`).
- **Notes:** Sniff shown three times (`01:309-311`; `03:122`;
  `04:59-61`). The ring is on its chain on the dresser mirror. His
  father's lantern came back down the path with him (`01:670-679`);
  where it ends up is not stated.

### Lamar Artare — as of Ep 1 / Scene 4

- **Location:** Clay's bed, asleep for real ("heavy on the exhale",
  `04:184-185`).
- **Emotional state:** Composed. She pretends to sleep, then speaks
  plainly. Her hand stops over the ring (`04:149-155`).
- **Physical state:** Unremarked. Wore Clay's old fleece with the hood
  up all night at the dock (`02:64, 245`), and a blanket from his
  father's chair in the channel (`03:87-88`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-05 (told the
  ring's meaning), K-1201-02 (McWaters, as heard on the page)
- **Pending decision:** none on the page.
- **Plans:** none stated.
- **Open with:** Clay — "Not tonight" (`03:112`), "Then don't"
  (`04:127`).
- **Notes:** Her look at the dock (K-1201-03) and her hand over the ring
  (K-1201-06) are the residue beats. Neither is read in Dec 2002.

### Pete Mart — as of Ep 1 / Scene 3 (South Cove drop-off)

- **Location:** South Cove, on the dock at Rachel's home
  (`02:363`; `03:41-44`). Plot says his own boat waits there
  (`plot/part-1-whos-the-girl.md:101`); the prose says only "his own
  dock" (`03:43`).
- **Emotional state:** Jovial, then shaken. His stick stops and he
  sits back at the news (`02:274, 303-304`). Gentle at parting: "Get
  some sleep, Mr. President."
- **Physical state:** Fine. "Six-three" (`02:303`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01 (teller),
  K-1201-02
- **Pending decision:** none.
- **Plans:** Friday's game; "Honey and the Pot Friday" (`02:231-237`).
- **Open with:** Clay — easy, old (`02:102-108`).
- **Notes:** —

### Rachel Snyder — as of Ep 1 / Scene 3

- **Location:** South Cove, her home; she goes up her dock ahead of
  Pete (`03:45-47`).
- **Emotional state:** Withdrawn since the fire, arms crossed, says
  nothing at the drop-off (`03:45-47`).
- **Physical state:** Restless at the dock, walking the perimeter of
  the bench (`02:67-69`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01, K-1201-02
- **Pending decision:** —
- **Plans:** "We better win. I need a good throw down." (`02:235`)
- **Open with:** Arcadia (her brother) — she asks him twice if he is
  serious (`02:280-284`). Clay — "I will get to Rachel" (`03:47`).
- **Notes:** "Snyder, and Snyder again": she and Arcadia are the one
  founding family at the fire (`02:220`).

### Matt Smith — as of Ep 1 / Scene 3

- **Location:** His own boat, tied at Panorama Cove (`03:32-34`).
- **Emotional state:** Still at the news (`02:304-307`); does not look
  at Kennedy when she speaks (`02:350`).
- **Physical state:** Fleece and shorts in the snow, head bare
  (`02:69-71`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01, K-1201-02
- **Pending decision:** —
- **Plans:** "Already put my order in" for Honey and the Pot (`02:233`).
- **Open with:** Kennedy (girlfriend) — the not-looking.
- **Notes:** `02:306` calls someone "his brother-in-law-by-our-conventions";
  the referent is unclear (open-questions § "Matt's
  brother-in-law-by-our-conventions").

### Kennedy Votolato — as of Ep 1 / Scene 3

- **Location:** Panorama Cove, stepping across toward home
  (`03:35-39`).
- **Emotional state:** Shaken. She stopped chewing her hair at the
  news, hands in her lap, looking "young" (`02:308-310`). By the
  drop-off she is chewing her hair again, quiet, and says goodnight
  to Clay only.
- **Physical state:** —
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01 (new to
  her), K-1201-02, K-1201-04
- **Pending decision:** Home before her parents notice (`02:338`).
- **Plans:** —
- **Open with:** Matt — not looking at each other. Clay — the one she
  says goodnight to.
- **Notes:** Quirk shown twice, chewing (`02:71-72`; `03:36`).

### Arcadia Snyder — as of Ep 1 / Scene 3 (opening)

- **Location:** Clay's dock, alone at the fire, his boat tied there
  (`02:389-390`; `03:13-18`).
- **Emotional state:** Fixed on Clay. He looks "only" at him and holds
  the look until they pull out (`02:266, 290, 393-395`).
- **Physical state:** Cold. He warms his hands before he speaks.
  Wearing his older sister's coat (`02:258-261`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-02 (the
  source; his own source is unstated)
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — "I want to come back to that" (`02:392-399`).
  Rachel — he does not look at her on arrival (`02:260`).
- **Notes:** Last on-page sight on Dec 1. Canon kills him Sat Dec 7
  (`characters/supporting.md:8-12`).

### Billy — as of Ep 1 / Cold Open

- **Location:** The Step, earlier than Clay. He left the Brun lantern at
  the lip of the cut (`01:273, 670`).
- **Emotional state:** not shown.
- **Physical state:** not shown.
- **Knowledge update:** none on the page.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — runs the Jump setup for him.
- **Notes:** Surname not given. Supporting has Billy (Machine loyalist)
  and Billy Pond (`characters/supporting.md:21, 26`).

### The chipped-tooth freshman — as of Ep 1 / Cold Open

- **Location:** In the Cup after the Jump, then off the page.
- **Emotional state:** Afraid and brave. The first to nod, the first to
  jump, backward (`01:369-371, 485-486, 521`).
- **Physical state:** Fine; warm spring water (`01:540-542`).
- **Knowledge update:** none.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — "someone else's problem by March" (`01:373`).
- **Notes:** Unnamed. "He sits next to a part of [the chain]"
  (`01:375-376`).

### The other six freshmen — as of Ep 1 / Cold Open

- **Location:** In the Cup, then off the page.
- **Emotional state:** One mouths "dreamt" back (`01:503-504`).
- **Physical state:** Fine.
- **Knowledge update:** none.
- **Pending decision:** —
- **Plans:** —
- **Open with:** —
- **Notes:** Unnamed.

---

## Ep 2 — Mon Dec 2 (end of day; last scene 08-dec-02-the-captive-mind)

Paths are `manuscript/part-1-whos-the-girl/`. Each character as of
their last scene that day.

### Clay Brun — as of Ep 2 / Scene 4 (his bed, night Mon Dec 2)

- **Location:** His bed, Brun house, Laurel Park; the dinghy is home
  (`08:286-289`). The Fon Brun is at his dock (`06:391-393`;
  `07:17`).
- **Emotional state:** Holding four things unconnected: the list, the
  eleven hours, the name, the door (`08:305-315`). "I do not yet know
  what any of it is. I know it is not nothing." Tender toward Lamar.
  Afraid of his own "voice that arrives early" (`08:262-278`).
- **Physical state:** Woke on "maybe two hours" of sleep (`05:16`,
  CANON?-flagged, Q17). A long day on the water; ran home in the dark
  under the curfew (`08:286-287`). Nothing further shown.
- **Knowledge update:** see ledgers/knowledge.md — K-1202-00 to
  K-1202-14
- **Pending decision:** Lamar's name is "on a shelf" (`05:427-429`).
  His orders stand: nobody raises anything at school (`06:240-245`);
  nobody goes down the corridor alone or without telling the table,
  and nobody speaks of the door past the boathouse door
  (`08:270-274`). Told Vance the names stay on the boat
  (`05:449-452`).
- **Plans:** Bridgewater on Friday (`08:72-75`); the Poinsettia Ball
  Saturday, "expected to be there and to be good" (`08:81-84`).
- **Open with:** Lamar — he did not ask where she was all day
  (`08:293-297`). Sophie — the meeting she asked for did not happen;
  "another day" (`07:196`). Vance — "I believed him. I still do"
  (`05:460`).
- **Notes:** Nose beats: the coffee (`05:82`), the door (`08:227-230`).
  The ring is not mentioned. Fake has his lighter (`06:299-300`).

### Lamar Artare — as of Ep 2 / Scene 4

- **Location:** Clay's bed, real sleep, her face against his neck
  (`08:291-301`).
- **Emotional state:** Morning: composed, warm, naming every boat on the
  Limerock (`05:94-109`); "Be nice to him. He's a freshman"
  (`05:137`). Night: asleep.
- **Physical state:** Real sleep, heavy on the exhale (`08:292`).
- **Knowledge update:** see ledgers/knowledge.md — K-1202-01 (what she
  told Clay). She knew the Board was sending someone (`05:131-136`).
- **Pending decision:** Park Walk theme due Thursday (`05:117-118`).
- **Plans:** —
- **Open with:** Clay — unchanged on the surface. Named last on the
  Board's list; he has not told her (K-1202-03).
- **Notes:** Off page from about 7:50 a.m. to night (negative-space
  Unit 2). Has her own small outboard, tied at the foot of the Brun
  bank (`05:142-143`). Stairs two at a time down, one up
  (`05:140-141`). "She did not perform leaving" (`05:147-148`). Her
  claimed whereabouts are Vance's claims, not facts (`05:390-398`).

### Vance — as of Ep 2 / Scene 2 (senior dock, after sundown)

- **Location:** Left the senior dock in a Board launch that "had not
  been there at three" (`06:388-389`).
- **Emotional state:** Steady; plain; "I don't talk" (`05:454-458`).
- **Physical state:** —
- **Knowledge update:** K-1202-03 (he gave it). Knows Clay said
  "Never heard of him" (`05:331`).
- **Pending decision:** The names stay on the boat (`05:449-454`).
- **Plans:** —
- **Open with:** Clay — liaison; Clay likes him (`05:209-210`), has
  "changed my mind about him twice since" (`05:178-180`).
- **Notes:** Fourteen, small, good wool coat, satchel; calls Clay "Mr.
  Brun", then "sir" (`05:182-197`). Not one of Sunday's seven
  (`05:185-187`, CANON?-flagged standing `05:189`). Came to the
  projection booth unbidden (`06:224-226`). Page Pinker watched him
  twice (`06:358-361`).

### Huron — as of Ep 2 / Scene 2 (chemistry)

- **Location:** Sent to the middle school to find Donnie McWaters;
  not seen again (`06:186-192`).
- **Emotional state:** Urgent ("the door hit the wall") (`06:144-155`).
- **Physical state:** —
- **Knowledge update:** K-1202-06 (he gave it); his source unstated.
- **Pending decision:** Sit with Donnie "until somebody who loves him
  gets there" (`06:186-188`).
- **Plans:** —
- **Open with:** Clay — "Sir"; "I will have to tell you about Huron. Not
  all of it. Not yet" (`06:148`).
- **Notes:** From the Park, a year younger than Clay (`06:150`).
  Canon: one of Clay's Abyss (`characters/supporting.md:15`); not named
  as such on the page.

### Ron Zanaty — as of Ep 2 / Scene 2 (school stairs)

- **Location:** LPHS stairs, morning (`06:80-88`).
- **Emotional state:** Nodding to nothing.
- **Physical state:** —
- **Knowledge update:** none on the page. Not shown knowing his mother
  is on the Board's list.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — chin lift exchanged; Clay ashamed he let his
  mother's name pass on the boat (`06:84-88`).
- **Notes:** Earphones, no music, since eighth grade, so people talk
  near him; Clay has never told him he knows (`06:80-84`). Quirk shown
  right.

### Billy — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall, then off the page (`06:302`).
- **Emotional state:** Arms folded "like a man twice his age"
  (`06:218-219`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** Under "Nobody raises anything" (`06:240-247`).
- **Plans:** —
- **Open with:** Clay — on the Step with him the day before
  (`06:218`).
- **Notes:** "They know he's got a knee and they protect it"
  (`06:324-325`).

### Neko — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:302, 327`).
- **Emotional state:** Quiet; watches the booth window (`06:219-221`).
- **Physical state:** —
- **Knowledge update:** He supplies the uncle-coach (K-1202-08).
- **Pending decision:** Under "Nobody raises anything".
- **Plans:** —
- **Open with:** —
- **Notes:** From Plantation Walk (`06:220, 333-334`).

### Dash — as of Ep 2 / Scene 2 (projection booth)

- **Location:** Back to class after the booth (`06:268`). Not named at
  the stadium.
- **Emotional state:** Talks; wants a plan; "That's the whole plan? Go
  back to class?" (`06:228-250`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** Under "Nobody raises anything".
- **Plans:** —
- **Open with:** —
- **Notes:** "five is the number everybody's been saying" (`06:230-231`).

### Pete Mart — as of Ep 2 / Scene 2 (stadium, sundown)

- **Location:** Stadium south wall; breaks the wall up at sundown;
  not seen after (`06:284-286, 380-382`).
- **Emotional state:** Jovial; hollering at the field crew.
- **Physical state:** —
- **Knowledge update:** He supplies the Dawson kid's knee (K-1202-08).
- **Pending decision:** —
- **Plans:** Bridgewater Friday.
- **Open with:** Clay — unchanged.
- **Notes:** "Pete can make a man re-chalk a field by being friendly at
  him" (`06:285-286`).

### Matt Smith — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:286-289`).
- **Emotional state:** Unbothered.
- **Physical state:** Fleece and shorts, bald head pink with cold he
  does not feel (`06:287-289`).
- **Knowledge update:** none new.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Kennedy — not on the page; Kennedy is on the Board's
  list, which Matt is not shown knowing.
- **Notes:** "Who told you that" (`06:316`).

### Fake Wittle — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:289-300, 321`).
- **Emotional state:** Warm; a story about a boat with no ending
  (`06:354-356`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — hugged him "the whole length of him".
- **Notes:** Quirks shown right: stands about four inches off; lost his
  lighter, has Clay's now (`06:289-300, 321`).

### Page Pinker — as of Ep 2 / Scene 2 (stadium)

- **Location:** On the stadium gate, back to the wall, eyes on the
  tunnel (`06:302-307`).
- **Emotional state:** Watchful; "habit".
- **Physical state:** —
- **Knowledge update:** none on the page.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — two-finger salute exchanged. Vance — watched
  him twice, "*Whose is that*" (`06:358-361`).
- **Notes:** "The Pinkers' only girl" (`06:304`; canon
  `characters/supporting.md:57`).

### Sophie Laswell — as of Ep 2 / Scene 3 (by text only)

- **Location:** Not stated. Not at school Dec 2 (`07:84-85`).
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** none on the page.
- **Pending decision:** "another day" (`07:196`).
- **Plans:** —
- **Open with:** Clay — senior, a friend; she asked for the Mondamin
  meeting, then cancelled with no reason (`07:83-88, 196-199`).
- **Notes:** Not on the page in person. Gives no reasons; signs "—S".
  Clay: "I will give you her properly when she arrives… in her own
  hour" (`07:81-82`).

### Evan Stone — as of Ep 2 / Scene 4 (vault corridor)

- **Location:** Up from the corridor; leaves the Captive Mind (not
  shown).
- **Emotional state:** Checks his watch, then doesn't (`08:52-53`).
- **Physical state:** —
- **Knowledge update:** K-1202-13 (the door).
- **Pending decision:** Under the silence order (`08:270-274`).
- **Plans:** —
- **Open with:** Clay — vice president, the chair to his right.
- **Notes:** Plantation Walk. "There's nothing. There's no mechanism"
  (`08:253`).

### Shin Fisher — as of Ep 2 / Scene 4

- **Location:** The Captive Mind, his house as Flat Rock rep ("host in
  that house", `08:53-54`).
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Says "Five weeks" (`08:94-96`); frisks the door with his
  hands (`08:247-248`). The freshman calls him "Mr. Fisher"
  (`08:159`).

### Ben Lee — as of Ep 2 / Scene 4

- **Location:** Captive Mind, then off the page.
- **Emotional state:** "My people want to know what we're doing"
  (`08:106-110`).
- **Physical state:** —
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** Take something back to Valley Hill.
- **Open with:** —
- **Notes:** Valley Hill, farm hands (`08:55`).

### Matt Aurthur — as of Ep 2 / Scene 4

- **Location:** Captive Mind, then off the page.
- **Emotional state:** —
- **Physical state:** In a suit (`08:55-57`).
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Five Points. Handled the Zirconia girl / Five Points boy
  matter (`08:86-87`).

### Graham Canova — as of Ep 2 / Scene 4

- **Location:** Captive Mind; two hours of open water back to
  Bridgewater under the curfew (`08:57-58`), not shown.
- **Emotional state:** Quiet, certain: "Or it's always been here"
  (`08:127-135`).
- **Physical state:** —
- **Knowledge update:** K-1202-12, K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** Bridgewater plays Laurel Park Friday; he knows about the
  Dawson kid's knee (`08:72-75`).
- **Open with:** Clay — said a true sentence Clay could not answer
  (`08:137-139`).
- **Notes:** Bridgewater is not inside the wall (`08:127`).

### The lantern freshman — as of Ep 2 / Scene 4

- **Location:** Vault corridor, then up.
- **Emotional state:** Out of breath, triumphant (`08:149-163`).
- **Physical state:** —
- **Knowledge update:** Found the door (K-1202-13).
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** Clay — "the second from the right on the Step"; Clay
  knows his name by Nov 2003 and withholds it (`08:155-157`).
- **Notes:** One of Sunday's seven. Not stated whether he is the
  chipped-tooth boy of Ep 1.

### The other four freshmen at the door — as of Ep 2 / Scene 4

- **Location:** Vault corridor, then up.
- **Emotional state:** "the faces boys have when they have done a thing
  nobody told them they could do" (`08:189-190`).
- **Physical state:** —
- **Knowledge update:** K-1202-13. One knocked three times
  (`08:248-251`).
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Of Sunday's seven. Two of the seven are not accounted for
  at the door.

### The old woman at Mondamin — as of Ep 2 / Scene 3

- **Location:** Taken by medical launch "where they take everybody"
  (`07:164-183`).
- **Emotional state:** —
- **Physical state:** Seizure; still breathing the word on the board
  (`07:150-169`).
- **Knowledge update:** — (what she knows is not on the page)
- **Pending decision:** —
- **Plans:** —
- **Open with:** —
- **Notes:** Unnamed; black ankle-length coat, white hair, hat pin;
  came Mondays and never drank her cup (`07:96-101, 178-179`). Whether
  she lives is not stated.

### The deck boy at Mondamin — as of Ep 2 / Scene 3

- **Location:** Cafe Mondamin deck.
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** Does not know who she is (`07:178-179`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** —
- **Notes:** Got his coat under her head; never left her
  (`07:155-156, 165`).

### Walk-ons — as of Ep 2

- **Location / notes:** The school reporter (female, unnamed; wrote
  down "fifty on Bridgewater by ten", `06:94-118`). A passing junior
  girl, Plantation Walk by the coat ("They do", `06:110-112`). The
  chemistry teacher (female, unnamed, `06:195-197`). Two men in white
  from the medical launch (`07:166-168`). The Board launch drivers
  (`05:162-166`; `06:388`). None carries state forward.

---

## Ep 3 — Tue Dec 3 (end of day; last scene 12-dec-03-the-suite)

Paths are `manuscript/part-1-whos-the-girl/` (`09`-`12`). Each character as
of their last scene that day. On the page: Clay and Lamar. Everyone else
below is a voice in Clay's memory or a name only. Recorded as shown; nothing
is projected into Dec 4.

### Clay Brun — as of Ep 3 / Scene 4 (his bed, night Tue Dec 3)

- **Location:** His bedroom, end of the landing at the top of the stairs,
  over the canal, Brun house ("Hillside Manor", `09:157`; Q36); not the
  Artare Suite (`12:117-119`). The Fon Brun came up to the bank at
  night (`11:289-296`); the dinghy was left tied at the dock in the morning
  (`09:145-147`). Nothing says where Lamar's own outboard is (Ep 2:
  foot of the Brun bank, `05:142-143`).
- **Emotional state:** Happy and says so: "I was happy. ... Hold it for me.
  I am going to need it back" (`09:226-231`); "the luckiest man who has ever
  lived in this town" (`11:282-285`). Holding a day he promised her where
  "nothing is happening" and keeping the investigation off it by promise
  (`10:56-59, 146-149`; `12:163-167`). Lying awake "from the opposite" of
  anything wrong, counting what he has, then asleep (`12:137-142`).
- **Physical state:** Rested at morning ("the only real sleep I had had
  since Saturday", `09:40-41`, Q17). Cold through the coat from the clay
  (`11:98`, `11:282-283`). Laugh "under my ribs" (`10:78`). Writes, in Nov
  2003, with "my hand flat on the table to keep it still" (`10:128-129`)
  and "My hand" (`10:336`).
- **Knowledge update:** see ledgers/knowledge.md, K-1203-00 to K-1203-18.
  Nothing new on the mysteries. He now holds, from his own reading, the
  dam/corridor tool-mark link and no recorded year for the house
  (K-1203-03, -06).
- **Pending decision:** Said nothing to Lamar about the dam stone or the
  old woman (`10:53-59, 145-149`). "The investigation" is set down "even
  here" (`12:163-167`). Wednesday "has the Machine in it, and the Machine
  can wait until I have slept" (`12:170-171`).
- **Plans:** None stated beyond sleep.
- **Open with:** Lamar: the deepest on the page. He asked what kind of
  person love could make of someone and she said "Yes" (`11:238-251`); he
  has told her he is lost without his father's building (`11:118-128`).
  Not told her about the old woman or the dam (K-1203-05, -06).
- **Notes:** Nose to the thing, once at the dam ("let the smell of the dam
  through my nose once", `10:151-154`), the alleys' mineral smell passive
  (`11:33-35`), and "my nose to the top of her head once" (`12:126-129`);
  never the bare verb. The chart's four marks and the day's seven stops do
  not line up (see ledgers/open-questions Q48). "I am sorry"
  catch used (`09:97`; `11:282`), refused once at the quarry (`10:328-330`).
  Says Joel's name to open each scene (`09:9`; `10:7`; `11:7`; `12:7`).

### Lamar Artare — as of Ep 3 / Scene 4 (Clay's bed, night Tue Dec 3)

- **Location:** Clay's bed, her back against his chest, asleep before him
  (`12:124-137`). Not in the Suite (`12:117-119`, `12:90-113`).
- **Emotional state:** As Clay sees it: fully present; "came out of sleep
  ... all at once and entirely" (`09:82-85`); warm, teasing ("You're doing
  the thing"), tender ("Thank you for the day"). Four sentences stopped
  short (`12:157-161`): "I want it before —" (`09:67`), the age
  (`10:257`), "I have —" some experience (`11:158`), "I am —" a different
  thing (`11:257`). She asked for one day where nothing happens and said
  "If I could keep one day of all of them, I'd keep this one"
  (`09:66-67`; `10:316-317`). Looks at three houses "the way you look at a
  thing you are not going to see again" (`10:39-42`). Stood at the
  landing and her head turned right, a quarter turn, "toward ... a
  *time*" (`12:98-104`).
- **Physical state:** Cold feet from the quarry water ("white with the
  cold", `10:311-312`), shoes in hand; cold hands on his face (`11:246`).
  Real sleep, "her breathing going heavy on the exhale" (`12:137-141`).
  Clay's clothes and hers off (`12:124-125`).
- **Knowledge update:** K-1203-07, -11, -12, -13, -16 are things she said or
  did. She is not shown learning anything on Dec 3.
- **Pending decision:** None stated. She did not take the Suite; chose
  "Your room" (`12:106-107`).
- **Plans:** None stated. Per her, Dec 3 is "the only one we've got"
  (`09:124`).
- **Open with:** Clay: said "Yes" to being "loved into being" and "I am a
  different thing than I was when I tied up at your dam" (`11:255-263`). He
  has not told her about the old woman or the dam (K-1203-05, -06).
- **Notes:** Eats standing: "sitting down to eat was for people with
  nowhere to be" (`09:108-110`). Stairs one at a time up (`12:14-15`; Ep 2
  `05:140-141`). Sheets corner by corner, as on Dec 1 (`12:121`;
  `04:153`). Wore nothing at the window (`09:94`). Touches "lightly and
  sideways"; had never held his face (`11:246-249`). Tears bread and feeds
  him half unasked (`10:63-64`, `10:206-208`). Goes first on the quarry
  steps "always" (`10:297-299`). Gives her age as eighteen after a pause
  (`10:257-262`); Clay's own dates make her seventeen (Q44). The "kept
  hour" in the morning is withheld (`09:38-40`; `12:148-149`).

### Mr. Brun (Clay's father, dead) — as of Ep 3 (memory only)

- **Location:** Dead since May 2002 (`11:126`, `11:143`). In memory: Dec
  1999, driving Lamar home through the Limerock four nights out of seven
  and mentioning it at breakfast (`12:36-41`); in the cellar with a
  trowel for ten years (`09:184-186`); across the dinner table "like I was
  a question he had been asked too early" (`10:175-177`).
- **Emotional state:** In memory: dry, joking, formal with Lamar ("It's a
  guest room, Lamar", `12:61`). Looks at Lamar "like a well-cut stone"
  (`12:78-79`).
- **Physical state:** —
- **Knowledge update:** Per Clay: "more about that house than they ever
  told me" (`09:197`). Nothing else on the page.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay (the lake chart "with his pencil on it in a hundred
  places", `09:113-115`; "like he was building a thing", `11:124-126`) and
  Lamar (the index card, `12:55-63`).
- **Notes:** Writes in draftsman's capitals (`12:56`). Canon: killed May 9
  (`characters/supporting.md:90-91`); the page says May.

### Mrs. Brun (Clay's mother, dead) — as of Ep 3 (memory only)

- **Location:** Dead since May 2002. In memory: Dec 1999, in the kitchen
  "behind the flour" (`12:47-48`); in the county archive in cotton gloves
  (`09:185-186`); painting the Suite sign in trim green (`12:65-67`).
- **Emotional state:** In memory: oblique; "My mother was not a woman who
  said *girlfriend* about a fourteen-year-old. She had other ways"
  (`12:52-53`).
- **Physical state:** —
- **Knowledge update:** Per Clay: "more about that house than they ever
  told me" (`09:197`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Lamar ("Your friend can stop making your father drive the
  canal", `12:49-50`); Clay.
- **Notes:** Made up the east room the fifth week of Lamar staying late
  (`12:43`); the flour recalls the chicory tin "behind the flour" in Ep 2
  (`05:83-85`).

### Mentioned only: the old woman at Mondamin, Pete, McWaters, the three boys

- **Old woman (Mondamin):** Named only as "an old woman and a word"; Clay
  keeps her from Lamar (`10:56-59`). No state change; last state is Ep 2's
  (seizure, medical launch).
- **Pete Mart:** "Pete thinks I'm being romantic" (`11:188`). Not on the
  page; no state change.
- **McWaters:** "a principal ... dead for a day and a half" (`09:54`); "a
  man I knew" dead on Monday (`11:120-121`). Dead; no state change.
- **"Three boys":** "I told three boys to pretend they were furniture"
  (`11:121`): the projection booth trio, not named on the page (Ep 2
  `06:203-266`).
- **Fisher, Carrow:** the Fisher boathouse (six slips, copper roof) and the
  old Carrow place (shuttered "since the grandmother died", one dock lamp
  still paid for) are houses, not persons on the page (`10:23-27`).

### Walk-ons — as of Ep 3

- **Location / notes:** The bakery on the corner of the second alley, a
  window counter (`10:61-63`): no person shown. The Rock Cafe, "one of those
  doors" in the mountain, passed (`11:23-26`); the "somebody's kitchen"
  lights along English Lane and "other people's suppers" (`11:21-23, 31-33`);
  no person shown. Nobody on the water on the way home, under the curfew
  (`11:291-292`). The great-grandfather's men, who cut the quarry steps
  (`10:287-288`). A chemistry teacher "tells me about covalent bonds"
  (`11:118-119`, from the school day he skipped, not on the page). None
  carries state forward.

---

## Drift warnings

<!-- Optional running list: characters who haven't been
     state-tracked recently (haven't appeared on-page in N
     scenes). They may need a negative-space entry to keep them
     locatable. Surface here for awareness; resolve via
     /negative-space-update. -->

---

## See also

- `ledgers/timeline.md` — anchors the scene references
- `ledgers/knowledge.md` — knowledge state per character
- `ledgers/negative-space.md` — state for off-page characters
- `ledgers/relationships.md` — pair status (updates when scene
  state shifts pair dynamic)
- `continuity-discipline.md` rule reads this file
- `/scene-state` skill writes to it
- `continuity-checker` agent audits it
