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

## Ep 4 — Wed Dec 4 (end of day; last scene 16-dec-04-the-night-run)

Paths are `manuscript/part-1-whos-the-girl/` (`13`-`16`). Each character as
of their last scene that day. On the page: Clay all day; Lamar in the
morning kitchen and at a distance at school; Pete, Rachel, Matt Smith, Fake,
Ron and Whitney at the wall, in the back room and on the boat (Kennedy on
the boat only); Evan, Shin, Ben, Matt Aurthur and Graham at the table;
Doyle; an unnamed runner; the Avatars. Recorded as shown; nothing is
projected into Dec 5 (forward hints are Nov-2003 Clay's and are marked).

### Clay Brun — as of Ep 4 / Scene 4 (his bed, half past one, Thu Dec 5)

- **Location:** His bedroom, Brun house, in the made bed, alone
  (`16:239-246`). The bag is on the chair by the door with the folder in it
  (`16:242-250`). The Fon Brun is back at the Brun dock (`16:223-227`); the
  dinghy was tied at a quarter past nine (`16:28`).
- **Emotional state:** Steady on Tuesday ("It held", `13:163-165`), then
  afraid of "the morning after I knew" (`15:322-325`). Counting askers:
  "Three, Joel" (`16:198-204`). The whole of his arithmetic is "*she said
  late*" (`16:37-42`, `16:246`). Sorry at himself for the Ron thought
  (`16:156-157`), not proud of how well he speaks in the chair
  (`15:116-118`).
- **Physical state:** One bourbon at Aurthur's (`14:144-146`); no drink of his
  own is shown on the boat. "Not well, and not soon, but I slept"
  (`16:248-250`). Dreamed of the dam, not of "any of it" (`16:250-251`).
- **Knowledge update:** see ledgers/knowledge.md, K-1204-00 to K-1204-26. New:
  the folder tabbed *ARTARE*, unopened (K-1204-18, -19); three askers
  (K-1204-10, -25); Arcadia out every night (K-1204-07); three of six
  (K-1204-16); the static (K-1204-13).
- **Pending decision:** The folder, unopened, in the back pocket of his
  father's leather school bag behind the chemistry book, band on
  (`15:289-291`). Eyes on every Valley Hill dock by Friday, ordered
  (`15:122-125`). The trophy case to go and look at (`13:130-131`). Not
  asking Huron anything (`15:299-301`, Nov-2003 retrospect).
- **Plans:** None stated on the day beyond sleep. Nov-2003 forward hint:
  "Thursday I am alone, and I go to a house I have never been in, and I will
  need to have slept" (`16:269-270`). Not Dec-4 Clay's plan.
- **Open with:** Lamar: unchanged on the surface; she is not home and he
  has "she said late" (`16:231-246`). Rachel: she said the accurate thing;
  he took it (`14:223-244`). Whitney and Ron: he saw "two friends" and
  nothing else (`14:138-140`).
- **Notes:** Nose to the folder's edge, once, "the way I do"
  (`15:281-283`); no other sniff on the page. Opens every scene with
  "Joel." (`13:9`; `14:7`; `15:7`; `16:7`). The cuss, once (`15:322`). The "I
  am sorry" catch, once (`16:156`). Sets his weight on Tuesday "the way the
  dam holds" (`13:163-165`). Takes the long way home "the first time that
  week" he had not (`16:225-227`).

### Lamar Artare — as of Ep 4 / Scene 1 (the door, then at school at a distance)

- **Location:** Last on the page with him at the Brun door, then down the
  bank to her boat (`13:88`). Twice at school at a distance: on the stairs
  with two Junior Board girls, and at the trophy cases at the end of the
  long hall (`13:121-128`). Not at the Brun house at a quarter past nine or
  at half past one (`16:19-29`, `16:231-240`). Whereabouts unseen all
  evening.
- **Emotional state:** As Clay sees it: calm, domestic, certain ("badly and
  with total confidence", `13:31-32`); a "plain, quick" Wednesday kiss
  (`13:83`). At the trophy case "standing still, looking at something in a
  case I could not see" (`13:123-125`).
- **Physical state:** Hair up in a pencil, in his shirt at the stove
  (`13:30-31`); coat on, boat key in her teeth while she did her hair
  (`13:71-72`). Went down the bank one step at a time (`13:88-90`).
- **Knowledge update:** K-1204-01, -02, -04 are things she said or did. She
  is not shown learning anything on Dec 4.
- **Pending decision:** Park Walk due Thursday; Mrs. Taylor wants to see it
  before the Board does (`13:76-77`). "Late" (`13:71`).
- **Plans:** Per her: Junior Board work tonight; no hour given. Rachel's
  "Till eleven" is Rachel's line, not hers (`16:179`).
- **Open with:** Clay: tender and routine; she knows his Wednesday and tells
  him not to fall in (`13:37-49`, `13:83-86`). Not shown with anyone else.
- **Notes:** Hung the father's chart back on its nail the night before,
  unasked (`13:33-35`). Went down one step at a time, against the Ep 2 habit
  of two at a time going down (`05:138-140`); flagged (`13:88-92`). Not at
  the house at 9:15 or 1:30 a.m. and not on the boat (`16:231-246`).

### Pete Mart — as of Ep 4 / Scene 4 (South Cove, after the drop)

- **Location:** South Cove, at Rachel's dock with the Fon Brun tied off at
  the end of the night (`16:215-217`). Earlier: the wall at three, the back
  room, the pickup at Rachel's dock (`13:133-135`; `14:83`; `16:54-56`).
- **Emotional state:** Jovial captain; counts days without a death like
  innings (`14:148-161`); soft with Rachel ("Rach", `16:196`).
- **Physical state:** Brought the bag that clinked (`16:130`); has a
  flashlight (`16:80-82`, `16:214-215`). Boots on the rail in the back room
  (`14:83`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room; heard
  K-1204-25 on the boat.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Hear him" (`14:216`); "Hear her" (`16:162`). Rachel:
  hand on her arm, shaken off gently (`14:235-236`); "Rach" to her back,
  she does not turn (`16:196`).
- **Notes:** "Captain's report" (`14:148`). Ties the boat off himself at
  both ends of the night (`16:54-55`, `16:215-216`). Found Fake on the wrong
  dock "with a flashlight" (`16:80-82`).

### Rachel Snyder — as of Ep 4 / Scene 4 (top of her South Cove dock)

- **Location:** The top of her dock, South Cove, turned to look back at the
  dark cabin door, then went in (`16:216-219`).
- **Emotional state:** Thinking since Sunday (`14:85-86`); the one who asks
  (`16:166-168`). Says the accurate thing and softens it: "I'm sorry. I'm
  not sorry. Be careful" (`14:237-238`).
- **Physical state:** Walked the room with a glass in hand (`14:84-86`); at
  the bow with her arms crossed most of the night (`16:55-57`). Her spare
  coat went to Whitney (`16:76-77`).
- **Knowledge update:** She tells K-1204-07 and asks K-1204-25. Hers is the
  one third asking.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Your parents had chairs, Clay" (`14:223`); her hand
  flat on his chest (`14:235-238`). Pete: shook off his hand (`14:235`).
  Arcadia: "He won't say to *me*" (`14:163-164`).
- **Notes:** Cannot sit (`14:85-86`); no sleepwalking on the page. Looks "a
  second too long ... *taking*" (`16:183-186`). Arms crossed up the dock as
  on Sunday (`16:216-217`; `03:46-47`).

### Matt Smith — as of Ep 4 / Scene 4 (Panorama Cove)

- **Location:** Panorama Cove, over the rail after Kennedy (`16:210-211`).
- **Emotional state:** At ease; looked at the stars "as though the cold were
  a rumor" (`16:133-135`).
- **Physical state:** Shorts on the cabin roof in December (`16:64-65`,
  `16:133-135`); long pants for Five Points (`14:88-90`); shorts at the
  wall at three (`13:134`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room (present at
  `14:88`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Kennedy: "did not look back and she did not look back and
  that is them" (`16:210-211`).
- **Notes:** Not the Matt Aurthur of the table (`15:96`).

### Kennedy Votolato — as of Ep 4 / Scene 4 (home, Panorama Cove, 12:52)

- **Location:** Home, Panorama Cove, 12:52 a.m. by her watch (`16:208-210`).
- **Emotional state:** Tense about the clock: "One, Clay. Not one-fifteen"
  (`16:61-63`).
- **Physical state:** Coat over her head, came out "a window she was not
  supposed to go out of" (`16:59-61`); front of her hair in her mouth
  (`16:63`, `16:133`).
- **Knowledge update:** Present for K-1204-22 to -25; not at the wall, the
  back room or the table on the page.
- **Pending decision:** Home before her parents notice (`16:208-210`; Ep 1
  `02:348-350`).
- **Plans:** —
- **Open with:** Matt: see above. Fake: hugged "as though she had come back
  from the war" (`16:82-84`).
- **Notes:** Looks at her watch every ten minutes (`16:132-133`). Shown her
  watch to Clay "as though I were the one who would be in trouble"
  (`16:208-209`).

### Ron Zanaty — as of Ep 4 / Scene 4 (the Taylor dock)

- **Location:** The Taylor dock, walked Whitney up it (`16:211-214`);
  unstated after.
- **Emotional state:** Silent, watching; "a look on his face I could not
  read" at his mother's dock (`16:68-69`); face "doing a thing" as Whitney
  sings (`16:149-152`).
- **Physical state:** Earphones in, nothing in them (`13:140-141`;
  `14:90-92`; `14:133`; `16:68`, `16:149-150`); a six-pack (`16:68`).
- **Knowledge update:** K-1204-08 (his line), K-1204-23.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: loves her in silence, "everybody knew it but
  Whitney" (`14:132-136`); walked her up though she said she did not need
  walking (`16:211-214`). Fake: allows the hug "because Ron allows
  everything" (`13:135-137`).
- **Notes:** The one sentence Clay remembers: "Mine too" (`14:195-198`). Put
  his mother to bed before sneaking out: "I waited till she was asleep"
  (`16:70-73`). "The way a plant watches a window" (`14:133-134`).

### Whitney Taylor — as of Ep 4 / Scene 4 (the Taylor dock)

- **Location:** The Taylor dock at the end of "the long cut", walked up by
  Ron (`16:75-76`, `16:211-214`).
- **Emotional state:** Quiet, honest ("My mother wants me home by dark
  now", `14:182`); sings under her breath, not out, on a curfew night
  (`16:141-147`).
- **Physical state:** Came aboard with a guitar case and no coat, took
  Rachel's spare (`16:75-77`).
- **Knowledge update:** She tells K-1204-08 and asks K-1204-10. Said by
  Pete, Rachel and Lamar to be in love with Clay (K-1204-11).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: asked where Lamar is, looked "a second longer than the
  sentence needed" (`14:264-265`). He "did not do anything with it"
  (`14:127-130`). Ron: unaware of his love (`14:132-136`).
- **Notes:** Sings "as a condition of being in a room" (`14:117-119`); the
  song is not named: "It would date us" (`16:145-147`). Mother met her at the
  dock with a light Tue Dec 3 (`14:186-191`). Sat on the wall at three
  singing under her breath with her boots crossed (`13:137-140`).

### Fake Wittle — as of Ep 4 / Scene 4 (the Wittle dock)

- **Location:** The Wittle dock, "the right one this time, by Pete's
  flashlight" (`16:214-215`).
- **Emotional state:** Warm, clingy: hugged Kennedy "as though she had come
  back from the war" (`16:82-84`).
- **Physical state:** Lost, "in order, his lighter, his hat, and the dock"
  (`16:81-82`); finds and loses an opener (`16:130-131`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: crossed the room to hug him, then four inches off
  while he took his coat off (`14:88-90`). Ron: arms around him at the wall
  (`13:135-137`).
- **Notes:** Found something to say about the Dawson kid when Rachel's
  "every night" landed (`14:171-172`). Said "the Wittle dock, nine-thirty"
  and was on the wrong dock two houses down (`16:79-82`).

### Evan Stone — as of Ep 4 / Scene 3 (the Captive Mind, after 8:30)

- **Location:** The Captive Mind, Flat Rock; stayed a moment after the
  table closed at half past eight (`15:160-163`). Unstated after.
- **Emotional state:** Supportive; "You did well" (`15:162-163`).
- **Physical state:** —
- **Knowledge update:** Present for K-1204-12 to -16.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the "You did well" is the one Clay gave Vance on
  Monday, and Clay "did not like" hearing it (`15:162-164`).
- **Notes:** Asked "With what" of Ben Lee (`15:83`). Not counted among
  the three silent reps.

### Shin Fisher — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind, Flat Rock, his own house as host (`15:51`;
  Ep 2 `08:54`, `08:94`). Unstated after the table.
- **Emotional state:** Looks at his hands when Clay gives the outside theory
  (`15:141-142`).
- **Physical state:** —
- **Knowledge update:** Brings K-1204-13 and gives K-1204-14 (the launches).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: one of the three silent reps (K-1204-16).
- **Notes:** Addressed and named as Shin (`15:51`, `15:101`), per ruling 25;
  not "Mr. Fisher". Read the Radio Room description out (`15:57-58`).

### Ben Lee — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Flat, direct: "My people want to arm" (`15:78-81`).
- **Physical state:** "I helped carry the mattresses" (`15:93-94`).
- **Knowledge update:** Gives K-1204-14 (Valley Hill).
- **Pending decision:** Valley Hill's wish to arm is unanswered by the
  Machine: "Then they'll do it without the Machine saying anything"
  (`15:90-91`). Clay: the Machine does not arm (`15:121-123`).
- **Plans:** Eyes on every Hill dock by Friday are Clay's order to the
  Avatars (`15:123-125`).
- **Open with:** Clay: "Sir" (`15:91`); one of the three silent reps.
- **Notes:** Valley Hill: "farms and long dark docks and the most water
  between neighbors" (`15:75-77`).

### Matt Aurthur — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Shaken: the fish market, open "since my
  great-grandfather" (`15:96-99`).
- **Physical state:** In his suit (`15:96`).
- **Knowledge update:** Gives K-1204-14 (Five Points). Learned of the
  fish-market closing from Doyle (`15:97-98`).
- **Pending decision:** None stated.
- **Plans:** The fish market will close at four from Thu Dec 5.
- **Open with:** Clay: "You saw it, Clay, you came through" (`15:97`); not
  counted among the three silent.
- **Notes:** Not in the back room on the page; the family's restaurant is
  where the back room is (`14:71-74`).

### Graham Canova — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Quiet, as always (`15:106`); "did not need to say it
  twice" (`15:139-141`).
- **Physical state:** —
- **Knowledge update:** Gives K-1204-14 (Bridgewater); in K-1204-16.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "On Monday it was Graham alone" (`15:146-148`); one of
  the three silent reps. His Bridgewater line, "since November", "landed"
  (`15:106-110`).
- **Notes:** The Dawson kid has been seen icing the knee behind the field
  house (`15:48-50`).

### Doyle — as of Ep 4 / Scene 2 (behind the bar, Aurthur's back room)

- **Location:** The short bar at Aurthur's back room, Five Points
  (`14:76-77`, `14:144`). CANON?-flagged (`14:81`).
- **Emotional state:** Not shown.
- **Physical state:** —
- **Knowledge update:** Told Matt Aurthur the fish market would close
  (`15:97-98`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay: puts a bourbon in front of him without being asked
  (`14:144-146`).
- **Notes:** "Has poured for underage Laurel Park boys for thirty years"
  (`14:76-77`). Silent.

### The Plantation Walk runner (unnamed, fifteen) — as of Ep 4 / Scene 3 (Tech Room)

- **Location:** The Tech Room bench; left after Clay's second "Thank you"
  (`15:293`).
- **Emotional state:** Waiting "to see what I did with it" (`15:263-265`).
- **Physical state:** Came down the canal in the dark under a curfew with
  the folder in his coat (`15:230-232`).
- **Knowledge update:** Does not know the contents (nothing on the page).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Sir" (`15:263`); "He runs for me still" (`15:228-229`).
- **Notes:** Unnamed by design "and the Board has already got one name it
  should not have" (`15:228-230`). "In your hand" (`15:236`).

### The Avatars (twenty to twenty-five) — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** Along the Basement Table walls, then up to the lounge and
  kitchen after half past eight (`15:33-38`, `15:160-162`).
- **Emotional state:** Afraid; "Fear fills a room" (`15:40`).
- **Physical state:** Hands in their coats (`15:37-38`).
- **Knowledge update:** Present for K-1204-12 to -16.
- **Pending decision:** Ordered to put eyes on every Valley Hill dock by
  Friday (`15:122-125`).
- **Plans:** As ordered.
- **Open with:** Clay: they came "without being called" as to the projection
  booth Monday (`15:35-37`; Ep 2 `06:213`).
- **Notes:** Scouts "who are not Machine and want to be" (`15:34-35`).

### Mentioned only: Arcadia, Mrs. Taylor, Mrs. Zanaty, Page Pinker, Van Buuren, Huron, Kango and Kongo, Vance, the Seat Member, Mr. and Mrs. Brun

- **Arcadia Snyder:** Out every night this week, in at four, tells Rachel
  nothing (`14:161-164`). Not on the page; no state change beyond K-1204-07.
- **Mrs. Taylor:** On her dock Tue Dec 3 with a light, "in her coat over her
  nightgown" (`14:186-191`); Park Walk reviewer (`13:76-77`). Off page.
- **Mrs. Zanaty:** On a dock with a light Tue Dec 3 (`14:198-200`;
  `16:71-73`); asleep, Wed night, when Ron leaves (`16:70-71`). On the
  Board's list (K-1202-03).
- **Page Pinker:** "not on the gate" Wed (`13:147-150`). Not seen.
- **Van Buuren:** Never met by Clay; sent the folder (`15:200-207`, `15:235`).
  Not on the page.
- **Huron:** The go-between through whom Van Buuren asked not to be met
  (`15:205`); not asked anything (`15:300`). Not on the page Dec 4.
- **Kango and Kongo:** Absent from the Tech Room (`15:221-223`).
- **Vance:** "a boy from the Board" Monday, remembered (`15:209-211`,
  `15:315`); "You did well" (`15:162-163`).
- **The Seat Member:** Chair empty "as it is most Wednesdays" (`15:30-32`).
- **Mr. Brun:** The chart "square, the way he hung it" (`13:35`); the bag,
  "my father's" (`15:289`); a cellar and a lintel (`16:151-152`); with
  Mrs. Brun he built the sit-down hull into the Fon Brun (`16:105-114`). Dead since May 2002.
- **Mrs. Brun:** The radio "the way my mother kept it" (`13:29`); "my dead
  mother's kitchen" (`13:55`). Dead since May 2002.

### Walk-ons — as of Ep 4

- **Location / notes:** The Zirconia boy on the second-floor landing and the
  freshmen he told (`13:111-114`); the two Junior Board girls with Lamar
  (`13:121-122`); the chemistry teacher "did not look at me" (`13:118-119`);
  the field crew re-chalking the hashes (`13:134-135`); the Radio Room's boy
  on shift (`15:54-57`); the fourteen monitors (`13:107-109`); no one on the
  Five Points decks (`14:46-57`); the Dawson kid, icing his knee behind the
  field house (`15:48-50`). No one on the lake Wed night (`16:121-128`). None
  carries state forward.

---

## Ep 5 — Thu Dec 5 (end of day; last scene 20-dec-05-the-rock-porch)

Paths are `manuscript/part-1-whos-the-girl/` (`17`-`20`). Each character as
of their last scene that day. On the page: Clay all day; Vance at the dock
(morning); one monitor; the Board's seven at Vestavia at eleven (Wittle,
Fisher, Eve Laswell, Smith, Mr. and Mrs. Taylor, Votolato); Sophie in the
evening. Lamar is not on the page. Recorded as shown; nothing is projected
into Dec 6. Forward hints are Nov-2003 Clay's and are marked.

### Clay Brun — as of Ep 5 / Scene 4 (his bed, in his clothes, Thu Dec 5)

- **Location:** The Brun house, his bed, in his clothes, alone, the blinds up;
  the bag on the chair, unopened (`20:336-345`). He came home "up my own
  water" in the dinghy (`20:331-333`); where it is tied is not stated. The Fon
  Brun was not taken ("dont bring the big boat", `17:374`).
- **Emotional state:** Counting. Warm things (the door, the glass), "a card
  with no chair", "a window that went out and came back", "nobody in my bed"
  (`20:341-349`). The second question asked inwardly, unanswered
  (`20:272-284`). "I did not think about the thing I was not thinking about"
  (`20:344-345`).
- **Physical state:** Smoked a blunt on the porch (`20:53-60`); climbed forty
  minutes up the hill and down in the dark; "the chalk still in my nose"
  (`20:340`); pine needles on his coat (`19:17`); lay down in his clothes,
  "which I never do" (`20:338-339`); slept.
- **Knowledge update:** see ledgers/knowledge.md, K-1205-00 to K-1205-33. New:
  the Pinkers' "martial law" from tonight and the train (K-1205-05); three asks
  (K-1205-06); 1913 (K-1205-07, -08); Votolato and Eve Laswell at the Board's
  table (K-1205-04, -09); the Panorama card (K-1205-11); the way up, the
  fortress, the chalk, *Enemies* (K-1205-15 to -22); Sophie's answers and
  prediction (K-1205-25 to -28); "Mondamin. Tomorrow. Daytime" (K-1205-30).
- **Pending decision:** The folder, unopened, in the bag on the chair
  (`20:338`). Wittle's ask: speak to the reps before Friday's game; he said he
  would (`17:323-325`); the three asks not yet carried. The Mondamin meeting
  tomorrow by day (`20:292-297`). The drawing of the wall's shape he cannot
  yet make (`20:46-49`).
- **Plans:** Mondamin, Friday, daytime, per Sophie (`20:292`). Nov-2003 hint:
  "Friday has a football game in it. I am going to try to let it"
  (`20:351`). Not Dec-5 Clay's plan beyond that.
- **Open with:** Lamar: no contact all day, nothing on his phone (`19:233-236`),
  not home (`20:336`); unchanged on the surface; the absence not named
  (`19:240-241`). Sophie: "a guest" in her room (`19:250-254`); asked once and
  stopped (`20:97-99`, `20:150-152`). The Board: "Sir"; he withheld his theory
  from Eve (`17:300-308`). Rachel: not looked at (`18:87-92`).
- **Notes:** Nose to the room at Vestavia, once (`17:94-96`); to the wall,
  once (`18:148-149`); to Sophie's room, once, "I will stop telling you I do
  this" (`19:92`): three sniffs in the Ep 1 form. Opens every scene with
  "Joel." (`17:9`; `18:7`; `19:7`; `20:7`). No cuss. "I am not going to say
  more about that" (`19:240`). A burst caught and taken back: "I am putting
  the wrong girl on her" (`20:145-148`). Broke Wittle's first ask that night (on the water
  after dark, `18:84-86`, `20:331-333`).

### Sophie Laswell — as of Ep 5 / Scene 4 (her room above South Cove, Thu Dec 5)

- **Location:** Her room in the rock above South Cove: last on the page at the
  window with the blanket round her, then unseen after Clay leaves
  (`20:289-291`). Her lamp goes out once and comes on again a few seconds
  later (`20:322-326`). Alone, as far as the page shows; her aunt's lavender in
  the room (`19:96-102`).
- **Emotional state:** As Clay sees it: composed, "choosing which true thing to
  give you, not whether" (`20:82-84`); happy only at the cup (`19:202-205`);
  flat, "not frightened", when she predicts (`20:236-237`); "the long look"
  (`20:93`). She smiles once at his arrival, "mostly in the eyes"
  (`19:47-51`), and once more, "the small Sophie smile ... gone almost before
  it came" (`20:128`).
- **Physical state:** In a grey oversized sweater, bare feet on warm stone,
  dark hair down, no makeup, a thin gold chain at her throat going under the
  sweater (`19:39-45`); in bed under covers with the set on, then with a
  blanket on the loveseat (`19:160-163`; `20:53`). Smoked with Clay. The room
  and glass are warm "from somewhere" (`19:61-62`).
- **Knowledge update:** She says and does K-1205-12, -18 to -23, -25 to -28,
  -30. Not shown learning anything on Dec 5 except what Eve tells her, which
  she says she was told "the same day" (K-1205-27).
- **Pending decision:** Mondamin tomorrow by day, "so you can't say I
  cancelled" (`20:292-297`).
- **Plans:** Per her: Mondamin Friday, daytime (`20:292`). "Before." What she is
  waiting to do "before" is not stated (`20:308-313`).
- **Open with:** Clay: he is "the first one who came" (`19:57-58`); she needs
  "to know if I was right" that he would find the pine (`20:308-309`); she
  asks him no question about Lamar. Eve: "She tells me everything. She's my
  aunt" (`20:203`).
- **Notes:** Does not smile at most people (`19:47`); the small smile for "about
  three people" (`19:49-50`). Embeds: the house is invisible unlit (`18:184-188`).
  Over-analyzes *Enemies* ("thirty minutes out of three seconds"): the cup scene
  run back three times, narrates "the nothing" through the episode (`19:165-224`).
  Pauses to choose (`20:81-84`, `20:203-204`, `20:296`). Stands at a seam in the
  rock and opens a door (`19:257-261`). Half-beat stillness at the wall's shape
  is not shown; "she let me" look (`20:43-44`).

### Eve Laswell — as of Ep 5 / Scene 1 (Vestavia, the Board's table)

- **Location:** Vestavia, second floor, back room, Wittle's left, at eleven
  (`17:115-122`). Not seen leaving. Per Sophie, later in the day she told
  Sophie what Clay said (`20:192-196`; place and hour not stated).
- **Emotional state:** "Amused, in the way a person is amused who has read the
  last page" (`17:120-121`); "Dry. Amused" (`17:279`). Held Clay's eye "a half
  second longer than the sentence needed" and said "Of course it does"
  (`17:313-316`).
- **Physical state:** Gray hair cut short; no jewelry; reading glasses pushed
  up, then down for her question, then up again (`17:119-120`, `17:279`,
  `17:316`). Lavender (`17:97-98`, `17:128`).
- **Knowledge update:** She does not learn anything new on the page. She
  "already know[s] the answer to a question she lets others ask" (`17:302-305`,
  as Clay reads it). Sophie reports she "liked" his answer (`20:194-196`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Wittle: "Eve." / "It's one question, Stephen" (`17:282-284`);
  they use first names. Clay: "a woman I knew by sight and had never been
  introduced to" (`17:117-118`). Sophie: tells her everything (`20:203`).
- **Notes:** Treasurer; the card at her place read *E. Laswell* (`17:121-122`);
  not "Miss" or "Ms." The only person at the table who looked amused. Clay: "a
  woman I did not understand on Thursday" (`17:115-116`).

### Mr. Wittle (Stephen) — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, the center chair, at eleven (`17:106`). Not seen
  leaving.
- **Emotional state:** "Still, exact" (`17:108-109`); "almost smiled" at Clay's
  answer (`17:310`); did not look at his paper until the third ask
  (`17:187-188`, `17:219-221`).
- **Physical state:** A single sheet in front of him, hands flat either side
  (`17:109-110`).
- **Knowledge update:** Not shown learning. He knows the Fon Brun's sit-down
  and the dark running light (`17:210-212`; Q75).
- **Pending decision:** The Board's three asks stand (`17:208-224`); the
  reps to be spoken to before Friday's game (`17:323-325`).
- **Plans:** The train into Tuxedo "Soon. Days." (`17:199`); the Pinkers on the
  water from tonight (`17:188-190`).
- **Open with:** Clay: "Clay. Thank you for coming" (`17:176`); "You know your
  history" (`17:230`). Eve: "Eve." / "Stephen" (`17:282-284`). Fake: Clay calls
  him "Fake's father ... everything Fake is not" (`17:106-109`).
- **Notes:** "He said *lengthened* the way my father would have said it"
  (`17:205`). Never lost a key. President of the Board; before that President
  of the Machine, "in the chair I sit in now" (`17:106-108`). Sophie: "Mr.
  Wittle says what he's told" (`20:188`). Alive on the page.

### Mr. Fisher — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, Wittle's right, at eleven (`17:112`). Not seen
  leaving.
- **Emotional state:** Not stated beyond the breath: "stopped breathing
  through his mouth for a moment" at "1913" (`17:228`); "breathed" when Clay
  answered Eve (`17:310`).
- **Physical state:** "A heavy man who breathes through his mouth and watches
  you while he does it" (`17:112-113`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: watched; not addressed. Wittle: his president.
- **Notes:** Vice President (`17:112`). Not the freshman Shin Fisher (ruling
  25); Clay names him only "Mr. Fisher". Silent.

### Mr. Smith — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, the Board's table, at eleven (`17:131`). Not seen
  leaving.
- **Emotional state:** "Cold the way Matt does not feel cold" (`17:132`). Did
  not look at Clay "once in the hour" and "did not look up" at the close
  (`17:132-133`, `17:327`).
- **Physical state:** "Polished the way Matt is polished" (`17:131-132`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "which I noted, and have not resolved" (`17:133`). Matt
  Smith: his son.
- **Notes:** First name not given. Said nothing on the page.

### Mr. Taylor — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, at the end of the table beside Mrs. Taylor, at
  eleven (`17:135-137`). Not seen leaving.
- **Emotional state:** Composed; not stated beyond that.
- **Physical state:** "In the good black the old families wear"; "hands
  folded" (`17:135-137`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: not addressed. Whitney: his daughter (Mrs. Taylor says
  "Give Whitney our love", `17:325-326`).
- **Notes:** Silent. First name not given.

### Mrs. Taylor — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, at the end of the table, at eleven (`17:135`). Not
  seen leaving.
- **Emotional state:** Composed; "She did not look like a woman who had done
  that" (stood on her dock Tuesday night, `17:140-145`).
- **Physical state:** In good black, hands in her lap (`17:136-137`).
- **Knowledge update:** She does not know Clay knows of the dock light
  (`17:326-327`; Clay learned it in K-1204-08).
- **Pending decision:** Park Walk: Lamar said Mrs. Taylor would want it before
  the Board (`13:76-77`); not mentioned at the table.
- **Plans:** None stated.
- **Open with:** Clay: "Give Whitney our love" "landed on me like a hand"
  (`17:325-327`). Whitney: her daughter. Lamar: not mentioned.
- **Notes:** Spoke once, at the close, as Clay stood. "That is the whole
  Board, in one woman's hands in her lap" (`17:144-145`).

### Mr. Votolato — as of Ep 5 / Scene 1 (Vestavia, the far right)

- **Location:** Vestavia, the seventh chair, far right, at eleven (`17:147-149`).
  Not seen leaving.
- **Emotional state:** Looked at his own hands when Eve asked her question
  (`17:310-311`). Not stated otherwise.
- **Physical state:** Seated; not described beyond that.
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: nodded to him, once, "a father's nod, the nod of a man
  whose daughter has been on your boat" (`17:327-329`); Clay nodded back.
  Kennedy: his daughter (`17:151`).
- **Notes:** Kennedy's father; on the Board's Monday list for three unaccounted
  nights in November (`17:151-153`; K-1202-03); "Sitting at the Board's table"
  (`17:155`). Ruling 6; CANON? at `17:170`. Silent.

### Vance — as of Ep 5 / Scene 1 (Clay's dock, 7:40 a.m.)

- **Location:** Last on the page on Clay's Fon Brun, being run in to school
  "because the rule is the rule" (`17:52-53`); later not on the page.
- **Emotional state:** "He looked at the card in my hand and not at me"
  (`17:44-45`); said nothing the whole way (`17:52-53`).
- **Physical state:** Dropped by a grey launch that backed away "before his
  second foot was down" (`17:28-30`).
- **Knowledge update:** Not shown learning; says the Board did not tell the
  liaison office, "They don't, when it's the whole table" (`17:44-46`), and that
  "all of them" were to be present, "That's what I heard the launch man say"
  (`17:50`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Do you know what it's about" / "No sir"; Clay "let him
  say" nothing (`17:42-53`). The Board: its liaison; "sir" to Clay.
- **Notes:** Brings the summons at 7:40 as he did at 7:52 on Dec 2
  (`05:162-172`); the launch leaves before his second foot. "Sir" (`17:44`,
  `17:50`). FS-13.

### The monitor (unnamed, one of the fourteen) — as of Ep 5 / Scene 1 (under the flags)

- **Location:** Under the flags at the school's west door, where he left Clay
  after walking him back across the lawn (`17:332-336`). The meeting room's
  outside door beforehand (`17:332`).
- **Emotional state:** Silent.
- **Physical state:** Grey coat, hands behind his back (`17:57-58`).
- **Knowledge update:** None shown.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: "two steps behind me" on the walk (`17:77-78`); the
  teacher: said "Mr. Brun" at sight of him (`17:59`).
- **Notes:** One of the fourteen (Ep 2, K-1202-04), here an escort.

### Walk-ons — as of Ep 5

- **Location / notes:** The grey launch and its "launch man" who told Vance
  "the whole table" (`17:28-30`, `17:50`); the teacher who says "Mr. Brun"
  without being asked (`17:59-60`); the Board's secretary, whose hand wrote the
  card (`17:33`). Not on the page: Pinkers (none seen on the water,
  `20:331-333`). None carries state forward.

### Mentioned only: Lamar, Rachel, Pete, Whitney, Kennedy, Matt Smith, Fake, Mr. and Mrs. Brun, Audrey Stone, Mr. Panorama, Hark's absence

- **Lamar Artare:** Not on the page; Clay "had Lamar" when he did not look at
  Sophie (`19:34-35`); "Lamar is" the prettiest girl in the Park, "and Audrey
  Stone, and Whitney when she sings" (`19:41-43`); holds out bread "the way
  Lamar holds out bread" (`20:55`); "the way Lamar looks at a thing she will not
  see again; no; I am putting the wrong girl on her" (`20:145-148`). Her mug
  washed and put away (`17:18-20`, `18:19`). Whereabouts unstated; Q74.
- **Rachel Snyder:** Her window lit at the Snyder dock at half past six; Clay
  avoids her (`18:87-92`); the dock "dark now" on his return (`20:331`).
- **Pete Mart:** Ties up at South Cove "four nights out of seven" (`18:33-35`);
  Sophie: "the way Pete does" (`20:108`); "Ask Pete" (`20:129`); lists the five
  founding families "at fires" (`20:133-134`); calls *Enemies* "the one where
  nothing happens" (`19:153-154`).
- **Whitney Taylor:** Told Clay of her mother's dock light in the back room
  (`17:138-142`); "Whitney tried [*Enemies*] and stopped" (`19:153`); Mrs. Taylor's
  "Give Whitney our love" (`17:325`).
- **Kennedy Votolato:** The Board's Monday list, via her father (`17:151-153`);
  "whose daughter has been on your boat" (`17:329`).
- **Matt Smith:** His father at the table (`17:131-132`).
- **Fake Wittle:** Mr. Wittle is "Fake's father ... everything Fake is not"
  (`17:106-109`). Not on the page.
- **Mr. Brun:** "My father sat at this table" (`17:205-206`); told Clay about
  1913 (`17:232`); "the handle of my father's lantern is worn where his thumb
  went" (`18:104-105`). **Mrs. Brun:** "my mother taught me" to smell a room
  (`17:94-95`). Both dead since May 2002. Clay's grandfather "would have
  approved" the roofless porch (`20:24`).
- **Audrey Stone:** One of the prettiest girls in the Park (`19:42`). Not on the
  page.
- **Mr. Panorama:** A name, a card at the Board's table, a family, land, "a
  man, or there isn't" (K-1205-11, -26). Not on the page.
- **Hark:** Not named on the page on Dec 5. Canon: Mr. Panorama is Hark
  (`bible/factions.md:309-313`); Sophie's "someone I trust more than the
  Board" is unnamed (`20:81`). Not Clay's knowledge.
- **Arcadia, Mrs. Zanaty, Page Pinker, Van Buuren, Huron, Evan, Shin, Ben,
  Matt Aurthur, Graham, Ron, Doyle:** Not on the page and not mentioned.
  Clay's order to put eyes on Valley Hill docks by Friday (Ep 4) is not
  recalled.

---

## Ep 6 — Fri Dec 6 (end of day; last scene 24-dec-06-honey-and-the-pot)

Paths are `manuscript/part-1-whos-the-girl/` (`21`-`24`). Each character as of
their last scene that day. On the page: Clay all day; Sophie at the cafe only
(scene 1); Lamar from about four to about midnight; the gang on the dock, the
pontoon, the stadium and the island; Dev Lavoie for the first time; Graham
Canova across the field. Pete is on the page until `24:91`. Recorded as shown;
nothing is projected into Dec 7. Forward hints are Nov-2003 Clay's and are
marked. Thirteen named characters are present on the page (Clay, Sophie, Lamar,
Pete, Rachel, Arcadia, Dev, Matt Smith, Kennedy, Fake, Ron, Whitney, Graham);
three more (Evan Stone, Shin Fisher, Ben Lee) are on it by telephone report only.

### Clay Brun — as of Ep 6 / Scene 4 (his bed, past twenty past one, Sat Dec 7)

- **Location:** The Brun house, his bed, alone, clothes off "this time", blinds
  up, the canal grey; the dock below with Pete's banked coals still warm under
  two splits (`24:229-235`). The bag, with the folder, is "on a chair at home"
  (`24:119-121`). The dinghy is back at his dock (`21:328`); the Fon Brun is on her
  lift (`21:32`); the pontoon went on with Matt (`24:229`).
- **Emotional state:** "Happy ... and a fucking fool", both true (`24:118-126`);
  "a Friday in which I did not think about anything" (`24:224-227`); keeping a count
  of Sophie's sentences (`21:66-70`); noticed that he carried the Board's words
  unchanged and did not stop (`21:89-99`); stepped between Rachel and Lamar for
  himself, "not to my credit" (`22:297-302`).
- **Physical state:** Drank the honey and fire cup (`24:85-87`); "the smoke of two
  fires in my hair" (`24:234`); slept "the way I had not slept since the fall"
  (`24:235`); was on his feet the whole third quarter, per Pete (`24:77-79`). Woke Friday in his clothes
  (`21:18`).
- **Knowledge update:** see ledgers/knowledge.md, K-1206-00 to K-1206-39. New: the
  Pinkers on the water, at the doors, counting (K-1206-02, -24, -26, -35); the
  Board's three sentences carried (K-1206-05); Sophie known to the old people
  (K-1206-07); Q35 answered, the "him" she argues with (K-1206-10); the chalk
  (K-1206-11); the golf rule (K-1206-19); Rachel's question (K-1206-22); the minute
  (K-1206-33). Not known: that Pete is gone (K-1206-36).
- **Pending decision:** Pass on Rachel's "Tell him I went with Arc" (he agreed,
  `24:196-197`; whom she meant he took to be Pete, `24:199`; nothing on the page
  says he does). The Ball Saturday (`24:246`). The folder unopened (K-1206-01).
  Matt Aurthur not raised; the three sentences' content (Q88); the eyes on Valley
  Hill due Friday (K-1204-15) not mentioned. Rachel's question unanswered, "I did
  not know the answer" (`22:297-300`). Arcadia "not gone back to" (`22:112-114`;
  `24:121-122`).
- **Plans:** None stated beyond the Ball tomorrow ("Saturday is the Ball. You will
  have Saturday next", `24:246-247`; Nov 2003).
- **Open with:** Lamar: the minute and "Go to bed, Mr. President" (`24:143-170`);
  she did not come home (`24:233`); he had "decided not to ask her things"
  (`22:41-46`). Sophie: "You came up the hill. That answered it"; "Go win it
  anyway" (`21:233`, `21:313`). Pete: "You alright, Clay" / "Yeah"; the cup; the
  hand on his neck (`22:271-274`; `24:75-87`); he takes Pete to be on the island with the fire, as after every win (`24:199-205`; K-1206-36). Rachel: "I'm asking her, Clay"
  (`22:293`). Arcadia: the hand raised "to a car", the cup unseen (`22:115-116`;
  `24:115-116`). Graham: two fingers (`23:157-160`). The Board: carried unchanged
  (`21:89-95`).
- **Notes:** Nose to the cafe, once (`21:255-256`), the island, once, "standing on
  the Five Points launch" (`24:57-58`): two sniffs. Counts: the nine on the pontoon
  (`22:308-312`), eight Pinkers at the gates (`23:94`), the launch's three
  (`23:30-31`), and not the boarding after the win (`23:256`). Opens scenes 1 and 4
  with "Joel." (`21:7`; `24:7`); one cuss, as self-judgment (`24:124`). Takes the
  dinghy to school and the cafe; the Fon Brun stays on her lift (`21:32-35`).
  Flags: the hood (`22:50-53`); the bowl, "I have made a new one" (`23:202-203`).
  "I am leaving it as I took it" or "where it fell" three times (`22:122-126`,
  `23:114-116`, `24:246`).

### Sophie Laswell — as of Ep 6 / Scene 1 (Cafe Mondamin, leaving down the alley)

- **Location:** Last on the page walking "down the alley into the blue" from the
  upper deck at Cafe Mondamin (`21:315-316`), after about an hour (`21:324`). Off
  the page thereafter. Not at the dock, the game or the island (she said she would
  not be at the island, `21:303`).
- **Emotional state:** Flat, patient, kind: "the look she has that is mostly
  patience" (`21:308-309`); lets him keep score (`21:202-204`); a reason she does
  not give for the Thursday argument beyond "a person she can argue with"
  (`21:241-244`).
- **Physical state:** Long dark coat buttoned to the throat, grey sweater, the chain
  at her throat going down into it (`21:137-139`, `21:307`); eyes grey with some
  green in daylight, "a head under me" seated (`21:178-180`); chalk on her sweater sleeve,
  which she pushes down (`21:253-261`). Drank the pale sweet
  drink the waitress brought (`21:158-161`).
- **Knowledge update:** She says and does K-1206-07 to K-1206-13; learns who will be
  on Clay's dock, in his order (K-1206-12). Not shown learning anything else.
- **Pending decision:** The Ball tomorrow: "Tomorrow I am [every senior girl in the
  Park]" (`21:297-301`). Not at the island after (`21:303`).
- **Plans:** Per her: the Ball; "Don't look for me" at the island (`21:303`).
- **Open with:** Clay: "You came up the hill. That answered it"; she lets him keep
  score and said "It's not a hard show to watch" (`21:199-200`, `21:233`). The old
  people and the waitress: known by name (K-1206-07). "Him": argued with on
  Thursday, asked not to (K-1206-10). Lamar: "Hm", "the whole of her opinion"
  (`21:280-281`).
- **Notes:** Eyes on something past you, a coot (`21:218-221`); turns the cup a
  quarter, handle toward her (`21:198`), then sets it with the handle toward Clay,
  "which I noticed, which she saw me notice" (`21:301-303`); the sleeve covered "the
  way you would cover a bruise" (`21:258-261`); pays with two old coins the waitress
  holds "a half second longer than coins need" (`21:307-320`; Q96). Says "Mornings"
  (`21:165`). Foreknowledge beats on this day: Q67 note, ruling 46.

### Lamar Artare — as of Ep 6 / Scene 4 (the island, leaving on the girls' boat about midnight)

- **Location:** Last on the page going "up the stone into the light" from the far
  rock, barefoot, shoes in hand, to the girls' boat (Whitney at the wheel, three
  senior girls) "because the girls' boat was going" (`24:163-168`). Not at the Brun
  house at twenty past one (`24:233`). Where the boat goes is not on the page.
- **Emotional state:** As Clay sees it: closed and warm in turn; hood up on the
  dock, down on the lantern path "exactly the girl I had tied up at the dam for",
  up at the island (`22:48`; `23:80-88`; `24:132-133`); "Here and there" with no
  weight (`22:286`); on the rock, quiet, "A little [drunk]" (`24:150-154`).
- **Physical state:** In Clay's old fleece, hood up (`22:30-31`); hair down on the
  path (`23:83`); barefoot on the cold rock (`24:136-137`); "A little" drunk
  (`24:153`).
- **Knowledge update:** She says and does K-1206-15, -20, -22, -23, -25, -28, -29,
  -33, -34. She hears Rachel's question and answers it with "Here and there"
  (K-1206-22). She is not shown learning anything.
- **Pending decision:** "I'll come to the island after. An hour" (kept, at eleven,
  `23:238`; `24:130`); "Save me the rock" (kept, `24:143`). The fitting "at eight"
  (`23:238`; `24:164`; Q90).
- **Plans:** Per her: the fitting at eight with Whitney and the girls (`23:237-238`).
  Nothing else stated.
- **Open with:** Clay: the minute; her hand flat on his chest twice (`23:234`;
  `24:165-166`); "Go to bed, Mr. President"; "You're good, Clay. You were always
  good" (K-1206-33). Rachel: "Your here or your there?" (`22:288`). Arcadia: her
  back to him "the whole time he was on that dock" (`22:118-120`). Whitney: heads
  together on dresses (`23:84-85`, `23:149`). Pete: "Water" before him (`22:242-243`).
  Sophie: "Hm", unshown from her side.
- **Notes:** Sets her feet "the way my father set his" (`22:239-240`). Hand in his
  coat pocket on the pontoon, still at the Pinker light (`22:314`; `23:41-42`).
  Screamed into his coat at the win (`23:208-209`). Says "Where else" (`22:37`). No
  tell shown (the pause before "eighteen" is not on the page on Dec 6). Not named by
  anyone but Clay and Rachel.

### Pete Mart — as of Ep 6 / Scene 4 (the island's center fire ring, last on the page)

- **Location:** Last on the page at the center ring of the island with the big fire,
  after the pontoon's arrival, hand on the back of Clay's neck, a cup handed over,
  Rachel at his other arm (`24:62-91`). Nothing on the page places him after
  `24:91`: he is "where everyone assumes he is" (`24:199-205`), and is evidenced
  only by the coals he banked on Clay's dock before loading (`24:229`) and, at about
  one, the center fire "still going", "taller than a man" (`24:216-218`, seen by Ron
  and Clay from the pontoon).
- **Emotional state:** Jovial, as at every win; "satisfied with the fire" at the dock
  (`22:274-278`); on the rail, arms up, "not shouting" (`23:211-214`).
- **Physical state:** Six-three, "warm from the fire" (`24:73`, `24:82-83`); took the
  cup from another man's hand (`24:75-77`). No injury or fatigue shown.
- **Knowledge update:** He says and does K-1206-18, -19, -21, -25, -28, -29, -31. He is
  not shown learning anything.
- **Pending decision:** None stated by Pete. (Clay's reading is that Pete "stays"
  with the center fire until it is a bed, `24:199-205`; that is Clay's account of
  custom, not a statement of Pete's.)
- **Plans:** None stated by Pete.
- **Open with:** Clay: "You alright, Clay" / "Yeah" (`22:271-274`); the cup and the
  hand on his neck (`24:82-87`). Rachel: said something into her hair "that made her
  stop walking" (`24:88-91`; Q91). Lamar: said "Water" before him (`22:242-243`).
- **Notes:** "Of course you did" (`22:160`); "Mr. President" (`22:156`; `24:75`);
  "Captain of Laurel Park ... a thing the path does" (`23:76-78`); tends fires to the
  end (`22:267-268`); his father's wooden-shafted seven-iron and the Fairway bucket
  (`22:175-184`); his father is dead, "in the ground longer than my parents"
  (`22:179-180`). Silent after `24:91`; no scene state is recorded for him after it.
  The man in the white suit is not on the page.

### Rachel Snyder — as of Ep 6 / Scene 4 (the island, boarding the cat with Arcadia)

- **Location:** Last on the page crossing "the raft to the cat" with "Arcadia's coat
  round her", not looking back at the fire (`24:195-198`). Home is not stated.
- **Emotional state:** Walks, cannot sit, "already not sitting down" (`22:153-154`);
  turned on Lamar with a plain question and let it go when Whitney sang (`22:280-295`);
  stopped walking at what Pete said (`24:88-90`); "did not look back" (`24:198`).
- **Physical state:** The flask at the game (`23:148`); three balls hit fast
  (`22:227-228`).
- **Knowledge update:** She says and does K-1206-18, -19, -22, -31, -36. She is not
  shown learning anything; the answer to her question is "Here and there".
- **Pending decision:** "Tell him I went with Arc" (`24:196-197`): the "him" is not
  named by her. The question to Lamar, unanswered.
- **Plans:** Per her: home with her brother (`24:195-198`).
- **Open with:** Lamar: "Your here or your there?" (`22:288`). Clay: "I'm asking her,
  Clay" (`22:293`); he stepped between them. Pete: what he said into her hair (Q91).
  Arcadia: goes with him.
- **Notes:** Look "since the seventh grade for anyone who gets between her and a thing
  she is walking toward" (`22:290-293`). Stopped twice, once at the dock (`22:282`)
  and once at the island (`24:89-90`).

### Arcadia Snyder — as of Ep 6 / Scene 4 (the cat, tied outside the island's raft)

- **Location:** In the cat tied outside the raft, where Rachel boards with him after
  midnight (`24:112-117`, `24:195-198`). Destination not stated.
- **Emotional state:** Watching, silent; "the hand you raise to a car" (`22:115-116`);
  his face "turned toward the beach" (`24:114-115`).
- **Physical state:** Hands in his pockets at the house end (`22:107-108`); the
  sister's coat over himself and Dev in the boat (`24:114`).
- **Knowledge update:** He is the on-page watcher of K-1206-17 and K-1206-32. Not shown
  learning anything.
- **Pending decision:** He "would follow in the cat" (said, `22:309-312`; done).
- **Plans:** None stated on the page. (Ep 8 gives Rachel words of his from Friday
  that are not on this page, Q92.)
- **Open with:** Lamar: her back to him (`22:118-120`). Clay: hand raised, hand
  returned (`22:115-116`); the cup raised and not seen (`24:115-116`). Rachel: takes her
  home. Dev: with him.
- **Notes:** Tuned Mercury, "the same small well-fed sound a quarter mile out"
  (`22:98`); tied at the house end, "forty feet from the fire", and did not come to the
  fire (`22:106-109`); spoke one sentence on the dock (`22:309-312`). Not at the stadium
  on the page. Alive.

### Dev Lavoie — as of Ep 6 / Scene 4 (the cat, tied outside the island's raft)

- **Location:** In the cat with Arcadia at the island, tied outside the raft
  (`24:112-114`). Whether she leaves with the cat after midnight is not stated
  (`24:195-198` names only Rachel and Arcadia).
- **Emotional state:** Silent; "stood where Arcadia stood and said less than he did"
  (`22:102-104`).
- **Physical state:** Under the sister's coat with Arcadia (`22:99-100`; `24:114`).
- **Knowledge update:** Not shown learning anything. First on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: "Arcadia's" (`22:100-101`). Clay: "You have not met Dev."
- **Notes:** The superintendent's daughter (`22:101-102`; `characters/supporting.md:74-76`).
  She is a girl: "she stood where Arcadia stood". Never speaks.

### Matt Smith — as of Ep 6 / Scene 4 (the Smiths' pontoon, Clay's dock, twenty past one)

- **Location:** At the wheel of the Smiths' pontoon, putting Clay on his dock at twenty
  past one (`24:229`); after that, not stated. The pontoon carries Kennedy, Fake and Ron
  (`24:209-216`).
- **Emotional state:** Bored, easy; hit his ball "clean and bored and did not watch it
  go" (`22:224-226`).
- **Physical state:** In shorts, bald head bare, in December (`22:136-137`; `24:211`);
  stood in the lake to his knees on a dare and was not cold (`24:104-106`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Kennedy: under his arm at the game (`23:147`); she watched him in the
  lake (`24:106-110`). Pete: "*Pete*" "the way you say a dog's name" (`22:152-153`).
  Clay: put him on his dock.
- **Notes:** Drives the pontoon both ways (`22:136`; `24:211`); his hand "on the throttle
  the way you would rest it on a dog" (`22:137-138`); played golf for a summer and quit
  because it made him cold (`22:224-225`). His father, Mr. Smith, sat at the Board's
  table (K-1205-04); not on the page here.

### Kennedy Votolato — as of Ep 6 / Scene 4 (the pontoon, asleep against the roof post)

- **Location:** On the Smiths' pontoon, asleep against the roof post before it
  cleared the raft (`24:211-213`); after Clay's dock not stated.
- **Emotional state:** "About to say a thing she had been not-saying all week" and did
  not (`24:106-111`; Clay's guess, `24:107-109`).
- **Physical state:** Coat to the ankles (`22:142`); hair in her mouth all night, then
  "out ... for the first time all night" asleep (`24:212-213`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** The thing not said (Clay's guess; Dec 10/12 per the sheet).
- **Plans:** None stated.
- **Open with:** Matt: under his arm (`23:147`); watched him in the lake.
- **Notes:** "Absolutely not" to the golf club (`22:221-222`); hair in her mouth
  (`22:142-143`; `23:147`; `24:108`). Her father is on the Board (K-1205-04).

### Fake Wittle — as of Ep 6 / Scene 4 (the pontoon, going through his coat)

- **Location:** On the Smiths' pontoon beside Clay at about one (`24:213-214`); after
  Clay's dock not stated. His own boat was left at Clay's dock (`22:79-80`; Q94).
- **Emotional state:** Loud and warm: "*Captain!*" (`22:146`); hugs Clay, Lamar,
  Whitney (`22:80-91`); the arms round Clay and Lamar at the win (`23:210`).
- **Physical state:** Lost the lighter (Monday, `22:85-89`) and the ticket
  (`22:324`); "found" a lighter that is not Clay's (`24:98-100`); no injury.
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** The lighter, the ticket: neither found, one replaced by a
  stranger's (`24:98-100`). Q35 note.
- **Plans:** None stated.
- **Open with:** Clay: "Mr. President"; stands "a little closer" (`22:328`; `23:144`;
  `24:98`; `24:213`). Ron: stood close enough to make him take an earphone out
  (`22:90-92`). Whitney: known "since she was six" (`22:90-91`).
- **Notes:** Loses things; stands too close; hugs "the way he does" (`22:81-83`); missed
  the ball, then hit the iron basket and rang it (`22:216-219`); walked into the stadium
  without a ticket (`23:101-102`). His father Mr. Wittle is not on the page today except
  as the man who asked (`21:79-81`).

### Ron Zanaty — as of Ep 6 / Scene 4 (the pontoon's stern, facing the island)

- **Location:** The stern of the Smiths' pontoon at about one, "facing back toward the
  island" (`24:215-218`); after Clay's dock not stated. The Zanaty runabout was tied at
  Clay's dock at four (`22:65-66`; Q94).
- **Emotional state:** Withdrawn, watching: "the way you watch a television you cannot
  hear" (`24:101-102`).
- **Physical state:** Earphones in (dead, `22:73-77`; `24:100-101`); one out at the dock,
  at the game (cold, Clay assumes) and once at the island (`22:91-92`; `23:145-146`;
  `24:103`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: she stands in front of him on the runabout (`22:66-68`); she is
  gone with the girls' boat (`24:218`). Clay: "Good night for it" (`24:103`). Fake: close.
- **Notes:** Earphones carry nothing; Clay "had known for a year ... and had never said so"
  (`22:73-77`); "long and loose and perfect" at golf, "in the end zone" (`22:210-213`).

### Whitney Taylor — as of Ep 6 / Scene 4 (the island, leaving on the girls' boat about midnight)

- **Location:** Gone from the island with the girls' boat, Lamar aboard, about midnight
  (`24:163-164`, `24:218-219`). She was at the wheel on the way in (`24:132`).
- **Emotional state:** Singing "not for anyone, just because the water is there"
  (`22:62-65`); stopped when the Pinker light hit the pontoon (`23:40-41`); sang over
  Rachel's question (`22:293-295`).
- **Physical state:** Standing in front of Ron at the windscreen on the way (`22:66-68`).
- **Knowledge update:** Not shown learning anything. "They would" is her reply to her
  parents' love (`22:70-71`; K-1205-10).
- **Pending decision:** The fitting at eight (`23:237`).
- **Plans:** Per Lamar: the fitting at eight with "the girls" (`23:237-238`).
- **Open with:** Lamar: "heads together", "about dresses" (`23:84-85`, `23:149`). Ron: his
  runabout. Clay: kissed his cheek; "Your parents send their love" (`22:68-70`).
- **Notes:** Sings coming up a canal, over an argument, on the pontoon "properly this time,
  with the words in", song unnamed "because it was hers" (`22:318-322`; Q61); first at the
  golf ball "to get it over with" (`22:203-206`).

### Graham Canova — as of Ep 6 / Scene 3 (the Bridgewater rail, across the field)

- **Location:** At the rail of the Bridgewater section, across the field, before the
  game (`23:154-156`); after the win not on the page.
- **Emotional state:** Quiet; "He did not wave" (`23:157`).
- **Physical state:** "A coat too light for the night" (`23:155`).
- **Knowledge update:** Not shown learning anything; "the Board's three sentences
  delivered to Bridgewater" is Clay's gloss on the two fingers (`23:158-160`).
- **Pending decision:** None stated. Not called by Clay (`21:85-87`).
- **Plans:** None stated.
- **Open with:** Clay: two fingers to the temple, returned; "the only exchange I have ever
  had with Graham that I did not walk away from feeling he had told me something I would
  understand later" (`23:160-163`; `08:127-139`).
- **Notes:** Stands "where I would stand, if I were him" (`23:154`).

### The Pinkers — as of Ep 6 / Scene 4 (a launch twice round the island)

- **Location:** Two grey launches on the Limerock in the morning; four on foot at the
  senior dock; a launch down the line of boats at six; eight at the four stadium gates;
  a launch twice round the island after midnight (`21:39-56`; `23:26-50`; `23:92-116`;
  `24:185-190`). Nothing on the page after.
- **Emotional state:** Silent; "They did not look at me. They looked at the docks"
  (`21:47`).
- **Physical state:** Long hull-grey coats; a light on the bow of each launch (`21:44-46`;
  `23:28-29`). CANON?-flagged (`21:56`; Q82).
- **Knowledge update:** Not shown learning anything on the page; they read faces
  (`23:104-107`).
- **Pending decision:** None stated.
- **Plans:** None stated. "They are counting" (`23:44`) is Clay's reading.
- **Open with:** The Board's monitors, beside them in the shorter grey (`21:50-52`;
  `23:95-97`). The gang: lit bow to stern, no word (`23:30-33`).
- **Notes:** "Checked nothing." (K-1206-02). None is named. Page Pinker is not on the page.

### Evan Stone, Shin Fisher, Ben Lee — as of Ep 6 / Scene 1 (by the office telephone)

- **Location:** Not stated; reached by telephone before second period (`21:79-87`).
- **Emotional state:** "All three said yes the way you say yes to the weather."
- **Physical state:** Not stated.
- **Knowledge update:** Each has the Board's three sentences from Clay (K-1206-05).
  Content not on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: carried unchanged; "yes".
- **Notes:** Not on the page in person. Ben Lee's family's boat is one of the boats the
  gang walks across at the game dock ("the Lees' boat", `23:62`, `24:100`); the page does
  not say Ben is aboard. Shin is never addressed as Mr. Fisher (ruling 25).

### The old people and the waitress at Cafe Mondamin — as of Ep 6 / Scene 1

- **Location:** The upper deck at the brazier, six old people "in the chairs they have
  held since before I was born", and the girl who waits the upper deck (`21:119-121`,
  `21:158`). Last on the page: the woman who said "Sophie" says it again under her breath;
  the waitress takes the two old coins and looks at them (`21:315-320`).
- **Emotional state:** Unsurprised at Sophie; the man with the cane lifts his cup an inch;
  the woman's name is said "with no question in it" (`21:145-149`).
- **Physical state:** Not stated beyond the cane.
- **Knowledge update:** They know Sophie "by her first name" (K-1206-07).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Sophie: known "the way the old people of the Park look at one of their
  own" (`21:143-146`). Clay: "not surprised to see her. I was" (`21:153-156`).
- **Notes:** The woman is "a woman I have known by sight my whole life and never spoken to"
  (`21:146-148`); not tied to the Ep 2 old woman (`07:110-169`).

### Walk-ons — as of Ep 6

- **Location / notes:** The Board's monitors beside the Pinkers at the senior dock and
  the gates (`21:49-52`; `23:95-98`); Whitney's three senior girls and the boat "one of the
  girls had brought" (`23:248-250`; `24:132`); the unnamed boy at halfback who ran eighty yards
  (`23:184-193`); the Flat Rock boy in the water (`24:183-185`); the man whose cup Pete took
  (`24:75-77`); the Flat Rock boat and the Five Points launch the pontoon rafts across (`23:62-63`;
  `24:46-47`); "four hundred" on the island (`24:51-52`). None carries state forward.

### Mentioned only: Matt Aurthur, Mr. Wittle, the Board, "him", Mr. and Mrs. Taylor, Mr. Brun, Mr. Mart, Andrew

- **Matt Aurthur:** "I could not raise" (`21:85`). Not on the page.
- **Mr. Wittle:** "had asked me to speak to the reps before Friday's game" (`21:79-81`); "Mr.
  Wittle's sentence" (`21:42-43`). Not on the page.
- **The Board:** "the Board's business", "three sentences, the Board's" (`21:79-84`);
  "the Machine thinks what the Board tells it to think" (`21:92-94`); "Honey and the Pot"
  is "decided" (`23:227-228`). Not on the page.
- **"Him":** "the same person I told you about", "I argued with him on a Thursday"
  (`21:229-231`). Unnamed; not Clay's knowledge who. Canon: not on the page.
- **Mr. and Mrs. Taylor:** "Your parents send their love", said by Clay "because I had
  been told to" (`22:69-70`). Not on the page.
- **Mr. Brun (Clay's father):** split the dock pine "last winter" (`22:18-19`); set his
  feet that way at the club (`22:239`); "since my father walked in" (`23:100-101`). Dead since
  May 2002.
- **Mr. Mart (Pete's father):** dead, "in the ground longer than my parents" (`22:179-180`);
  his seven-iron (`22:178-179`).
- **Andrew / the man in the white suit and green tie:** Not on the page and not mentioned
  (ruling 10).
- **Eve Laswell, Vance, Huron, Van Buuren, Hark, Page Pinker, Mrs. Zanaty, Doyle,
  Audrey Stone, Mr. Panorama:** Not on the page and not mentioned.

---

## Ep 7 — Sat Dec 7 (end of day; last scene 28-dec-07-dancing-in-the-dark)

Paths are `manuscript/part-1-whos-the-girl/` (`25`-`28`). Each character as of their last scene that day. On the page: Clay all day; Billy at ten (scene 1); Lamar at five on Clay's bed
and then at the Ball to a few minutes past midnight, last "against my neck" at the foot of the boathouse stair (`28:57-62`); Sophie and Eve at the top table and on the walk, gone before the drunk's story;
Whitney, Mrs. Taylor, Rachel, Kennedy, Matt, Fake, Ron at the Ball; Ron, Fake, Rachel, Dev, Mr. Fisher, the Pinkers and the Board's men at the boathouse; Arcadia found dead at the end. Recorded as shown; nothing is projected
into Dec 8 beyond Ep 8's hand-off (`p2/01:28-65`), which is noted where it binds. Forward hints are Nov-2003 Clay's and are marked. Clock: the Park counts the day until sleep, so the last scene is "the seventh by the Park" and
"the eighth by the clock" (`28:51-53`). Twenty-two blocks follow (named characters, grouped crowds and one mentioned-only block). Pete is not on the page.

### Clay Brun — as of Ep 7 / Scene 4 (the Club boathouse floor, a few minutes past midnight)

- **Location:** On his knees, then on the oiled planks at the back-left slip of the Club boathouse, holding Rachel, lights up white and flat, "Arcadia a yard off", the stair filled with the Pinkers; Dev over them, Ron against the stone,
  Fake with the lit lighter (`28:195-205`, `28:288-298`). The Fon Brun is tied at the Club dock "not badly" (`26:41-43`). The dinghy, the bag with the folder, the ring on the mirror are at the house (`25:44-49`; `28:130`). The Flat Rock boathouse door is locked (`25:106`).
- **Emotional state:** Happy and in love through the dance, "I was the luckiest man on the water" (`26:109-112`, `26:264-269`); then, on the planks, "He had been dead for hours. / I had put him off until Sunday for a tank of fuel" (`28:139-141`); "I danced on him" (`28:151`); the count of
  Sophie's sentences "finished" at *unprecedented* (`28:248`); "I did not have her" (`28:62`). Nov 2003: "I am sitting beside" the flag (`28:251-252`).
- **Physical state:** Slept well Friday (`25:21-28`); danced twice; in his father's dinner jacket with the sleeves let down, the old hem showing (`25:190-197`); on wet planks; a girl's whole weight, "her two hands in fists on my back" (`28:198-205`); knees gone (`28:201`). Hands cold from the neck's
  cold (`28:130-135`). Nothing injured.
- **Knowledge update:** see ledgers/knowledge.md, K-1207-00 to K-1207-40. New: Arcadia dead for hours (K-1207-31, -32); the name Sophie Laswell in a drunk's story and the shape (K-1207-23, -24); Sophie placed at the top table and walking last (K-1207-12, -20); Whitney inducted (K-1207-21);
  "unprecedented" (K-1207-36, -37); the grey launch (K-1207-38). Not known: who killed Arcadia; Lamar's whereabouts or why she went; where Pete is; what Sophie is; where Arcadia was taken.
- **Pending decision:** Sunday: the dock; he "would go Sunday" to South Cove (`25:87-91`) and now will not be sitting "on the Snyder granite" with Arcadia (`25:88-91`). The folder unopened for a fourth day (`25:44-46`). The Machine's list (`25:51-60`). The floor's pattern "I will draw it. Not tonight" (`26:281-282`).
  Who else caught the name (`27:246-247`). The arithmetic of the hours after "belongs to the entry after this one" (`28:282-289`). Ep 8 hand-off (binding): takes Rachel and Dev to South Cove "a little after three" in the Fon Brun, does not go in; does not look for Lamar; runs home alone; her side of the bed cold (`p2/01:28-65`).
- **Plans:** None stated beyond the hours after.
- **Open with:** Lamar: gone from his arms, "no minute" (`28:62-70`); her glass at her collarbone (`27:263-273`); "Dance with me"; the last dance not given (`27:277-279`). Rachel: held on the planks (`28:195-205`). Arcadia: put off until Sunday; the dead boy's open hand (`28:117-124`). Ron: "Clay." / "Don't step." (`28:87-104`). Fake: the lighter (`28:106-111`). Dev:
  the hand on Rachel's hair (`28:216-218`). Sophie: the chin lifts, nothing else (`26:171-177`); he did not look for her after the walk; he has her number in his coat (`27:246-247`). Whitney: "the resting note" (`26:203-209`). Eve: the half-second on Lamar (`27:86-90`). Fisher: "This is unprecedented" (`28:237`).
- **Notes:** Nose to the thing once: the gardenias, "a thing I put to my nose, once, going through the door" (`26:135-137`) (the one nose beat in the four scenes; "You smell like the boathouse" is Lamar's line about him, `25:166`). Counts: the Pinkers, chooses not to (`26:33-37`); the lanterns "eleven times" (`26:70`); the names "four of fifty" (`27:123`);
  the sentences, finished (`28:244-248`); and not the hours after, promised (`28:283-285`). Opens scenes 1 and 4 with "Joel." (`25:7`; `28:7`); "Joel"/"brother" in scenes 2-4 ("Joel", `26:71`; `27:215`; `28:280`). One cuss, as self-judgment: "the whole fucking time" (`28:150`). The (Flag:) device, eleven across the four scenes.
  Held bursts: the dock and the dance run long by design (`26:59-112`, `26:220-270`).

### Lamar Artare — as of Ep 7 / Scene 4 (the foot of the boathouse stair, last on the page)

- **Location:** Last on the page "at the foot of" the stone stair to the Club boathouse in the dark, "against me, with the lake grey in the doors behind her and the planks under us", her face against Clay's neck (`28:53-60`). "Then I did not have her" (`28:62`). No departure is on the page. Ep 8 hand-off (binding): not seen after; her
  side of Clay's bed "cold" and "Her boat was not at the foot of the bank" at about half past three or four (`p2/01:57-59`).
- **Emotional state:** As Clay sees it: still on his bed ("nothing going", `25:142-146`); "already arranged" when she turns (`25:161-163`); in white, "straight up the dock", breathes in once and says "Alright" "to herself, not to me" (`26:100-107`); "nothing arranged in" her face during the first dance
  (`26:256-259`); on the walk, "chin exactly where Rachel's had been" (`27:84-87`); "a kind of hum, the thing a bell does after" (`27:174`); glass stopped at the collarbone at the name (`27:265-267`); "Dance with me" (`27:272-273`); face against his neck "the way she does when she is going somewhere on the exhale" (`28:58-59`).
- **Physical state:** Plain white walking dress, no lace, no sleeve, hair up off the long neck; barefoot on his bedroom floor, shoes beside her; shoes on at the Club dock, one hand on his shoulder, "nearly my height" (`25:126-134`, `25:172`; `26:41-45`); a glass at the Ball; "one bare shoulder where the coat had slipped" (`26:68-69`). The Club fitting at eight (`25:30-34`) is Clay's report.
  Not hurt on the page.
- **Knowledge update:** Not shown learning anything on the page. Her glass stops at "Laswell" (K-1207-26); Clay cannot say what she heard (`27:268`). Writer-side only: she killed Arcadia in the day (canon `characters/lamar-artare.md:87-91`; ruling 1), writes the letter this night (ruling 31; off-page).
- **Pending decision:** None stated on the page. "Dance with me" kept (`27:273`). Off-page: the letter at the Artare Suite, Hark (canon; not on the page).
- **Plans:** None stated.
- **Open with:** Clay: "You're here" / "Where else"; "Zip me"; her thumb on his sleeve's old hem; her hand in his coat pocket down the Limerock; "Look at me, not the ceiling"; "Dance with me"; "no minute" (`25:159-186`, `25:194-205`; `26:247-248`; `27:272-273`; `28:62-70`). Eve: looked at her on the walk "a half second longer than the sentence needed" (`27:86-90`). Sophie: not shown together.
  Rachel: both walked alone; not on the page together. Whitney: not on the page together after the fitting.
- **Notes:** "Where else" (`25:165`); hands flat on his chest or coat (`25:173-175`); stillness on the bed is the exception that stops Clay ("I had never in three years seen her sit still", `25:137`); carries her shoes (`25:198`); hand in his coat pocket (`25:201-202`); "She was not from here. I have told you that" (`26:83-84`); tied up at his dam at fourteen in an aluminum boat (`26:88-89`;
  `10:167-225`); learned his father's stance with a seven-iron (`26:90-91`; `22:238-240`). No tell shown: the pause before "eighteen" is not on the page on Dec 7. "Hers was plain, which was her" (`25:128`).
### Arcadia Snyder — as of Ep 7 / Scene 4 (dead, the back-left slip of the Club boathouse, then carried out)

- **Location:** Found "on his side. On the planks, at the edge of the last slip, with his face to the stone and his back to us and one arm under him and the other out along the boards with the hand open" (`28:117-120`); carried out through the lake doors by four Pinkers, "one at each corner of him, the way you carry a boat",
  to a grey launch with no name "that was already there" (`28:258-261`); the launch goes "without a light on it" (`28:271`). Where to: not on the page (`28:264-266`).
- **Emotional state:** Dead. Last alive on the page Fri Dec 6 about ten, in the cat tied outside the island raft, face turned to the beach (`24:112-117`). Alive and looking at Clay on Friday's dock "twice like he had a thing to tell me" (`28:144-146`; `22:106-125`).
- **Physical state:** In his shirt, no coat (the coat is Dev's, `28:207-216`); "cold, the way the ring on my mirror is cold ... a cold that has been in a thing for hours" (`28:130-133`); no pulse "under the jaw"; "he turned the way a thing turns that is not going to help you turn it" (`28:125-126`). No wound described. Dead "for hours" (`28:139`).
- **Knowledge update:** none; dead. Writer-side only: killed in the day by Lamar (canon; ruling 1).
- **Pending decision:** None. Unfinished on the page: "a boy on a floor who had a thing to tell me and told the planks instead" (`28:304-305`); did not come to Dev's dock at six to bring her (`28:211-214`).
- **Plans:** None.
- **Open with:** Clay: put off until Sunday (`25:93-98`). Rachel: she understands at sixty feet (`28:183-193`). Dev: he did not come at six (`28:211-214`); his coat on her (`28:207-210`). Lamar: not shown together.
- **Notes:** Sister's coat since Dec 1 (`02:258`; `22:99-100`; `24:196-199`); now Dev's. Clay has "known since he was born" (`28:123`).

### Rachel Snyder — as of Ep 7 / Scene 4 (the planks of the boathouse, held by Clay)

- **Location:** On the oiled planks of the Club boathouse, down with Clay, her face in his father's jacket, her fists on his back (`28:198-205`). Ep 8 hand-off (binding): taken to South Cove "a little after three" in the Fon Brun with Dev; sleepwalks to the end of her dock at four (`p2/01:31-35`, `p2/01:145-159`).
- **Emotional state:** On the walk, "dead still ... with her chin up and her hands at her sides", "did not run"; "I have never been prouder of anyone" (`27:53-60`). At the back of the room, "He'll be at the dark" (`27:167-168`). At the lake doors, "I saw her understand it from the far end of the room" (`28:183-193`). "The sound she was making was not a sound I am going to write down" (`28:199-201`).
- **Physical state:** In white (walking dress); her whole weight against Clay (`28:195-198`). Not hurt on the page. Does not sit: "Rachel came and stood with us and did not sit" (`27:167-168`).
- **Knowledge update:** She learns Arcadia is dead (K-1207-34). Not shown learning anything else.
- **Pending decision:** None stated. Ep 8 binds her next hours.
- **Plans:** None stated.
- **Open with:** Clay: held (`28:198-205`). Arcadia: dead a yard off. Dev: her hand on Rachel's hair (`28:216-218`). Lamar: walked alone like her (`27:76-90`); not on the page together. Pete: "He'll be at the dark" (`27:168`).
- **Notes:** Walked the Ball alone, nobody behind her, "let them look at a Snyder with no Snyders behind her" (`27:53-57`); the room "knows why, and does not say" (`27:51-52`; Q15, ruling 58). "Rachel, who cannot sit, who walked the dock bench every Sunday of my life" (`27:53-54`). Not read among the four (`27:147`).

### Dev Lavoie — as of Ep 7 / Scene 4 (standing over Clay and Rachel, in Arcadia's coat)

- **Location:** On the boathouse floor, standing over Clay and Rachel, "looking down at him and at us, not making a sound" (`28:207-216`). Ep 8 hand-off (binding): in the stern of the Fon Brun to South Cove, not speaking (`p2/01:32-33`).
- **Emotional state:** Silent. "It is the only thing I have from her that night, and it is enough" (`28:217-218`).
- **Physical state:** In Arcadia's coat ("the sister's coat"), too big across the shoulders, "the sleeves down over her hands", over her dress (`28:207-215`). Came to the Ball alone (`28:211-213`).
- **Knowledge update:** She learns Arcadia is dead (K-1207-35). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: dead; he had not come at six (`28:211-214`). Rachel: "She put one hand on Rachel's hair" (`28:216-217`). Clay: stands over him.
- **Notes:** Has worn the coat since Friday night "in the cat" (`28:210-212`; `24:112-117`; `24:196-199`: Rachel carried it to the cat at midnight; how it passed to Dev is not on the page). "A sophomore ... sophomores do not come when they say" (`28:213-214`). Says less than Arcadia (`22:100-102`); no word on the page tonight.

### Whitney Taylor — as of Ep 7 / Scene 3 (the side of the ballroom, after the names)

- **Location:** Last on the page at the side of the ballroom after the names, "back to the side ... the red thing held low in her two hands", looking at Ron (`27:136-142`). The boathouse crowd after the stair: not placed.
- **Emotional state:** Opening chord: "her mouth went to the shape of it" (`26:203-209`). On the walk: "walked the way she sings, without looking" (`27:30-32`). After the name: "not joy and ... not fear ... the face of a girl who has been handed a note in class and told not to open it until she is home" (`27:136-140`).
- **Physical state:** In white; the small red thing held low (`27:123-126`, `27:137-138`). Not hurt.
- **Knowledge update:** She is inducted, the second of four names (K-1207-21). Not shown learning anything else.
- **Pending decision:** The red thing "not to open it until she is home" (`27:139-140`). Nothing stated beyond.
- **Plans:** None stated.
- **Open with:** Ron: she looks at him, he takes one earphone out (`27:140-142`). Mrs. Taylor: "She did not look at her mother" (`27:140-141`). Clay: the resting note, "she always lands there" (`26:205-209`). Lamar: heads together at the fitting (off the page, K-1206-29).
- **Notes:** Sings coming up the canal "with no words in it" (`26:206-208`); the note she rests on is the opening chord's (`26:207-209`). Not in the boathouse on the page.

### Mrs. Taylor — as of Ep 7 / Scene 3 (a step behind Whitney, then the side)

- **Location:** At the side of the ballroom with Whitney after the walk (`27:136-141`).
- **Emotional state:** "Mrs. Taylor's face did nothing" at the walk and at the name (`27:34`, `27:136`).
- **Physical state:** In "the black she had worn to Vestavia" (`27:30-31`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: a step behind on the walk; Whitney "did not look at her mother" (`27:140-141`). Clay: "give Whitney our love" recalled (`27:34-35`; `17:326`).
- **Notes:** Her Thursday sentence at the mahogany table is recalled "like a hand" (`27:34-35`). Not seen after.

### Ron Zanaty — as of Ep 7 / Scene 4 (against the stone at the back slip, the cord in his fist)

- **Location:** "Against the stone with the cord in his fist and nothing in his ears" at the back-left slip, the last slip, of the Club boathouse (`28:295-296`; `28:100-102`). Ep 8 hand-off: at the Snyder dock and kitchen on Sunday (`p2/01`, scene 1).
- **Emotional state:** Watching: "He had come down to watch four hundred people be in [the dark]" (`28:80-82`). Says "Clay." twice and "Don't. Don't step." (`28:87-104`).
- **Physical state:** Both earphones out, "the cord of the earphones hanging down out of his fist" (`28:101-102`). Not hurt.
- **Knowledge update:** He sees the body first (K-1207-30, -31). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "in ten years I can count on one hand the times he has said my name without being spoken to first" (`28:77-79`). Whitney: she looks at him after the names, he takes one earphone out (`27:140-142`). Fake: behind Clay. Arcadia: looking down at him.
- **Notes:** "Ron Zanaty has stood at the edge of every room I have been in for ten years with the earphones in and nothing in them" (`28:76-78`; "since the eighth grade", `06:82-84`: Q122). "Ron at the edge, one earphone out, since the names" (`27:166-167`). "Ron finds things on floors, because he looks down when the rest of us look at each other" (`28:97-98`). Earphones in all night (`27:141-142`).

### Fake Wittle — as of Ep 7 / Scene 4 (the back slip, the lighter still lit)

- **Location:** At the back-left slip of the Club boathouse behind Clay; "Fake with a lighter that was nobody's still burning in his hand because nobody had told him he could put it out" (`28:295-298`).
- **Emotional state:** Silent; no line of his on the page tonight.
- **Physical state:** A glass "he had already lost once" at the back of the ballroom (`27:163-164`); the lighter lit. Not hurt.
- **Knowledge update:** He sees the body (K-1207-31). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "closer to me than the bar required" (`27:163-164`); "Fake is always behind me" (`28:106`). Ron: at the slip. Arcadia: lit.
- **Notes:** Stands too close (`27:163-164`); loses a glass (`27:164`); "Fake strikes a lighter when a room goes quiet, it is a thing his hands do" (`28:107-109`); the lighter "that was not mine, that was nobody's" (`28:106-107`; `24:95-97`). Mr. Wittle is not mentioned and not on the page tonight.

### Matt Smith — as of Ep 7 / Scene 3 (the back of the ballroom)

- **Location:** At the back of the ballroom with Kennedy after the walk (`27:164-166`). The boathouse: not placed.
- **Emotional state:** Not given; "Matt had brought Kennedy back" (`27:164-165`).
- **Physical state:** Arm round Kennedy at the walk (`27:37-39`). Not hurt.
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Kennedy: his arm round her (`27:38`). Clay: in the back-of-the-room knot (`27:163-171`).
- **Notes:** Brought Kennedy to the Ball (`27:164-165`). Nothing else on the page.

### Kennedy Votolato — as of Ep 7 / Scene 3 (the dark of the back of the ballroom)

- **Location:** At the back of the ballroom with Matt, "in the dark with her hair out of her mouth for once, listening" (`27:164-166`). The boathouse: not placed.
- **Emotional state:** At the walk, "watched the floor the way you watch a thing you have been told is coming for you in two years" (`27:39-40`).
- **Physical state:** A sophomore, did not walk; in white or her dress is not stated. Hair in her mouth at the walk, out at the back of the room (`27:38-39`, `27:165`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: his arm round her (`27:38`). Whitney: inducted; not shown between them.
- **Notes:** Chews her hair when daydreaming (`27:38-39`); "listening" at the back (`27:165-166`). "Kennedy did not walk; she is a sophomore" (`27:37`).

### Sophie Laswell — as of Ep 7 / Scene 3 (gone from the top table before the drunk's story)

- **Location:** Last seen leaving the top table before the story: "Eve Laswell's chair and the one at her right hand, both pushed in, both neat" (`27:251-255`); "I had not seen them go" (`27:255`). Off the page thereafter; not placed in the boathouse.
- **Emotional state:** Held: "she did not smile; she has the smile for three people" (`26:171-172`); "looking at the room the way she had looked at her own chalk wall — like a thing she had stopped seeing and could not stop watching" (`26:167-169`).
- **Physical state:** In white, hair down "as it had been on the hill", the chain at her throat going down into the dress (`26:164-167`). Not hurt.
- **Knowledge update:** Not shown learning anything. Whether she heard the drunk: not shown.
- **Pending decision:** None stated on the page.
- **Plans:** Per her (Ep 6): "Tomorrow I am [every senior girl]" and not at the island after (`21:297-303`); "Don't look for me" (`21:303`; `27:109-111`).
- **Open with:** Clay: "She lifted her chin, a quarter inch ... I lifted mine ... She looked away first" (`26:171-177`); "She passed within six feet of me going back. She did not look" (`27:109-110`). Eve: "a step behind her in her reading glasses and her lavender" (`27:101-102`). The old women: "knew to the inch where she was" (`26:163-166`). Lamar: not on the page together.
- **Notes:** "Placed. Not seated" (`26:160`). Walks last, from the top table, "the wrong way", toward the doors and back (`27:97-107`). Eyes on the room "like a thing she had stopped seeing" (`26:167-169`). No speech tonight. The name Sophie Laswell is said by the drunk boy (`27:207`).

### Eve Laswell — as of Ep 7 / Scene 3 (the top table, then gone)

- **Location:** Center of the top table on the low dais in reading glasses (`26:147-150`); a step behind Sophie on Sophie's walk (`27:99-102`); gone from her chair before the drunk's story (`27:251-255`). Off the page thereafter.
- **Emotional state:** The top table's "only amused person" on Thursday (`26:149-150`); tonight not given. A half-second look at Lamar on the walk (`27:87-90`).
- **Physical state:** Reading glasses, lavender (`27:101-102`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Sophie: at her right hand, a step behind her on the walk. Lamar: "looked a half second longer than the sentence needed, the way she had looked at me on Thursday" (`27:87-90`). Clay: Thursday's question (`26:148-150`).
- **Notes:** Sat "at the center" of eleven old women (`26:146-148`). No speech. Left with Sophie. Ruling 64: the half-second look at Lamar (`27:87-90`) is cut at the final read-through; the page carries it until then.

### The old women at the top table (the oldest, and the ten) — as of Ep 7 / Scene 3 (the ten left, then all out the far doors at midnight)

- **Location:** Eleven old women in black and dark green at the top table (`26:144-147`); at midnight they "went out through the doors at the far end ... and did not look back" (`27:283-286`). The oldest, "a woman I have known by sight at Mondamin my whole life and could not name for you" (`27:117-119`), stood for the names and at midnight "stood at the top table and sat down again" (`27:282-283`).
- **Emotional state:** Unreadable; "none of whom was looking at her and all of whom ... knew to the inch where she was" (`26:163-165`).
- **Physical state:** Hands in their laps (`26:146-147`). The oldest read "four names off nothing, off the air, in a voice that did not carry and that every person in the room heard" (`27:120-121`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The girls: looked at each (`27:19-21`); Whitney "longer than they had looked at the three before" (`27:32-34`). Clay: the second room in which the old of the Park know Sophie (`26:179-184`).
- **Notes:** Ten "had not moved" while Eve and Sophie's chairs were empty (`27:254-255`). Eve is one of the eleven.

### Mr. Fisher — as of Ep 7 / Scene 4 (the boathouse floor, sending people home)

- **Location:** In the boathouse at the back slip with the Pinkers, then speaking to the Board's men (`28:222-236`, `28:273-276`).
- **Emotional state:** Said "This is unprecedented" "in the voice a man uses when he has been handed a sentence and told to say it" (`28:234-237`).
- **Physical state:** "In a dinner jacket, breathing through his mouth" (`28:224-225`, `28:247`).
- **Knowledge update:** Told something by a Pinker "that I could not hear" (`28:231`); not on the page.
- **Pending decision:** The Board's men "began, very quietly, to send people home" on his word (`28:274-276`).
- **Plans:** None stated.
- **Open with:** The Pinkers: one speaks to him (`28:230-231`). The Board's men: sets them to sending people home. Clay: says "This is unprecedented" within hearing, Clay on the floor (`28:239`).
- **Notes:** Board vice president (ruling 6); the first time "unprecedented" is said (ruling 61). Not on the page earlier in Ep 7; at Vestavia on Thursday (see the Ep 5 block). Breathes through his mouth (`28:225`).

### The Pinkers — as of Ep 7 / Scene 4 (the launch, the lake doors)

- **Location:** Two to a door at the Club dock beside the Board's men and a launch off the point (`26:27-33`); six down the boathouse stair (`28:222-224`); four carry Arcadia out the lake doors to a grey launch "with no name on it that was already there" (`28:258-261`); the launch off "without a light" (`28:271`).
- **Emotional state:** None shown; "did not stop and did not look down and did not answer" (`28:263-264`).
- **Physical state:** Long grey coats (`26:30-31`; `28:223`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Where are you taking him" unanswered (`28:262-266`). Fisher: one speaks to him. The Board's men: the Pinkers' "shorter grey" beside them.
- **Notes:** "exactly what they had been at the stadium: two to a door ... taking nothing, reading faces" (`26:29-32`). "Six men came down a stone stair into a room with four hundred witnesses and a dead boy and did not ask one question" (`28:227-229`). Two knelt where Clay had (`28:230`). Clay does not count them at the Ball (`26:33-37`).

### The Board's men — as of Ep 7 / Scene 4 (the boathouse floor)

- **Location:** Two in the "short grey" behind the Pinkers, down the boathouse stair (`28:223-224`); "began, very quietly, to send people home" (`28:274-276`). Two to a door at the Club dock beside the Pinkers (`26:30-31`).
- **Emotional state:** None shown.
- **Physical state:** "the shorter grey" (`26:31`).
- **Knowledge update:** None shown.
- **Pending decision:** Sending people home (`28:275-276`).
- **Plans:** None stated.
- **Open with:** Fisher: takes his word. The room: sent home.
- **Notes:** Two Board men at the Snyder dock on Sunday (`p2/01:113-124`); not shown to be the same two.

### Billy — as of Ep 7 / Scene 1 (Clay's dock, ten, gone by eleven)

- **Location:** On Clay's dock at ten with the list; gone by the time Clay turns to Flat Rock at one (`25:51-58`).
- **Emotional state:** None shown; "He said the reps had all called back" (`25:56-58`).
- **Physical state:** Not described.
- **Knowledge update:** None shown.
- **Pending decision:** The two freshmen "would be spoken to" (`25:53-54`).
- **Plans:** None stated.
- **Open with:** Clay: "a boy who had stood in a projection booth with me five days before and been told to be furniture" (`25:54-56`; `06:215-256`).
- **Notes:** The Machine's Saturday list, "the last list" (`25:51-63`).

### The drunk boy and the two boys — as of Ep 7 / Scene 3 (the bar at the back of the ballroom)

- **Location:** At the bar at the back of the ballroom, "leaning on the bar with the glass going" (`27:188-190`). Not seen after.
- **Emotional state:** "His whole face soft" (`27:229`); laughing after (`27:260`).
- **Physical state:** Drunk; a senior boy Clay has known since kindergarten, unnamed by choice (`27:178-181`).
- **Knowledge update:** None shown. "What he said he did not know he was saying" (`27:180-181`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The two other boys: one guesses a name, wrong (`27:204-205`). Clay: overheard.
- **Notes:** Said: "*Laswell*. Sophie Laswell. The one up the hill" (`27:207`). Two years' crush; "never came to parties" (`27:200-202`).

### The inducted four and the walking girls — as of Ep 7 / Scene 3 (the sides of the ballroom after the names)

- **Location:** About fifty girls in white walked; four "came up the floor again, alone this time, no mothers" and were given a red thing, then "went back to the sides" (`27:123-126`). Whitney is the second (K-1207-21); the other three are unnamed, "they have their own volumes" (`27:146-147`).
- **Emotional state:** Not given.
- **Physical state:** Small red things held low; in white (`27:123-126`).
- **Knowledge update:** Not given.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The old women: looked at each (`27:19-21`).
- **Notes:** "Four. Of fifty." (`27:123`). No one claps (`27:126`). The three others are not named.

### Walk-ons — as of Ep 7

- **Location / notes:** The Park in the boats, "red and green in one current, and this time the current was dresses ... the boys at the wheels in black, and nobody singing" (`26:19-25`); the families behind the girls on the walk, "a woman of her family one step behind" (`27:17-19`); three hundred people at the Ball, "four hundred" at the walk and in the boathouse (`26:135`, `27:129`, `28:56`, `28:173`; Q125); the senior boys at the back of the ballroom (`27:158-162`); the band "that comes every year from somewhere" (`26:194-196`); "somebody" who found the lights on the board by the stair (`28:166-168`); the woman who stands for the walk, "never the same woman two years running" (`27:14-16`). None carries state forward.

### Mentioned only: Pete Mart, Mr. Wittle, Shin Fisher, the reps, Mr. and Mrs. Brun, the old people at Mondamin, Eve's question, the Board

- **Pete Mart:** Named once, "He'll be at the dark" / "He's always at the dark" (`27:168-171`); lantern path "makes room for Pete" (`26:94-95`). Not on the page.
- **Mr. Wittle:** "a fourth under them that Mr. Wittle had not said" (`25:102-104`). Not on the page.
- **Shin Fisher:** "Shin had heard anyway" (`25:104`). Not on the page.
- **The reps (Evan Stone, Shin, Ben Lee):** "had all called back" (`25:56-58`). Not on the page.
- **Mr. Brun (Clay's father):** the dinner jacket, his seven-iron stance (`25:190`; `26:90-91`). Dead since May 2002.
- **Mrs. Brun (Clay's mother):** took the sleeves up in 1989; her scissors (`25:190-193`). Dead since May 2002.
- **The old people at Mondamin:** "Six old people at a brazier knew her name" (`26:180`). Not on the page.
- **The Board:** "what the Board wanted told" (`25:56-58`); the "fourth" sentence (`25:102-105`). Not on the page.
- **Andrew, Hark, Van Buuren, Vance, Huron, Page Pinker, Mrs. Zanaty, Doyle, Graham:** Not on the page and not mentioned.

---

## Ep 8 — Sun Dec 8 (end of day; last scene 04-dec-08-the-room)

Ep 7 (Sat Dec 7) not yet drafted; its fold goes before this block. (Ep 7 folded 2026-12-10, above.) Paths are
`manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; Week 1 files are cited bare
`NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Rachel in the kitchen, on
the Bricks and at the fire; Lamar from about half past six (scenes 3-4); Dev, Whitney, Ron, Fake, Mrs. Zanaty,
Page Pinker and two Board men in the morning (scene 1); Matt and Kennedy at the fire (scene 3). Twelve named or
grouped characters are on the page. Pete, Arcadia (dead), Sophie (unnamed), Hark and the Snyder parents are not on
it. Recorded as shown; nothing is projected into Dec 9. Forward hints are Nov-2003 Clay's and are marked. What Ep 8 says
about Sat Dec 7 is "recounted; Ep 7 undrafted".

### Clay Brun — as of Ep 8 / Scene 4 (his bed, the last hour of the eighth)

- **Location:** His bedroom, the Brun house, in bed with Lamar, her back to his chest then her face in his neck;
  blinds up, the canal black, the stars over the wall (`p2/04:60-65`, `p2/04:118-124`). The bag is on the floor against the
  wall under the window; her coat is on the chair (`p2/04:33-37`). The ring on the corner of the mirror (`p2/04:44-52`).
  The fire is banked below (`p2/03:296`). The Fon Brun is at his dock (he ran her home alone before dawn, `p2/01:52`); the
  dinghy is at his dock with Lamar's boat tied inside it (`p2/03:190`). (Conflict: `p2/02:102` puts the Fon Brun at South Cove
  by day, Q107.)
- **Emotional state:** Awake, not sleeping. "Protecting the shelf" (`p2/04:86-87`); has Rachel's whole case and has given
  her nothing and given Lamar "She walked"; neither "fool or in love", undecided "for him" (`p2/04:155-159`). Proud and
  ashamed of the Park's quiet (`p2/01:271-273`). Nov 2003: "I am not going to tell you what I think of that now" (`p2/02:369`).
- **Physical state:** Slept "maybe two hours" in his clothes and then the coat (`p2/01:65`, `p2/01:78`); walked the Bricks and
  back, about four miles; cold hands at the fire (`p2/03:296-297`); drank the chicory (`p2/03:252`). Nothing injured.
- **Knowledge update:** see ledgers/knowledge.md, K-1208-00 to K-1208-34. New: Rachel's case, heard and refused (K-1208-13 to
  -19); the Bricks and the hole (K-1208-11, -12); Arcadia's "something" (K-1208-17); the Board's folder and the quiet
  (K-1208-04, -08); "where they take everybody" still unknown (K-1208-23); Lamar's thermos (K-1208-27). Not known: that Pete is
  gone; where Lamar was Sat night or Sun; who killed Arcadia; what the girl in the name is.
- **Pending decision:** The two things on the shelf, Vance's list and Rachel's case, unopened (`p2/02:252-261`; `p2/04:92`). The
  Dec 4 folder unopened (`p2/03:19-21`). The name from Saturday held and unwritten (`p2/04:149-151`). He has not told Lamar the Bricks
  (`p2/04:81-93`). The ring untouched (`p2/04:51`). Rachel's Friday words he did not hear (`p2/02:287-294`; `22:309-312`).
- **Plans:** None stated (Nov 2003: "I am not going to tell you which one yet", `p2/04:175`).
- **Open with:** Rachel: red-bricked; he gave her nothing at the last brick and she said "Okay" twice (`p2/02:339-362`;
  `p2/01:346`). Lamar: she is in his bed, calm; he has not asked where she was (`p2/04:69-73`, `p2/04:136-140`). Pete: expects
  him at the dock "tonight" (`p2/02:276`); unfulfilled, unremarked. Matt, Kennedy: Sunday at the fire, "Night, Clay. You good?"
  Fake, Whitney, Ron, Dev, Mrs. Zanaty: left in the kitchen, "Clay —" (`p2/01:357`).
- **Notes:** Nose to the thing twice, never the bare verb: Mrs. Zanaty's bread, "let it through my nose once" (`p2/01:178`); the wall
  inside the hole, "I put my nose to it once" (`p2/02:154`). Counts: boats, eleven and fourteen (`p2/01:105`; `p2/02:403`); bricks "by
  tens" (`p2/02:203-205`); "I am a boy who counts" (`p2/04:135-136`). Opens every scene "Joel." (`p2/01:9`; `p2/02:7`; `p2/03:7`;
  `p2/04:7`); one restart ("Strike that", `p2/01:96`; "Let me go", `p2/02:15`); cusses twice, as self-judgment (`p2/01:272`, `p2/02:388`).
  Lays the fire "badly" the way Pete taught him (`p2/03:41`). Cannot find "the minute she went out of the frame" (`p2/01:43-46`).

### Lamar Artare — as of Ep 8 / Scene 4 (Clay's bed, asleep)

- **Location:** Clay's bed, the first to sleep, "the real one. Heavy on the exhale", her face turned into his neck (`p2/04:118-124`).
  Her boat is at the Brun dock, tied inside the dinghy (`p2/03:190`).
- **Emotional state:** As Clay sees it: "calm", "kind", present, "a beat too long" at each face (`p2/03:235-245`; `p2/04:97-110`).
  Her voice asking after Rachel: "the kindest voice I have ever heard her use ... steady" (`p2/04:101-105`).
- **Physical state:** Hood up at the dock, a thermos in both hands; "got out of her clothes in the dark" (`p2/03:190-192`; `p2/04:63-64`). Drank
  from the thermos lid (`p2/03:243`). Not hurt. Her side of the bed was "Cold" at dawn (`p2/01:57-59`).
- **Knowledge update:** Not shown learning anything. She says and does K-1208-25 to -31. She learns from Clay only "She walked. She needed to
  walk." (K-1208-30).
- **Pending decision:** None stated. "She did not say *not tonight*" (`p2/03:284`). She did not ask where Clay had been all day (`p2/04:69-73`).
- **Plans:** None stated.
- **Open with:** Clay: the sheets, "How is she", "Good", "Come in. It's cold." (`p2/03:292`; `p2/04:67-79`). Rachel: both hands above her elbows, "three or
  four words", "Thank you" (`p2/03:209-224`). Arcadia: she asks after "Arcadia's sister" and does not say his name on the page (`p2/04:101-102`). Matt,
  Kennedy: the dock "rearranged itself" (`p2/03:200-205`).
- **Notes:** Takes the stairs "one at a time" (`p2/04:14-15`); the sheets "corner by corner, the order she carries" (`p2/04:58-59`; K-1203-17, Dec 3). Ties "at the inside of the dinghy" (`p2/03:190`). Engine small, heard down the Limerock at idle (`p2/03:164-175`). She was in the Brun
  kitchen at some hour that day: chicory behind the flour in his mother's thermos (`p2/03:226-231`). Looks at each face "a beat too long" (`p2/03:242`).
  No tell shown; "eighteen" not on the page.

### Rachel Snyder — as of Ep 8 / Scene 3 (leaving Clay's dock in Matt's boat at seven, bound for South Cove)

- **Location:** In Matt's boat with Kennedy, going out the mouth of the Brun water with no light on it (`p2/03:262-280`). Arrival at South Cove is not shown.
  Earlier: the Snyder kitchen, the Bricks, the dock walk. The Snyder house: no parent on the page (Q15).
- **Emotional state:** Has said it and not been answered; "Okay" twice, in the kitchen (as Clay's word) and on the last brick (`p2/02:358-362`); at the fire
  "holding to it" (`p2/03:65-67`). Stood Lamar's hands and said "Thank you" "in a voice I have never heard Rachel Snyder use before or since" (`p2/03:218-224`).
  Looks back at the fire "the way you look at a room you are leaving and expect to see different the next time you walk into it" (`p2/03:266-269`).
- **Physical state:** No sleep; "crying for six hours and has finished"; boots, her father's old canvas coat, hair wet, no gloves (`p2/01:300-304`, `p2/01:353`).
  Sleepwalked to the end of her dock at four, shoes in her hand, "looking for his boat" (`p2/01:157-159`). Walked about four miles (`p2/02:341`).
- **Knowledge update:** see ledgers/knowledge.md, K-1208-13 to -18, -26, -28. She learns nothing on the page; she gives Clay her case (hers: the fall, "I asked
  him", the engine, the Monday meetings, Arcadia's Friday words). She does not say *killed* (`p2/02:314-317`).
- **Pending decision:** None stated. She did not ask Clay for the ride (`p2/03:262-264`).
- **Plans:** Home with Matt (`p2/03:262`).
- **Open with:** Clay: she red-bricked him; "You count things ... you have never in three years looked at her" (`p2/02:207-211`); "you are going to go home tonight
  and she is going to be in your bed and you are not going to look either" (`p2/02:319-320`). Lamar: "Thank you" (K-1208-26). Pete: "Pete's giving me room. He
  does that. He knows I can't — he knows me." (`p2/02:270-271`). Arcadia: dead; "I know he said *Saturday*. I know he's dead." Dev: found her at four.
- **Notes:** Sleepwalks, "worse when something is wrong", eyes open and answering when very wrong (`p2/01:148-153`). Comes "*through*" a stair, two at a time
  and then three (`p2/01:295-297`). "Don't. I know what you're doing with your mouth" (`p2/02:207`). Cannot sit still: walks the bench perimeter (`p2/03:67-70`,
  `p2/03:131-139`). Stopped walking for Lamar's engine, "which Rachel does not do" (`p2/03:182-186`).

### Matt Smith — as of Ep 8 / Scene 3 (his boat, leaving Clay's dock at seven)

- **Location:** At the wheel of his boat with Rachel and Kennedy aboard, going out the mouth of the Brun water, "no light on it"; bound for home with Rachel and Kennedy
  (`p2/03:262-280`).
- **Emotional state:** Quiet; says little; "stick in the fire". Does not look at Kennedy at either of her lines (`p2/03:93`, `p2/03:156-157`). Asks Clay "You good?"
- **Physical state:** Fleece and shorts, bald head pink, bare-legged in the cold; "his skin had an agreement with the weather" (`p2/03:52-57`).
- **Knowledge update:** Not shown learning anything. He does not know where the Board takes the dead: "I thought you'd know" (`p2/03:112-117`).
- **Pending decision:** None stated.
- **Plans:** Takes Rachel and Kennedy home (`p2/03:262-264`).
- **Open with:** Kennedy: does not look at her; she does not look at him (`p2/03:149-158`). Clay: "Night, Clay. You good?" "I'm good." Rachel: Rachel asked him, not Clay.
- **Notes:** Boat "out of the dark of the Limerock with no running light because Matt does not believe in them" (`p2/03:48-50`). Shorts in December (`p2/03:52-57`;
  `22:136-137`). Arrives "a little after five"; his father is on the Board (K-1205-04), not on the page.

### Kennedy Votolato — as of Ep 8 / Scene 3 (stepping down into Matt's boat)

- **Location:** Matt's boat, leaving Clay's dock at seven; "stepped down" with her hair in her mouth (`p2/03:275-276`). The tin is on the bench (`p2/03:76`); it is not mentioned going with her.
- **Emotional state:** Quiet; "looking at the fire and not at anything" (`p2/03:60-61`). "She didn't ask where I was going." Said at a quarter past six, to the fire, "I have to be
  home before my parents notice I'm gone" (`p2/03:149-158`).
- **Physical state:** Hair "in her mouth, chewing it slow" on arrival, "took the hair out of her mouth" to speak, back in at "Thank your mother" (`p2/03:59-61`, `p2/03:90`, `p2/03:275`).
  She came home "at four in the morning with a face on her" (`p2/03:85-86`; Clay's picture of what Kennedy's mother saw).
- **Knowledge update:** Not shown learning anything. She brings the shortbread her mother "made this morning" for a boy "she had never met" (`p2/03:76-86`).
- **Pending decision:** None stated. "Thank your mother" is Clay's (`p2/03:275`).
- **Plans:** Home.
- **Open with:** Matt: "did not look at Matt, and Matt did not look at her" (`p2/03:156-157`). Clay: "Tell her thank you."
- **Notes:** Puts the lid back on the tin when Lamar arrives (`p2/03:203-204`). Her father is on the Board (K-1205-04), not on the page. She says the line she said on Dec 1 at 10 or 11 at "a quarter past
  six" (`p2/03:149-155`; K-1201-04).

### Dev Lavoie — as of Ep 8 / Scene 1 (the Snyder kitchen, the dark end of the table)

- **Location:** Last on the page at the end of the long table "where the light did not reach", in Arcadia's coat, a cup in front of her she is not drinking; hands out of the sleeves and flat on the table
  when Rachel says "the Bricks" (`p2/01:191-200`, `p2/01:328-329`). After 9:25 not stated.
- **Emotional state:** Silent; "did not look up" (`p2/01:328-329`). Looked at Clay "and did not say anything and did not have to" (`p2/01:197-200`).
- **Physical state:** Sleeves down over her hands, the coat "too big across the shoulders" (`p2/01:196-198`). Was in the stern of the Fon Brun at three; found Rachel at four (`p2/01:31-32`; `p2/01:157`). No
  sleep stated.
- **Knowledge update:** Not shown learning anything. Says nothing on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: "his girl", wears his coat (`p2/01:196`). Rachel: found her sleepwalking. Clay: "We had been in a boat together at three in the morning." Canon: tells Clay on Wed Dec 11
  (`characters/supporting.md:13`).
- **Notes:** The coat is the one Arcadia wore "in his older sister's coat" on the first (`p2/01:194-196`; `02:258`; `22:99`; Q94 item 7). "On the first of the month Arcadia had come onto my dock ... and I had flagged the
  coat" (Ep 1 mentions it and does not flag it; Q110). The superintendent's daughter (`22:101`).

### Whitney Taylor — as of Ep 8 / Scene 1 (the Snyder kitchen, a cup in each hand)

- **Location:** In the kitchen at the stove side, "with a cup in each hand" when the room goes still (`p2/01:325-326`); "from the stove, not turning around" when she answers Fake (`p2/01:253-254`).
  After 9:25 not stated. Not at the dock fire.
- **Emotional state:** "Making coffee for people who had not asked for it"; "she did not sing" (`p2/01:206-213`).
- **Physical state:** Not stated beyond movement.
- **Knowledge update:** Not shown learning anything. Tells Clay Ron has been on the dock "since seven" (`p2/01:217-218`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: puts a cup in his hand (`p2/01:215`). Fake: "You rode over with Whitney" (`p2/01:253`). Ron: his dock, her silence. Rachel/Arcadia: her kitchen for the day.
- **Notes:** Lends a hand; "Snyders' good cups" (`p2/01:209-211`). Humming expected, absent (`p2/01:212-213`; `22:62-65`, K-1206-14).

### Ron Zanaty — as of Ep 8 / Scene 1 (the far end of the Snyder dock)

- **Location:** The far end of the Snyder dock, away from Page and the boats, "on his heels with his hands in his pockets", turned toward the fog where the Board launch went (`p2/01:220-225`).
  Not at the fire.
- **Emotional state:** Listening; his head "very slightly moving, the way a man's head moves when he is following a sound none of the rest of us can hear" (`p2/01:223-226`). "Ron does not want to be gone
  out to. He wants to be let listen" (`p2/01:228-229`).
- **Physical state:** Earphones in, "No music in them. There has never been music in them" (`p2/01:222-223`). Out on the dock "since seven" (Whitney).
- **Knowledge update:** Not shown learning anything. Not spoken to.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: Clay does not go out to him. Whitney: she reports him. Mrs. Zanaty: his mother is at the Snyders' stove.
- **Notes:** Silent on the page. His mother Mrs. Zanaty is on the Board's Dec 2 list (K-1202-03, K-1204-23); not remarked. The earphones carry nothing (`p2/01:222`; `06:79-84`).

### Fake Wittle — as of Ep 8 / Scene 1 (the kitchen, "Clay —")

- **Location:** In the Snyder kitchen; last on the page saying "Clay —" as Clay goes out to the dock after Rachel (`p2/01:357`). After that not stated. Not at the fire.
- **Emotional state:** Warm, rattled; "You okay. You're not okay. I'm not okay" (`p2/01:241-242`); "looked relieved, and then looked at the ceiling, where Rachel was, and stopped" (`p2/01:256-257`).
- **Physical state:** Lost "the boat keys ... I came in on the boat"; searches both coat pockets, back pockets, coat again; "did I ride over with Whitney?" (`p2/01:247-256`).
- **Knowledge update:** Not shown learning anything. "You got her home. Dev said" (`p2/01:241-242`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: hugs him from behind, "longer than you hold on to a man", stands "about four inches from my face" (`p2/01:235-245`). Whitney: rode over with her. Rachel: "Fake, who does not close his mouth on things, closed his mouth."
- **Notes:** "Arrives the way weather arrives" (`p2/01:235-236`); loses things, stands too close, both on the page. His father, Mr. Wittle, is not on the page.

### Mrs. Zanaty — as of Ep 8 / Scene 1 (the Snyder stove)

- **Location:** At the Snyders' stove, three loaves out on the board and a fourth in (`p2/01:174-176`). Her spoon stops when Rachel comes down and "did not start the spoon again" until Clay leaves (`p2/01:297-298`, `p2/01:325`,
  `p2/01:359`).
- **Emotional state:** Not stated; she "has fed half of South Cove out of kitchens that were not hers" (`p2/01:175-177`).
- **Physical state:** Sleeves up (`p2/01:174`). Oven runs hot on the left (`p2/01:179-180`).
- **Knowledge update:** Not shown learning anything. Says nothing on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the bread and the spoon. Ron: her son on the dock.
- **Notes:** The Board's list names her (K-1202-03). Bakes for other people's houses (Ep 2 continuity).

### Page Pinker — as of Ep 8 / Scene 2 (the last piling of the Snyder dock, noon)

- **Location:** On the Snyder dock "back to the last piling" with her eyes on the mouth of the cove, at nine and again at the walk's end, when "Page Pinker on the last piling lifted two fingers" (`p2/01:130-134`, `p2/02:405-406`).
- **Emotional state:** Watchful; "she saw me before I saw her" (`p2/01:133-134`).
- **Physical state:** Coat buttoned to the throat (`p2/01:132-133`).
- **Knowledge update:** Not shown learning anything. She tells Clay "She's up. She hasn't been down", "She walked last night" (`p2/01:141-159`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: two fingers, two back, "I did not ask her whose habit had put her on a dead boy's dock" (`p2/01:135-137`). Rachel: she guards the dock.
- **Notes:** "The Pinkers' only girl" (`p2/01:134`; `characters/supporting.md:58`). First time on the page. Stands where she can see the way in. Alone, not with the Board's launches.

### The two Board men — as of Ep 8 / Scene 1 (the grey launch)

- **Location:** In the stern of a grey Board launch backing off the end of the Snyder dock, then up the cove into the fog (`p2/01:113-119`).
- **Emotional state:** Silent; "not looking at the house they had come out of" (`p2/01:116-117`).
- **Physical state:** Grey coats, a leather folder between them (`p2/01:115-116`). Board canopy, "the engine note that costs money to make quiet" (`p2/01:114-115`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: one "looked at the dinghy, and at me in it, and looked away" (`p2/01:117-118`).
- **Notes:** Unnamed; not Pinkers on the page. CANON?-flagged (`p2/01:126`; Q97).

### Walk-ons — as of Ep 8

- **Location / notes:** The women of the Park in the Snyder kitchen, "finding where everything was kept and putting it somewhere better" (`p2/01:172-173`); the owners of eleven then fourteen boats on the Snyder
  dock, among them "a runabout I did not know" Clay ties to (`p2/01:105-107`, `p2/01:139-140`, `p2/02:403`). None carries state forward.

### Mentioned only: Pete Mart, Arcadia Snyder, Sophie Laswell (unnamed), Mr. Snyder, Mr. and Mrs. Brun, Kennedy's mother, Vance, the Board, the Junior Board

- **Pete Mart:** Not on the page. Clay "thought he had probably been here at dawn and gone again" (`p2/01:284-289`); "Pete's giving me room" (`p2/02:270`); Clay lays the fire as Pete taught him (`p2/03:41`) and banks it "the
  way Pete would have wanted" (`p2/03:296`); the first Sunday's legend is Pete's (`p2/03:100-103`). Gone since Fri Dec 6 (writer-side; FS-35). Unnoticed.
- **Arcadia Snyder:** Dead; body with the Board; "his sister" upstairs; Dev in his coat; named in narration only (`p2/01:81-82`, `p2/01:194-196`; `p2/03:112`). Nobody in the kitchen says his name (`p2/01:261-267`).
- **Sophie Laswell:** Not named, not mentioned except as "a name" from a drunk's story about "a girl in middle school who never came to parties" (`p2/04:142-148`); "the top of the hill" above South Cove not looked for
  (`p2/01:100-103`).
- **Mr. Snyder:** "her father's old canvas coat" (`p2/01:301`); no father on the page (Q15).
- **Mr. Brun (Clay's father):** the Bricks' rules, "when I was eleven" (`p2/02:65-70`); "false springs" (`p2/01:76`). Dead since May 2002. **Mrs. Brun:** her flour and thermos
  (`p2/03:228-229`). Dead since May 2002.
- **Kennedy's mother:** baked shortbread "this morning" for "a dead boy she had never met" (`p2/03:78-86`). Not on the page.
- **Vance:** "A boy from the Board had said *hours* to me on my own boat on the second" (`p2/02:252-253`; K-1202-03). Unnamed.
- **The Board / the Junior Board:** the folder (`p2/01:113-124`); "the Junior Board" has no Monday-morning meeting (`p2/02:244-250`). Not on the page.
- **Not on the page and not mentioned:** Hark, Eve Laswell, Van Buuren, Huron, Andrew, Graham, Evan, Shin, Ben, Mr. Wittle, Mr. Taylor, the Pinkers' launches on the water.

## Ep 9 — Mon Dec 9 (end of day; last scene 08-dec-09-the-artare-suite)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay and Lamar all day (scenes 1-4 and the list); the Rabbit Island man (scene 1), the Rock Cafe proprietor
(scene 2), the stick-boat man and the Bridgewater dock boy (the list, scene 3), and the other boats at the drive-in (scene 4) as walk-ons. Four named or grouped characters carry state. Rachel, Pete, Arcadia (dead), Whitney, Ron, Matt, Kennedy, Fake, Sophie and Hark are not on the page. Recorded as shown; nothing is projected into
Dec 10. Forward hints are Nov-2003 Clay's and are marked. **Clay now wears the ring** (`p2/08:135-158`; ruling 3, R-a).

### Clay Brun — as of Ep 9 / Scene 4 (the east room of the Artare Suite, Lamar asleep against him, about eleven and after)

- **Location:** The east room of the Artare Suite, in the bed under his mother's blue quilt, the blinds up on the lake, Lamar's face in his neck (`p2/08:196-204`). The bag with the folder is on the floor under the window of his own room across the landing, unopened (`p2/08:116-118`). The Fon Brun is not placed after the drive-in ("home, across the black lake, low,
  with nobody on it", `p2/08:37`); Lamar's own boat was last seen tied inside the dinghy on Dec 8 (`p2/03:190`) and is not mentioned Dec 9. The chart is on its nail (`p2/05:83`). The lamp in the Suite he moved back (`p2/08:95-96`).
- **Emotional state:** "Let it be the last good day for as long as it would hold, and it held until the light" (`p2/08:209-211`); "a girl having the best day of her life" is all he saw in fourteen hours (`p2/07:208-228`); glad to have gone and not able to make that one thing with the guilt (`p2/05:103-106`); "I do not know what I am flagging" (`p2/05:269-270`).
  He did not cry at the clasp (`p2/08:152`). Nov 2003: "I know what the next entry has in it. You do not" (`p2/08:215`).
- **Physical state:** Up since half past four (`p2/05:33`); about fourteen hours on the water and on foot by his own count (`p2/07:208`); fed (coffee at five, the balcony breakfast at nine, a late lunch, a thermos at the drive-in). Cold hands at the beach (hers; his coat round both, `p2/07:122-124`, `p2/07:256-257`). **The ring is on its chain on his chest under his shirt**
  (`p2/08:149-150`; "cold, and then it was not"). Not hurt. Not asleep.
- **Knowledge update:** see ledgers/knowledge.md, K-1209-00 to K-1209-33. New: nothing told him; his own readings of the Rock Cafe's back wall, its warm water, its tool marks, and Bridgewater's sand (K-1209-12, -13, -17, -20); Lamar's "sit on this side", "Don't sell the house", "Before —", "There." (K-1209-15, -23, -27, -31). Not known: that Pete is gone; where Lamar was Sat night or Sun; who killed Arcadia; what the girl in the name is;
  that the ring opens anything.
- **Pending decision:** The folder, unopened, chosen against in a dark room (`p2/08:118`, `p2/08:127-131`). The column of warm water with the line "not drawn" (`p2/06:140-143`). The column under *why this house* now holds "Stay in it" (`p2/07:189-192`). The column of her small sentences has "there" (`p2/08:187-190`). Rachel's case still shelved: he "looked" and saw nothing
  (`p2/07:204-228`). He does not tell Lamar the tool marks (`p2/06:228-230`).
- **Plans:** None stated beyond sleeping in the Suite; Lamar's own "Nine. One more. Then home" (`p2/07:259`) is met. "Goodnight, brother. Sleep in the east room with us. It is warm" (`p2/08:220`).
- **Open with:** Lamar: slept in her named room with her for the first time; she watched the clasp and said "There."; the rest "is ours" (`p2/08:164-196`). Rachel: not seen; Lamar says she will not be at school (`p2/05:53-54`); he answers her last line "I looked" (`p2/07:204`). Pete: named once as the legend's teller (`p2/07:72`); not asked for.
  The Rabbit Island man: "Brun", two cups, a refill (`p2/05:185`, `p2/05:274-275`). The Rock Cafe man: says "Miss Artare" "and nothing to me" (`p2/06:155-157`). Graham Canova: recalled at the beach, "I did not think of Graham Canova once until I was writing this page" (`p2/07:88-89`).
- **Notes:** Nose to the thing once on the page, "let it through my nose once" at the Rabbit Island mat (`p2/05:181-183`); refused and named at the Rock ("I did not put my nose to it ... because she was watching me", `p2/06:131-138`); declined at the ring ("I did not put it to my nose", `p2/08:136`). Counts: nine places, nine boats, forty buoys, "six hundred words" (`p2/05:72`; `p2/08:28`;
  `p2/08:18`; `p2/07:36`). Opens every scene "Joel." (`p2/05:9`; `p2/06:7`; `p2/07:7`; `p2/08:7`); one restart per scene at most: "That was mood. Back down to the fact" (`p2/05:134`); the Rabbit Island burst stops on the page (`p2/05:208-214`); "Let me put it down plainer" (`p2/07:151-152`). Cusses once, as self-judgment: "That is the fucking pattern" (`p2/06:234`).
  "I am sorry. I have been doing so well" (`p2/07:150`). Flags and columns: the column of warm water, *the wall is what they built*, *the edge nobody built*, *stay in the house*, *there*. Does not sniff the ring (`p2/08:136`). His coat goes under them on the sand (`p2/07:122`) and round his shoulders after she shakes it out (`p2/07:256-257`); her hand is in its pocket on English Lane (`p2/06:58`).

### Lamar Artare — as of Ep 9 / Scene 4 (the Artare Suite bed, asleep, her face in his neck)

- **Location:** The Artare Suite, the east room, "the room they made her", in the bed under the blue quilt with Clay, her face in his neck over the ring (`p2/08:196-204`). Where her own boat is: not placed (tied inside the dinghy at the Brun dock on Dec 8, `p2/03:190`; she rode in the Fon Brun all day).
- **Emotional state:** As Clay sees it: happy, present, "a girl having the best day of her life" (`p2/07:216`); finishing every sentence (`p2/05:259-267`; `p2/07:180-182`) except the one at the Suite door, "Before —" (`p2/08:61-63`); her face "did not do anything" at the clasp (`p2/08:171-175`). "She looked at all of it ... slowly" (`p2/05:220-225`). Looks "at home long after there was nothing to see"
  (`p2/07:243-248`). Nothing is shown of what she feels about any of it.
- **Physical state:** Up before four (`p2/06:26`; `p2/05:78-80`); cold hands at the beach, hood up (`p2/07:121-123`, `p2/07:168-169`); drank coffee and ate bread she tore (`p2/05:248`; `p2/07:33`); hands in her lap on the bed's edge at the clasp (`p2/08:169-170`); sleeps "the real one, heavy on the exhale" (`p2/08:200-201`). Not hurt.
- **Knowledge update:** Not shown learning anything. Does and says K-1209-02, -03, -07, -10, -15, -16, -21, -23, -25, -27, -31. Watches the ring go on (K-1209-30). She knows the Rock Cafe by name and is known there (K-1209-14).
- **Pending decision:** None stated. "Nine. One more. Then home" is done (`p2/07:259`). She said "One night. Before —" and did not finish it (`p2/08:61-63`).
- **Plans:** None stated.
- **Open with:** Clay: slept first in "the room they made me", said "There" at the clasp, held his hand on the stairs "one at a time" while he took two (`p2/08:41`); coat round his shoulders on the sand (`p2/07:256-257`); "When you come here without me, sit on this side" (`p2/06:183-184`); "Don't sell the house" (`p2/07:166-182`). The Rock Cafe man: "Miss Artare" (`p2/06:155-157`); she leaves "a bill ... that would have bought the table"
  (`p2/06:207-209`). The Rabbit Island man: ties the boat, hand on the ring, up the dock "ahead of me into the light" (`p2/05:174-177`); he does not call her by name on the page.
- **Notes:** Her hand flat on things all day: the Rabbit Island ring (`p2/05:176`), the Five Points door ring (`p2/06:18-19`), the Rock Cafe wall (`p2/06:162-168`), the glasshouse glass (`p2/07:23-24`); Clay lists them. Pays everywhere (`p2/06:204-211`). Always has a plan and acts as if events just happen: the breakfast before four, the nine in her head, the chart left on its nail (`p2/05:66-87`). Takes the stairs "one at a time" (`p2/08:41`); does the sheets "corner by corner"
  (`p2/08:100`; K-1203-17; K-1208-29). Eats bread she tore (`p2/07:33`). Ties the boat herself and "wanted to" (`p2/05:174`). Stands in the cabin doorway with a mug "where she stands" (`p2/05:119`). The "eighteen" tell is not on the page; she is not asked her age. Not stated: her clothes beyond a coat and a hood.

### The Rabbit Island man — as of Ep 9 / Scene 1 (the dock end, refilling the coffee)

- **Location:** Rabbit Island, the nameless building and the one dock, off Tuxedo's shore (`p2/05:158-170`), after he fills Clay and Lamar at the dock's end and goes back up (`p2/05:274-276`).
- **Emotional state:** Not shown; silent but for "Brun." "I have thought about that man more than he would believe" (`p2/05:188-189`, Clay).
- **Physical state:** Not described beyond "a man I have known the face of since I was eight and never once the name of" (`p2/05:180-181`). The window lit "at five" (`p2/05:166-170`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated; he keeps the light on "every morning".
- **Open with:** Clay: calls him "Brun", never "Mr." (`p2/05:185-188`). Lamar: puts two cups down without being asked and does not speak to her on the page.
- **Notes:** Unnamed; "he is the only adult on the water who never did [say *Mr.*], before or after" (`p2/05:187-188`). Coffee, bacon fat, woodsmoke (`p2/05:181-184`). Six stools, a stove, a counter (`p2/05:179-180`).

### The Rock Cafe proprietor — as of Ep 9 / Scene 2 (behind the counter, the table left with a bill under the cup)

- **Location:** The Rock Cafe, English Lane, English Rock: a room "the width of a boathouse" with the living rock for a back wall; fills the pot from the iron pipe (`p2/06:70-120`).
- **Emotional state:** Not shown. He says "Miss Artare" and "nothing to me"; he "did not say anything" when she leaves the bill (`p2/06:155-157`, `p2/06:209-211`).
- **Physical state:** Not described.
- **Knowledge update:** Not shown learning anything; he knows her name and, by implication, her (`p2/06:155-158`; CANON?, Q134).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Lamar: "Miss Artare"; "He's been here a long time" (`p2/06:155`, `p2/06:209`). Clay: nothing said to him.
- **Notes:** Unnamed. Runs the place; Clay's father brought Clay at twelve (`p2/06:122-123`). Clay "has thought about" the silence (`p2/06:156-157`).

### Walk-ons — as of Ep 9

- **Location / notes:** The stick-boat man who poles from the stern, "an hour" round Five Points (`p2/07:29-32`); the Bridgewater dock boy "I did not know", who looks at the Fon Brun and then at Clay "and then went back inside" (`p2/07:118-120`); the people in the eight other boats in the drive-in lagoon, not seen (`p2/08:28`). None carries state forward.

### Mentioned only: Rachel Snyder, Pete Mart, Arcadia Snyder, Graham Canova, Mr. and Mrs. Brun, the grandmother, the Zirconia boy, the Board

- **Rachel Snyder:** "Rachel is not going to be at school" (Lamar, `p2/05:53-54`); "his sister had walked me two miles on red brick the morning before and laid her whole case down" (`p2/05:98-100`); her last-stair line recalled and answered (`p2/07:200-204`). Not on the page.
- **Pete Mart:** "Pete's legend says the whole place is man-made" (`p2/07:72-73`). Gone since Fri Dec 6 (writer-side; FS-35). Unnoticed: nobody asks for him all day.
- **Arcadia Snyder:** "A boy was dead a day and a half" (`p2/05:98`). Dead; the Board has him.
- **Graham Canova:** "a boy from Bridgewater" and "*Mine have been across the water watching you for a hundred years*" (`p2/07:50-54`; `08:135-137`). Not on the page.
- **Mr. Brun (Clay's father):** brought Clay to the Rock Cafe at twelve (`p2/06:122-123`); "built her to take water into the lower hull" (`p2/05:112-114`); the chart "My father's chart" (`p2/05:83`); the Suite's index card (`p2/08:59-61`); "the way my father said it when a stone sat true" (`p2/08:181-182`). Dead since May 2002. **Mrs. Brun:** the fig preserve "from the back of the pantry" (`p2/06:28-29`); the good quilt, the blue one
  (`p2/08:85-86`); the clasp "every morning for twenty years" (`p2/08:146-147`; Q144); "the way my mother said it over a finished seam" (`p2/08:181`). Dead since May 2002. **Clay's grandmother:** slept in the east room at Christmas (`p2/08:73-75`).
- **The Zirconia boy:** the source of the train rumour, "if a Zirconia boy was to be believed" (`p2/05:126-127`; `13:111-114`).
- **The Board:** "Board launches somewhere; men in grey on docks" (`p2/05:124-126`). Not on the page.
- **Not on the page and not mentioned:** Whitney, Ron, Matt, Kennedy, Fake, Dev, Sophie, Hark, Eve Laswell, Van Buuren (but "a hand I know", `p2/08:125-126`), Huron, Vance, Andrew, Evan, Shin, Ben, Mr. Wittle, the Pinkers, Page Pinker, Mr. Snyder.

## Ep 10 — Tue Dec 10 (end of day; last scene 12-dec-10-the-count)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/09` to `p2/12`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay and Lamar all day; Matt, Kennedy, Fake, Whitney, Ron, Rachel (the eight; scenes 1-4, Kennedy and Fake gone by scene 3); Page Pinker and two brothers (scenes 1, 2, 4); Mr. Smith (scenes 1, 2, silent); Mr. and Mrs. Votolato (scene 3); Mr. Wittle (scene 3); a nurse (scene 3); Huron by telephone (scene 4, four words in, "yes sir" out). Twelve character blocks carry state; walk-ons are grouped. Recorded as shown; nothing is projected into Dec 11. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring all day (second night). Q10.1 (a), Q10.2 both, Q10.3 (a), Q10.4 (a) are taken.

### Clay Brun — as of Ep 10 / Scene 4 (the east room of the Artare Suite, in his clothes under the quilt, Lamar asleep against him, after midnight)

- **Location:** The east room of the Artare Suite, in the bed under his mother's quilt (not turned down: "we got under it in our clothes"), the lake "black in the window", Lamar's face in his neck over the ring (`p2/12:232-239`). The bag and the folder are on the floor of his own room across the landing, unopened; he did not look left at the door (`p2/12:227-231`). The Fon Brun is at the dock (`p2/12:205`, not re-placed after the landing). His coat: last placed folded under Fake's head (`p2/10:154-157`); not placed after.
- **Emotional state:** "I had not counted my best friend" (`p2/12:116-117`); "That is the fucking arithmetic" (`p2/12:119`); the story he could tell himself has stopped holding ("Everything below the line, I could not", `p2/12:270`); the register fails on the page twice and he counts instead (`p2/09:112-118`; `p2/10:183-187`; `p2/11:65-73`). "I did not have the sentence and I did not reach for it" (`p2/12:212-214`). He hates that his theory holds (`p2/09:159-160`). Of Monday: "I did not think of Pete Mart once ... I cannot find him in it" (`p2/12:83-87`). "Fake, you —" never finished (`p2/10:244-251`).
- **Physical state:** Up since ten past seven (woke at the engine, `p2/09:26-38`); awake and up all day; coffee and eggs made and not eaten (`p2/09:138-144`); no food noted after. **Fake's blood** dried brown to the wrist, washed by Lamar at the sink, still "in the creases of my knuckles where the sink had not got it" (`p2/11:46-63`; `p2/12:211-212`). Knelt on a dock; no injury. **The ring is on its chain on his chest under his shirt** (`p2/09:32-38`; `p2/12:210`, `p2/12:234`). He does not sleep (`p2/12:236-239`). Frost on the grass at seven.
- **Knowledge update:** see ledgers/knowledge.md, K-1210-00 to K-1210-35. New: Mrs. Smith is dead, found at five (Matt); Fake and Kennedy shot and alive (saw it; nurse; Rachel); Pete not seen since Friday (Rachel, Ron, his own count, the Mart house); Wittle says *unprecedented* (second Board man). Not known: whom the shot was for, who shot, who took Pete, what Wittle's look meant, what Lamar knows.
- **Pending decision:** The folder unopened "on the worst day of the month any more than on the best one" (`p2/12:227-229`). The question *where did she learn it*, on the page without a flag, and the flag *eleven* under it (`p2/09:133-134`; `p2/11:75-76`). *He did not ask who* under *the Board* (`p2/11:148-150`). *Mr. Smith does not look*, "moving it. I do not know where to" (`p2/09:236-237`). Huron's search; Page's word to the Board; Fake's bed; Matt's house; Rachel's two losses; Wittle's "Go home" broken.
- **Plans:** None stated. "Turn the page slowly. I did not get to." (`p2/12:272`).
- **Open with:** Lamar: asleep against him "almost at once, as if the day had cost her something too" (`p2/12:233-236`); every hour of her accounted for. Rachel: taken to South Cove by Page (`p2/12:204`). Matt: the Smith house with Whitney and Ron. Huron: "yes sir" and a click (`p2/12:177`). Wittle: "the Board will be saying so tonight" (`p2/11:183-184`). Pete: nobody has him.
- **Notes:** Nose to the thing: **refused twice and the refusal named** (`p2/09:219-223` "I did not let it through my nose on purpose, Joel, I breathed through my mouth like a boy"; `p2/11:32-34` "I did not let it through my nose. I am telling you I noticed it. I am telling you I turned my face from it"). No "to my nose, once" this day (sheet; Q152). Counts: eight of us; eleven things; eleven minutes; four days; nine places; "Four of us, and then five, and I did not count the sixth" (`p2/12:79-81`). Opens every scene "Joel." (`p2/09:9`; `p2/10:7`; `p2/11:7`; `p2/12:7`); restart moves: "And it did not hold" (`p2/09:112`); "I am going to do this one in short lines" (`p2/10:9`). Cusses once, as self-judgment (`p2/12:119`). "I am sorry": none. Flags: *adults with chairs. Still holding*; *Mr. Smith does not look*; *eleven*; *he did not ask who*; the question *without a flag*. Does the thing Fake would do: puts his arms round Matt (`p2/09:72-75`). The President's chair: "that is what the chair at the end of the table is for" (`p2/11:86-87`). Draws a line across the page (`p2/12:9-10`, `p2/12:256-270`).

### Lamar Artare — as of Ep 10 / Scene 4 (the east room, asleep, her face in his neck over the ring)

- **Location:** The Artare Suite, the east room, under the blue quilt in her clothes with Clay, her face in his neck over the ring (`p2/12:232-236`). She drove the Fon Brun to and from the Smith house and home from the hospital water (`p2/09:175-181`; `p2/12:205-210`). Her own boat is not mentioned Dec 10 (last placed tied inside the dinghy at the Brun dock Dec 8, `p2/03:190`; she is not on the page in it Dec 9 or 10).
- **Emotional state:** As Clay sees it: composed; steady; the still thing; "composed and useful and kind" (`p2/11:231-233`). Her face with Matt's hands in hers: not described. A voice he "did not know she had" with the Pinkers (`p2/10:163-164`). Her sleep "as if the day had cost her something too" (`p2/12:234-236`). Nothing is shown of what she feels about any of it.
- **Physical state:** Up before Clay at ten past seven (`p2/09:40`), the quilt round her, at the window; "in my shirt" for the eggs (`p2/09:142`); standing, then kneeling, on the dock for Fake and Kennedy (`p2/10:154-169`); washed Clay's hands at the sink (`p2/11:60-63`). Drove all day (`p2/12:210`). Not hurt; no injury or blood on her is noted. Sleeps "the real one, almost at once" (`p2/12:233-234`).
- **Knowledge update:** Not shown learning anything. Does and says K-1210-03, -05, -13, -17, -19, -23, -33, -34. She knew the engine at once ("It's Matt"). She is not shown reacting when Rachel asks "Where's Pete?" (`p2/11:254-264`).
- **Pending decision:** None stated. She has not been asked anything on the page.
- **Plans:** None stated.
- **Open with:** Clay: held in the east room all night; "every hour of her accounted for" (`p2/12:251-252`). Matt: held both hands at the dock (`p2/09:89-95`). Fake: her coat strip and pressure on his chest (`p2/10:154-169`). Kennedy: "Look at me, Kennedy. You're going to be fine." (`p2/10:171-175`). Mr. Wittle: one short look at her (`p2/11:178`). Rachel: did not look at her at the Smith house (`p2/09:267-268`).
- **Notes:** Her small sentence of the day: *It's Matt* (`p2/09:44`; `p2/12:218-219`). Ties a line "properly" (`p2/09:88-89`). Drives: "Lamar drove. I want that on the page." (`p2/09:177-179`). Takes the stairs "her one and me two" (`p2/12:225`). Does the sheets (`p2/12:232`). Always has a plan and acts as if events just happen: coffee on "before we were up the bank" (`p2/09:138`); the chair for Whitney, water for Matt, the sink (`p2/11:56-63`). Standing, not kneeling, when she takes the coat (`p2/10:154`). Never in the building before and knows where the sink is (`p2/11:56-58`). Eats nothing noted (eggs she does not eat, `p2/09:142-144`). The "eighteen" tell is not on the page.

### Matt Smith — as of Ep 10 / Scene 4 (the bench, then home to the Smith house with Whitney and Ron)

- **Location:** The Smith house at midnight, with Whitney and Ron "who would not let him go alone" (`p2/12:203-204`); his father in the chair by the window when he left (`p2/10:30-31`); his mother taken by the medical launch earlier (`p2/10:28`). His boat: tied at the Brun dock at ten past seven with the engine running (`p2/09:50-55`), run back "for her" (Rachel) by someone unnamed (`p2/09:265-267`), at the Smith dock at dusk (`p2/10:111`); not placed after.
- **Emotional state:** Level and warm at seven: "My mother." "They found her at five ... I didn't know where else to go" (`p2/09:81-83`); "his face did the thing it had not done for me" when Lamar takes his hands (`p2/09:92-93`); "isn't he with —" and stops (`p2/12:24-26`); "He'd have been the first one up the bank" (`p2/12:191-193`). Clay: "I am going to leave his face alone" (`p2/09:95`). Looks at the water "like his father" (`p2/10:199-202`).
- **Physical state:** In the fleece and shorts of Sunday, bald head bare, in frost, "as warm as a stove" and not shivering (`p2/09:53-58`, `p2/09:75-79`); still in shorts at dusk and in the corridor (`p2/10:30`; `p2/11:44`). Came to the hospital on the launch "because nobody could make him stay on his own dock" (`p2/11:44-46`). Not hurt.
- **Knowledge update:** Mrs. Smith is dead (his own telling). Fake and Kennedy hurt (saw it). Pete missing (the corridor, K-1210-25, -32). Not known: who shot; where Pete is.
- **Pending decision:** None stated.
- **Plans:** None stated beyond going home.
- **Open with:** Clay: held him on the bank, "Here. Here's where." (`p2/09:85`). Kennedy: his arm round her on the boards, her face in his shoulder (`p2/10:198-200`). Fake: stood four inches from his face all morning and Matt "let him do" it (`p2/09:253-254`). Lamar: held both his hands. Rachel: held him and said something into his shoulder "that made him nod" (`p2/09:268-270`). His father: in the window, not looking.
- **Notes:** Cold tolerance (`characters/matt-smith.md:13-16`): shorts, bald head bare, frost, warm. His boat: inboard, "run hard", no light (`p2/09:19-23`; Ep 8 `p2/03:46-47`). Drives hard (`p2/09:21-24`).

### Kennedy Votolato — as of Ep 10 / Scene 3 (the hospital doors, leaving with both parents, about seven)

- **Location:** Walking out of the hospital doors with her mother on one side and her father on the other, "home, before midnight" (`p2/11:141-146`; ruling 12). Home by about seven on the sheet's reckoning; the prose has only "home, before midnight". Her own boat is at the Smith dock (`p2/10:111-112`).
- **Emotional state:** "I'm fine" (`p2/11:117`); "He stepped. He stepped. He stepped in front of me." said over and over until Lamar's "Look at me" (`p2/10:141-143`, `p2/10:175-177`); her face "the color of the corridor" (`p2/11:111-112`); looked back at the dock once, "at the place on the boards where Fake had been" (`p2/10:232-233`) and back at the others once from the doors (`p2/11:143-145`). Her parents "had noticed" (`p2/11:128-130`).
- **Physical state:** **Wound: the outside of her right arm above the elbow, through and out, light** (`p2/10:139-141`, `p2/10:171-173`; Rachel: "Through and through. The outside of the arm. Eleven stitches." `p2/11:114-115`). Left hand clamped over the arm on the dock; Lamar's strip round it above the wound; arm out of the coat sleeve (`p2/10:167-169`). Arm in a sling at 6:45 (`p2/11:110-111`). Walked onto the launch and out on her own feet. **Hair not in her mouth all day**, noted three times (`p2/09:246-248`; `p2/10:231-232`; `p2/11:143-144`). Not hospitalized: treated and released within two hours (ruling 12).
- **Knowledge update:** Not shown learning anything beyond what she saw (Fake stepping, her own wound).
- **Pending decision:** None stated.
- **Plans:** Home with her parents. Nothing on the page of English Lane (Dec 11 is not projected).
- **Open with:** Fake: stepped in front of her; she looked back at where he fell. Lamar: bound her arm. Rachel: with her through the stitches. Matt: his arm round her. Her father: the nod across the Board's table on Thursday, now again; "He did not ask what had happened. He did not ask who." (`p2/11:132-146`). Matt: at eight she put both arms round his middle and "did not say anything about her parents noticing" (`p2/09:246-249`).
- **Notes:** Her line "I have to be home before my parents notice I am gone" (`02:338`; `p2/03:149`) is paid: "they had noticed, and ... it had taken a bullet" (`p2/11:128-130`). Hair-chewing: absent all day, on purpose of the prose. Walks onto the boat instead of being carried (`p2/10:229`). Arrives alone at eight in a boat Clay did not know (`p2/09:246-247`).

### Fake Wittle — as of Ep 10 / Scene 3 (the hospital, behind a door, asleep)

- **Location:** A room off the milk-colored corridor of the hospital, "behind a door", asleep (`p2/11:229-231`). His father sat with him twenty minutes at about seven (`p2/11:154-166`). His own boat: not placed; he came to the Smith house in a borrowed one (`p2/09:251-253`).
- **Emotional state:** Last words on the page: "Clay. I think I dropped —" (`p2/10:127-131`) and, on the board, "Clay, where's my —" (`p2/10:225-227`). Not seen after the board; "My son tells me you kept your hand on him" is Mr. Wittle's report of what Fake said (`p2/11:174`). Nothing of his feeling is on the page.
- **Physical state:** **Wound: high on the right side of the chest, in and out; "A lung. A great deal of blood. They had him. He was going to live. He was not going to be getting out of a bed for some time, and when he did he was not going to be the same shape for a while"** (the nurse, `p2/11:92-96`; on the dock "one hand on his own chest, high, on the right, and the hand was red", `p2/10:122-125`). Went down at the shots; eyes open; talking; Clay's hand over his on the wound, Clay's coat folded under his head, a blanket from the chest down (`p2/10:118-169`). Taken first onto the board (`p2/10:220`). Lost his own keys "again or still" that morning (`p2/09:251-252`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated on the page. "where's my —" unfinished.
- **Plans:** None.
- **Open with:** His father: twenty minutes behind the door. Kennedy: he stepped in front of her. Clay: his hand on his chest; "Fake, you —". Lamar: the pressure and the blanket. Whitney: held his free hand and talked low (`p2/10:212-216`). The nurse: "Then who is with him" (`p2/11:85-86`).
- **Notes:** Stands too close: four inches from Matt all morning, four inches from Kennedy's shoulder at the dock, (`p2/09:252-254`; `p2/10:38-43`; the mechanism of the sacrifice: "Fake knew where the edge of Kennedy was", `p2/10:81`). Loses things: keys, "his lighter and his hat and his dock" (`p2/10:76-78`), and, at the end, "I think I dropped —" (Clay: "I do not know what he was going to say he dropped", `p2/10:135-136`). Hugs: Matt "the whole length of him" (`p2/09:252-253`). Knew where the edge of another person was, once.

### Rachel Snyder — as of Ep 10 / Scene 4 (South Cove, taken home by Page Pinker at midnight)

- **Location:** On the water to South Cove with Page Pinker, "who asked for it" (`p2/12:204`); arrives about midnight or after, not on the page. Her brother's body: "still wherever they take everybody" (`p2/09:272-273`). Her father's canvas coat on (`p2/09:267`; `p2/11:252-253`). Matt's boat was run back from the Brun dock for her (`p2/09:265-267`).
- **Emotional state:** Does not look at Clay or Lamar at the Smith house; holds Matt (`p2/09:267-270`); on the dock with Kennedy "already there with both hands on her" (`p2/10:138-139`); asks: "Where's Pete?" then "Where is Pete." "the sound a thing makes when it goes through a floor" (`p2/11:257-264`); walks the corridor three hours, one flat line each pass (`p2/12:124-158`); stops in front of Clay "waiting for the word I was allowed" and says "Okay" "for the third time in three days" (`p2/12:152-158`; Q151 item 4). "She did not cry. She had cried for six hours on Saturday night" (`p2/12:129-130`).
- **Physical state:** Arms crossed, her father's canvas coat (`p2/09:266-267`); walked the corridor "for three hours the way she walks a bench, end to end" (`p2/11:250-253`). With Kennedy through the stitches at the hospital (`p2/11:40-42`). Not hurt.
- **Knowledge update:** Pete is missing and has been since Friday (her own count, `p2/12:63-69`, `p2/12:138-150`). Not shown learning anything of Lamar.
- **Pending decision:** Two losses. "I *told* Clay he was giving me room" (`p2/12:150`): her own cover is the thing she cannot let go.
- **Plans:** None stated.
- **Open with:** Clay: "She looked at me the way she had looked at me on the last brick, waiting for the word I was allowed, and I did not have it then either" (`p2/12:155-157`). Page: asked to take her home. Matt: held at the Smith house. Kennedy: held on the dock and in the corridor. Lamar: not looked at all day.
- **Notes:** Cannot sit still: walks (`p2/11:250-254`; `p2/12:131-136`). Does not ask whether she is allowed: goes through Kennedy's door (`p2/11:40-42`). Counts: looks at them "all of them, the way she had looked around her kitchen on Sunday, counting" (`p2/11:253-254`). The one who asks (`p2/11:257`). Sleepwalking: not on the page.

### Whitney Taylor — as of Ep 10 / Scene 4 (the Smith house, with Matt and Ron)

- **Location:** The Smith house with Matt and Ron "who would not let him go alone" (`p2/12:203-204`). She and Ron went to the Mart house in the Zanaty boat with a Pinker brother and "were back inside the hour" (`p2/12:167-170`).
- **Emotional state:** "He wasn't at the Smith house. I thought he was coming. I kept thinking he was coming and I'd look up." (`p2/12:28-29`). Put her face in her hands at "He's going to live" (`p2/11:100`). Not singing. "Talking to him low, the way she sings" on the dock (`p2/10:214-216`).
- **Physical state:** On her knees on the boards on Fake's other side with his free hand in both of hers (`p2/10:213-216`); took over the coffee at the Smith kitchen door "without a word" (`p2/09:258-260`). Not hurt.
- **Knowledge update:** Pete missing (the corridor; the Mart house). Not known: who took him.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Ron: his hand on the back of her neck at the news (`p2/11:100-102`). Fake: held his hand. Matt: stays with him. Clay: sent her to the Mart house.
- **Notes:** Lends a hand: the coffee, Fake's hand, a chair from Lamar (`p2/11:59`). Talks low "the way she sings" (`p2/10:214-215`). The Zanaty bread via Mrs. Zanaty (`p2/09:256-258`). Looks up for Pete (`p2/12:29`).

### Ron Zanaty — as of Ep 10 / Scene 4 (the Smith house, with Matt and Whitney; earphones out)

- **Location:** The Smith house with Matt and Whitney (`p2/12:203-204`); the Zanaty boat is his and Whitney's to the Mart house (`p2/12:167`). His earphones: last placed "held them in his fist" (`p2/12:37-38`); whether they are back in his ears is not stated.
- **Emotional state:** "In the kindest voice in the Park": "I haven't seen Pete since Friday." (`p2/12:38-40`). Counted the launch "Eleven" "to nobody" (`p2/10:211-212`). Put his hand on the back of Whitney's neck (`p2/11:100-101`). Stood with Page on the Smith dock, not talking (`p2/09:260-263`).
- **Physical state:** Not hurt; earphones **both out** in the corridor (`p2/12:31-38`).
- **Knowledge update:** Pete missing since Friday (he says it). Not known: who took him. His Dec 11 turn is not on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: his hand on her neck. Clay: sent him to the Mart house. Page Pinker: stood with her at the Smith dock.
- **Notes:** Earphones with nothing in them: "with his earphones in and nothing in them" (`p2/09:261-262`); Clay: "I have stopped telling you it is strange, because it is not, it is Ron" (`p2/09:262-263`); "dead earphones since the eighth" (`p2/12:35-36`; ruling 73; `06:80-83`). He takes both out to say Pete's name; Clay says he has "never once seen him take them out in company" (`p2/12:36-38`), against Ep 7's boathouse (`28:84-103`) where both come out and Clay hears the cord: Q149. Watches the water (`p2/09:262-263`). Counts (the launch).

### Mr. Smith — as of Ep 10 / Scene 2 (a chair by the window of the Smith house, back to the room, in the lit window)

- **Location:** The Smith house front room, in the chair by the window with the lake in it, "his father behind him in the lit window not looking" at dusk (`p2/09:225-231`; `p2/10:30-31`). His wife is under a sheet in the closed kitchen in the morning and gone with the medical launch by dusk (`p2/09:213-217`; `p2/10:28`).
- **Emotional state:** Not shown; "the not-looking was not about me. It was how the man was" (`p2/09:231-233`).
- **Physical state:** Seated, hands on his knees, back to the room (`p2/09:225-230`). Found his wife at five in the kitchen (`p2/09:81-82`).
- **Knowledge update:** Not shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: stays at the top of the bank with his father behind him. Clay: "He did not look at me on Tuesday either."
- **Notes:** Does not look: at Clay on Thursday (`17:132`, `17:328`) and not at Clay, Matt or the men in grey on Tuesday (`p2/09:228-231`). On the Board.

### Mr. Wittle (Stephen) — as of Ep 10 / Scene 3 (leaving the hospital by the Board's launch, about half past seven)

- **Location:** Left the hospital by the Board's launch after twenty minutes with Fake and a few words to Clay, about half past seven (`p2/11:166-218`; the hour is inferred from "seven" and the twenty minutes). Alive. Where he goes is not stated; "the Board will be saying so tonight" (`p2/11:183-184`).
- **Emotional state:** "Still and exact, a tall man in a dark coat who had never lost a key" (`p2/11:161-163`); "the voice from the table" (`p2/11:182`). He stands in front of Clay "Not the others. Me." (`p2/11:168-169`). Nothing of his feeling is shown.
- **Physical state:** Tall, dark coat; walked past the five "as though we were the furniture" (`p2/11:162-164`). Came by the Board's launch at seven (`p2/11:154-156`).
- **Knowledge update:** Not shown learning anything on the page beyond what Fake told him ("My son tells me you kept your hand on him").
- **Pending decision:** None stated.
- **Plans:** "The Board will be saying so tonight." (`p2/11:183-184`).
- **Open with:** Clay: "Mr. Brun." / "Sir." / "My son tells me you kept your hand on him." / "Lamar told me where to put it." Lamar: he gave her a short look (`p2/11:178`). Fake: twenty minutes. Clay's break of his rule: "I did not go home. You know I did not." (`p2/11:218`).
- **Notes:** Still, exact, "never lost a key" (`p2/11:161-163`; Ep 5 continuity). Says *unprecedented* "to me. In the voice from the table" (`p2/11:182-183`), "on purpose, as a thing he had decided" (`p2/11:198`). Restates the after-dark rule: "The water after dark is not the Machine's this week. I said that to you at a table and I am saying it to you here." (`p2/11:213-214`). Seen once in the building; Clay has known him all his life as Fake's father (`p2/11:156-160`). Ruling 51: the short look at Lamar is a plant.

### Mr. and Mrs. Votolato — as of Ep 10 / Scene 3 (leaving the hospital doors with Kennedy)

- **Location:** The hospital doors, then home with Kennedy (`p2/11:121-146`).
- **Emotional state:** Coats open, "their faces undone" (`p2/11:127-128`). Mr. Votolato "stood with his hands at his sides" a yard short of Kennedy (`p2/11:132-134`).
- **Physical state:** Not described beyond coats and faces.
- **Knowledge update:** Not shown learning anything on the page.
- **Pending decision:** None stated.
- **Plans:** "We're going home." (`p2/11:141`).
- **Open with:** Clay: the nod, "the nod he had given me across the Board's table on Thursday. A father's nod." (`p2/11:134-136`). Kennedy: her good shoulder, a hand on it.
- **Notes:** Mr. Votolato does not ask what happened or who (`p2/11:140-141`); Clay files it under *the Board* (`p2/11:148-150`). Mrs. Votolato reaches Kennedy first (`p2/11:132`). Writer-side Votolato is ETA (ruling 74's VOTOLATO box, Dec 17); not on the page.

### Page Pinker and two brothers (unnamed) — as of Ep 10 / Scene 4 (Page taking Rachel to South Cove; a brother at the Mart house)

- **Location:** Page: the water to South Cove with Rachel at midnight (`p2/12:203-204`). One brother went with Whitney and Ron to the Mart house (`p2/12:167-169`). The other: not placed after the dock (`p2/10:163-166`).
- **Emotional state:** Page on the piling "with her back to the house" (`p2/09:188-190`); came off it before Clay understood the engine was wrong (`p2/10:56-61`); fired four times (`p2/10:100-104`). Not shown after.
- **Physical state:** Armed; coat open on the dock (`p2/10:59`). Not hurt.
- **Knowledge update:** Told by Clay that Pete is missing, and "told the Board, I suppose" (`p2/12:184`). Not shown what she knew of the shooter.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Rachel: asked for Page to take her home (`p2/12:204`). Ron: stood with her on the Smith dock. Clay: told her.
- **Notes:** Page "understands engines the way Rachel does" (`p2/10:58-61`); stands on the end piling with her back to the house (`p2/09:188-190`; "the way she had stood on the Snyder dock two days before"). One of her four hit "something that was not water" (`p2/10:103-105`; FS-54). The Pinkers "hold the Park" and "had not been able to keep a woman alive in her own kitchen" (`p2/09:203-205`).

### Walk-ons — as of Ep 10

- **Location / notes:** The two men in grey at the Smith kitchen door (`p2/09:215-216`); the Board's launch crew and the medical launch's men (the launch with its light off at the Smith dock; later "two men in white" with a board, `p2/09:187-188`; `p2/10:218-219`); the woman in white (the nurse) who asks for Fake's family (`p2/11:80-87`); the Pinker brother's radio (`p2/10:164-166`); the men on the Park's docks at midnight who do not stop the Fon Brun (`p2/12:207-208`); the unnamed hands who run Matt's boat back to the Smith dock (`p2/09:265-267`). None carries state forward. **Huron** (by telephone, "yes sir", `p2/12:176-178`): at his house; off the page after the click.

### Mentioned only: Mrs. Smith, Pete Mart, Arcadia Snyder, Sophie Laswell, Mrs. Zanaty, Mr. Snyder, the Board, Fisher, Mr. and Mrs. Brun

- **Mrs. Smith:** Dead, found at five in the kitchen by her husband; Clay has known her all his life, "had put a plate in front of me on more Fridays than I could name" (`p2/09:148-150`); under a sheet, then taken by the medical launch (`p2/10:28`). Not on the page.
- **Pete Mart:** Missing since Fri Dec 6 (the page: "Four days", `p2/12:92`); the Mart house dark, boat not in the slip, Friday's coffee in the pot (`p2/12:167-173`); "the Captain" (`p2/12:57`, `p2/12:102`); lives alone, parents dead (`p2/12:98-108`; Q148). Not on the page.
- **Arcadia Snyder:** "A boy in a white shirt on a boathouse floor three nights before" (`p2/09:165-167`); left out of the count (ruling 53); his body "wherever they take everybody" (`p2/09:272-273`).
- **Sophie Laswell:** "the girl from the porch ... Sophie. On the spot, with the blanket" (`p2/11:188-207`). Named once. Not on the page.
- **Mrs. Zanaty:** "feeds the dead's houses" and had been up since five; the bread (`p2/09:256-258`).
- **Mr. Snyder:** the "father's canvas coat" Rachel wears (`p2/09:267`; Q15).
- **The Board / Fisher:** "Fisher in a dinner jacket over Arcadia" (`p2/11:188-190`); the Board's grey launch and its table (`p2/09:199-207`); no police (`p2/12:185-186`).
- **Mr. and Mrs. Brun:** the smell "in May, in my own house" (`p2/09:219-222`); his mother washing clay off him (`p2/11:62-63`).
- **Not on the page and not mentioned:** Hark, Eve Laswell, Van Buuren (but "the folder ... with her name on it", `p2/12:227-229`), Andrew, Vance, Evan, Shin, Ben, Graham, Dev, Mr. Taylor, Mrs. Taylor.

## Ep 11 — Wed Dec 11 (end of day; last scene 16-dec-11-the-room-over-the-canal)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/13` to `p2/16`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Kennedy, Matt, Ron and Whitney (scene 1; Whitney until she is killed); Evan, Graham, Ben Lee, Shin, Matt Aurthur, the freshmen and the forty along the wall (scenes 2-3); Dev (scenes 2-3, to the launch); Juztin Pinker (scene 3); Rachel (scene 4); Page Pinker a shape on the dock outside the kitchen window (scene 4), her brothers named in the boathouse. Lamar is not on the page. Thirteen character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 12. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring all day (third night). 11-A (A), 11-B (A), Q11.1 (a) to Q11.4 (a), Q11.5 (ruling 38), Q11.6 (a) and Q-W4 (a) are taken.

### Clay Brun — as of Ep 11 / Scene 4 (his own room over the canal, in his bed, boots off, clothes on, asleep, Rachel's hand closed on his wrist, grey in the window)

- **Location:** His own bed in the room over the canal where he grew up, "not the Suite" (he went left at the fork, `p2/16:131-139`); Rachel on top of the blankets facing him (`p2/16:141-145`). Whether he is under or on the blankets is not stated. His coat is over the back of his father's chair in the kitchen, Whitney's blood on it (`p2/16:120-124`, `p2/16:223-224`). The dinghy is in the slip at his dock with the Pinkers' launch (`p2/16:16-24`); Ron's earphones were last "in my fist in my pocket" at the boathouse (`p2/15:359-360`), i.e. in the coat now on the chair; not placed after. The folder and bag are on the floor of his own room (recalled `p2/16:207-210`: "in the back pocket of a bag, behind a chemistry book, with a grey rubber band around it"); the page does not place the bag in the room he now lies in, which is his own. The Fon Brun is at his dock "where she had left it" (`p2/16:21-22`).
- **Emotional state:** The story he could tell himself ended Dec 10 (`p2/12:270`); on the eleventh he "did the flags" on her for the first time and "hated it" (`p2/16:165-203`); "I did not have a where" (`p2/16:99`); "I am not drawing the line ... That is the eleventh" (`p2/15:182-186`); relief at the struck theory and shame at the relief (`p2/14:93-105`); "Where is she" in "the voice that arrives early, the one I do not trust" (`p2/15:313-316`); "I was wrong both times" (`p2/14:154-155`). He sets down Ron's *them* and the Pinker's sentence "the way you set down a thing too hot to hold" (`p2/15:310-313`). Nov 2003: "I fell asleep" (`p2/16:220`).
- **Physical state:** Woke grey before sunrise, about six (`p2/15:329`); awake and moving all day; Whitney's blood "drying on my sleeve" (`p2/14:293`) and on the coat; Ron's wound under his hand on English Lane (`p2/13:307-309`); no injury noted. **The ring is on its chain on his chest**, "warm all day" (`p2/14:298-299`), "moved once" at the door (`p2/15:113-115`). Boots taken off by Rachel (`p2/16:141-143`). He slept about six hours (`p2/16:231-233`; the sheet's "by about one" is not on the page). The coat is off him (`p2/16:120-123`). Last meal not noted.
- **Knowledge update:** see ledgers/knowledge.md, K-1211-00 to K-1211-45. New: Whitney dead and Ron wounded (saw); Ron "with them" since the summer (Ron); Mr. Wittle and Sam Lovato dead (Evan); Arcadia told Dev to trust only Clay (Dev); the door opened and the first room (saw); a Pinker says Lamar murdered Arcadia and the Pinkers stood down on Arcadia's order (Juztin); Lamar left at 4:45 a.m., unlit (Juztin; Rachel). Not known: who the three men were, what *them* is, where Lamar is, what the ring has to do with the door, where Sam Lovato fits, that Mr. Wittle was Sacred Society.
- **Pending decision:** The Pinker's sentence "where I keep the papers ... Not believed. Not refused. Kept" (`p2/16:205-210`). The column on Lamar, "I did not finish the column" (`p2/16:212`). The folder unopened. Fake does not know his father is dead (as Clay believes, `p2/16:224-226`). The door open with Evan at it (`p2/15:346-347`). Ron's words, unread and unshared. The standing order (boats with lights, two to a boat, `p2/14:148-153`). Huron's search; Pete. Whether to go looking for her (Rachel's hold).
- **Plans:** None stated that night beyond "I'm going home to find out which one I am" (`p2/15:362-364`). Nov 2003 sign-off: "I am going to go and look at what the column says in daylight." (`p2/16:263`).
- **Open with:** Rachel: her hand on his wrist, "you are not going anywhere, Clay Brun" (`p2/16:151-155`). Lamar: gone; "She'll come back to the house" (`p2/15:334-337`). Dev: "I don't know if I do" (`p2/14:233-234`); the launch. Evan: stays at the door. Juztin and the Pinkers: "Yes sir"; at his house. Kennedy, Matt: at the hospital with Ron. Fake: asleep; Clay did not go. Ron: "I've got you."
- **Notes:** Nose to the thing, Ep 1 form, **twice**: the Tuesday's smell on English Lane (`p2/13:189-195`) and "iron, and under it old oil and something warm" at the door (`p2/15:72-83`). Counts: the eighth to the eleventh in his socks (`p2/13:44-47`); eleven of us; eleven minutes (Kennedy's); eight hours; nine nights; nine days; four lines; a quarter to five; six hours of sleep. Opens every scene "Joel." (`p2/13:9`; `p2/14:7`; `p2/15:7`; `p2/16:7`); "Say it" three times (Vance, Evan, Juztin; `p2/14:57-62`, `p2/15:242`); restart moves: one per scene or none. Cusses once, as self-judgment (`p2/16:235`). "I am sorry": none; "I regret" once (`p2/15:268-269`). Flags: *the eleventh, gone before I woke* (beside the eighth); *they went up the passage*; *adults with chairs* struck; *I was wrong both times*; *not the Board, not his sister, not her father*; *oil, under the iron*; *she never asked*; *Rachel's hand on my wrist*. Hands in his pockets at the door (`p2/15:91-101`). The President of the Machine "being the chair" (`p2/14:24-26`, `p2/14:117-118`). Stands with his hands at his sides on the Lane (`p2/13:260-266`).

### Rachel Snyder — as of Ep 11 / Scene 4 (Clay's bed, on top of the blankets in her clothes, asleep, her hand closed on his wrist, grey in the window)

- **Location:** In Clay's bed in the room over the canal, on top of the blankets on the other side, facing him, her hand "still closed on" his wrist (`p2/16:141-145`, `p2/16:231-232`). Page is on the dock and her brothers in the boathouse (`p2/16:152-153`). Her father's canvas coat: taken off beside the boots, place not stated (`p2/16:142-143`). The cup of coffee she made and did not drink is on his mother's table (`p2/16:36-38`, `p2/16:107-109`).
- **Emotional state:** Afraid; "I am not losing one more person on that water tonight. I'm not. I can't." Her voice "did the thing, the first time, the only time" (`p2/16:113-116`). "That's what I've got, Clay. That's the whole thing I've got about Wednesday." (`p2/16:58-60`). She did not say *her* and Clay "saw her not say it" (`p2/16:50-52`). "It was the cruelest thing anyone said to me in December and she said it quietly" (`p2/16:107-109`).
- **Physical state:** Sat four hours at his table "with the lights on so you'd see them from the water" (`p2/16:47-50`); in clothes, boots off, no coat; asleep by light (`p2/16:231-232`). Cannot sit still but sat. Not hurt.
- **Knowledge update:** Whitney dead (Page, "At six", `p2/16:43`); Page told her "what her brother was going to tell you" before he went down (`p2/16:74-76`); Lamar left "at a quarter to five" in the dark with no light (Page's brother, via Page, `p2/16:108-111`); Arcadia dead; Pete gone (`p2/16:112-113`). Not shown: what she believes of Lamar ("I don't care what she did or didn't do"); that Ron said *them*.
- **Pending decision:** Hold him until it is light; "if you get up I'm getting up" (`p2/16:151-155`).
- **Plans:** "I'm going to hold on to you until it's light" (`p2/16:151`).
- **Open with:** Clay: she takes his coat off the way Lamar put it on (`p2/16:120-124`), takes his boots off, "Go to sleep" / "Then lie there. I don't care." (`p2/16:147-155`). Page: on the dock where she can see the way in. Dev: "the Snyder word" (*Okay*) is Rachel's (`p2/14:249-250`). Lamar: not named; "*her*" unsaid.
- **Notes:** Her father's canvas coat on (`p2/16:36`; Ep 10 `p2/09:267`). *Okay* as her word is Dev's observation (`p2/14:249-250`). Does not look away. Whitney's coffee on Sunday (`p2/16:56-60`; Ep 8). **Sleepwalking: not on the page** (held to Dec 12, ruling 59). Page Pinker's closeness carries her to the house (`bible/factions.md:289`).

### Whitney Taylor — as of Ep 11 / Scene 1 (dead, English Lane, the narrow place two hundred yards short of the English Rock passage; final state)

- **Location:** On her back on the shine of the stone, head in Matt's lap, eyes open, the thermoses on the fingers of her left hand (`p2/13:290-293`); taken after Ron, "a different way" (`p2/13:370-371`), by the launch crew or others; the page does not say where.
- **Emotional state:** Last on the page alive: singing, "the low thing with no words ... not for anyone" (`p2/13:207-209`); "Let's go up" (`p2/13:151`); "I don't want to do it alone and I don't want to go home yet, and neither does he" (`p2/13:155-157`).
- **Physical state:** Dead at about a quarter past four (`p2/14:124-125`); one flat sound; down "the way a coat slides off a chair" (`p2/13:231-238`). Clay did not look for the wound (`p2/13:295-297`).
- **Knowledge update:** None; dead.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Matt: her arm through his; "Matt was still holding her arm. He went down with it." (`p2/13:240`). Ron: not shown with her except "Not her." (`p2/13:334-335`). Clay: sets the thermoses "in a row" (`p2/13:293`).
- **Notes:** Coffee for forty out of four thermoses, "a hand on the back of a neck here and a shoulder there" (`p2/13:97-100`); a coat on Matt "because he had not thought to" (`p2/13:394`); the singing "does not go on a page" (`p2/13:392`). "That is the last day of her ... and the Park buried the rest" (`p2/13:397-398`). Her Godrick role is not on the page.

### Ron Zanaty — as of Ep 11 / Scene 1 (on a board on the medical launch from English Lane; the hospital by inference)

- **Location:** Taken from English Lane on a board by two men in white (`p2/13:366-368`); "at the hospital, through the side, alive at six; Kennedy and Matt with him" per the table (`p2/14:126-127`). The hospital's name and ward are not on the page.
- **Emotional state:** "I'm done. Tell them I'm done. Whoever you tell." (`p2/13:340`); eyes shut for the last of it, his hand on Clay's wrist (`p2/13:342-348`); "Not this. Not her." (`p2/13:334-335`).
- **Physical state:** Hit once by the second sound; down in the gutter, on his side then on his back (Kennedy turned him), breathing "with a catch in it"; blood going dark on the stone under him; Kennedy's hand and Clay's below the ribs (`p2/13:250-256`, `p2/13:299-309`). "Through the side" (`p2/14:126`). Earphones out on the stone, now in Clay's coat (`p2/13:254-255`, `p2/13:376-377`). Conscious through the last words.
- **Knowledge update:** Whitney dead: he "read" it from Clay's face (`p2/13:323-326`). He tells Clay what he was (K-1211-13).
- **Pending decision:** "Tell them I'm done." (`p2/13:340`).
- **Plans:** None stated.
- **Open with:** Clay: his hand on Clay's wrist; "I've got you" (`p2/13:321`). Kennedy: her hand over Clay's. Matt: "his eyes going past me to where Matt was and coming back" (`p2/13:316-317`). Whitney: "a girl he had loved since before he could say so" (Nov-2003 Clay, `p2/13:355-356`).
- **Notes:** Earphones: with nothing in them; "I had them in the whole time. I heard everything anybody said." (`p2/13:346-348`; FS-56). Goes at three men "with nothing in his hands and his earphones still in" (`p2/13:246-247`). "Ron was the one who counted" the launch's minutes (`p2/13:363-364`). Dead earphones since the eighth grade (ruling 73). Clay: "who allows everything, who says *mine too* and puts his mother to bed before he sneaks out" (`p2/13:244-245`; Q163).

### Kennedy Votolato — as of Ep 11 / Scene 1 (on the medical launch with Matt, to the hospital)

- **Location:** On the launch with Matt after Ron (`p2/13:373`); "with him" at the hospital per the table at about eight (`p2/14:126-127`).
- **Emotional state:** "I'm done waiting for people to notice me. I noticed him. That's what I've got." (`p2/13:130-132`). On English Lane: pulling Matt by the collar, then at Ron with her weight on the wound; "Clay. Here. Your hand here." (`p2/13:257-259`, `p2/13:305`).
- **Physical state:** Right arm in a sling under her coat, the sleeve pinned (ruling 12; the eleven stitches); "walked up the bank holding the arm against her like a thing she was carrying for someone else" (`p2/13:93-96`); one-handed. Her hair is out of her mouth, second day: "Her good hand came up, and went down again, because the hair was out of reach, or because she had decided" (`p2/13:130-132`). Not hurt again.
- **Knowledge update:** Whitney dead; Ron wounded (witnessed). Within reach of Ron's words (K-1211-13), not shown reacting. Fake: she sat an hour with him that morning (`p2/13:126-129`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: "Kennedy told him to" board the launch (`p2/13:373`); she stood beside him at the Bend, "and they stood there" (`p2/13:134-135`). Ron: her hand. Clay: her hand on his. Fake: "He asked for you. On the boat." (`p2/13:126`).
- **Notes:** "Told her parents she was going to school" (`p2/13:93-95`; her parents saw her shot on Dec 10, K-1210-20; Q162). "Walks like she is late" (`p2/13:199-200`). Learned the pressure "on a dock twenty-four hours before" from Lamar (`p2/13:301-303`). Counted the launch's eleven minutes (`p2/13:362-364`). Hair chewing: not on the page.

### Matt Smith — as of Ep 11 / Scene 1 (on the medical launch with Kennedy; Whitney's body behind him on English Lane)

- **Location:** On the launch to the hospital (`p2/13:373`), with Ron and Kennedy per the table (`p2/14:127`). Whitney's body is taken after, "a different way". His father is "in the chair by the window" at the Smith house (`p2/13:82-84`; not on the page).
- **Emotional state:** "Making a sound I will not write down" (`p2/13:287-288`); he looks at Whitney "the way he had looked at the water from the Smith bank" (`p2/13:159-160`). His mother died Dec 10; Whitney is dead the next afternoon.
- **Physical state:** Bareheaded and bald, in a coat Whitney put on him (`p2/13:92-93`); went down with Whitney's arm through his and held her; Kennedy pulled him by the collar (`p2/13:240`, `p2/13:257-259`). Not hurt; Whitney's blood on him is not stated.
- **Knowledge update:** Whitney dead (witnessed); Ron wounded.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: arm through his; her head in his lap. Kennedy: stood beside him at the Bend; told him to board. Clay: sets the thermoses down beside him.
- **Notes:** "Matt would not be in the Smith house with the Board's men in the kitchen" (`p2/13:82-83`). "Where Matt was, we were" (`p2/13:84`). Matt's cold tolerance and his father (K-1210-14; orphan).

### Dev Lavoie — as of Ep 11 / Scene 3 (the Flat Rock boathouse, stepping into the Pinkers' launch)

- **Location:** At the Flat Rock boathouse, getting into the Pinkers' launch coming round the point with no light (`p2/15:350-352`, `p2/15:368-369`). How she came across the lake and where her own boat is are not stated; where the launch takes her is not on the page.
- **Emotional state:** "She did not cry and she did not sit" (`p2/14:205-206`); "I don't know if I do [trust only Clay]" (`p2/14:233-234`); "I don't know if that's a good thing, Clay. I think he thought it was." (`p2/15:368-370`). Said one thing under the mountain: "He'd have wanted to see this." (`p2/15:216-218`).
- **Physical state:** In Arcadia's sister's coat "too big for her with the collar up" (`p2/14:170-172`); hands came out of the pockets "empty" (`p2/14:232-233`); "Arcadia's sister's coat ... she was not going to take it off for the Board or for anybody" (`p2/14:249-253`). Walked the corridor with the eleven, six feet from Juztin when he spoke (`p2/15:265-268`).
- **Knowledge update:** Whitney dead; Clay did not ask if it was true (she asked). She has heard Juztin say Lamar murdered Arcadia and that the Pinkers watched. Not shown what she believes.
- **Pending decision:** Whether she trusts Clay (open on her own words).
- **Plans:** None stated.
- **Open with:** Clay: gave him Arcadia's instruction; "You didn't ask him if it was true." Arcadia: "He'd have wanted to see this." Rachel: "Everybody says you're hers"; "the Snyder word" (`p2/14:249`).
- **Notes:** Says less than Arcadia did (`p2/14:173-174`); sentences "rehearsed across a lake" (`p2/14:207-209`). The first girl ever down the basement stairs during the table (`p2/14:189-191`). The only person not Machine to walk the corridor, Clay "that I know of" (`p2/15:24-26`). "Superintendent's daughter" (`p2/14:183`).

### Juztin Pinker — as of Ep 11 / Scene 3 (the Flat Rock boathouse; then behind Clay's dinghy up the Limerock at eleven in the Pinkers' launch)

- **Location:** In the Pinkers' launch coming round the point with no light (`p2/15:350-351`), and "behind" the dinghy up the Limerock at eleven (`p2/16:16-17`). Whether he is at Clay's house or on the dock is not stated; Page is on the dock and "her brothers are in the boathouse" (`p2/16:152-153`).
- **Emotional state:** Flat: "The flat voice the Pinkers have for a thing they have decided to say" (`p2/15:260-261`); his face "did not do anything" at the open door (`p2/15:234-236`); "like weather" (`p2/15:322-323`). Did not look away (`p2/15:278`).
- **Physical state:** "A man with a gun under his coat," boots; came a quarter mile down the corridor unheard (`p2/15:226-230`). Stands "the way Page stands, where he can see every way in" (`p2/15:232-234`).
- **Knowledge update:** Told Clay what the Pinkers saw (K-1211-33). Knows the 4:45 sighting and "I do [know whose]" (`p2/15:325-326`). Took an order from a boy: "Yes sir" (`p2/15:339-341`).
- **Pending decision:** Coming to Clay's house "all of you the Board can spare" (`p2/15:334-335`).
- **Plans:** Stay with Clay; the Board has the Pinkers on the Park (`p2/15:326-327`).
- **Open with:** Clay: "Say it." / "I really don't know how to tell you ..." Page: his sister. Dev: stood six feet from her. Huron: "Yes sir" "the way Huron says it".
- **Notes:** "The oldest of them" (`p2/15:232`). "I don't know what *it* is, Clay." (`p2/15:279-280`). The ring and way-down lines are cut (ruling 59); "somebody told me a long time ago" is not on the page. He said the sentence "in front of the Machine ... on purpose" (`p2/15:244-246`).

### Page Pinker and her brothers — as of Ep 11 / Scene 4 (Page on Clay's dock where she can see the way in; brothers in the boathouse)

- **Location:** Page: on Clay's dock behind Rachel's window, "where she had put herself to see the way in" (`p2/16:38-39`, `p2/16:152`). Her brothers: in Clay's boathouse (`p2/16:152-153`; the page does not show them). Juztin is among "her brothers" only by inference.
- **Emotional state:** Not shown. Told Rachel at six (`p2/16:43`); told Evan at the Flat Rock boathouse at six about Mr. Wittle (`p2/14:71`): "she didn't say".
- **Physical state:** Armed (Ep 10). Not described.
- **Knowledge update:** Mr. Wittle and Sam Lovato dead (via the Board); Whitney dead; what Juztin would say to Clay before he went down (`p2/16:74-76`); the 4:45 sighting ("Page's brother told Page", `p2/16:109`).
- **Pending decision:** None stated.
- **Plans:** Stay on the dock through the night (`p2/16:152`).
- **Open with:** Rachel: brought her to Clay's house and told her at six (`p2/16:43`, `p2/16:47-48`); Evan: told at six (`p2/14:71`). Clay: no dialogue.
- **Notes:** "Page Pinker's shape outside the window" (`p2/16:38`). She "put herself" on the dock; stands where she can see the way in (Ep 10). Page told Evan and Rachel "at six", one at the Flat Rock boathouse and one at South Cove: Q162.

### Evan Stone — as of Ep 11 / Scene 3 (the open vault door, with Shin and two freshmen)

- **Location:** At the open door of the vault under Flat Rock, the room dark behind it, with Shin Fisher and two freshmen, "because somebody had to" (`p2/15:346-347`). Hour not given (after nine).
- **Emotional state:** "Evan Stone, who says *you did well* and means it, who had nothing to say to me the Wednesday before" (`p2/14:52-54`); "I thought it should be you. And you were on English Lane" (`p2/14:111`); "very quietly, 'Clay'" at the door (`p2/15:190`).
- **Physical state:** Hands in his lap at the oak (`p2/14:72`); lantern in the corridor. Not hurt.
- **Knowledge update:** Mr. Wittle dead (Page, at six, `p2/14:71`); the door opened for Clay; Juztin's sentence in front of him (`p2/15:244-249`).
- **Pending decision:** The open door: who guards it, the table's leave to the freshmen (`p2/14:276-281`).
- **Plans:** None stated.
- **Open with:** Clay: "What did you do." / "Nothing. I walked up to it." Shin, the freshmen: at the door with him. Graham: at the oak.
- **Notes:** Looks at the empty Seat Member's chair first (`p2/14:50`). Gave the freshmen leave to go down since Dec 2 (`p2/14:276-280`). "You did well" withheld (`p2/14:52-55`). Sits at Clay's right (`p2/14:42`).

### Shin Fisher — as of Ep 11 / Scene 3 (the open vault door, with Evan and two freshmen)

- **Location:** At the open door of the vault with Evan and two freshmen (`p2/15:346-347`). The Flat Rock house is his: "He is Flat Rock, it is his house, and he has manners" (`p2/14:269-270`).
- **Emotional state:** "had the grace to look at the floor" (`p2/14:276-277`); "could not hold it" (`p2/14:287-288`): "It hums, Clay."
- **Physical state:** Carried an unlit lantern to the stair-top at nine (`p2/14:264-267`). Not hurt.
- **Knowledge update:** The door opens for Clay; Juztin's sentence.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: at the stair-top ("They want to show you something"). Evan, freshmen: at the door.
- **Notes:** The Basement Table's host; manners; says the true thing he cannot hold in. Sat at the oak at Clay's table (`p2/14:42`).

### Graham Canova — as of Ep 11 / Scene 3 (the vault corridor, going up with Clay; not placed after)

- **Location:** In the corridor party of eleven (`p2/15:18`); "We went up. Evan stayed at the open door with Shin and two freshmen" (`p2/15:346-347`): Graham is not at the door; he goes up with Clay by inference. Not placed after.
- **Emotional state:** "That's two days." / "That's not a list of adults with chairs." (`p2/14:131-135`); "He did not say *I told you*" (`p2/14:139-141`). Clay: "Graham, if you ever hold this book: you were right" (`p2/14:141-142`).
- **Physical state:** Put his hand on the door an hour before the table and "took it off like a stove" (`p2/14:288-290`). Not hurt.
- **Knowledge update:** The door opens; Juztin's sentence; Mr. Wittle dead.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the first person to say the true thing at the table, and let him find it out himself. Evan, Shin: at the oak.
- **Notes:** Says the true sentence once and does not repeat it (`p2/14:131-141`).

### Ben Lee and Matt Aurthur — as of Ep 11 / Scene 2 (the oak at Flat Rock; not in the corridor party)

- **Location:** At the oak (`p2/14:42-44`). Not named among the eleven in the corridor (`p2/15:17-21`): they are not at the door.
- **Emotional state:** Ben Lee "had his hands flat on the oak in front of him, the way the old woman had put hers, and did not know he was doing it" (`p2/14:43-44`; `08:226`). Clay looks at his hands during the dock fund (`p2/14:168-169`).
- **Physical state:** Seated; not hurt.
- **Knowledge update:** Mr. Wittle dead; Whitney dead; the standing order (`p2/14:148-155`). Not shown what either said.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: at the oak. Evan: next to Clay.
- **Notes:** Matt Aurthur is named once (`p2/14:42`).

### Walk-ons — as of Ep 11

- **Location / notes:** The forty at Cherokee Bend, "in coats, with thermoses and nothing to say" (`p2/13:84-87`), "going home by twos and threes" by four (`p2/13:146-147`); the three men on English Lane, "in coats", "not Park", "stood wrong", who went up the passage toward the Red Hills "not running" (`p2/13:221-225`, `p2/13:272-275`); a woman's voice from a mountain kitchen and "a woman with her hands under her apron looking at me" (`p2/13:272-273`, `p2/13:375-376`); somebody "in a kitchen" with a radio (`p2/13:362`); two men in white with a board (`p2/13:366`); the forty boys along the wall at the Captive Mind (`p2/14:35-40`, `p2/14:197`); the four freshmen who found the door (the one who knocked on Dec 2 answers "We needed to know if it was the same all over", `p2/15:47-48`) and two more who have come since (`p2/15:18-19`), two of whom stay at the open door; a Board man who "saw a small boat with no light go out the mouth of the Limerock at a quarter to five" (reported, `p2/15:323-325`); the Board's men "on every dock" at eleven (`p2/16:17-19`). None carries state forward.

### Mentioned only: Lamar Artare, Fake Wittle, Mr. Wittle, Sam Lovato, Huron, Pete Mart, Arcadia Snyder, Mrs. Smith, Mr. Smith, Hark, Sophie, Vance, the Taylors

- **Lamar Artare:** Not on the page. Gone before Clay woke; quilt turned back, boots and coat gone, lamp on the far side, her small boat gone from inside the dinghy (`p2/13:16-39`); a small boat with no light out the mouth of the Limerock at 4:45 a.m. per a Board man (`p2/15:322-327`); "the morning after she slept in the room with her name on it" (`p2/16:111-112`). Her quilt "turned back on one side, and a lamp on the wrong side of a table" at the Suite door (`p2/16:136-138`).
- **Fake Wittle:** Asleep in the hospital when Clay stood at his door twenty minutes (`p2/13:61-63`); Kennedy sat an hour with him, "I looked at his face a whole hour" (`p2/13:128-129`); "where's Clay" and "where's my" on the launch Dec 10 (`p2/13:126-127`). "In a bed with a hole through him" and not told (`p2/14:115-118`); at midnight Clay thinks he does not know (`p2/16:224-226`).
- **Mr. Wittle (Stephen):** Dead; "found him at four" by the Board's men (`p2/14:64-65`); "had the President's chair before any of us" (`p2/14:89`). His corridor words to Clay on Dec 10 recalled (`p2/14:81-87`).
- **Sam Lovato:** Dead, found with Mr. Wittle; "nobody at this table knows" who he is (`p2/14:73-75`).
- **Huron:** Out "since eleven the night before with three of the Abyss and nothing" (`p2/14:128-129`); "Yes sir" "the way Huron says it" (`p2/15:340`).
- **Pete Mart:** "Pete was not anywhere" (`p2/13:105`); "Pete Mart, since Friday" (`p2/14:128`); "Pete's gone" (`p2/16:112-113`).
- **Arcadia Snyder:** Dead; his October words to Dev (`p2/14:211-217`); "he was a Snyder, and he asked right" (`p2/15:277`).
- **Mrs. Smith, Mr. Smith:** "A woman under a sheet the day before" (`p2/13:87-88`); "his father in the chair by the window" (`p2/13:83`).
- **Hark, Sophie, Vance, the Taylors:** Not mentioned except Vance's list (`p2/15:296-298`, `p2/16:193`). Sophie: not named.
- **Not on the page and not mentioned:** Mrs. Zanaty, the Votolatos, Eve Laswell, Van Buuren, Andrew, Mr. Bruce (by name), the Board's president, the train.

## Ep 12 — Thu Dec 12 (end of day; last scene 20-dec-12-kennedy)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/17` to `p2/20`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Rachel (scenes 1-2, to the Snyder dock; silent while sleepwalking); Page Pinker (scene 2 a voice and the end of the Pinkers' line, scene 4 a shape at the end of the dock and in the launch behind); Kennedy (scene 2 in her parents' boat, scene 4 at his dock and in the Fon Brun); Mr. Votolato (scene 2 on the Board's dock, scene 4 at his dock and at Vestavia); Mr. Fisher and Eve Laswell (scene 2, speaking and reading); Matt (scene 2, alone in the Smith boat). Lamar is not on the page; she is the letter. Eight character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 13. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring (fourth night) and carries the letter against it from Dec 12 on (`p2/17:299-301`). 12-A (A), 12-B (A) as rendered, Q12.3 (a), Q12.4 (a), Q12.5 (a), Q12.6 (b), Q12.7 (a) are taken.

### Clay Brun — as of Ep 12 / Scene 4 (his own bed over the canal, the letter and the ring on his chest, nobody's hand on his wrist, not sleeping well)

- **Location:** His own bed in the room over the canal, "nobody's hand on my wrist" (`p2/20:284-286`); before that, at eleven, on his father's stool in the office with the ROYAL box on the drafting table under the lamp, unopened (`p2/20:222-226`). The Pinkers' launch at the dock, Page on the end of it "where she lives now" (`p2/20:222-223`). The letter is "in my shirt" all day (`p2/17:299`) and on his chest at night. His coat is on Kennedy at the Votolato dock (`p2/20:188-190`), so it is not on him or in the house. The Fon Brun is at his dock (last placed `p2/20:222`). The folder and bag: on the floor of his bedroom, unopened since Dec 4 (`p2/19:170-174`). The office wall is shut and the mother's desk back against it (`p2/19:316-321`). Ron's earphones were last placed "in my fist in my pocket" at the boathouse on Dec 11 (`p2/15:359-360`; K-1211-15; ruling 87); if the coat he puts on Kennedy is that coat they are on her, and the page does not say (Q180 item 16).
- **Emotional state:** "I felt *held*. ... and I knew what I was feeling was wrong, and I felt it" (`p2/17:252-257`); "I have stopped believing in good reasons" (`p2/18:73-74`); the voice "early, the one I do not trust" (`p2/20:228-229`); "I was done with that" (`p2/20:249-250`); "It is a coward's reason" (`p2/20:216-217`); "glad" he did not sleep well, "the first thing all week I have been glad of that I should be" (`p2/20:285-287`). Not drawing the line "for the second day running" and "harder today than yesterday" (`p2/17:259-262`).
- **Physical state:** Woke at six; on his feet and on the water from morning to about nine at night; "cold" on the dock at dusk (`p2/20:27-28`); no injury noted. The ring on its chain on his chest; the letter on top of it. The coat off him since the Votolato dock (`p2/20:188-190`). Last meal not noted. Slept "not well".
- **Knowledge update:** see ledgers/knowledge.md, K-1212-00 to K-1212-52. New: Lamar's farewell, dated Saturday (Lamar); her May 9 account (Lamar); the train is in and the Board's day (Page); Fisher is president and told Fake (Page); the five names (Eve Laswell); his parents' room, the lake ledgers, ROYAL, the man on the sheet (found); Whitney's file is one sheet (found); no ARTARE box (found); Kennedy's evidence (Kennedy). Not known: where Lamar is, that she is ETA, who *them* is, who the girl is (a name he does not write), what the man on the sheet is to *them*.
- **Pending decision:** The VOTOLATO box: "I will open the box tomorrow" (`p2/20:217`). The ARTARE folder, unopened (`p2/19:184`). The SNYDER file he put back and will not give Joel "before it is hers" (`p2/19:124-126`). The ROYAL box on the drafting table (`p2/19:316-317`). The man on the sheet: his two theories on the back (`p2/19:288-304`). Kennedy under Neko's watch (`p2/20:91-112`). The column: *Saturday* at the top, the line undrawn (`p2/17:259-262`). Fake and Ron unvisited, "Two days" (`p2/18:71-74`). Pete (Huron's work). The question for Mr. Panorama, which he does not have (`p2/20:261-265`).
- **Plans:** "Friday I am going to find Mr. Panorama." (`p2/20:289`): by asking Juztin Pinker where he is (`p2/20:254-259`). Open the VOTOLATO box tomorrow. Rachel returns in the morning "to find out who *them* is" (`p2/18:232`). Nov 2003 sign-off: "Goodnight." (`p2/20:291`).
- **Open with:** Rachel: she folds his fingers over the letter; "Not her. *Them.*"; she has gone home with a man in a coat at her dock (`p2/17:290-295`; `p2/18:236-241`). Kennedy: "Fine"; Neko on her; her father's door shut on them (`p2/20:116`, `p2/20:191-194`). Lamar: a letter; *Saturday*. Page: on the dock; she followed the scout unasked. Fisher: "He wants you there" and Clay went. Fake: unvisited, told by Fisher. Sophie: the empty stern (`p2/18:209-213`).
- **Notes:** Nose beat: refused in the office ("I did not put anything to my nose", `p2/19:38-40`); used once, in the Ep 1 form, on the clothier's ticket (`p2/20:73-77`). Counts: three hundred boats, eleven coats, the five names, four minutes at the plan, thirteen boxes, twenty ledgers, "the second day", "two nights", forty minutes under the willow, a quarter to seven, a quarter to nine, "two hours". Opens every scene "Joel." (`p2/17:9`; `p2/18:7`; `p2/19:7`; `p2/20:7`); the last "Goodnight." "I am sorry": none in his voice (the letter's "I am not going to say I am sorry" is Lamar's). Cusses once, on himself (`p2/19:90`). "Say it": absent. Flags drawn: *Saturday.*; *the train. Thursday.* (not added to); *two lines of coats that do not look at each other*; *Samuel Lovato* ("a space ... the size of a man"); *I turned round.*; *Whitney's sheet.*; *no ARTARE*; *they kept the lake*; *the girl* (a box with nothing in it); *the man on the sheet*; *he looked at the boat, not at her*; *Mr. Panorama* ("turning it face up"). Restart move: none noted. Rachel's sentence in his mouth (`p2/20:101-103`).

### Rachel Snyder — as of Ep 12 / Scene 2 (the Snyder dock, put off by Clay in the afternoon; the page leaves her there)

- **Location:** The Snyder dock at South Cove, going home "to sit in my kitchen" (`p2/18:223-233`); a man in a long coat stands at the foot of the dock, "not Park" and not a Pinker (`p2/18:25-27`, `p2/18:236-237`). She has her father's coat on (`p2/18:116`). Not placed after "Go through your parents' things" (`p2/18:239-241`); not at Clay's house that night (`p2/20:284-286`).
- **Emotional state:** Level: "Her voice was very level" (`p2/17:213`); the Snyder look (`p2/17:290`); arms crossed at the Mourning and when Arcadia is not read (`p2/18:184-186`). "It was not cruel. It was the thing she had decided on the water, said level." (`p2/18:229-230`). "That's what I've got, Clay. Pete's gone and my brother's gone and I've got *them*." (`p2/18:232-234`).
- **Physical state:** Slept (as the page has it) from about midnight Dec 11 to six; sleepwalked at six in her clothes and socks, eyes open, arms at her sides, did not hear her name, woke standing "all at once" (`p2/17:30-98`). Not hurt. Did not eat on the page.
- **Knowledge update:** see K-1212-03, -05, -14, -17, -29. She reads the letter (over his shoulder, then standing, then "again in my head"); knows it was written Saturday, "the night Arcadia died", and that Lamar stayed four days; hears nothing from Clay about Ron's *them*. She does not remember the sleepwalk (K-1212-03). She does not know the Brun room exists, or that her own file is in it (K-1212-35).
- **Pending decision:** Come back tomorrow "and we're going to find out who *them* is" (`p2/18:231-232`).
- **Plans:** Sit in her own kitchen and read the letter again in her head; return in the morning (`p2/18:231-232`).
- **Open with:** Clay: she tells him "You'll sleep. You did last night" and does not stay (`p2/18:227-229`); the letter folded into his hand (`p2/17:290-295`); "Go through your parents' things" (`p2/18:239-241`). Lamar: "She wrote you goodbye on Saturday" (`p2/17:213-218`); "That's not a girl saying a thing either" (`p2/17:273`). Page: her brother's loss; Page's shape on the dock is Clay's. Kennedy: in her parents' boat at the Mourning, not near the Fon Brun (`p2/18:117-120`); not on the page together this day.
- **Notes:** Sleepwalking: **on the page**, first seen by Clay at the fork (`p2/17:30-58`; ECHO `p2/17:56`); told Dec 8 (`p2/01:154-165`; Q180 item 1). Arms crossed all day; uncrossed once (`p2/17:290-292`). "Rachel sees everything a person does with their hands" (`p2/17:206-207`). Says "Okay": none this day. Her father's canvas coat (`p2/18:116`). She says "Arcadia" once, at the arithmetic: "The night Arcadia died" (`p2/17:215`).

### Kennedy Votolato — as of Ep 12 / Scene 4 (the Votolato dock, going up it with one arm, Clay's coat on her, her father at the lit kitchen door)

- **Location:** Her own dock, the kitchen door opening before she reaches it, her father "in the light of it", who "looked past her at the Fon Brun on the water, and at me ... and shut the door" (`p2/20:188-194`). The Votolato boat she took to Clay's dock at dusk (`p2/20:9-14`) is not placed again (Q180 item 5).
- **Emotional state:** Hair in her mouth for the evening telling; "I'm not sorry, and I'm not going to be" (`p2/20:70-71`); "Fine" (`p2/20:116`); at the water: "I hate that one ... Because it's probably the true one" (`p2/20:179-184`); not chewing her hair in the willow's forty minutes ("watched her father's house the way Ron watches a thing", `p2/20:139-141`). "Did not look back" (`p2/20:191-192`).
- **Physical state:** Right arm in a sling, sleeve pinned, eleven stitches (`p2/20:12`); ties a line with her left hand and teeth (`p2/20:10-17`); cold; in Clay's coat, hood up in the Fon Brun (`p2/20:129-130`). Nothing else.
- **Knowledge update:** K-1212-45, -46, -49. She knows her father lied; has the ticket and the key; saw him at Vestavia (the scout shows it); does not know the Brun room exists or that her family has a box (K-1212-50).
- **Pending decision:** To watch her father; Clay's order of "someone on you" accepted (`p2/20:91-116`).
- **Plans:** Not stated beyond going in; "the second thing" was the scout (`p2/20:117-119`).
- **Open with:** Clay: "I need you to find something out"; "Fine"; his coat on her. Mr. Votolato: "My father has never once looked at me while he told me a thing" (`p2/20:53`). Matt: not on the page together this day (he is alone in the Smith boat, `p2/18:117-118`). Neko: unseen, "from tonight". Page: behind the scout.
- **Notes:** **Hair in her mouth** at the Mourning (`p2/18:119`) and at the dock (`p2/20:34-39`); out of her mouth at "He said the Board" (`p2/20:51-52`) and "On *him*" (`p2/20:93`), in again at the key and the dock's end (`p2/20:81`, `p2/20:179-180`). Pushes through one-armed, takes the boat. "Home before my parents notice" inverted: she goes through her father's coat (`p2/20:68-71`). At the Mourning she looks at the dock and not at her father (`p2/18:119-120`; flag Q180 item 4). Sophomore (`p2/20:100`, `p2/20:130`).

### Mr. Votolato — as of Ep 12 / Scene 4 (the kitchen door of the Votolato dock, in the light, after two hours at Vestavia)

- **Location:** The lit kitchen door of his own house; his dock light went off and his kitchen light came on at a quarter to nine (`p2/20:162-164`); he "stood in the light of it" as Kennedy reached the door, looked at the Fon Brun and shut the door (`p2/20:192-194`). Earlier: the Board's dock at the school at noon, right-hand end, "hands behind him" (`p2/18:109-110`, `p2/18:155-157`); Vestavia from about 6:45 to 8:45 p.m., "two hours with Fisher and the others" (`p2/20:145-164`).
- **Emotional state:** Face "did nothing" when Mr. Wittle's name was read (`p2/18:156-157`); "did not check anything" (`p2/20:194`). Not otherwise shown.
- **Physical state:** In a coat at his dock at a quarter to seven (`p2/20:145-147`). Nothing else.
- **Knowledge update:** None on the page. He has "looked at the boat, not at her" (`p2/20:196`); the page does not say he knows she took it, scouted him, or has the ticket. Writer-side: ETA (not on the page).
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Kennedy: shuts the door. Fisher and the Board: Vestavia, two hours. Clay: he looks at him and "did not check anything".
- **Notes:** Out Tuesday night Dec 10 for four hours in the family boat and in at two (Kennedy; `p2/20:41-47`); a clothier's ticket in his coat, a brass key on his ring (`p2/20:60-84`); "has never once looked at me while he told me a thing" (`p2/20:53`). Nothing confirmed (Votolato revealed Dec 17).

### Page Pinker — as of Ep 12 / Scene 4 (the end of Clay's dock, "where she lives now")

- **Location:** On the Brun dock's end, in front of the Pinkers' launch (`p2/20:222-223`); earlier, in the Pinkers' launch "a hundred yards back" behind the Fon Brun on the scout, then "further back than us" (`p2/20:131-132`, `p2/20:151`); at the end of the Pinkers' line at the school dock (`p2/18:101-102`).
- **Emotional state:** Not shown; "She did not turn round" (`p2/18:18`); "She looked at me the way she looks at a way in" (`p2/18:57`).
- **Physical state:** On the dock "all night" Dec 11-12 with her back to the house, facing the Limerock (`p2/18:9-11`). Armed (Ep 10); not described.
- **Knowledge update:** The train (she brought it); the Board's day; Fisher president and told Fake at eight, and sat an hour; Fake asked about his keys (`p2/18:14-69`). Not shown: what she knows of Votolato, Lamar, or Hark.
- **Pending decision:** None stated.
- **Plans:** Stay at the dock; followed the scout "not asked, not refused" (`p2/20:131-132`).
- **Open with:** Clay: gives him the news on the dock "when we came down"; follows him unasked; "where she lives now". Rachel: Page speaks in her hearing (`p2/18:9-23`; Rachel is present, `p2/18:223`); no exchange. Juztin and the brothers: Clay's plan is to ask Juztin where Mr. Panorama is (`p2/20:254-259`); they are not on the page.
- **Notes:** "stands where she can see the way in" (`p2/18:57`; Ep 10). Page "had been all night" on the dock (`p2/18:9`; Ep 11 `p2/16:152`). She is not at the hospital, the Mourning's Board dock (she is at the end of the Pinkers' line, `p2/18:101-102`), or the room.

### Mr. Fisher — as of Ep 12 / Scene 2 (the school dock, the Board's front, after "Go home before dark")

- **Location:** The Board's dock at the school at noon, in front, "in the dinner jacket's daytime brother", with Eve Laswell beside him (`p2/18:108-111`). After noon not placed on the page except by the scout: at Vestavia with Votolato "and the others" from about 6:45 to 8:45 p.m. (`p2/20:158-162`). At eight a.m. at the hospital, with Fake for an hour (Page's account, `p2/18:57-69`).
- **Emotional state:** Said what he was handed: "The Board has done this before" (`p2/18:191`); "Go home before dark. Stay there." (`p2/18:198-200`). He "stood" at Mr. Wittle's name (`p2/18:155`). "He had done it right, Page said." (`p2/18:68-69`).
- **Physical state:** Not described beyond the coat; "the dinner jacket he had worn on Saturday" is Clay's image, not what he wore (`p2/18:64-68`; ruling 83).
- **Knowledge update:** None on the page. Board president "as of six this morning" (Page).
- **Pending decision:** The Board's word: the men "will stay until it is finished" (`p2/18:196-198`).
- **Plans:** None stated.
- **Open with:** Eve Laswell: beside him with the paper. Votolato: the right-hand end; later Vestavia. Clay: "He wants you there" (`p2/18:53-57`). Fake: sat an hour.
- **Notes:** Breathes through his mouth (Ep 5, Ep 7; not on the page this day). Is "the Board's vice president" again in Ep 17 (`p3/11:136`; Q180 item 11). Dies Dec 17 (ruling 25), not on this page.

### Eve Laswell — as of Ep 12 / Scene 2 (the Board's dock at the school, folding the paper after the names)

- **Location:** Beside Fisher on the Board's dock "with a sheet of paper" (`p2/18:110-111`); after reading, "when she had folded the paper" (`p2/18:191`). Not placed after.
- **Emotional state:** Not shown; she reads in order and does not read Arcadia or the four from November (`p2/18:184-189`).
- **Physical state:** Not described.
- **Knowledge update:** None on the page.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Fisher: beside him. Clay: she is "the Board's treasurer" (`p2/18:172-173`). Sophie: not named on the page; the LASWELL box is in the room (`p2/19:111`).
- **Notes:** Reads the names: "Thomas McWaters." ... "Samuel Lovato." (`p2/18:138-161`). "the Board's treasurer" is Clay's identification.

### Matt Smith — as of Ep 12 / Scene 2 (alone in the Smith boat at the school water, bareheaded, in Whitney's coat)

- **Location:** The Smith boat, two boats over from the Fon Brun, in the second row (`p2/18:117-118`); not placed after the boats untie.
- **Emotional state:** "did not move" at his mother's name (`p2/18:144-146`). Not otherwise shown.
- **Physical state:** Bareheaded "with the coat Whitney had put on him still on" (`p2/18:117-118`). Nothing else.
- **Knowledge update:** None shown. He hears his mother's and Whitney's names read.
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: two boats over; he is "alone". Kennedy: she is in her parents' boat; "Matt and Kennedy" is not on the page together this day.
- **Notes:** "He looked at the dock the way he had looked at the water from the Smith bank and he did not move" (`p2/18:144-146`; Ep 10 `p2/09`). Mr. Smith is not named; "No Smith" on the Board's dock (`p2/18:111`).

### Walk-ons — as of Ep 12

- **Location / notes:** The three hundred boats at the school water, "every boat in Laurel Park and most of Flat Rock and a line of Five Points launches" with their lights on (`p2/18:87-96`); the forty to sixty Pinkertons posted one to a Board family's dock, and the eleven on the school dock (`p2/18:18-23`, `p2/18:100-103`); the man in a long coat at the foot of the Snyder dock, "not Park and ... not a Pinker" (`p2/18:25-27`); Whitney's parents "in a boat I did not know", one sound from her mother (`p2/18:121-123`, `p2/18:150-151`); Mrs. Zanaty alone in the Zanaty boat with bread under a cloth, her hand on the cloth at Whitney's name (`p2/18:122-125`, `p2/18:151`); Mrs. Votolato in the Votolato boat (`p2/18:118-119`); Dev "somewhere behind us in the cat; I heard the Mercury" (`p2/18:120-121`); a Pinkerton at the foot of the Votolato dock and the Board's launch men on every dock (`p2/20:13-14`, `p2/20:134-135`); the Pinkers' own line with Page at the end (`p2/18:101-102`). None carries state forward.

### Mentioned only: Lamar Artare, Fake Wittle, Ron Zanaty, Pete Mart, Sophie Laswell, Hark, Mr. Panorama, Neko, Huron, Billy, Dash, Juztin Pinker, Arcadia Snyder, Mr. Wittle, Sam Lovato, Mrs. Smith, Thomas McWaters, the Bruns, the Machine and the Board's others

- **Lamar Artare:** Not on the page. The letter (`p2/17:114-187`); *Saturday*; "Lamar not anywhere" (`p2/18:127`); "the girl who watched him put the ring on" (`p2/17:303`); the east room's wardrobe (`p2/17:67-85`); "Three years in this house with her name on a door upstairs and no box" (`p2/19:167-168`).
- **Fake Wittle:** In a bed (`p2/18:127`); told by Fisher at eight, asked where his keys were (`p2/18:57-69`); Clay did not go (`p2/18:71-74`).
- **Ron Zanaty:** "in a bed" (`p2/18:123-127`); "the thing Ron was with" (`p2/19:301-302`); "a boy in a gutter had said *them*" (`p2/17:282-284`). Not visited.
- **Pete Mart:** "Pete not anywhere" (`p2/18:127`); "Pete's gone" (`p2/18:233`); "Billy and Dash were on the Pete work with Huron" (`p2/20:110`); "Pete's legend" (`p2/19:294`); the MART box (`p2/19:111`).
- **Sophie Laswell:** Not named in Clay's voice. The empty stern (`p2/18:209-213`); "a girl on a porch" (`p2/20:236-238`); *the girl* (`p2/19:246-264`); the LASWELL box (`p2/19:111`).
- **Hark; Mr. Panorama:** *Hark* written on the back of the sheet (`p2/19:288-304`); the card "turned face up" (`p2/20:267-268`).
- **Neko, Huron, Billy, Dash:** Neko "from tonight" on Kennedy (`p2/20:110-112`); Huron with Billy and Dash on Pete (`p2/20:110`). None is seen.
- **Juztin Pinker:** "whose oldest had come down a quarter mile of corridor ... and had said *Yes sir* to a boy" (`p2/20:255-257`); the man Clay will ask where Mr. Panorama is.
- **Arcadia Snyder, Mr. Wittle, Sam Lovato, Mrs. Smith, Thomas McWaters:** Dead; Arcadia "read on Saturday" and not today (`p2/18:184-187`); the other four read (`p2/18:138-161`).
- **The Bruns:** the father's drafting table, plan, stool, capitals; the mother's desk, hand, note (`p2/19:26-60`, `p2/19:270-286`); "the royals of the Park" (`p2/19:222-226`).
- **Not on the page and not mentioned:** Mr. Smith (by name), Graham Canova, Shin Fisher, Ben Lee, Matt Aurthur, Mr. Snyder, Mr. Bruce, Vance, Van Buuren (the folder's tab hand only, `p2/19:175-176`), Andrew, Oasii, Bishop. Evan Stone is named once, at the oak table the night before (`p2/18:169`); "the boys at the oak" is Lamar's phrase in the letter (`p2/17:181`).

## Ep 13 — Fri Dec 13 (end of day; last scene 24-dec-13-the-telling)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/21` to `p2/24`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Rachel (all four scenes: the kitchen, the Fon Brun's stern, the front room, the hall, the telling); Page Pinker (the dock, the slab, the chase's rear, the front-room door, the telling); Juztin Pinker (the launch, the slab, the Fon Brun, the grey boat, the hall, the dock); Hark (the cove and the telling); the partner (silent, scene 4); Sophie (from the grey boat on); Kennedy (the Votolato dock seen, the kitchen, the telling); Huron and Lamar (scene 3); the grey man (scene 2); Neko (a shape on the dock; in the kitchen at midnight). Eleven character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 14. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring (fifth night) and carries the letter against it (`p2/21:35-36`). 13-A (A), 13-B (A), 13-C (A), Q13.1 (b), Q13.2 (b), Q13.3 (a), Q13.4 (a), Q13.5 per ruling 39, Q12.7 (a) carried. The scene-24 chairs: Kennedy sat in the father's chair at three (`p2/23:38-39`); at the telling Hark is "in my father's chair" and Rachel and Kennedy in "the two chairs" (`p2/24:19-23`); at one a.m. Clay is in "my father's chair" (`p2/24:205`, `p2/24:218`, `p2/24:272`).

### Clay Brun — as of Ep 13 / Scene 4 (the front room, in his father's chair at one in the morning, the coat across his knees, the line drawn, awake)

- **Location:** The front room of the Brun house, in his father's chair, facing Sophie asleep on his mother's couch by the fire (`p2/24:205-206`, `p2/24:272-277`); Rachel and Kennedy in his bed in the room over the canal; Neko in the kitchen; Page on the end of the dock; three Pinker launches off the dock with no light (`p2/24:180-196`). The Fon Brun: at the dock or off it, last placed at South Cove's landing for the run home (`p2/22:249`); the page does not tie it to the dock again. The letter against the ring on his chest or in his shirt: "under it against the ring" in the morning (`p2/21:35-36`); not mentioned at night. The coat: in his hands at one a.m., "my coat ... on the back of my father's chair where Rachel had put it on Wednesday night, and I had worn it on Friday over everything" (`p2/24:237-240`; Q183 item 1). His phone was in the coat in the morning (`p2/21:279`). Ron's earphones: not mentioned (they are in "the coat" per ruling 87 and K-1211-15). Kennedy had the coat at her dock on the night of Dec 12 (`p2/20:188-190`). The ROYAL box on the drafting table, the ARTARE folder in the bag on his bedroom floor, the VOTOLATO box on its shelf: none mentioned.
- **Emotional state:** "I am going to do this one badly" (`p2/23:9`); "the one with the least of me in it" (`p2/23:12-13`); on the bottom stair: "I did not count. I did not flag ... I did not do the arithmetic and I did not refuse the arithmetic" (`p2/23:256-258`); "I hated him for it ... and then I stopped, and I do not know when" (`p2/24:42-44`); the one warm thing "in the chair, on the worst night of my life" (`p2/24:223-226`); at one: "I did not feel clever" (the morning, `p2/21:210`), the line drawn "in the dark" and told to nobody (`p2/24:272`). "I am not going to say goodnight. I did not sleep" (`p2/24:299-300`).
- **Physical state:** Up since before seven; on the water and the stone from about nine; carried Sophie's weight across the water once (`p2/22:182-184`); held Lamar's head on the floor and was lifted off it "with my hands still reaching" (`p2/23:168-205`); sat on the bottom stair; no injury noted; wrote *Alignment* on the back of his hand (`p2/24:152`: "that night"). No food noted. Slept: "I did not sleep".
- **Knowledge update:** see ledgers/knowledge.md, K-1213-00 to K-1213-57. New: Mr. Panorama = Hark = the man on the sheet = the grey man (Hark; the nose); the safe question's other half is Hark's (Hark); Sophie is the girl and "the thing they are here for" (Hark); Lamar killed Arcadia and "is what they are" (Huron; Lamar); she fell and he never saw her again (own eyes); the ETA, Born Curious, Bishop, the Oust, five thousand years, time, Alignment (Hark); his parents were Godricks (Hark); the Pinkers have known the question since before he was born (Hark). Not known: who the men in no coats were, where Lamar was taken, who Hark is beyond the name, what the Godricks guard, what Sophie is, the name Van Buuren, who took Pete, what the ring opens.
- **Pending decision:** To keep Sophie in the house (Hark's order). The line "the same man", told to nobody (`p2/24:272`). *Alignment* on the back of his hand. The VOTOLATO box, promised "tomorrow" on Dec 12 (`p2/20:217`) and not opened or mentioned. The ARTARE folder, unopened. The ROYAL box. The column on Lamar: "I did not count. I did not flag" (`p2/23:256-258`): not finished. Fake and Ron unvisited, third day (not mentioned on the page; ruling 77). Pete (Huron's work; Huron found nothing). The question for Hark he never had (`p2/20:261-265`): he asks none in the room beyond "How do you know about the sheet", "You're Mr. Panorama", "And you're the man on the sheet", "They call him Hark".
- **Plans:** None stated. "I have asked since" where Lamar was taken (`p2/23:240`). Nov 2003 sign-off: "Turn the page." (`p2/24:303`).
- **Open with:** Sophie: "You came." / "He said you would."; he did not ask (`p2/22:224-242`); "No. Here."; the chair. Rachel: she holds his wrist twice, puts her coat on Sophie, "Take us home, Clay." Lamar: the confession; "Don't —"; his hand on her head. Hark: "Clay Brun." / "Sir."; "I am the card on the table." Juztin: "Let them. Come away." Page: lets the men in. Kennedy: "Okay" and both hands over her mouth. Huron: "having been right."
- **Notes:** Nose beat: used once, on the coat (`p2/24:242`), and deferred from the room (`p2/21:176-180`), in the Ep 1 form. Counts: pages on both sides, three nights, "eleven ways ... the twelfth", the five Pinkers, three men, four men, "a fourth man", "forty minutes", "I had counted three ... on the step ... down the Limerock ... through every turn" (`p2/22:141-143`), "four of them" in no coats, "the eight", "eleven months", "for an hour", "one in the morning". Opens every scene "Joel." (`p2/21:9`; `p2/22:7`; `p2/23:7`; `p2/24:7`); the last closes "Turn the page." Cusses once, at the setting-down: "That is the fucking cost of it" (`p2/23:89-90`). "I am sorry": Hark's, not Clay's. "Say it": not used. Flags drawn: *Kennedy on the dock as we went up*; *she will. Not today.*; *the fourth man.*; *right.*; *where they take everybody.* ("the third time"); *Royals and Godricks.*; *Alignment.*; *the chair.* ("three now"); the first drawn line (`p2/24:268-270`). Restart move: "I have tried this one eleven ways" (`p2/23:11`).

### Lamar Artare — as of Ep 13 / Scene 3 (Clay's front room, on the floor at about four p.m., eyes open, carried out by four men; the last on-page sight is her open hand on the boards)

- **Location:** What the page shows: the floor of the Brun front room, by the couch, "her head, and my hands ... warm ... her eyes were open and looking at a place over my shoulder where there was nothing" (`p2/23:168-173`); then "her hand once, on the boards, open, and then ... four backs" (`p2/23:204-205`); then the room empty, "not a mark on the boards" (`p2/23:234-238`). Where the men took her is not on the page (`p2/23:240-241`). Before: she came by the front door, the path and the pine (`p2/23:100-106`), from nowhere the page names; absent since 4:45 a.m. Dec 11 (Ep 11; K-1211-35).
- **Emotional state:** "Flat. Not frightened." (`p2/23:139`); she says the confession "the way she had said *there*. A thing done, said by the one who had done it" (`p2/23:133-134`); "I can't live with it." The look at Sophie "the length of a breath" (`p2/23:114-117`). Nothing after "Don't —".
- **Physical state:** What the page shows: she stands, speaks in sentences, her right hand closed at her side; then "Her hand opened. Something fell out of it ... small, bright, and rang once on the boards, the way a pin rings ... A needle. Not a sewing needle. The other kind. And she went down." (`p2/23:142-160`); eyes open; warm; a name said to her in the ordinary voice and then not. The page does not say she is dead and does not say what the needle did (ruling 77); Clay calls the room "a room where a girl had died at four o'clock" (`p2/24:195-196`) and later "the last time I saw Lamar Artare" (`p2/23:212`). Not recorded here as dead as fact: writer-side she lives (rulings 4, 13-C (A)); Clay does not know.
- **Knowledge update:** see K-1213-35 to -41. On the page she says: she killed Arcadia; he saw her go into a house and come out; he was going to tell Clay; she is "what they are"; "theirs since before the dam"; "sent here"; "not sent for you"; she cannot live with it or with Clay knowing. Not said: where, when, how, whose house; the Bruns; Hark; Sophie; the ETA by name; why now.
- **Pending decision:** None shown after the fall.
- **Plans:** None shown.
- **Open with:** Clay: "Clay." / "Lamar."; his last "Lamar —"; "the way she brought bread" (`p2/23:147-149`). Sophie: "looked at her once"; Sophie's face "did nothing". Rachel: stands up off the arm (`p2/23:109-110`); the killer of Rachel's brother says his name in her hearing. Page, Kennedy, Huron: see their blocks. Juztin: "Let them. Come away." (her phrase from the Smith dock, `p2/10:222-223`).
- **Notes:** Quirk: finishes every sentence until the last one, "Don't —" (`p2/23:151`; Q13.4 (a)); the closed hand "the way she holds a thing she is about to give you" (`p2/23:146-147`). The needle is an object on the page (ruling 77); the mother's needle-tin on the mantel is untouched "since May" (`p2/23:236-238`); the needle that rang "was not anywhere" afterward. She wears no coat or anything specified. After Dec 13 the page's entries on her go quiet (`voice/register-arc.md`). The confession's ECHO to Ep 3 `11:213` makes "before the dam" three years (`p2/23:164`).

### Sophie Laswell — as of Ep 13 / Scene 4 (Clay's mother's couch in the front room, asleep lightly by the fire, in Rachel's coat under Kennedy's folded blanket)

- **Location:** The couch in the Brun front room, "in a room where a girl had died at four o'clock" (`p2/24:194-196`); she refused the east room: "No. Here." (`p2/24:198-203`). Earlier: the grey boat (hands tied, mouth taped) from the step under the leaning pine to the Fairway; the Fon Brun's stern deck; the Brun front room from three; the hall door at the fall.
- **Emotional state:** "Not fear. Not relief." (`p2/22:216`); the long look; "Ask me something else" (`p2/22:236`); at the front room "saying nothing, looking at the fire" (`p2/23:36-37`); at Lamar's entrance "her face did nothing" (`p2/23:114`); in the hall door "with her back to the room and her face to me" and "did not come to me and did not look away" (`p2/23:227-229`, `p2/23:262-264`); at Hark's line Eight "she looked at him, and did not look away, and did not say anything" (`p2/24:161-162`).
- **Physical state:** Cord-marks on both wrists "red" then "dark" (`p2/22:240`; `p2/23:36`; `p2/24:220`); her grey sweater; Rachel's coat over her and a blanket on top; asleep "lightly. The way a person sleeps who has slept in rooms where things happened before" (`p2/24:211-214`). Hair over her face when handed across (`p2/22:181-182`). Not hurt otherwise on the page.
- **Knowledge update:** On the page: "He said you would" (who not said); she hears Hark's eight lines and the confession; "Ask me something else". Not on the page: how she was taken, what she knows (sophie-laswell.md:200-204); Hark's order is to her face: "she has known it every day of her life" (`p2/21:248`).
- **Pending decision:** Stays in this house under the Pinkers (Hark's line Eight; she says nothing).
- **Plans:** None stated.
- **Open with:** Clay: "You came." / "Yes." / "He said you would." / "Who." / "Ask me something else."; the weight across the water; "No. Here."; he watches her sleep; Nov 2003: "she had known the line before I drew it" (`p2/24:272-277`; his inference). Rachel: her coat over her; "Take us home, Clay." Lamar: looked at once; Sophie's face does nothing. Hark: line Eight said to her; he did not look at her at line Two. Kennedy: folds the blanket. The grey man: hands her across.
- **Notes:** Quirks: the long look; takes the tape off "slowly, the way she does everything" (`p2/22:204-206`); does not answer the second question (`p2/22:232`). Ruling 46: oddness, not foreknowledge; the Nov-2003 undertow once per scene (`p2/22:253-270`; `p2/24:272-277`). In "four years" (`p2/22:260`; `p2/21:246`); never carried by Clay before (`p2/22:258-262`). Cuss: none. Sophie in Clay's own voice by name from `p2/22:179` ("Sophie."); Hark says it first (`p2/21:244`).

### Rachel Snyder — as of Ep 13 / Scene 4 (in Clay's bed over the canal with Kennedy, at midnight)

- **Location:** In Clay's bed in his room over the canal, "because I put them there ... Rachel had said *then she's at Rachel's* and had taken her upstairs" (`p2/24:187-191`). Her father's canvas coat is on Sophie (she put "her coat over Sophie's shoulders", `p2/22:244-245`; the coat "on her" at `p2/23:19-20`); if that is the father's coat (`p2/21:25-26`), Rachel is without it tonight; the page does not say (Q183 item 10).
- **Emotional state:** "She did not laugh" (`p2/21:30`); "uncrossed her arms and put her coat over Sophie's shoulders" (`p2/22:244`); at the confession "Rachel stood up off the arm of the couch" (`p2/23:109-110`) and says "*Clay*" "from somewhere" (`p2/23:176`); in the hall "holding my wrist again, the same wrist ... not crossing her arms" (`p2/23:221-222`); at line Four "Rachel made a sound" (`p2/24:88`). Her reaction to the killer of her brother is not written (ruling 76; Ep 14's opening).
- **Physical state:** Went down in the stern at the collision "and came up" (`p2/22:129-130`); both hands on the rail, "not a sound out of her" (`p2/22:74-75`). No injury noted.
- **Knowledge update:** She hears the confession (Arcadia), the eight lines, and "I am the card on the table"; she sees the grey man and Sophie handed across; she does not know the line Clay drew. She knows the name Mr. Panorama (the card). She does not know what Clay found in the room (K-1212-35 holds).
- **Pending decision:** None stated.
- **Plans:** None stated; she came at seven for "who *them* is" (Ep 12 `p2/18:231-232`); that is now "the ETA".
- **Open with:** Clay: unasked in the Fon Brun; in the door of Hark's room "with her arms crossed" (`p2/21:182-183`); "Take us home, Clay." Sophie: the coat. Lamar: stood; no word. Kennedy: both are in Clay's bed. Page, Juztin: in the Fon Brun with Juztin; Page behind.
- **Notes:** Arms crossed at the door, uncrossed twice (Sophie's shoulders; the hall) (`p2/22:244`; `p2/23:221-222`). Sleepwalking: not on the page Dec 13. "Okay": none this day (Kennedy says "the Snyder word", `p2/24:106`). Her brother: "the Snyder boy" in Hark's mouth (`p2/24:93-94`), "Arcadia" in Lamar's.

### Kennedy Votolato — as of Ep 13 / Scene 4 (in Clay's bed with Rachel, at midnight)

- **Location:** Clay's bed, upstairs, with Rachel (`p2/24:187-191`); told her father she was at Rachel's; Neko in the kitchen below (`p2/24:191-192`). Earlier: on the Votolato dock with a Pinkerton at nine (`p2/21:73-80`); in Clay's kitchen by three, Neko on the dock (`p2/23:25-32`); in the father's chair in the front room (`p2/23:38-39`); in the kitchen door at the fall; in one of "the two chairs" at the telling (`p2/24:19-20`).
- **Emotional state:** "her hair came out of her mouth and she did not wave" (`p2/21:75-76`); "Kennedy's hair came out of her mouth" at Lamar's entrance (`p2/23:109`); "both hands over her mouth, which I had never seen her do" (`p2/23:222-223`); at the year "Kennedy's hair went into her mouth" (`p2/24:88-89`); "took her hair out of her mouth and said, 'Okay,'" to five thousand years (`p2/24:106-107`).
- **Physical state:** Right arm in a sling (Ep 12 `p2/20:12`; "with her arm", `p2/21:73`; `p2/23:27`). No other detail.
- **Knowledge update:** Sees the Fon Brun go up the cove at nine; hears the confession and the eight lines; knows Clay's house has Sophie in it. She does not know the line Clay drew. Her father is not told; her evidence on him (the ticket, the key) is not mentioned Dec 13.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "told her father she was going to Rachel's and come" (`p2/23:30-31`); "I did not ask her how long she had been sitting in my kitchen" (`p2/23:31-32`). Rachel: upstairs. Neko: on the dock, then the kitchen. Hark: the old man "looked at her for the first time" at "Okay" (`p2/24:107-108`). Mr. Votolato: "her father's boat in the slip" (`p2/21:74`); she lies to him.
- **Notes:** Quirk: hair in and out (five times). A sophomore "and a force" (`p2/24:105-106`). She calls Sophie by no name on the page.

### Page Pinker — as of Ep 13 / Scene 4 (the end of Clay's dock "where she lives", after the telling)

- **Location:** The end of the Brun dock (`p2/24:191-192`: "Page on the end of the dock where she lives"); earlier, the front-room door "where she could see the kitchen and the stairs and the front door at once" (`p2/23:39-40`); at the slab at the cove; "behind in hers" in the chase (`p2/22:17`).
- **Emotional state:** "looked at me the way she looks at a way in" (`p2/21:41-42`); "her face did a thing I had never seen a Pinker's face do, and then it stopped doing it" (`p2/23:22-23`); at Lamar's entrance "Page's hand went inside her coat and stayed there"; "her hand came out of her coat empty" when the men came (`p2/23:108-109`, `p2/23:189-190`); at the foot of the stairs "not looking at the front room, looking at me" (`p2/23:223-224`).
- **Physical state:** Armed (hand in the coat); no other detail.
- **Knowledge update:** Page knew: "He's been waiting since Wednesday"; the five at the stone; "the names Page gave me afterward"; she let the four men in (`p2/23:189`); on the page she says nothing at the telling. Not on the page: what she knows of the men or of Lamar.
- **Pending decision:** None.
- **Plans:** Stays at the dock (`p2/24:180`).
- **Open with:** Clay: "Tell Juztin." / "He knows." Sophie: the face. Lamar: the hand in the coat, then out. Hark: stands on his slab; Clay does not see her speak to him. Juztin: the Pinkers' line.
- **Notes:** Laughs "with her hand over her mouth" at the safe question's answer (`p2/21:165-166`). Gets to Clay's dock before the Fon Brun without being seen (`p2/23:19-21`). "where she lives now" (Ep 12 `p2/20:222-223`).

### Juztin Pinker — as of Ep 13 / Scene 4 (on Clay's dock or the Pinkers' launch, with the launches off the dock; "Juztin stayed")

- **Location:** Stayed (`p2/24:180`): the Brun dock or the launch off it; the page does not place him more exactly. Earlier: the launch at nine; the slab; the Fon Brun; the grey boat; the hall; the door ("He's here").
- **Emotional state:** "put his head back" laughing at the slab (`p2/21:164-165`); "did not look round for him" (`p2/22:188-191`); "Let them. Come away." in Clay's ear (`p2/23:195-197`).
- **Physical state:** Went over the side into the Flat Rock canal (`p2/22:130`); in the grey boat with a man with his hands up and a man in the bottom (`p2/22:188-189`); lifted Clay "off the floor ... with my hands still reaching" (`p2/23:199-205`). No injury noted.
- **Knowledge update:** Knows the way through Flat Rock; knows Hark; knew the question; saw the shape; did not look for the grey man. Not on the page: what he knows of the men in no coats.
- **Pending decision:** None shown.
- **Plans:** Stays; Pinkers around the house "until it is over" (`p2/24:164-165`).
- **Open with:** Clay: "Bring your own boat. You'll want it after." Hark: "He'll come" and "He's here" (`p2/23:41-42`, `p2/23:267`). Page: the line. Lamar: "Let them" (hers, repeated). The grey man: does not look for him.
- **Notes:** "who is the oldest of them and the strongest" (`p2/23:200-201`). Called Flat Rock's turns "a half-second before" (`p2/22:109-113`). Ruling 59: no minor-character foreshadowing; the "way down" line is Nov-2003 Clay's (`p2/22:115-116`; Q183 item 4).

### Hark / Mr. Panorama — as of Ep 13 / Scene 4 (gone from Clay's front room by the front door and the path at the end of the eight, with the partner)

- **Location:** Left "by the front door ... the path through the pine, not the water" (`p2/24:173-178`); where he goes is not on the page. Earlier: the slab and door of the house at the head of Panorama Cove; his room (books, a fire); Clay's front room, in the father's chair, from dark.
- **Emotional state:** "careful. Patient. A little tired" (`p2/21:136-138`); "something moved in the face" at "Hark" (`p2/21:220-224`); "He did not raise his voice. He had not raised it once." (`p2/21:244-245`); to the fire at "Time is a god" (`p2/24:119`); at Kennedy's "Okay" "something in his face did the thing it had done when I said *Hark*" (`p2/24:107-108`). "I am sorry about the girl" (`p2/24:38`).
- **Physical state:** "Old the way the stone was old. Not frail. A man who had been tall and had decided at some point to be less so. White hair cut short ... Grey clothes, good, plain, of no year. Hands folded." (`p2/21:114-120`); stood up out of the chair for line Eight (`p2/24:160`). The "unfolded his hands" at the unanswered call (`p2/21:293`).
- **Knowledge update:** On the page: knows the safe question; the sheet; the box ROYAL and *sworn to the girl*; the door's opening; Sophie; the Pinkers' answer; that the Pinkers let the men in. Says he lived about five thousand years. Does not say: Melancholia, the ark, the founder, the catastrophe, who Clay is, what the ETA wanted, where Lamar went, the ring.
- **Pending decision:** Sophie stays in Clay's house under the Pinkers "until it is over" (`p2/24:164`).
- **Plans:** None stated beyond his leaving.
- **Open with:** Clay: "Clay Brun."; "I am the card on the table."; "Come inside."; Clay: "Sir." The Pinkers: they laugh; "They knew." Sophie: line Eight to her. Rachel, Kennedy: "Okay". The partner: with him; silent. Lamar: "I am sorry about the girl ... That is all I am going to say about her tonight."
- **Notes:** Takes Pete's line "word for word" (`p2/21:226-233`; ECHO `p2/21:228`). Does not sit in the cove house; sits in Clay's father's chair at the telling. "stand where it is going to be" (`p2/24:127-128`). Same man as the grey man (Clay's inference; K-1213-54).

### The partner (Hark's, unnamed) — as of Ep 13 / Scene 4 (left with Hark; "I did not see him go")

- **Location:** By the window "where the light was not" in the front room (`p2/24:25-27`); left with Hark by the front door and the path, unseen going (`p2/24:176-178`).
- **Emotional state:** Not shown; "He did not sit. He did not speak." (`p2/24:27-28`).
- **Physical state:** Undescribed: "I am not going to describe, because I could not then and I cannot now" (`p2/24:26-29`). No white suit, no green tie (CANON? `p2/24:32`; Q193).
- **Knowledge update:** None on the page.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Hark: "a partner", "in the voice that does not take a second question" (`p2/24:28-30`). Clay: "I have been told *a partner*".
- **Notes:** Q13.3 (a). Canon (writer-side, never on the page): Andrew Copeland (ruling 10, 39).

### Huron — as of Ep 13 / Scene 3 (Clay's front room, at the fall, "standing over us with his mouth open, having been right")

- **Location:** The front room, over Clay and Lamar (`p2/23:176-178`); not placed after the men come or in the hall (`p2/23:221-229` lists Juztin, Rachel, Kennedy, Page, Sophie; not Huron).
- **Emotional state:** "breath going", "coat open" (`p2/23:57-58`); "I'm sorry" (`p2/23:71-72`); at Lamar's entrance he "stopped talking" (`p2/23:108`); "having been right".
- **Physical state:** Ran up the bank; out of breath. No injury noted.
- **Knowledge update:** The Pinkers' public word at the school dock "this morning" (`p2/23:67-70`); he has no eyewitness and no place for Lamar on Dec 11-12 (ruling 74; ruling 1). Three days looking for Pete, nothing found on the page (`p2/23:67`).
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: "a boy I had sent after someone else" (`p2/23:84-86`). Page: she says his name at the dock (`p2/23:56-57`). Lamar: "Lamar's in danger" and then she stands in the room.
- **Notes:** Runs up the bank with the sentence as on Dec 2 (`p2/23:59-61`; ECHO to Ep 2 `08`'s McWaters run). He is not at the telling (the page puts the front room with Rachel, Kennedy, Page, Sophie, Hark, the partner, `p2/24:17-30`).

### The grey man ("the fourth man"; Van Buuren, writer-side; not named on the page) — as of Ep 13 / Scene 2 (gone from the grey boat at the Fairway bend before Clay looked up)

- **Location:** Gone: "when I looked up the grey man was not in the grey boat ... not in the water that I could see ... not on the barge" (`p2/22:185-188`); unplaced after. At one a.m. Clay places him as the old man (`p2/24:260-270`).
- **Emotional state:** Not shown; "He looked at me for the length of a breath" (`p2/22:166`).
- **Physical state:** "A man of no age. Grey ... a face that could have been fifty and could have been seventy ... Not tall." (`p2/22:157-160`); killed one of the three men with a forearm across the throat; his hand gripped Clay's coat on the right shoulder "as he passed a girl across water" (`p2/24:249-250`; not planted in scene 22: Q183 item 9).
- **Knowledge update:** None on the page; "Take her. Go home. Don't stop." (`p2/22:173`).
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: the one look; "Take her." Sophie: hands her across; "He said you would" is hers about someone. Juztin: does not look for him. The grey boat's three men: kills the one who was fighting.
- **Notes:** Canon: "the only time he shows his face" (`bible/factions.md:140-144`). Not named; the Van Buuren alias is not on the page (Q198).

### Walk-ons — as of Ep 13

- **Location / notes:** **Willason, Roytoy, Tinanthony Pinker**: on the slab at the cove in a row, coats open, laughing at the answer; the three "I knew by shape and had never had a name for", named by Page "afterward" (`p2/21:99-108`, `p2/21:163-166`); in the launch(es) "with four in it" ahead of the Fon Brun (`p2/22:16-17`); the Pinkers on the dock at three (`p2/23:41`); the launches off the dock at night, three boats (`p2/24:180-182`). **Neko**: on Clay's dock behind Kennedy "looking at the water as if he had happened to be passing, which is what Neko is for" (`p2/23:27-28`); "in the kitchen with coffee" at midnight (`p2/24:191-192`). **The three men in the grey boat**: one at the wheel then with his hands up, one in the water "not swimming", one killed by the fourth man and "in the bottom of the boat" (`p2/22:47-50`, `p2/22:135-147`); in Juztin's keeping; unnamed and unplaced. **The four men in no coats**: "four of them, who had come up the path through the pine and not the water" (`p2/23:186-190`); in and out of the front room in minutes; unnamed; Page lets them. **The man with the mop** in a Flat Rock boathouse door "who did not have time to be surprised" (`p2/22:101-103`). **The Pinkerton at the foot of the Votolato dock** (`p2/21:73-75`) and **at the Snyder dock** (`p2/22:28-29`). None carries state forward.

### Mentioned only: Pete Mart, Fake Wittle, Ron Zanaty, Matt Smith, Mr. Votolato, Eve Laswell (as "her aunt"), Arcadia Snyder, Whitney Taylor, Clay's parents, the old woman at Mondamin, Bishop, the Board

- **Pete Mart:** Huron "looking for Pete for three days" (`p2/23:67`); Pete's legend: "They call him Hark" (`p2/21:214-218`; `p2/21:226-233`); "Pete tells it at fires". Not seen.
- **Fake Wittle, Ron Zanaty:** not mentioned Dec 13 (third day unvisited; ruling 77). **Matt Smith:** "Matt's boat has waited at her dock a hundred nights" (`p2/21:61-62`). Not seen.
- **Mr. Votolato:** "her father's boat in the slip" (`p2/21:74`); "told her father she was going to Rachel's" (`p2/23:30`; `p2/24:189-190`). Not seen.
- **Eve Laswell:** "Her aunt knows" (`p2/24:164-165`). Not seen.
- **Arcadia Snyder:** "the Snyder boy" (`p2/24:93-94`); "Arcadia" in Huron's and Lamar's mouths (`p2/23:71`, `p2/23:132`); "I have asked since" is not about him. **Whitney Taylor:** "what killed Whitney Taylor" (`p2/24:93`); "Whitney Taylor's thermoses off her fingers" (`p2/22:259`).
- **Clay's parents:** the safe question taught "in the kitchen when I was seven" (`p2/21:146-150`); "Your father asked me a question once" (`p2/21:133-136`); "Your parents were Godricks" (`p2/24:48`); the mother's needle-tin on the mantel "since May" (`p2/23:236-238`); the father's knife in the Fon Brun's cabin (`p2/22:201`); the father's chair and the mother's couch; "my father's chair" (`p2/24:23`).
- **The old woman at Mondamin:** "the way the old woman at Mondamin had looked at the water" (`p2/21:126-127`; Ep 2 `07:92-110`). **Bishop:** "A man named Bishop took it" (`p2/24:91`). **The Board:** "what your Board means *protected*" (`p2/24:121`); the Board's launches' grey (`p2/22:39-42`); "the Board's table" and the card (`p2/21:66-68`).
- **Not on the page and not mentioned:** Dev, Evan, Shin, Graham, the Machine, Vance, Mr. Fisher, Mrs. Zanaty, the Smiths, Van Buuren (by name), Andrew, Oasii, Mr. Bruce, the Pinker mother (cut).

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
