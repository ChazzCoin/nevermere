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
  house (`02:331`; `03:132-145`).
- **Emotional state:** In love and held. He has said the true thing
  about the ring aloud for the first time (`04:103-105`). He put the
  McWaters news down "for the length of the Limerock" (`03:123-128`).
- **Physical state:** Asleep at sunrise (`04:159-163`), subject to
  open-questions Q17. *Corrected 2026-12-10 per review #13: "up since
  Sunday morning" is not shown, and "little or no sleep into Mon Dec 2"
  projected into an undrafted day; both removed.*
- **Knowledge update:** see ledgers/knowledge.md — K-1201-00 to
  K-1201-06
- **Pending decision:** The ring stays on the mirror; he is "in the
  middle of the sentence" (`04:167-168`).
- **Plans:** None stated. The Nov-2003 self-reproach: the "correct
  thing" was to sit with his father's maps (`03:47-51`).
- **Open with:** Lamar — closest it gets. Arcadia — the two-finger
  goodbye at the fire (`03:9-12`).
- **Notes:** Sniff shown three times (`01:47`; `03:117`;
  `04:48-49`). The ring is on its chain on the dresser mirror. His
  father's lantern came back down the path with him (`01:97`);
  where it ends up is not stated.

### Lamar Artare — as of Ep 1 / Scene 4

- **Location:** Clay's bed, asleep for real ("heavy on the exhale",
  `04:160-161`).
- **Emotional state:** Composed. She pretends to sleep, then speaks
  plainly. Her hand stops over the ring (`04:131-137`).
- **Physical state:** Unremarked. Wore Clay's old fleece with the hood
  up all night at the dock (`02:43, 207`), and a blanket from his
  father's chair at the fire on the dock (p1/03, Draft 5.1).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-05 (told the
  ring's meaning), K-1201-02 (McWaters, as heard on the page)
- **Pending decision:** none on the page.
- **Plans:** none stated.
- **Open with:** Clay — "Not tonight" (`03:109`), "Then don't"
  (`04:113`).
- **Notes:** Her look at the dock (K-1201-03) and her hand over the ring
  (K-1201-06) are the residue beats. Neither is read in Dec 2002.

### Pete Mart — as of Ep 1 / Scene 3 (South Cove drop-off)

- **Location:** South Cove, on the dock at Rachel's home
  (`02:319`; `03:33-36`). Plot says his own boat waits there
  (`plot/part-1-whos-the-girl.md:101`); the prose says only "his own
  dock" (`03:35`).
- **Emotional state:** Jovial, then shaken. His stick stops and he
  sits back at the news (`02:233, 269-270`). Gentle at parting: "Get
  some sleep, Mr. President."
- **Physical state:** Fine. "Six-three" (`02:269`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01 (teller),
  K-1201-02
- **Pending decision:** none.
- **Plans:** Friday's game; "Honey and the Pot Friday" (`02:195-201`).
- **Open with:** Clay — easy, old (`02:83-89`).
- **Notes:** —

### Rachel Snyder — as of Ep 1 / Scene 3

- **Location:** South Cove, her home; she goes up her dock ahead of
  Pete (`03:37-39`).
- **Emotional state:** Withdrawn since the fire, arms crossed, says
  nothing at the drop-off (`03:37-39`).
- **Physical state:** Restless at the dock, walking the perimeter of
  the bench (`02:51-53`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01, K-1201-02
- **Pending decision:** —
- **Plans:** "We better win. I need a good throw down." (`02:199`)
- **Open with:** Arcadia (her brother) — she asks him twice if he is
  serious (`02:239-243`). Clay — "I will get to Rachel" (`03:39`).
- **Notes:** "Snyder, and Snyder again": she and Arcadia are the one
  founding family at the fire (`02:185-187`).

### Matt Smith — as of Ep 1 / Scene 3

- **Location:** His own boat, tied at Panorama Cove (`03:24-26`).
- **Emotional state:** Still at the news (`02:270-272`); does not look
  at Kennedy when she speaks (`02:309`).
- **Physical state:** Fleece and shorts in the snow, head bare
  (`02:53-61`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01, K-1201-02
- **Pending decision:** —
- **Plans:** "Already put my order in" for Honey and the Pot (`02:197`).
- **Open with:** Kennedy (girlfriend) — the not-looking.
- **Notes:** `02:272` calls someone "his brother-in-law-by-our-conventions";
  the referent is unclear (open-questions § "Matt's
  brother-in-law-by-our-conventions").

### Kennedy Votolato — as of Ep 1 / Scene 3

- **Location:** Panorama Cove, stepping across toward home
  (`03:27-31`).
- **Emotional state:** Shaken. She stopped chewing her hair at the
  news, hands in her lap, looking "young" (`02:274-275`). By the
  drop-off she is chewing her hair again, quiet, and says goodnight
  to Clay only.
- **Physical state:** —
- **Knowledge update:** see ledgers/knowledge.md — K-1201-01 (new to
  her), K-1201-02, K-1201-04
- **Pending decision:** Home before her parents notice (`02:297`).
- **Plans:** —
- **Open with:** Matt — not looking at each other. Clay — the one she
  says goodnight to.
- **Notes:** Quirk shown twice, chewing (`02:61-62`; `03:28`).

### Arcadia Snyder — as of Ep 1 / Scene 3 (opening)

- **Location:** Clay's dock, alone at the fire, his boat tied there
  (`02:338-339`; `03:7-12`).
- **Emotional state:** Fixed on Clay. He looks "only" at him and holds
  the look until they pull out (`02:225, 249, 340`).
- **Physical state:** Cold. He warms his hands before he speaks.
  Wearing his older sister's coat (`02:219-221`).
- **Knowledge update:** see ledgers/knowledge.md — K-1201-02 (the
  source; his own source is unstated)
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — "I will come back to him." (`02:340`).
  Rachel — he does not look at her on arrival (`02:221`).
- **Notes:** Last on-page sight on Dec 1. Canon kills him Sat Dec 7
  (`characters/supporting.md:8-12`).

### Billy — as of Ep 1 / Cold Open

- **Location:** The Step, earlier than Clay. He left the Brun lantern at
  the lip of the cut (`01:45, 97`).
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
  jump, backward (`01:59, 59, 75`).
- **Physical state:** Fine; warm spring water (`01:77`).
- **Knowledge update:** none.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — "someone else's problem by March" (`01:59`).
- **Notes:** Unnamed. "He sits next to a part of [the chain]"
  (`01:59`).

### The other six freshmen — as of Ep 1 / Cold Open

- **Location:** In the Cup, then off the page.
- **Emotional state:** One mouths "dreamt" back (`01:69`).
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
  (`08:121-123`). The Fon Brun is at his dock (`06:153`;
  `07:7`).
- **Emotional state:** Holding four things unconnected: the list, the
  eleven hours, the name, the door (`08:129-131`). "I do not yet know
  what any of it is. I know it is not nothing." Tender toward Lamar.
  Afraid of his own "voice that arrives early" (`08:109-115`).
- **Physical state:** Woke on "maybe two hours" of sleep (`05:11`,
  CANON?-flagged, Q17). A long day on the water; ran home in the dark
  under the curfew (`08:121`). Nothing further shown.
- **Knowledge update:** see ledgers/knowledge.md — K-1202-00 to
  K-1202-14
- **Pending decision:** Lamar's name is "on a shelf" (`05:189`).
  His orders stand: nobody raises anything at school (`06:89`);
  nobody goes down the corridor alone or without telling the table,
  and nobody speaks of the door past the boathouse door
  (`08:113`). Told Vance the names stay on the boat
  (`05:197`).
- **Plans:** Bridgewater on Friday (`08:31`); the Poinsettia Ball
  Saturday, "expected to be there and to be good" (`08:31`).
- **Open with:** Lamar — he did not ask where she was all day
  (`08:125`). Sophie — the meeting she asked for did not happen;
  "another day" (`07:59`). Vance — "I believed him. I still do"
  (`05:205`).
- **Notes:** Nose beats: the coffee (`05:29`), the door (`08:93`).
  The ring is not mentioned. Fake has his lighter (`06:115`).

### Lamar Artare — as of Ep 2 / Scene 4

- **Location:** Clay's bed, real sleep, her face against his neck
  (`08:125-127`).
- **Emotional state:** Morning: composed, warm, naming every boat on the
  Limerock (`05:33-35`); "Be nice to him. He's a freshman"
  (`05:55`). Night: asleep.
- **Physical state:** Real sleep, heavy on the exhale (`08:125`).
- **Knowledge update:** see ledgers/knowledge.md — K-1202-01 (what she
  told Clay). She knew the Board was sending someone (`05:51-55`).
- **Pending decision:** Park Walk theme due Thursday (`05:43`).
- **Plans:** —
- **Open with:** Clay — unchanged on the surface. Named last on the
  Board's list; he has not told her (K-1202-03).
- **Notes:** Off page from about 7:50 a.m. to night (negative-space
  Unit 2). Has her own small outboard, tied at the foot of the Brun
  bank (`05:57`). Stairs two at a time down, one up
  (`05:57`). "She did not perform leaving" (`05:57`). Her
  claimed whereabouts are Vance's claims, not facts (`05:177`).

### Vance — as of Ep 2 / Scene 2 (senior dock, after sundown)

- **Location:** Left the senior dock in a Board launch that "had not
  been there at three" (`06:153`).
- **Emotional state:** Steady; plain; "I don't talk" (`05:199-203`).
- **Physical state:** —
- **Knowledge update:** K-1202-03 (he gave it). Knows Clay said
  "Never heard of him" (`05:139`).
- **Pending decision:** The names stay on the boat (`05:197-199`).
- **Plans:** —
- **Open with:** Clay — liaison; Clay likes him (`05:79-85`), has
  "changed my mind about him twice since" (`05:65`).
- **Notes:** Fourteen, small, good wool coat, satchel; calls Clay "Mr.
  Brun", then "sir" (`05:67-77`). Not one of Sunday's seven
  (`05:67`, CANON?-flagged standing `05:69`). Came to the
  projection booth unbidden (`06:81`). Page Pinker watched him
  twice (`06:141-153`).

### Huron — as of Ep 2 / Scene 2 (chemistry)

- **Location:** Sent to the middle school to find Donnie McWaters;
  not seen again (`06:69-73`).
- **Emotional state:** Urgent ("the door hit the wall") (`06:53-55`).
- **Physical state:** —
- **Knowledge update:** K-1202-06 (he gave it); his source unstated.
- **Pending decision:** Sit with Donnie "until somebody who loves him
  gets there" (`06:69`).
- **Plans:** —
- **Open with:** Clay — "Sir"; "I will have to tell you about Huron. Not
  all of it. Not yet" (`06:148 [cut in voice pass; device only]`).
- **Notes:** From the Park, a year younger than Clay (`06:55`).
  Canon: one of Clay's Abyss (`characters/supporting.md:15`); not named
  as such on the page.

### Ron Zanaty — as of Ep 2 / Scene 2 (school stairs)

- **Location:** LPHS stairs, morning (`06:27`).
- **Emotional state:** Nodding to nothing.
- **Physical state:** —
- **Knowledge update:** none on the page. Not shown knowing his mother
  is on the Board's list.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — chin lift exchanged; Clay ashamed he let his
  mother's name pass on the boat (`06:27`).
- **Notes:** Earphones, no music, since eighth grade, so people talk
  near him; Clay has never told him he knows (`06:27`). Quirk shown
  right.

### Billy — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall, then off the page (`06:117`).
- **Emotional state:** Arms folded "like a man twice his age"
  (`06:81-83`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** Under "Nobody raises anything" (`06:89-91`).
- **Plans:** —
- **Open with:** Clay — on the Step with him the day before
  (`06:83`).
- **Notes:** "They know he's got a knee and they protect it"
  (`06:129`).

### Neko — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:117, 131`).
- **Emotional state:** Quiet; watches the booth window (`06:81`).
- **Physical state:** —
- **Knowledge update:** He supplies the uncle-coach (K-1202-08).
- **Pending decision:** Under "Nobody raises anything".
- **Plans:** —
- **Open with:** —
- **Notes:** From Plantation Walk (`06:81, 135`).

### Dash — as of Ep 2 / Scene 2 (projection booth)

- **Location:** Back to class after the booth (`06:103`). Not named at
  the stadium.
- **Emotional state:** Talks; wants a plan; "That's the whole plan? Go
  back to class?" (`06:83-93`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** Under "Nobody raises anything".
- **Plans:** —
- **Open with:** —
- **Notes:** "five is the number everybody's been saying" (`06:83`).

### Pete Mart — as of Ep 2 / Scene 2 (stadium, sundown)

- **Location:** Stadium south wall; breaks the wall up at sundown;
  not seen after (`06:109, 149`).
- **Emotional state:** Jovial; hollering at the field crew.
- **Physical state:** —
- **Knowledge update:** He supplies the Dawson kid's knee (K-1202-08).
- **Pending decision:** —
- **Plans:** Bridgewater Friday.
- **Open with:** Clay — unchanged.
- **Notes:** "Pete can make a man re-chalk a field by being friendly at
  him" (`06:109`).

### Matt Smith — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:109`).
- **Emotional state:** Unbothered.
- **Physical state:** Fleece and shorts, bald head pink with cold he
  does not feel (`06:109`).
- **Knowledge update:** none new.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Kennedy — not on the page; Kennedy is on the Board's
  list, which Matt is not shown knowing.
- **Notes:** "Who told you that" (`06:316 [cut in voice pass; fact not in current prose]`).

### Fake Wittle — as of Ep 2 / Scene 2 (stadium)

- **Location:** Stadium south wall (`06:109-115, 109-115`).
- **Emotional state:** Warm; a story about a boat with no ending
  (`06:109`).
- **Physical state:** —
- **Knowledge update:** none new.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — hugged him "the whole length of him".
- **Notes:** Quirks shown right: stands about four inches off; lost his
  lighter, has Clay's now (`06:109-115, 111-115`).

### Page Pinker — as of Ep 2 / Scene 2 (stadium)

- **Location:** On the stadium gate, back to the wall, eyes on the
  tunnel (`06:117`).
- **Emotional state:** Watchful; "habit".
- **Physical state:** —
- **Knowledge update:** none on the page.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay — two-finger salute exchanged. Vance — watched
  him twice, "*Whose is that*" (`06:141-153`).
- **Notes:** "The Pinkers' only girl" (`06:117`; canon
  `characters/supporting.md:57`).

### Sophie Laswell — as of Ep 2 / Scene 3 (by text only)

- **Location:** Not stated. Not at school Dec 2 (`07:21`).
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** none on the page.
- **Pending decision:** "another day" (`07:59`).
- **Plans:** —
- **Open with:** Clay — senior, a friend; she asked for the Mondamin
  meeting, then cancelled with no reason (`07:21, 59-61`).
- **Notes:** Not on the page in person. Gives no reasons; signs "—S".
  Clay: "I will give you her properly when she arrives… in her own
  hour" (`07:21`).

### Evan Stone — as of Ep 2 / Scene 4 (vault corridor)

- **Location:** Up from the corridor; leaves the Captive Mind (not
  shown).
- **Emotional state:** Checks his watch, then doesn't (`08:25`).
- **Physical state:** —
- **Knowledge update:** K-1202-13 (the door).
- **Pending decision:** Under the silence order (`08:113`).
- **Plans:** —
- **Open with:** Clay — vice president, the chair to his right.
- **Notes:** Plantation Walk. "There's nothing. There's no mechanism"
  (`08:101`).

### Shin Fisher — as of Ep 2 / Scene 4

- **Location:** The Captive Mind, his house as Flat Rock rep ("host in
  that house", `08:25`).
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Says "Five weeks" (`08:37-39`); frisks the door with his
  hands (`08:99`). The freshman calls him "Mr. Fisher"
  (`08:71`).

### Ben Lee — as of Ep 2 / Scene 4

- **Location:** Captive Mind, then off the page.
- **Emotional state:** "My people want to know what we're doing"
  (`08:47-51`).
- **Physical state:** —
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** Take something back to Valley Hill.
- **Open with:** —
- **Notes:** Valley Hill, farm hands (`08:25`).

### Matt Aurthur — as of Ep 2 / Scene 4

- **Location:** Captive Mind, then off the page.
- **Emotional state:** —
- **Physical state:** In a suit (`08:25`).
- **Knowledge update:** K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Five Points. Handled the Zirconia girl / Five Points boy
  matter (`08:31`).

### Graham Canova — as of Ep 2 / Scene 4

- **Location:** Captive Mind; two hours of open water back to
  Bridgewater under the curfew (`08:25`), not shown.
- **Emotional state:** Quiet, certain: "Or it's always been here"
  (`08:57-61`).
- **Physical state:** —
- **Knowledge update:** K-1202-12, K-1202-13.
- **Pending decision:** Under the silence order.
- **Plans:** Bridgewater plays Laurel Park Friday; he knows about the
  Dawson kid's knee (`08:31`).
- **Open with:** Clay — said a true sentence Clay could not answer
  (`08:63`).
- **Notes:** Bridgewater is not inside the wall (`08:57`).

### The lantern freshman — as of Ep 2 / Scene 4

- **Location:** Vault corridor, then up.
- **Emotional state:** Out of breath, triumphant (`08:69-75`).
- **Physical state:** —
- **Knowledge update:** Found the door (K-1202-13).
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** Clay — "the second from the right on the Step"; Clay
  knows his name by Nov 2003 and withholds it (`08:69`).
- **Notes:** One of Sunday's seven. Not stated whether he is the
  chipped-tooth boy of Ep 1.

### The other four freshmen at the door — as of Ep 2 / Scene 4

- **Location:** Vault corridor, then up.
- **Emotional state:** "the faces boys have when they have done a thing
  nobody told them they could do" (`08:83`).
- **Physical state:** —
- **Knowledge update:** K-1202-13. One knocked three times
  (`08:99`).
- **Pending decision:** Under the silence order.
- **Plans:** —
- **Open with:** —
- **Notes:** Of Sunday's seven. Two of the seven are not accounted for
  at the door.

### The old woman at Mondamin — as of Ep 2 / Scene 3

- **Location:** Taken by medical launch "where they take everybody"
  (`07:51`).
- **Emotional state:** —
- **Physical state:** Seizure; still breathing the word on the board
  (`07:47-49`).
- **Knowledge update:** — (what she knows is not on the page)
- **Pending decision:** —
- **Plans:** —
- **Open with:** —
- **Notes:** Unnamed; black ankle-length coat, white hair, hat pin;
  came Mondays and never drank her cup (`07:27-29, 51`). Whether
  she lives is not stated.

### The deck boy at Mondamin — as of Ep 2 / Scene 3

- **Location:** Cafe Mondamin deck.
- **Emotional state:** —
- **Physical state:** —
- **Knowledge update:** Does not know who she is (`07:51`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** —
- **Notes:** Got his coat under her head; never left her
  (`07:47, 51`).

### Walk-ons — as of Ep 2

- **Location / notes:** The school reporter (female, unnamed; wrote
  down "fifty on Bridgewater by ten", `06:31-47`). A passing junior
  girl, Plantation Walk by the coat ("They do", `06:43`). The
  chemistry teacher (female, unnamed, `06:75`). Two men in white
  from the medical launch (`07:49`). The Board launch drivers
  (`05:63`; `06:153`). None carries state forward.

---

## Ep 3 — Tue Dec 3 (end of day; last scene 12-dec-03-the-suite)

Paths are `manuscript/part-1-whos-the-girl/` (`09`-`12`). Each character as
of their last scene that day. On the page: Clay and Lamar. Everyone else
below is a voice in Clay's memory or a name only. Recorded as shown; nothing
is projected into Dec 4.

### Clay Brun — as of Ep 3 / Scene 4 (his bed, night Tue Dec 3)

- **Location:** His bedroom, end of the landing at the top of the stairs,
  over the canal, Brun house ("Hillside Manor", `09:144`; Q36); not the
  Artare Suite (`12:100`). The Fon Brun came up to the bank at
  night (`11:286-293`); the dinghy was left tied at the dock in the morning
  (`09:134-136`). Nothing says where Lamar's own outboard is (Ep 2:
  foot of the Brun bank, `05:57`).
- **Emotional state:** Happy and says so: "I was happy. ... Hold it for me.
  I am going to need it back" (`09:199-203`); "the luckiest man who has ever
  lived in this town" (`11:279-282`). Holding a day he promised her where
  "nothing is happening" and keeping the investigation off it by promise
  (`10:32-35, 114-117`; `12:141-144`). Lying awake "from the opposite" of
  anything wrong, counting what he has, then asleep (`12:119-124`).
- **Physical state:** Rested at morning ("the only real sleep I had had
  since Saturday", `09:26-27`, Q17). Cold through the coat from the clay
  (`11:109`, `11:279-280`). Laugh "under my ribs" (`10:54`). Writes, in Nov
  2003, with "my hand flat on the table to keep it still" (`10:130-131 [cut in voice pass; device only]`)
  and "My hand" (`10:351 [cut in voice pass; device only]`).
- **Knowledge update:** see ledgers/knowledge.md, K-1203-00 to K-1203-18.
  Nothing new on the mysteries. He now holds, from his own reading, the
  dam/corridor tool-mark link and no recorded year for the house
  (K-1203-03, -06).
- **Pending decision:** Said nothing to Lamar about the dam stone or the
  old woman (`10:30-35, 113-117`). "The investigation" is set down "even
  here" (`12:141-144`). Wednesday "has the Machine in it, and the Machine
  can wait until I have slept" (`12:147-148`).
- **Plans:** None stated beyond sleep.
- **Open with:** Lamar: the deepest on the page. He asked what kind of
  person love could make of someone and she said "Yes" (`11:238-251`); he
  has told her he is lost without his father's building (`11:122-132`).
  Not told her about the old woman or the dam (K-1203-05, -06).
- **Notes:** Nose to the thing, once at the dam ("let the smell of the dam
  through my nose once", `10:119-121`), the alleys' mineral smell passive
  (`11:28-30`), and "my nose to the top of her head once" (`12:108-111`);
  never the bare verb. The chart's four marks and the day's seven stops do
  not line up (see ledgers/open-questions Q48). "I am sorry"
  catch used (`09:97 [cut in voice pass; device only]`; `11:279`), refused once at the quarry (`10:343-345 [cut in voice pass; device only]`).
  Says Joel's name to open each scene (`09:9`; `10:7 [cut in voice pass; device only]`; `11:7 [cut in voice pass; device only]`; `12:7 [cut in voice pass; device only]`).

### Lamar Artare — as of Ep 3 / Scene 4 (Clay's bed, night Tue Dec 3)

- **Location:** Clay's bed, her back against his chest, asleep before him
  (`12:106-119`). Not in the Suite (`12:100`, `12:78-96`).
- **Emotional state:** As Clay sees it: fully present; "came out of sleep
  ... all at once and entirely" (`09:61-64`); warm, teasing ("You're doing
  the thing"), tender ("Thank you for the day"). Four sentences stopped
  short (`12:113`): "I want it before —" (`09:52`), the age
  (`10:235`), "I have —" some experience (`11:162`), "I am —" a different
  thing (`11:257`). She asked for one day where nothing happens and said
  "If I could keep one day of all of them, I'd keep this one"
  (`09:51-52`; `10:286-287`). Looks at three houses "the way you look at a
  thing you are not going to see again" (`10:22-23`). Stood at the
  landing and her head turned right, a quarter turn, "toward ... a
  *time*" (`12:86-90`).
- **Physical state:** Cold feet from the quarry water ("white with the
  cold", `10:281-282`), shoes in hand; cold hands on his face (`11:246`).
  Real sleep, "her breathing going heavy on the exhale" (`12:119-123`).
  Clay's clothes and hers off (`12:106-107`).
- **Knowledge update:** K-1203-07, -11, -12, -13, -16 are things she said or
  did. She is not shown learning anything on Dec 3.
- **Pending decision:** None stated. She did not take the Suite; chose
  "Your room" (`12:92-93`).
- **Plans:** None stated. Per her, Dec 3 is "the only one we've got"
  (`09:122`).
- **Open with:** Clay: said "Yes" to being "loved into being" and "I am a
  different thing than I was when I tied up at your dam" (`11:255-262`). He
  has not told her about the old woman or the dam (K-1203-05, -06).
- **Notes:** Eats standing: "sitting down to eat was for people with
  nowhere to be" (`09:105-107`). Stairs one at a time up (`12:11-12`; Ep 2
  `05:57`). Sheets corner by corner, as on Dec 1 (`12:103`;
  `04:135`). Wore nothing at the window (`09:73`). Touches "lightly and
  sideways"; had never held his face (`11:246-249`). Tears bread and feeds
  him half unasked (`10:39-40`, `10:170-172`). Goes first on the quarry
  steps "always" (`10:268-269`). Gives her age as eighteen after a pause
  (`10:235`); Clay's own dates make her seventeen (Q44). The "kept
  hour" in the morning is withheld (`09:25-26`; `12:135`).

### Mr. Brun (Clay's father, dead) — as of Ep 3 (memory only)

- **Location:** Dead since May 2002 (`11:130`, `11:147`). In memory: Dec
  1999, driving Lamar home through the Limerock four nights out of seven
  and mentioning it at breakfast (`12:30-35`); in the cellar with a
  trowel for ten years (`09:163-165`); across the dinner table "like I was
  a question he had been asked too early" (`10:137-139`).
- **Emotional state:** In memory: dry, joking, formal with Lamar ("It's a
  guest room, Lamar", `12:55`). Looks at Lamar "like a well-cut stone"
  (`12:69-70`).
- **Physical state:** —
- **Knowledge update:** Per Clay: "more about that house than they ever
  told me" (`09:173`). Nothing else on the page.
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay (the lake chart "with his pencil on it in a hundred
  places", `09:110-112`; "like he was building a thing", `11:128-130`) and
  Lamar (the index card, `12:49-57`).
- **Notes:** Writes in draftsman's capitals (`12:50`). Canon: killed May 9
  (`characters/supporting.md:90-91`); the page says May.

### Mrs. Brun (Clay's mother, dead) — as of Ep 3 (memory only)

- **Location:** Dead since May 2002. In memory: Dec 1999, in the kitchen
  "behind the flour" (`12:41-42`); in the county archive in cotton gloves
  (`09:164-165`); painting the Suite sign in trim green (`12:59-61`).
- **Emotional state:** In memory: oblique; "My mother was not a woman who
  said *girlfriend* about a fourteen-year-old. She had other ways"
  (`12:46-47`).
- **Physical state:** —
- **Knowledge update:** Per Clay: "more about that house than they ever
  told me" (`09:173`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Lamar ("Your friend can stop making your father drive the
  canal", `12:43-44`); Clay.
- **Notes:** Made up the east room the fifth week of Lamar staying late
  (`12:37`); the flour recalls the chicory tin "behind the flour" in Ep 2
  (`05:29-31`).

### Mentioned only: the old woman at Mondamin, Pete, McWaters, the three boys

- **Old woman (Mondamin):** Named only as "an old woman and a word"; Clay
  keeps her from Lamar (`10:32-35`). No state change; last state is Ep 2's
  (seizure, medical launch).
- **Pete Mart:** "Pete thinks I'm being romantic" (`11:190`). Not on the
  page; no state change.
- **McWaters:** "a principal ... dead for a day and a half" (`09:39`); "a
  man I knew" dead on Monday (`11:124-125`). Dead; no state change.
- **"Three boys":** "I told three boys to pretend they were furniture"
  (`11:125`): the projection booth trio, not named on the page (Ep 2
  `06:80-101`).
- **Fisher, Carrow:** the Fisher boathouse (six slips, copper roof) and the
  old Carrow place (shuttered "since the grandmother died", one dock lamp
  still paid for) are houses, not persons on the page (`10:12-16`).

### Walk-ons — as of Ep 3

- **Location / notes:** The bakery on the corner of the second alley, a
  window counter (`10:37-39`): no person shown. The Rock Cafe, "one of those
  doors" in the mountain, passed (`11:20-23`); the "somebody's kitchen"
  lights along English Lane and "other people's suppers" (`11:27-29, 26-28`);
  no person shown. Nobody on the water on the way home, under the curfew
  (`11:288-289`). The great-grandfather's men, who cut the quarry steps
  (`10:258-259`). A chemistry teacher "tells me about covalent bonds"
  (`11:122-123`, from the school day he skipped, not on the page). None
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
  (`16:221-239`). The bag is on the chair by the door with the folder in it
  (`16:235-242`). The Fon Brun is back at the Brun dock (`16:205-208`); the
  dinghy was tied at a quarter past nine (`16:24`).
- **Emotional state:** Steady on Tuesday ("It held", `13:145-147`), then
  afraid of "the morning after I knew" (`15:292-295`). Counting askers:
  "Three, Joel" (`16:182-186`). The whole of his arithmetic is "*she said
  late*" (`16:31-36`, `16:239`). Sorry at himself for the Ron thought
  (`16:156-157 [cut in voice pass; device only]`), not proud of how well he speaks in the chair
  (`15:103-105`).
- **Physical state:** One bourbon at Aurthur's (`14:106-108`); no drink of his
  own is shown on the boat. "Not well, and not soon, but I slept"
  (`16:241-242`). Dreamed of the dam, not of "any of it" (`16:242-243`).
- **Knowledge update:** see ledgers/knowledge.md, K-1204-00 to K-1204-26. New:
  the folder tabbed *ARTARE*, unopened (K-1204-18, -19); three askers
  (K-1204-10, -25); Arcadia out every night (K-1204-07); three of six
  (K-1204-16); the static (K-1204-13).
- **Pending decision:** The folder, unopened, in the back pocket of his
  father's leather school bag behind the chemistry book, band on
  (`15:262-264`). Eyes on every Valley Hill dock by Friday, ordered
  (`15:109-112`). The trophy case to go and look at (`13:13`). Not
  asking Huron anything (`15:272-274`, Nov-2003 retrospect).
- **Plans:** None stated on the day beyond sleep. Nov-2003 forward hint:
  "Thursday I am alone, and I go to a house I have never been in, and I will
  need to have slept" (`16:261`). Not Dec-4 Clay's plan.
- **Open with:** Lamar: unchanged on the surface; she is not home and he
  has "she said late" (`16:213-239`). Rachel: she said the accurate thing;
  he took it (`14:179-197`). Whitney and Ron: he saw "two friends" and
  nothing else (`14:102`).
- **Notes:** Nose to the folder's edge, once, "the way I do"
  (`15:254-255`); no other sniff on the page. Opens every scene with
  "Joel." (`13:9`; `14:7 [cut in voice pass; device only]`; `15:7 [cut in voice pass; device only]`; `16:7 [cut in voice pass; device only]`). The cuss, once (`15:292`). The "I
  am sorry" catch, once (`16:156 [cut in voice pass; device only]`). Sets his weight on Tuesday "the way the
  dam holds" (`13:145-147`). Takes the long way home "the first time that
  week" he had not (`16:207-208`).

### Lamar Artare — as of Ep 4 / Scene 1 (the door, then at school at a distance)

- **Location:** Last on the page with him at the Brun door, then down the
  bank to her boat (`13:81`). Twice at school at a distance: on the stairs
  with two Junior Board girls, and at the trophy cases at the end of the
  long hall (`13:107-114`). Not at the Brun house at a quarter past nine or
  at half past one (`16:15-25`, `16:213-222`). Whereabouts unseen all
  evening.
- **Emotional state:** As Clay sees it: calm, domestic, certain ("badly and
  with total confidence", `13:26-27`); a "plain, quick" Wednesday kiss
  (`13:76`). At the trophy case "standing still, looking at something in a
  case I could not see" (`13:109-111`).
- **Physical state:** Hair up in a pencil, in his shirt at the stove
  (`13:25-26`); coat on, boat key in her teeth while she did her hair
  (`13:64-65`). Went down the bank one step at a time (`13:81-83`).
- **Knowledge update:** K-1204-01, -02, -04 are things she said or did. She
  is not shown learning anything on Dec 4.
- **Pending decision:** Park Walk due Thursday; Mrs. Taylor wants to see it
  before the Board does (`13:69-70`). "Late" (`13:64`).
- **Plans:** Per her: Junior Board work tonight; no hour given. Rachel's
  "Till eleven" is Rachel's line, not hers (`16:163`).
- **Open with:** Clay: tender and routine; she knows his Wednesday and tells
  him not to fall in (`13:32-44`, `13:76-79`). Not shown with anyone else.
- **Notes:** Hung the father's chart back on its nail the night before,
  unasked (`13:28-30`). Went down one step at a time, against the Ep 2 habit
  of two at a time going down (`05:56-57`); flagged (`13:81`). Not at
  the house at 9:15 or 1:30 a.m. and not on the boat (`16:213-239`).

### Pete Mart — as of Ep 4 / Scene 4 (South Cove, after the drop)

- **Location:** South Cove, at Rachel's dock with the Fon Brun tied off at
  the end of the night (`16:197-199`). Earlier: the wall at three, the back
  room, the pickup at Rachel's dock (`13:116-118`; `14:65`; `16:46-48`).
- **Emotional state:** Jovial captain; counts days without a death like
  innings (`14:110-123`); soft with Rachel ("Rach", `16:180`).
- **Physical state:** Brought the bag that clinked (`16:118`); has a
  flashlight (`16:72-74`, `16:196-197`). Boots on the rail in the back room
  (`14:65`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room; heard
  K-1204-25 on the boat.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Hear him" (`14:172`); "Hear her" (`16:146`). Rachel:
  hand on her arm, shaken off gently (`14:188-189`); "Rach" to her back,
  she does not turn (`16:180`).
- **Notes:** "Captain's report" (`14:110`). Ties the boat off himself at
  both ends of the night (`16:46-47`, `16:197-198`). Found Fake on the wrong
  dock "with a flashlight" (`16:72-74`).

### Rachel Snyder — as of Ep 4 / Scene 4 (top of her South Cove dock)

- **Location:** The top of her dock, South Cove, turned to look back at the
  dark cabin door, then went in (`16:198-201`).
- **Emotional state:** Thinking since Sunday (`14:67-68`); the one who asks
  (`16:150-152`). Says the accurate thing and softens it: "I'm sorry. I'm
  not sorry. Be careful" (`14:190-191`).
- **Physical state:** Walked the room with a glass in hand (`14:66-68`); at
  the bow with her arms crossed most of the night (`16:47-49`). Her spare
  coat went to Whitney (`16:68-69`).
- **Knowledge update:** She tells K-1204-07 and asks K-1204-25. Hers is the
  one third asking.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Your parents had chairs, Clay" (`14:179`); her hand
  flat on his chest (`14:188-191`). Pete: shook off his hand (`14:188`).
  Arcadia: "He won't say to *me*" (`14:125-126`).
- **Notes:** Cannot sit (`14:67-68`); no sleepwalking on the page. Looks "a
  second too long ... *taking*" (`16:167-170`). Arms crossed up the dock as
  on Sunday (`16:198-199`; `03:38-39`).

### Matt Smith — as of Ep 4 / Scene 4 (Panorama Cove)

- **Location:** Panorama Cove, over the rail after Kennedy (`16:192-193`).
- **Emotional state:** At ease; looked at the stars "as though the cold were
  a rumor" (`16:121-123`).
- **Physical state:** Shorts on the cabin roof in December (`16:56-57`,
  `16:121-123`); long pants for Five Points (`14:70-72`); shorts at the
  wall at three (`13:117`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room (present at
  `14:70`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Kennedy: "did not look back and she did not look back and
  that is them" (`16:192-193`).
- **Notes:** Not the Matt Aurthur of the table (`15:83`).

### Kennedy Votolato — as of Ep 4 / Scene 4 (home, Panorama Cove, 12:52)

- **Location:** Home, Panorama Cove, 12:52 a.m. by her watch (`16:190-192`).
- **Emotional state:** Tense about the clock: "One, Clay. Not one-fifteen"
  (`16:53-55`).
- **Physical state:** Coat over her head, came out "a window she was not
  supposed to go out of" (`16:51-53`); front of her hair in her mouth
  (`16:55`, `16:121`).
- **Knowledge update:** Present for K-1204-22 to -25; not at the wall, the
  back room or the table on the page.
- **Pending decision:** Home before her parents notice (`16:190-192`; Ep 1
  `02:307-309`).
- **Plans:** —
- **Open with:** Matt: see above. Fake: hugged "as though she had come back
  from the war" (`16:74-76`).
- **Notes:** Looks at her watch every ten minutes (`16:120-121`). Shown her
  watch to Clay "as though I were the one who would be in trouble"
  (`16:190-191`).

### Ron Zanaty — as of Ep 4 / Scene 4 (the Taylor dock)

- **Location:** The Taylor dock, walked Whitney up it (`16:193-196`);
  unstated after.
- **Emotional state:** Silent, watching; "a look on his face I could not
  read" at his mother's dock (`16:60-61`); face "doing a thing" as Whitney
  sings (`16:136-139`).
- **Physical state:** Earphones in, nothing in them (`13:125-126`;
  `14:72-74`; `14:98`; `16:60`, `16:136-137`); a six-pack (`16:60`).
- **Knowledge update:** K-1204-08 (his line), K-1204-23.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: loves her in silence, "everybody knew it but
  Whitney" (`14:98-101`); walked her up though she said she did not need
  walking (`16:193-196`). Fake: allows the hug "because Ron allows
  everything" (`13:118-119`).
- **Notes:** The one sentence Clay remembers: "Mine too" (`14:153-156`). Put
  his mother to bed before sneaking out: "I waited till she was asleep"
  (`16:62-65`). "The way a plant watches a window" (`14:98-99`).

### Whitney Taylor — as of Ep 4 / Scene 4 (the Taylor dock)

- **Location:** The Taylor dock at the end of "the long cut", walked up by
  Ron (`16:67-68`, `16:193-196`).
- **Emotional state:** Quiet, honest ("My mother wants me home by dark
  now", `14:140`); sings under her breath, not out, on a curfew night
  (`16:129-134`).
- **Physical state:** Came aboard with a guitar case and no coat, took
  Rachel's spare (`16:67-69`).
- **Knowledge update:** She tells K-1204-08 and asks K-1204-10. Said by
  Pete, Rachel and Lamar to be in love with Clay (K-1204-11).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: asked where Lamar is, looked "a second longer than the
  sentence needed" (`14:217-218`). He "did not do anything with it"
  (`14:96`). Ron: unaware of his love (`14:98-101`).
- **Notes:** Sings "as a condition of being in a room" (`14:90`); the
  song is not named: "It would date us" (`16:133-134`). Mother met her at the
  dock with a light Tue Dec 3 (`14:144-149`). Sat on the wall at three
  singing under her breath with her boots crossed (`13:124-125`).

### Fake Wittle — as of Ep 4 / Scene 4 (the Wittle dock)

- **Location:** The Wittle dock, "the right one this time, by Pete's
  flashlight" (`16:196-197`).
- **Emotional state:** Warm, clingy: hugged Kennedy "as though she had come
  back from the war" (`16:74-76`).
- **Physical state:** Lost, "in order, his lighter, his hat, and the dock"
  (`16:73-74`); finds and loses an opener (`16:118-119`).
- **Knowledge update:** Heard K-1204-07 to -10 in the back room.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: crossed the room to hug him, then four inches off
  while he took his coat off (`14:70-72`). Ron: arms around him at the wall
  (`13:118-119`).
- **Notes:** Found something to say about the Dawson kid when Rachel's
  "every night" landed (`14:131-132`). Said "the Wittle dock, nine-thirty"
  and was on the wrong dock two houses down (`16:71-74`).

### Evan Stone — as of Ep 4 / Scene 3 (the Captive Mind, after 8:30)

- **Location:** The Captive Mind, Flat Rock; stayed a moment after the
  table closed at half past eight (`15:144-147`). Unstated after.
- **Emotional state:** Supportive; "You did well" (`15:146-147`).
- **Physical state:** —
- **Knowledge update:** Present for K-1204-12 to -16.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the "You did well" is the one Clay gave Vance on
  Monday, and Clay "did not like" hearing it (`15:146-148`).
- **Notes:** Asked "With what" of Ben Lee (`15:70`). Not counted among
  the three silent reps.

### Shin Fisher — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind, Flat Rock, his own house as host (`15:43`;
  Ep 2 `08:25`, `08:37`). Unstated after the table.
- **Emotional state:** Looks at his hands when Clay gives the outside theory
  (`15:128-129`).
- **Physical state:** —
- **Knowledge update:** Brings K-1204-13 and gives K-1204-14 (the launches).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: one of the three silent reps (K-1204-16).
- **Notes:** Addressed and named as Shin (`15:43`, `15:88`), per ruling 25;
  not "Mr. Fisher". Read the Radio Room description out (`15:49-50`).

### Ben Lee — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Flat, direct: "My people want to arm" (`15:65-68`).
- **Physical state:** "I helped carry the mattresses" (`15:80-81`).
- **Knowledge update:** Gives K-1204-14 (Valley Hill).
- **Pending decision:** Valley Hill's wish to arm is unanswered by the
  Machine: "Then they'll do it without the Machine saying anything"
  (`15:77-78`). Clay: the Machine does not arm (`15:108-110`).
- **Plans:** Eyes on every Hill dock by Friday are Clay's order to the
  Avatars (`15:110-112`).
- **Open with:** Clay: "Sir" (`15:78`); one of the three silent reps.
- **Notes:** Valley Hill: "farms and long dark docks and the most water
  between neighbors" (`15:62-64`).

### Matt Aurthur — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Shaken: the fish market, open "since my
  great-grandfather" (`15:83-86`).
- **Physical state:** In his suit (`15:83`).
- **Knowledge update:** Gives K-1204-14 (Five Points). Learned of the
  fish-market closing from Doyle (`15:84-85`).
- **Pending decision:** None stated.
- **Plans:** The fish market will close at four from Thu Dec 5.
- **Open with:** Clay: "You saw it, Clay, you came through" (`15:84`); not
  counted among the three silent.
- **Notes:** Not in the back room on the page; the family's restaurant is
  where the back room is (`14:55-58`).

### Graham Canova — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** The Captive Mind. Unstated after the table.
- **Emotional state:** Quiet, as always (`15:93`); "did not need to say it
  twice" (`15:126-128`).
- **Physical state:** —
- **Knowledge update:** Gives K-1204-14 (Bridgewater); in K-1204-16.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "On Monday it was Graham alone" (`15:133-135`); one of
  the three silent reps. His Bridgewater line, "since November", "landed"
  (`15:93-97`).
- **Notes:** The Dawson kid has been seen icing the knee behind the field
  house (`15:40-42`).

### Doyle — as of Ep 4 / Scene 2 (behind the bar, Aurthur's back room)

- **Location:** The short bar at Aurthur's back room, Five Points
  (`14:60-61`, `14:106`). CANON?-flagged (`14:65`).
- **Emotional state:** Not shown.
- **Physical state:** —
- **Knowledge update:** Told Matt Aurthur the fish market would close
  (`15:84-85`).
- **Pending decision:** —
- **Plans:** —
- **Open with:** Clay: puts a bourbon in front of him without being asked
  (`14:106-108`).
- **Notes:** "Has poured for underage Laurel Park boys for thirty years"
  (`14:60-61`). Silent.

### The Plantation Walk runner (unnamed, fifteen) — as of Ep 4 / Scene 3 (Tech Room)

- **Location:** The Tech Room bench; left after Clay's second "Thank you"
  (`15:266`).
- **Emotional state:** Waiting "to see what I did with it" (`15:237-239`).
- **Physical state:** Came down the canal in the dark under a curfew with
  the folder in his coat (`15:204-206`).
- **Knowledge update:** Does not know the contents (nothing on the page).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Sir" (`15:237`); "He runs for me still" (`15:202-203`).
- **Notes:** Unnamed by design "and the Board has already got one name it
  should not have" (`15:202-204`). "In your hand" (`15:210`).

### The Avatars (twenty to twenty-five) — as of Ep 4 / Scene 3 (the Captive Mind)

- **Location:** Along the Basement Table walls, then up to the lounge and
  kitchen after half past eight (`15:25-30`, `15:144-146`).
- **Emotional state:** Afraid; "Fear fills a room" (`15:32`).
- **Physical state:** Hands in their coats (`15:29-30`).
- **Knowledge update:** Present for K-1204-12 to -16.
- **Pending decision:** Ordered to put eyes on every Valley Hill dock by
  Friday (`15:109-112`).
- **Plans:** As ordered.
- **Open with:** Clay: they came "without being called" as to the projection
  booth Monday (`15:27-29`; Ep 2 `06:81`).
- **Notes:** Scouts "who are not Machine and want to be" (`15:26-27`).

### Mentioned only: Arcadia, Mrs. Taylor, Mrs. Zanaty, Page Pinker, Van Buuren, Huron, Kango and Kongo, Vance, the Seat Member, Mr. and Mrs. Brun

- **Arcadia Snyder:** Out every night this week, in at four, tells Rachel
  nothing (`14:123-126`). Not on the page; no state change beyond K-1204-07.
- **Mrs. Taylor:** On her dock Tue Dec 3 with a light, "in her coat over her
  nightgown" (`14:144-149`); Park Walk reviewer (`13:69-70`). Off page.
- **Mrs. Zanaty:** On a dock with a light Tue Dec 3 (`14:156-158`;
  `16:63-65`); asleep, Wed night, when Ron leaves (`16:62-63`). On the
  Board's list (K-1202-03).
- **Page Pinker:** "not on the gate" Wed (`13:132-133`). Not seen.
- **Van Buuren:** Never met by Clay; sent the folder (`15:176-183`, `15:209`).
  Not on the page.
- **Huron:** The go-between through whom Van Buuren asked not to be met
  (`15:181`); not asked anything (`15:273`). Not on the page Dec 4.
- **Kango and Kongo:** Absent from the Tech Room (`15:195-197`).
- **Vance:** "a boy from the Board" Monday, remembered (`15:185-187`,
  `15:285`); "You did well" (`15:146-147`).
- **The Seat Member:** Chair empty "as it is most Wednesdays" (`15:22-24`).
- **Mr. Brun:** The chart "square, the way he hung it" (`13:30`); the bag,
  "my father's" (`15:262`); a cellar and a lintel (`16:138-139`); with
  Mrs. Brun he built the sit-down hull into the Fon Brun (`16:93-102`). Dead since May 2002.
- **Mrs. Brun:** The radio "the way my mother kept it" (`13:24`); "my dead
  mother's kitchen" (`13:49`). Dead since May 2002.

### Walk-ons — as of Ep 4

- **Location / notes:** The Zirconia boy on the second-floor landing and the
  freshmen he told (`13:97-100`); the two Junior Board girls with Lamar
  (`13:107-108`); the chemistry teacher "did not look at me" (`13:104-105`);
  the field crew re-chalking the hashes (`13:117-118`); the Radio Room's boy
  on shift (`15:46-49`); the fourteen monitors (`13:93-95`); no one on the
  Five Points decks (`14:33-44`); the Dawson kid, icing his knee behind the
  field house (`15:40-42`). No one on the lake Wed night (`16:109-116`). None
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
  the bag on the chair, unopened (`20:282-291`). He came home "up my own
  water" in the dinghy (`20:277-279`); where it is tied is not stated. The Fon
  Brun was not taken ("dont bring the big boat", `17:342`).
- **Emotional state:** Counting. Warm things (the door, the glass), "a card
  with no chair", "a window that went out and came back", "nobody in my bed"
  (`20:287-296`). The second question asked inwardly, unanswered
  (`20:226`). "I did not think about the thing I was not thinking about"
  (`20:290-291`).
- **Physical state:** Smoked a blunt on the porch (`20:41-47`); climbed forty
  minutes up the hill and down in the dark; "the chalk still in my nose"
  (`20:286`); pine needles on his coat (`19:10`); lay down in his clothes,
  "which I never do" (`20:284-285`); slept.
- **Knowledge update:** see ledgers/knowledge.md, K-1205-00 to K-1205-33. New:
  the Pinkers' "martial law" from tonight and the train (K-1205-05); three asks
  (K-1205-06); 1913 (K-1205-07, -08); Votolato and Eve Laswell at the Board's
  table (K-1205-04, -09); the Panorama card (K-1205-11); the way up, the
  fortress, the chalk, *Enemies* (K-1205-15 to -22); Sophie's answers and
  prediction (K-1205-25 to -28); "Mondamin. Tomorrow. Daytime" (K-1205-30).
- **Pending decision:** The folder, unopened, in the bag on the chair
  (`20:284`). Wittle's ask: speak to the reps before Friday's game; he said he
  would (`17:292-294`); the three asks not yet carried. The Mondamin meeting
  tomorrow by day (`20:239-244`). The drawing of the wall's shape he cannot
  yet make (`20:35-37`).
- **Plans:** Mondamin, Friday, daytime, per Sophie (`20:239`). Nov-2003 hint:
  "Friday has a football game in it. I am going to try to let it"
  (`20:298`). Not Dec-5 Clay's plan beyond that.
- **Open with:** Lamar: no contact all day, nothing on his phone (`19:200-203`),
  not home (`20:282`); unchanged on the surface; the absence not named
  (`19:71`). Sophie: "a guest" in her room (`19:214-218`); asked once and
  stopped (`20:79-81`, `20:132-134`). The Board: "Sir"; he withheld his theory
  from Eve (`17:271-278`). Rachel: not looked at (`18:75-80`).
- **Notes:** Nose to the room at Vestavia, once (`17:86-88`); to the wall,
  once (`18:130-131`); to Sophie's room, once, "I will stop telling you I do
  this" (`19:71`): three sniffs in the Ep 1 form. Opens every scene with
  "Joel." (`17:9`; `18:7 [cut in voice pass; device only]`; `19:7 [cut in voice pass; device only]`; `20:300`). No cuss. "I am not going to say
  more about that" (`19:238 [cut in voice pass; device only]`). A burst caught and taken back: "I am putting
  the wrong girl on her" (`20:127-130`). Broke Wittle's first ask that night (on the water
  after dark, `18:72-74`, `20:277-279`).

### Sophie Laswell — as of Ep 5 / Scene 4 (her room above South Cove, Thu Dec 5)

- **Location:** Her room in the rock above South Cove: last on the page at the
  window with the blanket round her, then unseen after Clay leaves
  (`20:236-238`). Her lamp goes out once and comes on again a few seconds
  later (`20:269-273`). Alone, as far as the page shows; her aunt's lavender in
  the room (`19:74-77`).
- **Emotional state:** As Clay sees it: composed, "choosing which true thing to
  give you, not whether" (`20:64-66`); happy only at the cup (`19:174-177`);
  flat, "not frightened", when she predicts (`20:201-202`); "the long look"
  (`20:75`). She smiles once at his arrival, "mostly in the eyes"
  (`19:30-34`), and once more, "the small Sophie smile ... gone almost before
  it came" (`20:110`).
- **Physical state:** In a grey oversized sweater, bare feet on warm stone,
  dark hair down, no makeup, a thin gold chain at her throat going under the
  sweater (`19:22-28`); in bed under covers with the set on, then with a
  blanket on the loveseat (`19:132-135`; `20:41`). Smoked with Clay. The room
  and glass are warm "from somewhere" (`19:44-45`).
- **Knowledge update:** She says and does K-1205-12, -18 to -23, -25 to -28,
  -30. Not shown learning anything on Dec 5 except what Eve tells her, which
  she says she was told "the same day" (K-1205-27).
- **Pending decision:** Mondamin tomorrow by day, "so you can't say I
  cancelled" (`20:239-244`).
- **Plans:** Per her: Mondamin Friday, daytime (`20:239`). "Before." What she is
  waiting to do "before" is not stated (`20:255-260`).
- **Open with:** Clay: he is "the first one who came" (`19:40-41`); she needs
  "to know if I was right" that he would find the pine (`20:255-256`); she
  asks him no question about Lamar. Eve: "She tells me everything. She's my
  aunt" (`20:177`).
- **Notes:** Does not smile at most people (`19:30`); the small smile for "about
  three people" (`19:32-33`). Embeds: the house is invisible unlit (`18:157-161`).
  Over-analyzes *Enemies* ("thirty minutes out of three seconds"): the cup scene
  run back three times, narrates "the nothing" through the episode (`19:137-193`).
  Pauses to choose (`20:63-66`, `20:177-178`, `20:243`). Stands at a seam in the
  rock and opens a door (`19:221-225`). Half-beat stillness at the wall's shape
  is not shown; "she let me" look (`20:34-35`).

### Eve Laswell — as of Ep 5 / Scene 1 (Vestavia, the Board's table)

- **Location:** Vestavia, second floor, back room, Wittle's left, at eleven
  (`17:105-110`). Not seen leaving. Per Sophie, later in the day she told
  Sophie what Clay said (`20:166-170`; place and hour not stated).
- **Emotional state:** "Amused, in the way a person is amused who has read the
  last page" (`17:108-109`); "Dry. Amused" (`17:250`). Held Clay's eye "a half
  second longer than the sentence needed" and said "Of course it does"
  (`17:283-286`).
- **Physical state:** Gray hair cut short; no jewelry; reading glasses pushed
  up, then down for her question, then up again (`17:107-108`, `17:250`,
  `17:286`). Lavender (`17:89-90`, `17:116`).
- **Knowledge update:** She does not learn anything new on the page. She
  "already know[s] the answer to a question she lets others ask" (`17:273-275`,
  as Clay reads it). Sophie reports she "liked" his answer (`20:168-170`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Wittle: "Eve." / "It's one question, Stephen" (`17:253-255`);
  they use first names. Clay: "a woman I knew by sight and had never been
  introduced to" (`17:105`). Sophie: tells her everything (`20:177`).
- **Notes:** Treasurer; the card at her place read *E. Laswell* (`17:109-110`);
  not "Miss" or "Ms." The only person at the table who looked amused. Clay: "a
  woman I did not understand on Thursday" (`17:105`).

### Mr. Wittle (Stephen) — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, the center chair, at eleven (`17:96`). Not seen
  leaving.
- **Emotional state:** "Still, exact" (`17:98-99`); "almost smiled" at Clay's
  answer (`17:280`); did not look at his paper until the third ask
  (`17:171-172`, `17:203-205`).
- **Physical state:** A single sheet in front of him, hands flat either side
  (`17:99-100`).
- **Knowledge update:** Not shown learning. He knows the Fon Brun's sit-down
  and the dark running light (`17:194-196`; Q75).
- **Pending decision:** The Board's three asks stand (`17:192-208`); the
  reps to be spoken to before Friday's game (`17:292-294`).
- **Plans:** The train into Tuxedo "Soon. Days." (`17:183`); the Pinkers on the
  water from tonight (`17:172-174`).
- **Open with:** Clay: "Clay. Thank you for coming" (`17:160`); "You know your
  history" (`17:214`). Eve: "Eve." / "Stephen" (`17:253-255`). Fake: Clay calls
  him "Fake's father ... everything Fake is not" (`17:96-99`).
- **Notes:** "He said *lengthened* the way my father would have said it"
  (`17:188 [cut in shape pass]`). Never lost a key. President of the Board; before that President
  of the Machine, "in the chair I sit in now" (`17:96-98`). Sophie: "Mr.
  Wittle says what he's told" (`20:162`). Alive on the page.

### Mr. Fisher — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, Wittle's right, at eleven (`17:102`). Not seen
  leaving.
- **Emotional state:** Not stated beyond the breath: "stopped breathing
  through his mouth for a moment" at "1913" (`17:212`); "breathed" when Clay
  answered Eve (`17:280`).
- **Physical state:** "A heavy man who breathes through his mouth and watches
  you while he does it" (`17:102-103`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: watched; not addressed. Wittle: his president.
- **Notes:** Vice President (`17:102`). Not the freshman Shin Fisher (ruling
  25); Clay names him only "Mr. Fisher". Silent.

### Mr. Smith — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, the Board's table, at eleven (`17:119`). Not seen
  leaving.
- **Emotional state:** "Cold the way Matt does not feel cold" (`17:120`). Did
  not look at Clay "once in the hour" and "did not look up" at the close
  (`17:296-297`, `17:296`).
- **Physical state:** "Polished the way Matt is polished" (`17:119-120`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "which I noted, and have not resolved" (`17:121`). Matt
  Smith: his son.
- **Notes:** First name not given. Said nothing on the page.

### Mr. Taylor — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, at the end of the table beside Mrs. Taylor, at
  eleven (`17:123-125`). Not seen leaving.
- **Emotional state:** Composed; not stated beyond that.
- **Physical state:** "In the good black the old families wear"; "hands
  folded" (`17:123-125`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: not addressed. Whitney: his daughter (Mrs. Taylor says
  "Give Whitney our love", `17:294-295`).
- **Notes:** Silent. First name not given.

### Mrs. Taylor — as of Ep 5 / Scene 1 (Vestavia)

- **Location:** Vestavia, at the end of the table, at eleven (`17:123`). Not
  seen leaving.
- **Emotional state:** Composed; "She did not look like a woman who had done
  that" (stood on her dock Tuesday night, `17:128-133`).
- **Physical state:** In good black, hands in her lap (`17:124-125`).
- **Knowledge update:** She does not know Clay knows of the dock light
  (`17:295-296`; Clay learned it in K-1204-08).
- **Pending decision:** Park Walk: Lamar said Mrs. Taylor would want it before
  the Board (`13:69-70`); not mentioned at the table.
- **Plans:** None stated.
- **Open with:** Clay: "Give Whitney our love" "landed on me like a hand"
  (`17:294-296`). Whitney: her daughter. Lamar: not mentioned.
- **Notes:** Spoke once, at the close, as Clay stood. "That is the whole
  Board, in one woman's hands in her lap" (`17:132-133`).

### Mr. Votolato — as of Ep 5 / Scene 1 (Vestavia, the far right)

- **Location:** Vestavia, the seventh chair, far right, at eleven (`17:135-137`).
  Not seen leaving.
- **Emotional state:** Looked at his own hands when Eve asked her question
  (`17:280-281`). Not stated otherwise.
- **Physical state:** Seated; not described beyond that.
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: nodded to him, once, "a father's nod, the nod of a man
  whose daughter has been on your boat" (`17:296-298`); Clay nodded back.
  Kennedy: his daughter (`17:139`).
- **Notes:** Kennedy's father; on the Board's Monday list for three unaccounted
  nights in November (`17:139-141`; K-1202-03); "Sitting at the Board's table"
  (`17:143`). Ruling 6; CANON? at `17:170 [cut in voice pass; device only]`. Silent.

### Vance — as of Ep 5 / Scene 1 (Clay's dock, 7:40 a.m.)

- **Location:** Last on the page on Clay's Fon Brun, being run in to school
  "because the rule is the rule" (`17:43-44`); later not on the page.
- **Emotional state:** "He looked at the card in my hand and not at me"
  (`17:35-36`); said nothing the whole way (`17:43-44`).
- **Physical state:** Dropped by a grey launch that backed away "before his
  second foot was down" (`17:20-22`).
- **Knowledge update:** Not shown learning; says the Board did not tell the
  liaison office, "They don't, when it's the whole table" (`17:35-37`), and that
  "all of them" were to be present, "That's what I heard the launch man say"
  (`17:41`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Do you know what it's about" / "No sir"; Clay "let him
  say" nothing (`17:33-44`). The Board: its liaison; "sir" to Clay.
- **Notes:** Brings the summons at 7:40 as he did at 7:52 on Dec 2
  (`05:63`); the launch leaves before his second foot. "Sir" (`17:35`,
  `17:41`). FS-13.

### The monitor (unnamed, one of the fourteen) — as of Ep 5 / Scene 1 (under the flags)

- **Location:** Under the flags at the school's west door, where he left Clay
  after walking him back across the lawn (`17:301-305`). The meeting room's
  outside door beforehand (`17:301`).
- **Emotional state:** Silent.
- **Physical state:** Grey coat, hands behind his back (`17:48-49`).
- **Knowledge update:** None shown.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: "two steps behind me" on the walk (`17:69-70`); the
  teacher: said "Mr. Brun" at sight of him (`17:50`).
- **Notes:** One of the fourteen (Ep 2, K-1202-04), here an escort.

### Walk-ons — as of Ep 5

- **Location / notes:** The grey launch and its "launch man" who told Vance
  "the whole table" (`17:20-22`, `17:41`); the teacher who says "Mr. Brun"
  without being asked (`17:50-51`); the Board's secretary, whose hand wrote the
  card (`17:25`). Not on the page: Pinkers (none seen on the water,
  `20:277-279`). None carries state forward.

### Mentioned only: Lamar, Rachel, Pete, Whitney, Kennedy, Matt Smith, Fake, Mr. and Mrs. Brun, Audrey Stone, Mr. Panorama, Hark's absence

- **Lamar Artare:** Not on the page; Clay "had Lamar" when he did not look at
  Sophie (`19:16-17`); "Lamar is" the prettiest girl in the Park, "and Audrey
  Stone, and Whitney when she sings" (`19:24-26`); holds out bread "the way
  Lamar holds out bread" (`20:43`); "the way Lamar looks at a thing she will not
  see again; no; I am putting the wrong girl on her" (`20:127-130`). Her mug
  washed and put away (`17:13-14`, `18:9`). Whereabouts unstated; Q74.
- **Rachel Snyder:** Her window lit at the Snyder dock at half past six; Clay
  avoids her (`18:75-80`); the dock "dark now" on his return (`20:277`).
- **Pete Mart:** Ties up at South Cove "four nights out of seven" (`18:23-25`);
  Sophie: "the way Pete does" (`20:90`); "Ask Pete" (`20:111`); lists the five
  founding families "at fires" (`20:115-116`); calls *Enemies* "the one where
  nothing happens" (`19:125-126`).
- **Whitney Taylor:** Told Clay of her mother's dock light in the back room
  (`17:126-130`); "Whitney tried [*Enemies*] and stopped" (`19:125`); Mrs. Taylor's
  "Give Whitney our love" (`17:294`).
- **Kennedy Votolato:** The Board's Monday list, via her father (`17:139-141`);
  "whose daughter has been on your boat" (`17:298`).
- **Matt Smith:** His father at the table (`17:119-120`).
- **Fake Wittle:** Mr. Wittle is "Fake's father ... everything Fake is not"
  (`17:96-99`). Not on the page.
- **Mr. Brun:** "My father sat at this table" (`17:190`); told Clay about
  1913 (`17:216`); "the handle of my father's lantern is worn where his thumb
  went" (`18:92-93`). **Mrs. Brun:** "my mother taught me" to smell a room
  (`17:86-87`). Both dead since May 2002. Clay's grandfather "would have
  approved" the roofless porch (`20:15`).
- **Audrey Stone:** One of the prettiest girls in the Park (`19:25`). Not on the
  page.
- **Mr. Panorama:** A name, a card at the Board's table, a family, land, "a
  man, or there isn't" (K-1205-11, -26). Not on the page.
- **Hark:** Not named on the page on Dec 5. Canon: Mr. Panorama is Hark
  (`bible/factions.md:309-313`); Sophie's "someone I trust more than the
  Board" is unnamed (`20:63`). Not Clay's knowledge.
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
Canova across the field. Pete is on the page until `24:82`. Recorded as shown;
nothing is projected into Dec 7. Forward hints are Nov-2003 Clay's and are
marked. Thirteen named characters are present on the page (Clay, Sophie, Lamar,
Pete, Rachel, Arcadia, Dev, Matt Smith, Kennedy, Fake, Ron, Whitney, Graham);
three more (Evan Stone, Shin Fisher, Ben Lee) are on it by telephone report only.

### Clay Brun — as of Ep 6 / Scene 4 (his bed, past twenty past one, Sat Dec 7)

- **Location:** The Brun house, his bed, alone, clothes off "this time", blinds
  up, the canal grey; the dock below with Pete's banked coals still warm under
  two splits (`24:213-222`). The bag, with the folder, is "on a chair at home"
  (`24:107-109`). The dinghy is back at his dock (`21:286`); the Fon Brun is on her
  lift (`21:30`); the pontoon went on with Matt (`24:213`).
- **Emotional state:** "Happy ... and a fucking fool", both true (`24:106-114`);
  "a Friday in which I did not think about anything" (`24:208-211`); keeping a count
  of Sophie's sentences (`21:60`); noticed that he carried the Board's words
  unchanged and did not stop (`21:77-84`); stepped between Rachel and Lamar for
  himself, "not to my credit" (`22:262-267`).
- **Physical state:** Drank the honey and fire cup (`24:76-78`); "the smoke of two
  fires in my hair" (`24:221`); slept "the way I had not slept since the fall"
  (`24:222`); was on his feet the whole third quarter, per Pete (`24:68-70`). Woke Friday in his clothes
  (`21:16`).
- **Knowledge update:** see ledgers/knowledge.md, K-1206-00 to K-1206-39. New: the
  Pinkers on the water, at the doors, counting (K-1206-02, -24, -26, -35); the
  Board's three sentences carried (K-1206-05); Sophie known to the old people
  (K-1206-07); Q35 answered, the "him" she argues with (K-1206-10); the chalk
  (K-1206-11); the golf rule (K-1206-19); Rachel's question (K-1206-22); the minute
  (K-1206-33). Not known: that Pete is gone (K-1206-36).
- **Pending decision:** Pass on Rachel's "Tell him I went with Arc" (he agreed,
  `24:179-181`; whom she meant he took to be Pete, `24:183`; nothing on the page
  says he does). The Ball Saturday (`24:233`). The folder unopened (K-1206-01).
  Matt Aurthur not raised; the three sentences' content (Q88); the eyes on Valley
  Hill due Friday (K-1204-15) not mentioned. Rachel's question unanswered, "I did
  not know the answer" (`22:262-265`). Arcadia "not gone back to" (`22:96-98`;
  `24:109-110`).
- **Plans:** None stated beyond the Ball tomorrow ("Saturday is the Ball. You will
  have Saturday next", `24:250-251 [cut in voice pass; device only]`; Nov 2003).
- **Open with:** Lamar: the minute and "Go to bed, Mr. President" (`24:128-155`);
  she did not come home (`24:220`); he had "decided not to ask her things"
  (`22:36-40`). Sophie: "You came up the hill. That answered it"; "Go win it
  anyway" (`21:271`, `21:271`). Pete: "You alright, Clay" / "Yeah"; the cup; the
  hand on his neck (`22:236-239`; `24:66-78`); he takes Pete to be on the island with the fire, as after every win (`24:183-189`; K-1206-36). Rachel: "I'm asking her, Clay"
  (`22:258`). Arcadia: the hand raised "to a car", the cup unseen (`22:99-100`;
  `24:103-104`). Graham: two fingers (`23:164-167`). The Board: carried unchanged
  (`21:77-81`).
- **Notes:** Nose to the cafe, once (`21:219-220`), the island, once, "standing on
  the Five Points launch" (`24:51-52`): two sniffs. Counts: the nine on the pontoon
  (`22:271-274`), eight Pinkers at the gates (`23:106`), the launch's three
  (`23:30-31`), and not the boarding after the win (`23:255`). Opens scenes 1 and 4
  with "Joel." (`21:9`; `24:7`); one cuss, as self-judgment (`24:112`). Takes the
  dinghy to school and the cafe; the Fon Brun stays on her lift (`21:30-31`).
  Flags: the hood (`22:42`); the bowl, "I have made a new one" (`23:202`).
  "I am leaving it as I took it" or "where it fell" three times (`22:122-126 [cut in voice pass; device only]`,
  `23:126-127`, `24:250 [cut in voice pass; device only]`).

### Sophie Laswell — as of Ep 6 / Scene 1 (Cafe Mondamin, leaving down the alley)

- **Location:** Last on the page walking "down the alley into the blue" from the
  upper deck at Cafe Mondamin (`21:273-274`), after about an hour (`21:282`). Off
  the page thereafter. Not at the dock, the game or the island (she said she would
  not be at the island, `21:261`).
- **Emotional state:** Flat, patient, kind: "the look she has that is mostly
  patience" (`21:266-267`); lets him keep score (`21:174-175`); a reason she does
  not give for the Thursday argument beyond "a person she can argue with"
  (`21:211-212`).
- **Physical state:** Long dark coat buttoned to the throat, grey sweater, the chain
  at her throat going down into it (`21:118-120`, `21:265`); eyes grey with some
  green in daylight, "a head under me" seated (`21:150-152`); chalk on her sweater sleeve,
  which she pushes down (`21:217-225`). Drank the pale sweet
  drink the waitress brought (`21:135-138`).
- **Knowledge update:** She says and does K-1206-07 to K-1206-13; learns who will be
  on Clay's dock, in his order (K-1206-12). Not shown learning anything else.
- **Pending decision:** The Ball tomorrow: "Tomorrow I am [every senior girl in the
  Park]" (`21:255-259`). Not at the island after (`21:261`).
- **Plans:** Per her: the Ball; "Don't look for me" at the island (`21:261`).
- **Open with:** Clay: "You came up the hill. That answered it"; she lets him keep
  score and said "It's not a hard show to watch" (`21:171-172`, `21:171`). The old
  people and the waitress: known by name (K-1206-07). "Him": argued with on
  Thursday, asked not to (K-1206-10). Lamar: "Hm", "the whole of her opinion"
  (`21:244-245`).
- **Notes:** Eyes on something past you, a coot (`21:189-192`); turns the cup a
  quarter, handle toward her (`21:170`), then sets it with the handle toward Clay,
  "which I noticed, which she saw me notice" (`21:259-261`); the sleeve covered "the
  way you would cover a bruise" (`21:222-225`); pays with two old coins the waitress
  holds "a half second longer than coins need" (`21:265-278`; Q96). Says "Mornings"
  (`21:142`). Foreknowledge beats on this day: Q67 note, ruling 46.

### Lamar Artare — as of Ep 6 / Scene 4 (the island, leaving on the girls' boat about midnight)

- **Location:** Last on the page going "up the stone into the light" from the far
  rock, barefoot, shoes in hand, to the girls' boat (Whitney at the wheel, three
  senior girls) "because the girls' boat was going" (`24:148-153`). Not at the Brun
  house at twenty past one (`24:220`). Where the boat goes is not on the page.
- **Emotional state:** As Clay sees it: closed and warm in turn; hood up on the
  dock, down on the lantern path "exactly the girl I had tied up at the dam for",
  up at the island (`22:42`; `23:73-76`; `24:120-121`); "Here and there" with no
  weight (`22:251`); on the rock, quiet, "A little [drunk]" (`24:135-139`).
- **Physical state:** In Clay's old fleece, hood up (`22:25-26`); hair down on the
  path (`23:84-88`); barefoot on the cold rock (`24:124-125`); "A little" drunk
  (`24:138`).
- **Knowledge update:** She says and does K-1206-15, -20, -22, -23, -25, -28, -29,
  -33, -34. She hears Rachel's question and answers it with "Here and there"
  (K-1206-22). She is not shown learning anything.
- **Pending decision:** "I'll come to the island after. An hour" (kept, at eleven,
  `23:236`; `24:118`); "Save me the rock" (kept, `24:128`). The fitting "at eight"
  (`23:236`; `24:149`; Q90).
- **Plans:** Per her: the fitting at eight with Whitney and the girls (`23:235-236`).
  Nothing else stated.
- **Open with:** Clay: the minute; her hand flat on his chest twice (`23:232`;
  `24:150-151`); "Go to bed, Mr. President"; "You're good, Clay. You were always
  good" (K-1206-33). Rachel: "Your here or your there?" (`22:253`). Arcadia: her
  back to him "the whole time he was on that dock" (`22:102`). Whitney: heads
  together on dresses (`23:81-83`, `23:156`). Pete: "Water" before him (`22:209-210`).
  Sophie: "Hm", unshown from her side.
- **Notes:** Sets her feet "the way my father set his" (`22:206-207`). Hand in his
  coat pocket on the pontoon, still at the Pinker light (`22:277`; `23:41-42`).
  Screamed into his coat at the win (`23:209-210`). Says "Where else" (`22:32`). No
  tell shown (the pause before "eighteen" is not on the page on Dec 6). Not named by
  anyone but Clay and Rachel.

### Pete Mart — as of Ep 6 / Scene 4 (the island's center fire ring, last on the page)

- **Location:** Last on the page at the center ring of the island with the big fire,
  after the pontoon's arrival, hand on the back of Clay's neck, a cup handed over,
  Rachel at his other arm (`24:56-82`). Nothing on the page places him after
  `24:82`: he is "where everyone assumes he is" (`24:183-189`), and is evidenced
  only by the coals he banked on Clay's dock before loading (`24:213`) and, at about
  one, the center fire "still going", "taller than a man" (`24:200-202`, seen by Ron
  and Clay from the pontoon).
- **Emotional state:** Jovial, as at every win; "satisfied with the fire" at the dock
  (`22:239-243`); on the rail, arms up, "not shouting" (`23:212-215`).
- **Physical state:** Six-three, "warm from the fire" (`24:74`, `24:73-74`); took the
  cup from another man's hand (`24:66-68`). No injury or fatigue shown.
- **Knowledge update:** He says and does K-1206-18, -19, -21, -25, -28, -29, -31. He is
  not shown learning anything.
- **Pending decision:** None stated by Pete. (Clay's reading is that Pete "stays"
  with the center fire until it is a bed, `24:183-189`; that is Clay's account of
  custom, not a statement of Pete's.)
- **Plans:** None stated by Pete.
- **Open with:** Clay: "You alright, Clay" / "Yeah" (`22:236-239`); the cup and the
  hand on his neck (`24:73-78`). Rachel: said something into her hair "that made her
  stop walking" (`24:79-82`; Q91). Lamar: said "Water" before him (`22:209-210`).
- **Notes:** "Of course you did" (`22:135`); "Mr. President" (`22:131`; `24:66`);
  "Captain of Laurel Park ... a thing the path does" (`23:70-71`); tends fires to the
  end (`22:233`); his father's wooden-shafted seven-iron and the Fairway bucket
  (`22:148-157`); his father is dead, "in the ground longer than my parents"
  (`22:152-153`). Silent after `24:82`; no scene state is recorded for him after it.
  The man in the white suit is not on the page.

### Rachel Snyder — as of Ep 6 / Scene 4 (the island, boarding the cat with Arcadia)

- **Location:** Last on the page crossing "the raft to the cat" with "Arcadia's coat
  round her", not looking back at the fire (`24:178-182`). Home is not stated.
- **Emotional state:** Walks, cannot sit, "already not sitting down" (`22:128-129`);
  turned on Lamar with a plain question and let it go when Whitney sang (`22:245-260`);
  stopped walking at what Pete said (`24:79-81`); "did not look back" (`24:182`).
- **Physical state:** The flask at the game (`23:155`); three balls hit fast
  (`22:198-199`).
- **Knowledge update:** She says and does K-1206-18, -19, -22, -31, -36. She is not
  shown learning anything; the answer to her question is "Here and there".
- **Pending decision:** "Tell him I went with Arc" (`24:179-181`): the "him" is not
  named by her. The question to Lamar, unanswered.
- **Plans:** Per her: home with her brother (`24:178-182`).
- **Open with:** Lamar: "Your here or your there?" (`22:253`). Clay: "I'm asking her,
  Clay" (`22:258`); he stepped between them. Pete: what he said into her hair (Q91).
  Arcadia: goes with him.
- **Notes:** Look "since the seventh grade for anyone who gets between her and a thing
  she is walking toward" (`22:255-258`). Stopped twice, once at the dock (`22:247`)
  and once at the island (`24:80-81`).

### Arcadia Snyder — as of Ep 6 / Scene 4 (the cat, tied outside the island's raft)

- **Location:** In the cat tied outside the raft, where Rachel boards with him after
  midnight (`24:100-105`, `24:178-182`). Destination not stated.
- **Emotional state:** Watching, silent; "the hand you raise to a car" (`22:99-100`);
  his face "turned toward the beach" (`24:102-103`).
- **Physical state:** Hands in his pockets at the house end (`22:92-93`); the
  sister's coat over himself and Dev in the boat (`24:102`).
- **Knowledge update:** He is the on-page watcher of K-1206-17 and K-1206-32. Not shown
  learning anything.
- **Pending decision:** He "would follow in the cat" (said, `22:272-274`; done).
- **Plans:** None stated on the page. (Ep 8 gives Rachel words of his from Friday
  that are not on this page, Q92.)
- **Open with:** Lamar: her back to him (`22:102`). Clay: hand raised, hand
  returned (`22:99-100`); the cup raised and not seen (`24:103-104`). Rachel: takes her
  home. Dev: with him.
- **Notes:** Tuned Mercury, "the same small well-fed sound a quarter mile out"
  (`22:83`); tied at the house end, "forty feet from the fire", and did not come to the
  fire (`22:91-94`); spoke one sentence on the dock (`22:272-274`). Not at the stadium
  on the page. Alive.

### Dev Lavoie — as of Ep 6 / Scene 4 (the cat, tied outside the island's raft)

- **Location:** In the cat with Arcadia at the island, tied outside the raft
  (`24:100-102`). Whether she leaves with the cat after midnight is not stated
  (`24:178-182` names only Rachel and Arcadia).
- **Emotional state:** Silent; "stood where Arcadia stood and said less than he did"
  (`22:87-89`).
- **Physical state:** Under the sister's coat with Arcadia (`22:84-85`; `24:102`).
- **Knowledge update:** Not shown learning anything. First on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: "Arcadia's" (`22:85-86`). Clay: "You have not met Dev."
- **Notes:** The superintendent's daughter (`22:86-87`; `characters/supporting.md:74-76`).
  She is a girl: "she stood where Arcadia stood". Never speaks.

### Matt Smith — as of Ep 6 / Scene 4 (the Smiths' pontoon, Clay's dock, twenty past one)

- **Location:** At the wheel of the Smiths' pontoon, putting Clay on his dock at twenty
  past one (`24:213`); after that, not stated. The pontoon carries Kennedy, Fake and Ron
  (`24:193-200`).
- **Emotional state:** Bored, easy; hit his ball "clean and bored and did not watch it
  go" (`22:195-197`).
- **Physical state:** In shorts, bald head bare, in December (`22:113-114`; `24:195`);
  stood in the lake to his knees on a dare and was not cold (`24:92-94`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Kennedy: under his arm at the game (`23:154`); she watched him in the
  lake (`24:94-98`). Pete: "*Pete*" "the way you say a dog's name" (`22:127-128`).
  Clay: put him on his dock.
- **Notes:** Drives the pontoon both ways (`22:113`; `24:195`); his hand "on the throttle
  the way you would rest it on a dog" (`22:114-115`); played golf for a summer and quit
  because it made him cold (`22:195-196`). His father, Mr. Smith, sat at the Board's
  table (K-1205-04); not on the page here.

### Kennedy Votolato — as of Ep 6 / Scene 4 (the pontoon, asleep against the roof post)

- **Location:** On the Smiths' pontoon, asleep against the roof post before it
  cleared the raft (`24:195-197`); after Clay's dock not stated.
- **Emotional state:** "About to say a thing she had been not-saying all week" and did
  not (`24:94-99`; Clay's guess, `24:95-97`).
- **Physical state:** Coat to the ankles (`22:117`); hair in her mouth all night, then
  "out ... for the first time all night" asleep (`24:196-197`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** The thing not said (Clay's guess; Dec 10/12 per the sheet).
- **Plans:** None stated.
- **Open with:** Matt: under his arm (`23:154`); watched him in the lake.
- **Notes:** "Absolutely not" to the golf club (`22:192-193`); hair in her mouth
  (`22:117-118`; `23:154`; `24:96`). Her father is on the Board (K-1205-04).

### Fake Wittle — as of Ep 6 / Scene 4 (the pontoon, going through his coat)

- **Location:** On the Smiths' pontoon beside Clay at about one (`24:197-198`); after
  Clay's dock not stated. His own boat was left at Clay's dock (`22:64-65`; Q94).
- **Emotional state:** Loud and warm: "*Captain!*" (`22:121`); hugs Clay, Lamar,
  Whitney (`22:65-76`); the arms round Clay and Lamar at the win (`23:211`).
- **Physical state:** Lost the lighter (Monday, `22:70-74`) and the ticket
  (`22:286`); "found" a lighter that is not Clay's (`24:86-88`); no injury.
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** The lighter, the ticket: neither found, one replaced by a
  stranger's (`24:86-88`). Q35 note.
- **Plans:** None stated.
- **Open with:** Clay: "Mr. President"; stands "a little closer" (`22:290`; `23:151`;
  `24:86`; `24:197`). Ron: stood close enough to make him take an earphone out
  (`22:75-77`). Whitney: known "since she was six" (`22:75-76`).
- **Notes:** Loses things; stands too close; hugs "the way he does" (`22:66-68`); missed
  the ball, then hit the iron basket and rang it (`22:187-190`); walked into the stadium
  without a ticket (`23:113-114`). His father Mr. Wittle is not on the page today except
  as the man who asked (`21:67-69`).

### Ron Zanaty — as of Ep 6 / Scene 4 (the pontoon's stern, facing the island)

- **Location:** The stern of the Smiths' pontoon at about one, "facing back toward the
  island" (`24:199-202`); after Clay's dock not stated. The Zanaty runabout was tied at
  Clay's dock at four (`22:52-53`; Q94).
- **Emotional state:** Withdrawn, watching: "the way you watch a television you cannot
  hear" (`24:89-90`).
- **Physical state:** Earphones in (dead, `22:60-62`; `24:88-89`); one out at the dock,
  at the game (cold, Clay assumes) and once at the island (`22:76-77`; `23:152-153`;
  `24:91`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: she stands in front of him on the runabout (`22:53-55`); she is
  gone with the girls' boat (`24:202`). Clay: "Good night for it" (`24:91`). Fake: close.
- **Notes:** Earphones carry nothing; Clay "had known for a year ... and had never said so"
  (`22:60-62`); "long and loose and perfect" at golf, "in the end zone" (`22:181-184`).

### Whitney Taylor — as of Ep 6 / Scene 4 (the island, leaving on the girls' boat about midnight)

- **Location:** Gone from the island with the girls' boat, Lamar aboard, about midnight
  (`24:148-149`, `24:202-203`). She was at the wheel on the way in (`24:120`).
- **Emotional state:** Singing "not for anyone, just because the water is there"
  (`22:49-52`); stopped when the Pinker light hit the pontoon (`23:40-41`); sang over
  Rachel's question (`22:258-260`).
- **Physical state:** Standing in front of Ron at the windscreen on the way (`22:53-55`).
- **Knowledge update:** Not shown learning anything. "They would" is her reply to her
  parents' love (`22:57-58`; K-1205-10).
- **Pending decision:** The fitting at eight (`23:235`).
- **Plans:** Per Lamar: the fitting at eight with "the girls" (`23:235-236`).
- **Open with:** Lamar: "heads together", "about dresses" (`23:82-83`, `23:156`). Ron: his
  runabout. Clay: kissed his cheek; "Your parents send their love" (`22:55-57`).
- **Notes:** Sings coming up a canal, over an argument, on the pontoon "properly this time,
  with the words in", song unnamed "because it was hers" (`22:281-284`; Q61); first at the
  golf ball "to get it over with" (`22:174-177`).

### Graham Canova — as of Ep 6 / Scene 3 (the Bridgewater rail, across the field)

- **Location:** At the rail of the Bridgewater section, across the field, before the
  game (`23:161-163`); after the win not on the page.
- **Emotional state:** Quiet; "He did not wave" (`23:164`).
- **Physical state:** "A coat too light for the night" (`23:162`).
- **Knowledge update:** Not shown learning anything; "the Board's three sentences
  delivered to Bridgewater" is Clay's gloss on the two fingers (`23:165-167`).
- **Pending decision:** None stated. Not called by Clay (`21:73-75`).
- **Plans:** None stated.
- **Open with:** Clay: two fingers to the temple, returned; "the only exchange I have ever
  had with Graham that I did not walk away from feeling he had told me something I would
  understand later" (`23:167-170`; `08:55-63`).
- **Notes:** Stands "where I would stand, if I were him" (`23:161`).

### The Pinkers — as of Ep 6 / Scene 4 (a launch twice round the island)

- **Location:** Two grey launches on the Limerock in the morning; four on foot at the
  senior dock; a launch down the line of boats at six; eight at the four stadium gates;
  a launch twice round the island after midnight (`21:36-52`; `23:26-47`; `23:104-127`;
  `24:168-173`). Nothing on the page after.
- **Emotional state:** Silent; "They did not look at me. They looked at the docks"
  (`21:44`).
- **Physical state:** Long hull-grey coats; a light on the bow of each launch (`21:41-43`;
  `23:28-29`). CANON?-flagged (`21:52-58`; Q82).
- **Knowledge update:** Not shown learning anything on the page; they read faces
  (`23:116-119`).
- **Pending decision:** None stated.
- **Plans:** None stated. "They are counting" (`23:44`) is Clay's reading.
- **Open with:** The Board's monitors, beside them in the shorter grey (`21:47-49`;
  `23:107-109`). The gang: lit bow to stern, no word (`23:30-33`).
- **Notes:** "Checked nothing." (K-1206-02). None is named. Page Pinker is not on the page.

### Evan Stone, Shin Fisher, Ben Lee — as of Ep 6 / Scene 1 (by the office telephone)

- **Location:** Not stated; reached by telephone before second period (`21:67-75`).
- **Emotional state:** "All three said yes the way you say yes to the weather."
- **Physical state:** Not stated.
- **Knowledge update:** Each has the Board's three sentences from Clay (K-1206-05).
  Content not on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: carried unchanged; "yes".
- **Notes:** Not on the page in person. Ben Lee's family's boat is one of the boats the
  gang walks across at the game dock ("the Lees' boat", `23:58`, `24:88`); the page does
  not say Ben is aboard. Shin is never addressed as Mr. Fisher (ruling 25).

### The old people and the waitress at Cafe Mondamin — as of Ep 6 / Scene 1

- **Location:** The upper deck at the brazier, six old people "in the chairs they have
  held since before I was born", and the girl who waits the upper deck (`21:101-103`,
  `21:135`). Last on the page: the woman who said "Sophie" says it again under her breath;
  the waitress takes the two old coins and looks at them (`21:273-278`).
- **Emotional state:** Unsurprised at Sophie; the man with the cane lifts his cup an inch;
  the woman's name is said "with no question in it" (`21:126-130`).
- **Physical state:** Not stated beyond the cane.
- **Knowledge update:** They know Sophie "by her first name" (K-1206-07).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Sophie: known "the way the old people of the Park look at one of their
  own" (`21:124-127`). Clay: "not surprised to see her. I was" (`21:132`).
- **Notes:** The woman is "a woman I have known by sight my whole life and never spoken to"
  (`21:127-129`); not tied to the Ep 2 old woman (`07:30-49`).

### Walk-ons — as of Ep 6

- **Location / notes:** The Board's monitors beside the Pinkers at the senior dock and
  the gates (`21:46-49`; `23:107-110`); Whitney's three senior girls and the boat "one of the
  girls had brought" (`23:247-249`; `24:120`); the unnamed boy at halfback who ran eighty yards
  (`23:190-199`); the Flat Rock boy in the water (`24:166-168`); the man whose cup Pete took
  (`24:66-68`); the Flat Rock boat and the Five Points launch the pontoon rafts across (`23:58-59`;
  `24:40-41`); "four hundred" on the island (`24:45-46`). None carries state forward.

### Mentioned only: Matt Aurthur, Mr. Wittle, the Board, "him", Mr. and Mrs. Taylor, Mr. Brun, Mr. Mart, Andrew

- **Matt Aurthur:** "I could not raise" (`21:73`). Not on the page.
- **Mr. Wittle:** "had asked me to speak to the reps before Friday's game" (`21:67-69`); "Mr.
  Wittle's sentence" (`21:39-40`). Not on the page.
- **The Board:** "the Board's business", "three sentences, the Board's" (`21:67-72`);
  "the Machine thinks what the Board tells it to think" (`21:79-81`); "Honey and the Pot"
  is "decided" (`23:225-226`). Not on the page.
- **"Him":** "the same person I told you about", "I argued with him on a Thursday"
  (`21:200-202`). Unnamed; not Clay's knowledge who. Canon: not on the page.
- **Mr. and Mrs. Taylor:** "Your parents send their love", said by Clay "because I had
  been told to" (`22:56-57`). Not on the page.
- **Mr. Brun (Clay's father):** split the dock pine "last winter" (`22:15-16`); set his
  feet that way at the club (`22:206`); "since my father walked in" (`23:112-113`). Dead since
  May 2002.
- **Mr. Mart (Pete's father):** dead, "in the ground longer than my parents" (`22:152-153`);
  his seven-iron (`22:151-152`).
- **Andrew / the man in the white suit and green tie:** Not on the page and not mentioned
  (ruling 10).
- **Eve Laswell, Vance, Huron, Van Buuren, Hark, Page Pinker, Mrs. Zanaty, Doyle,
  Audrey Stone, Mr. Panorama:** Not on the page and not mentioned.

---

## Ep 7 — Sat Dec 7 (end of day; last scene 28-dec-07-dancing-in-the-dark)

Paths are `manuscript/part-1-whos-the-girl/` (`25`-`28`). Each character as of their last scene that day. On the page: Clay all day; Billy at ten (scene 1); Lamar at five on Clay's bed
and then at the Ball to a few minutes past midnight, last "against my neck" at the foot of the boathouse stair (`28:50-55`); Sophie and Eve at the top table and on the walk, gone before the drunk's story;
Whitney, Mrs. Taylor, Rachel, Kennedy, Matt, Fake, Ron at the Ball; Ron, Fake, Rachel, Dev, Mr. Fisher, the Pinkers and the Board's men at the boathouse; Arcadia found dead at the end. Recorded as shown; nothing is projected
into Dec 8 beyond Ep 8's hand-off (`p2/01:22-57`), which is noted where it binds. Forward hints are Nov-2003 Clay's and are marked. Clock: the Park counts the day until sleep, so the last scene is "the seventh by the Park" and
"the eighth by the clock" (`28:238-239`). Twenty-two blocks follow (named characters, grouped crowds and one mentioned-only block). Pete is not on the page.

### Clay Brun — as of Ep 7 / Scene 4 (the Club boathouse floor, a few minutes past midnight)

- **Location:** On his knees, then on the oiled planks at the back-left slip of the Club boathouse, holding Rachel, lights up white and flat, "Arcadia a yard off", the stair filled with the Pinkers; Dev over them, Ron against the stone,
  Fake with the lit lighter (`28:184-194`, `28:268-278`). The Fon Brun is tied at the Club dock "not badly" (`26:38-40`). The dinghy, the bag with the folder, the ring on the mirror are at the house (`25:42-47`; `28:122`). The Flat Rock boathouse door is locked (`25:100`).
- **Emotional state:** Happy and in love through the dance, "I was the luckiest man on the water" (`26:95-97`, `26:225-229`); then, on the planks, "He had been dead for hours. / I had put him off until Sunday for a tank of fuel" (`28:130-132`); "I danced on him" (`28:130-142`); the count of
  Sophie's sentences "finished" at *unprecedented* (`28:237`); "I did not have her" (`28:55`). Nov 2003: "I am sitting beside" the flag (`28:238-239`).
- **Physical state:** Slept well Friday (`25:19-24`); danced twice; in his father's dinner jacket with the sleeves let down, the old hem showing (`25:178-186`); on wet planks; a girl's whole weight, "her two hands in fists on my back" (`28:187-194`); knees gone (`28:188-190`). Hands cold from the neck's
  cold (`28:122-127`). Nothing injured.
- **Knowledge update:** see ledgers/knowledge.md, K-1207-00 to K-1207-40. New: Arcadia dead for hours (K-1207-31, -32); the name Sophie Laswell in a drunk's story and the shape (K-1207-23, -24); Sophie placed at the top table and walking last (K-1207-12, -20); Whitney inducted (K-1207-21);
  "unprecedented" (K-1207-36, -37); the grey launch (K-1207-38). Not known: who killed Arcadia; Lamar's whereabouts or why she went; where Pete is; what Sophie is; where Arcadia was taken.
- **Pending decision:** Sunday: the dock; he "would go Sunday" to South Cove (`25:81-85`) and now will not be sitting "on the Snyder granite" with Arcadia (`25:82-85`). The folder unopened for a fourth day (`25:42-44`). The Machine's list (`25:49-58`). The floor's pattern "I will draw it. Not tonight" (`26:241-242`).
  Who else caught the name (`27:219-220`). The arithmetic of the hours after "belongs to the entry after this one" (`28:266-268`). Ep 8 hand-off (binding): takes Rachel and Dev to South Cove "a little after three" in the Fon Brun, does not go in; does not look for Lamar; runs home alone; her side of the bed cold (`p2/01:22-57`).
- **Plans:** None stated beyond the hours after.
- **Open with:** Lamar: gone from his arms, "no minute" (`28:55-63`); her glass at her collarbone (`27:236-245`); "Dance with me"; the last dance not given (`27:245-247`). Rachel: held on the planks (`28:184-194`). Arcadia: put off until Sunday; the dead boy's open hand (`28:109-116`). Ron: "Clay." / "Don't step." (`28:79-96`). Fake: the lighter (`28:98-103`). Dev:
  the hand on Rachel's hair (`28:205-207`). Sophie: the chin lifts, nothing else (`26:148-152`); he did not look for her after the walk; he has her number in his coat (`27:219-220`). Whitney: "the resting note" (`26:172-178`). Eve: the half-second on Lamar (`27:77-78`). Fisher: "This is unprecedented" (`28:226`).
- **Notes:** Nose to the thing once: the gardenias, "a thing I put to my nose, once, going through the door" (`26:117-119`) (the one nose beat in the four scenes; "You smell like the boathouse" is Lamar's line about him, `25:155`). Counts: the Pinkers, chooses not to (`26:32-34`); the lanterns "eleven times" (`26:59`); the names "four of fifty" (`27:109`);
  the sentences, finished (`28:233-237`); and not the hours after, promised (`28:267`). Opens scenes 1 and 4 with "Joel." (`25:9`; `28:7 [cut in voice pass; device only]`); "Joel"/"brother" in scenes 2-4 ("Joel", `26:60`; `27:194`; `28:265`). One cuss, as self-judgment: "the whole fucking time" (`28:141`). The (Flag:) device, eleven across the four scenes.
  Held bursts: the dock and the dance run long by design (`26:48-97`, `26:186-230`).

### Lamar Artare — as of Ep 7 / Scene 4 (the foot of the boathouse stair, last on the page)

- **Location:** Last on the page "at the foot of" the stone stair to the Club boathouse in the dark, "against me, with the lake grey in the doors behind her and the planks under us", her face against Clay's neck (`28:46-53`). "Then I did not have her" (`28:55`). No departure is on the page. Ep 8 hand-off (binding): not seen after; her
  side of Clay's bed "cold" and "Her boat was not at the foot of the bank" at about half past three or four (`p2/01:49-51`).
- **Emotional state:** As Clay sees it: still on his bed ("nothing going", `25:136-140`); "already arranged" when she turns (`25:150-152`); in white, "straight up the dock", breathes in once and says "Alright" "to herself, not to me" (`26:86-93`); "nothing arranged in" her face during the first dance
  (`26:217-220`); on the walk, "chin exactly where Rachel's had been" (`27:75-78`); "a kind of hum, the thing a bell does after" (`27:156`); glass stopped at the collarbone at the name (`27:156-158`); "Dance with me" (`27:156-157`); face against his neck "the way she does when she is going somewhere on the exhale" (`28:51-52`).
- **Physical state:** Plain white walking dress, no lace, no sleeve, hair up off the long neck; barefoot on his bedroom floor, shoes beside her; shoes on at the Club dock, one hand on his shoulder, "nearly my height" (`25:119-127`, `25:161`; `26:38-42`); a glass at the Ball; "one bare shoulder where the coat had slipped" (`26:57-58`). The Club fitting at eight (`25:26-34`) is Clay's report.
  Not hurt on the page.
- **Knowledge update:** Not shown learning anything on the page. Her glass stops at "Laswell" (K-1207-26); Clay cannot say what she heard (`27:241`). Writer-side only: she killed Arcadia in the day (canon `characters/lamar-artare.md:87-91`; ruling 1), writes the letter this night (ruling 31; off-page).
- **Pending decision:** None stated on the page. "Dance with me" kept (`27:245`). Off-page: the letter at the Artare Suite, Hark (canon; not on the page).
- **Plans:** None stated.
- **Open with:** Clay: "You're here" / "Where else"; "Zip me"; her thumb on his sleeve's old hem; her hand in his coat pocket down the Limerock; "Look at me, not the ceiling"; "Dance with me"; "no minute" (`25:148-174`, `25:183-194`; `26:210-211`; `27:244-245`; `28:55-63`). Eve: looked at her on the walk "a half second longer than the sentence needed" (`27:77-78`). Sophie: not shown together.
  Rachel: both walked alone; not on the page together. Whitney: not on the page together after the fitting.
- **Notes:** "Where else" (`25:154`); hands flat on his chest or coat (`25:162-164`); stillness on the bed is the exception that stops Clay ("I had never in three years seen her sit still", `25:130`); carries her shoes (`25:187`); hand in his coat pocket (`25:190-191`); "She was not from here. I had made a flag out of it and put it on a shelf and been a boy about it for a week." (`26:72-73`); tied up at his dam at fourteen in an aluminum boat (`26:72-78`;
  `10:128-185`); learned his father's stance with a seven-iron (`26:79-80`; `22:206-208`). No tell shown: the pause before "eighteen" is not on the page on Dec 7. "Hers was plain, which was her" (`25:121`).
### Arcadia Snyder — as of Ep 7 / Scene 4 (dead, the back-left slip of the Club boathouse, then carried out)

- **Location:** Found "on his side. On the planks, at the edge of the last slip, with his face to the stone and his back to us and one arm under him and the other out along the boards with the hand open" (`28:109-112`); carried out through the lake doors by four Pinkers, "one at each corner of him, the way you carry a boat",
  to a grey launch with no name "that was already there" (`28:245-248`); the launch goes "without a light on it" (`28:255`). Where to: not on the page (`28:251-255`).
- **Emotional state:** Dead. Last alive on the page Fri Dec 6 about ten, in the cat tied outside the island raft, face turned to the beach (`24:100-105`). Alive and looking at Clay on Friday's dock "twice like he had a thing to tell me" (`28:135-137`; `22:91-103`).
- **Physical state:** In his shirt, no coat (the coat is Dev's, `28:196-205`); "cold, the way the ring on my mirror is cold ... a cold that has been in a thing for hours" (`28:122-125`); no pulse "under the jaw"; "he turned the way a thing turns that is not going to help you turn it" (`28:117-118`). No wound described. Dead "for hours" (`28:117-130`).
- **Knowledge update:** none; dead. Writer-side only: killed in the day by Lamar (canon; ruling 1).
- **Pending decision:** None. Unfinished on the page: "a boy on a floor who had a thing to tell me and told the planks instead" (`28:283-284`); did not come to Dev's dock at six to bring her (`28:283-286`).
- **Plans:** None.
- **Open with:** Clay: put off until Sunday (`25:87-92`). Rachel: she understands at sixty feet (`28:172-182`). Dev: he did not come at six (`28:200-203`); his coat on her (`28:196-199`). Lamar: not shown together.
- **Notes:** Sister's coat since Dec 1 (`02:219`; `22:84-85`; `24:179-182`); now Dev's. Clay has "known since he was born" (`28:115`).

### Rachel Snyder — as of Ep 7 / Scene 4 (the planks of the boathouse, held by Clay)

- **Location:** On the oiled planks of the Club boathouse, down with Clay, her face in his father's jacket, her fists on his back (`28:187-194`). Ep 8 hand-off (binding): taken to South Cove "a little after three" in the Fon Brun with Dev; sleepwalks to the end of her dock at four (`p2/01:25-29`, `p2/01:26-34`).
- **Emotional state:** On the walk, "dead still ... with her chin up and her hands at her sides", "did not run"; "I have never been prouder of anyone" (`27:46-52`). At the back of the room, "He'll be at the dark" (`27:149-150`). At the lake doors, "I saw her understand it from the far end of the room" (`28:172-182`). "The sound she was making was not a sound I am going to write down" (`28:188-190`).
- **Physical state:** In white (walking dress); her whole weight against Clay (`28:184-187`). Not hurt on the page. Does not sit: "Rachel came and stood with us and did not sit" (`27:149-150`).
- **Knowledge update:** She learns Arcadia is dead (K-1207-34). Not shown learning anything else.
- **Pending decision:** None stated. Ep 8 binds her next hours.
- **Plans:** None stated.
- **Open with:** Clay: held (`28:187-194`). Arcadia: dead a yard off. Dev: her hand on Rachel's hair (`28:205-207`). Lamar: walked alone like her (`27:68-78`); not on the page together. Pete: "He'll be at the dark" (`27:150`).
- **Notes:** Walked the Ball alone, nobody behind her, "let them look at a Snyder with no Snyders behind her" (`27:46-50`); the room "knows why, and does not say" (`27:44-45`; Q15, ruling 58). "Rachel, who cannot sit, who walked the dock bench every Sunday of my life" (`27:46-47`). Not read among the four (`27:46`).

### Dev Lavoie — as of Ep 7 / Scene 4 (standing over Clay and Rachel, in Arcadia's coat)

- **Location:** On the boathouse floor, standing over Clay and Rachel, "looking down at him and at us, not making a sound" (`28:196-205`). Ep 8 hand-off (binding): in the stern of the Fon Brun to South Cove, not speaking (`p2/01:26-27`).
- **Emotional state:** Silent. "It is the only thing I have from her that night, and it is enough" (`28:206-207`).
- **Physical state:** In Arcadia's coat ("the sister's coat"), too big across the shoulders, "the sleeves down over her hands", over her dress (`28:196-204`). Came to the Ball alone (`28:200-202`).
- **Knowledge update:** She learns Arcadia is dead (K-1207-35). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: dead; he had not come at six (`28:200-203`). Rachel: "She put one hand on Rachel's hair" (`28:205-206`). Clay: stands over him.
- **Notes:** Has worn the coat since Friday night "in the cat" (`28:199-201`; `24:100-105`; `24:179-182`: Rachel carried it to the cat at midnight; how it passed to Dev is not on the page). "A sophomore ... sophomores do not come when they say" (`28:202-203`). Says less than Arcadia (`22:85-87`); no word on the page tonight.

### Whitney Taylor — as of Ep 7 / Scene 3 (the side of the ballroom, after the names)

- **Location:** Last on the page at the side of the ballroom after the names, "back to the side ... the red thing held low in her two hands", looking at Ron (`27:120-126`). The boathouse crowd after the stair: not placed.
- **Emotional state:** Opening chord: "her mouth went to the shape of it" (`26:172-178`). On the walk: "walked the way she sings, without looking" (`27:24-26`). After the name: "not joy and ... not fear ... the face of a girl who has been handed a note in class and told not to open it until she is home" (`27:120-124`).
- **Physical state:** In white; the small red thing held low (`27:109-112`, `27:121-122`). Not hurt.
- **Knowledge update:** She is inducted, the second of four names (K-1207-21). Not shown learning anything else.
- **Pending decision:** The red thing "not to open it until she is home" (`27:123-124`). Nothing stated beyond.
- **Plans:** None stated.
- **Open with:** Ron: she looks at him, he takes one earphone out (`27:124-126`). Mrs. Taylor: "She did not look at her mother" (`27:124-125`). Clay: the resting note, "she always lands there" (`26:174-178`). Lamar: heads together at the fitting (off the page, K-1206-29).
- **Notes:** Sings coming up the canal "with no words in it" (`26:175-177`); the note she rests on is the opening chord's (`26:176-178`). Not in the boathouse on the page.

### Mrs. Taylor — as of Ep 7 / Scene 3 (a step behind Whitney, then the side)

- **Location:** At the side of the ballroom with Whitney after the walk (`27:120-125`).
- **Emotional state:** "Mrs. Taylor's face did nothing" at the walk and at the name (`27:28`, `27:120`).
- **Physical state:** In "the black she had worn to Vestavia" (`27:24-25`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: a step behind on the walk; Whitney "did not look at her mother" (`27:124-125`). Clay: "give Whitney our love" recalled (`27:28-29`; `17:294`).
- **Notes:** Her Thursday sentence at the mahogany table is recalled "like a hand" (`27:28-29`). Not seen after.

### Ron Zanaty — as of Ep 7 / Scene 4 (against the stone at the back slip, the cord in his fist)

- **Location:** "Against the stone with the cord in his fist and nothing in his ears" at the back-left slip, the last slip, of the Club boathouse (`28:275-276`; `28:275-277`). Ep 8 hand-off: at the Snyder dock and kitchen on Sunday (`p2/01`, scene 1).
- **Emotional state:** Watching: "He had come down to watch four hundred people be in [the dark]" (`28:72-74`). Says "Clay." twice and "Don't. Don't step." (`28:79-96`).
- **Physical state:** Both earphones out, "the cord of the earphones hanging down out of his fist" (`28:93-94`). Not hurt.
- **Knowledge update:** He sees the body first (K-1207-30, -31). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "in ten years I can count on one hand the times he has said my name without being spoken to first" (`28:70-71`). Whitney: she looks at him after the names, he takes one earphone out (`27:124-126`). Fake: behind Clay. Arcadia: looking down at him.
- **Notes:** "Ron Zanaty has stood at the edge of every room I have been in for ten years with the earphones in and nothing in them" (`28:69-70`; "since the eighth grade", `06:27`: Q122). "Ron at the edge, one earphone out, since the names" (`27:148-149`). "Ron finds things on floors, because he looks down when the rest of us look at each other" (`28:89-90`). Earphones in all night (`27:125-126`).

### Fake Wittle — as of Ep 7 / Scene 4 (the back slip, the lighter still lit)

- **Location:** At the back-left slip of the Club boathouse behind Clay; "Fake with a lighter that was nobody's still burning in his hand because nobody had told him he could put it out" (`28:275-278`).
- **Emotional state:** Silent; no line of his on the page tonight.
- **Physical state:** A glass "he had already lost once" at the back of the ballroom (`27:145-146`); the lighter lit. Not hurt.
- **Knowledge update:** He sees the body (K-1207-31). Not shown learning anything else.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "closer to me than the bar required" (`27:145-146`); "Fake is always behind me" (`28:98`). Ron: at the slip. Arcadia: lit.
- **Notes:** Stands too close (`27:145-146`); loses a glass (`27:146`); "Fake strikes a lighter when a room goes quiet, it is a thing his hands do" (`28:99-101`); the lighter "that was not mine, that was nobody's" (`28:98-99`; `24:85`). Mr. Wittle is not mentioned and not on the page tonight.

### Matt Smith — as of Ep 7 / Scene 3 (the back of the ballroom)

- **Location:** At the back of the ballroom with Kennedy after the walk (`27:146-148`). The boathouse: not placed.
- **Emotional state:** Not given; "Matt had brought Kennedy back" (`27:146-147`).
- **Physical state:** Arm round Kennedy at the walk (`27:31-33`). Not hurt.
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Kennedy: his arm round her (`27:32`). Clay: in the back-of-the-room knot (`27:145-153`).
- **Notes:** Brought Kennedy to the Ball (`27:146-147`). Nothing else on the page.

### Kennedy Votolato — as of Ep 7 / Scene 3 (the dark of the back of the ballroom)

- **Location:** At the back of the ballroom with Matt, "in the dark with her hair out of her mouth for once, listening" (`27:146-148`). The boathouse: not placed.
- **Emotional state:** At the walk, "watched the floor the way you watch a thing you have been told is coming for you in two years" (`27:33-34`).
- **Physical state:** A sophomore, did not walk; in white or her dress is not stated. Hair in her mouth at the walk, out at the back of the room (`27:32-33`, `27:147`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: his arm round her (`27:32`). Whitney: inducted; not shown between them.
- **Notes:** Chews her hair when daydreaming (`27:32-33`); "listening" at the back (`27:147-148`). "Kennedy did not walk; she is a sophomore" (`27:31`).

### Sophie Laswell — as of Ep 7 / Scene 3 (gone from the top table before the drunk's story)

- **Location:** Last seen leaving the top table before the story: "Eve Laswell's chair and the one at her right hand, both pushed in, both neat" (`27:225-229`); "I had not seen them go" (`27:229`). Off the page thereafter; not placed in the boathouse.
- **Emotional state:** Held: "she did not smile; she has the smile for three people" (`26:148-149`); "looking at the room the way she had looked at her own chalk wall — like a thing she had stopped seeing and could not stop watching" (`26:144-146`).
- **Physical state:** In white, hair down "as it had been on the hill", the chain at her throat going down into the dress (`26:141-144`). Not hurt.
- **Knowledge update:** Not shown learning anything. Whether she heard the drunk: not shown.
- **Pending decision:** None stated on the page.
- **Plans:** Per her (Ep 6): "Tomorrow I am [every senior girl]" and not at the island after (`21:255-261`); "Don't look for me" (`21:261`; `27:95-97`).
- **Open with:** Clay: "She lifted her chin, a quarter inch ... I lifted mine ... She looked away first" (`26:148-152`); "She passed within six feet of me going back. She did not look" (`27:95-96`). Eve: "a step behind her in her reading glasses and her lavender" (`27:87-88`). The old women: "knew to the inch where she was" (`26:140-143`). Lamar: not on the page together.
- **Notes:** "Placed. Not seated" (`26:137`). Walks last, from the top table, "the wrong way", toward the doors and back (`27:83-93`). Eyes on the room "like a thing she had stopped seeing" (`26:144-146`). No speech tonight. The name Sophie Laswell is said by the drunk boy (`27:186`).

### Eve Laswell — as of Ep 7 / Scene 3 (the top table, then gone)

- **Location:** Center of the top table on the low dais in reading glasses (`26:127-130`); a step behind Sophie on Sophie's walk (`27:85-88`); gone from her chair before the drunk's story (`27:225-229`). Off the page thereafter.
- **Emotional state:** The top table's "only amused person" on Thursday (`26:129-130`); tonight not given. A half-second look at Lamar on the walk (`27:78`).
- **Physical state:** Reading glasses, lavender (`27:87-88`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Sophie: at her right hand, a step behind her on the walk. Lamar: "looked a half second longer than the sentence needed, the way she had looked at me on Thursday" (`27:78`). Clay: Thursday's question (`26:128-130`).
- **Notes:** Sat "at the center" of eleven old women (`26:126-128`). No speech. Left with Sophie. Ruling 64: the half-second look at Lamar (`27:78`) is cut at the final read-through; the page carries it until then.

### The old women at the top table (the oldest, and the ten) — as of Ep 7 / Scene 3 (the ten left, then all out the far doors at midnight)

- **Location:** Eleven old women in black and dark green at the top table (`26:124-127`); at midnight they "went out through the doors at the far end ... and did not look back" (`27:254-257`). The oldest, "a woman I have known by sight at Mondamin my whole life and could not name for you" (`27:103-105`), stood for the names and at midnight "stood at the top table and sat down again" (`27:253-254`).
- **Emotional state:** Unreadable; "none of whom was looking at her and all of whom ... knew to the inch where she was" (`26:140-142`).
- **Physical state:** Hands in their laps (`26:126-127`). The oldest read "four names off nothing, off the air, in a voice that did not carry and that every person in the room heard" (`27:106-107`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The girls: looked at each (`27:13-15`); Whitney "longer than they had looked at the three before" (`27:26-28`). Clay: the second room in which the old of the Park know Sophie (`26:154-157`).
- **Notes:** Ten "had not moved" while Eve and Sophie's chairs were empty (`27:228-229`). Eve is one of the eleven.

### Mr. Fisher — as of Ep 7 / Scene 4 (the boathouse floor, sending people home)

- **Location:** In the boathouse at the back slip with the Pinkers, then speaking to the Board's men (`28:211-225`, `28:257-260`).
- **Emotional state:** Said "This is unprecedented" "in the voice a man uses when he has been handed a sentence and told to say it" (`28:223-226`).
- **Physical state:** "In a dinner jacket, breathing through his mouth" (`28:236-237`, `28:236`).
- **Knowledge update:** Told something by a Pinker "that I could not hear" (`28:220`); not on the page.
- **Pending decision:** The Board's men "began, very quietly, to send people home" on his word (`28:258-260`).
- **Plans:** None stated.
- **Open with:** The Pinkers: one speaks to him (`28:219-220`). The Board's men: sets them to sending people home. Clay: says "This is unprecedented" within hearing, Clay on the floor (`28:226`).
- **Notes:** Board vice president (ruling 6); the first time "unprecedented" is said (ruling 61). Not on the page earlier in Ep 7; at Vestavia on Thursday (see the Ep 5 block). Breathes through his mouth (`28:214`).

### The Pinkers — as of Ep 7 / Scene 4 (the launch, the lake doors)

- **Location:** Two to a door at the Club dock beside the Board's men and a launch off the point (`26:27-32`); six down the boathouse stair (`28:211-213`); four carry Arcadia out the lake doors to a grey launch "with no name on it that was already there" (`28:245-248`); the launch off "without a light" (`28:247-255`).
- **Emotional state:** None shown; "did not stop and did not look down and did not answer" (`28:250-251`).
- **Physical state:** Long grey coats (`26:29-30`; `28:212`).
- **Knowledge update:** None shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "Where are you taking him" unanswered (`28:249-252`). Fisher: one speaks to him. The Board's men: the Pinkers' "shorter grey" beside them.
- **Notes:** "exactly what they had been at the stadium: two to a door ... taking nothing, reading faces" (`26:29-31`). "Six men came down a stone stair into a room with four hundred witnesses and a dead boy and did not ask one question" (`28:216-218`). Two knelt where Clay had (`28:219`). Clay does not count them at the Ball (`26:32-34`).

### The Board's men — as of Ep 7 / Scene 4 (the boathouse floor)

- **Location:** Two in the "short grey" behind the Pinkers, down the boathouse stair (`28:212-213`); "began, very quietly, to send people home" (`28:258-260`). Two to a door at the Club dock beside the Pinkers (`26:29-30`).
- **Emotional state:** None shown.
- **Physical state:** "the shorter grey" (`26:30`).
- **Knowledge update:** None shown.
- **Pending decision:** Sending people home (`28:259-260`).
- **Plans:** None stated.
- **Open with:** Fisher: takes his word. The room: sent home.
- **Notes:** Two Board men at the Snyder dock on Sunday (`p2/01:106-117`); not shown to be the same two.

### Billy — as of Ep 7 / Scene 1 (Clay's dock, ten, gone by eleven)

- **Location:** On Clay's dock at ten with the list; gone by the time Clay turns to Flat Rock at one (`25:49-56`).
- **Emotional state:** None shown; "He said the reps had all called back" (`25:54-56`).
- **Physical state:** Not described.
- **Knowledge update:** None shown.
- **Pending decision:** The two freshmen "would be spoken to" (`25:51-52`).
- **Plans:** None stated.
- **Open with:** Clay: "a boy who had stood in a projection booth with me five days before and been told to be furniture" (`25:52-54`; `06:81-97`).
- **Notes:** The Machine's Saturday list, "the last list" (`25:49-58`).

### The drunk boy and the two boys — as of Ep 7 / Scene 3 (the bar at the back of the ballroom)

- **Location:** At the bar at the back of the ballroom, "leaning on the bar with the glass going" (`27:167-169`). Not seen after.
- **Emotional state:** "His whole face soft" (`27:207`); laughing after (`27:206`).
- **Physical state:** Drunk; a senior boy Clay has known since kindergarten, unnamed by choice (`27:160-163`).
- **Knowledge update:** None shown. "What he said he did not know he was saying" (`27:162-163`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The two other boys: one guesses a name, wrong (`27:183-184`). Clay: overheard.
- **Notes:** Said: "*Laswell*. Sophie Laswell. The one up the hill" (`27:186`). Two years' crush; "never came to parties" (`27:179-181`).

### The inducted four and the walking girls — as of Ep 7 / Scene 3 (the sides of the ballroom after the names)

- **Location:** About fifty girls in white walked; four "came up the floor again, alone this time, no mothers" and were given a red thing, then "went back to the sides" (`27:109-112`). Whitney is the second (K-1207-21); the other three are unnamed, "they have their own volumes" (`27:130-131`).
- **Emotional state:** Not given.
- **Physical state:** Small red things held low; in white (`27:109-112`).
- **Knowledge update:** Not given.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** The old women: looked at each (`27:13-15`).
- **Notes:** "Four. Of fifty." (`27:109`). No one claps (`27:112`). The three others are not named.

### Walk-ons — as of Ep 7

- **Location / notes:** The Park in the boats, "red and green in one current, and this time the current was dresses ... the boys at the wheels in black, and nobody singing" (`26:17-25`); the families behind the girls on the walk, "a woman of her family one step behind" (`27:11-13`); three hundred people at the Ball, "four hundred" at the walk and in the boathouse (`26:117`, `27:115`, `28:49`, `28:162`; Q125); the senior boys at the back of the ballroom (`27:12-16`); the band "that comes every year from somewhere" (`26:163-165`); "somebody" who found the lights on the board by the stair (`28:155-157`); the woman who stands for the walk, "never the same woman two years running" (`27:8-10`). None carries state forward.

### Mentioned only: Pete Mart, Mr. Wittle, Shin Fisher, the reps, Mr. and Mrs. Brun, the old people at Mondamin, Eve's question, the Board

- **Pete Mart:** Named once, "He'll be at the dark" / "He's always at the dark" (`27:150-153`); lantern path "makes room for Pete" (`26:83-84`). Not on the page.
- **Mr. Wittle:** "a fourth under them that Mr. Wittle had not said" (`25:96-98`). Not on the page.
- **Shin Fisher:** "Shin had heard anyway" (`25:98`). Not on the page.
- **The reps (Evan Stone, Shin, Ben Lee):** "had all called back" (`25:54-56`). Not on the page.
- **Mr. Brun (Clay's father):** the dinner jacket, his seven-iron stance (`25:178`; `26:79-80`). Dead since May 2002.
- **Mrs. Brun (Clay's mother):** took the sleeves up in 1989; her scissors (`25:178-182`). Dead since May 2002.
- **The old people at Mondamin:** "Six old people at a brazier knew her name" (`26:153`). Not on the page.
- **The Board:** "what the Board wanted told" (`25:54-56`); the "fourth" sentence (`25:55-58`). Not on the page.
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
  blinds up, the canal black, the stars over the wall (`p2/04:47-52`, `p2/04:93-110`). The bag is on the floor against the
  wall under the window; her coat is on the chair (`p2/04:23-26`). The ring on the corner of the mirror (`p2/04:33-40`).
  The fire is banked below (`p2/03:289`). The Fon Brun is at his dock (he ran her home alone before dawn, `p2/01:45`); the
  dinghy is at his dock with Lamar's boat tied inside it (`p2/03:174`). (Conflict: `p2/02:92` puts the Fon Brun at South Cove
  by day, Q107.)
- **Emotional state:** Awake, not sleeping. "Protecting the shelf" (`p2/04:73-74`); has Rachel's whole case and has given
  her nothing and given Lamar "She walked"; neither "fool or in love", undecided "for him" (`p2/04:115`). Proud and
  ashamed of the Park's quiet (`p2/01:262-264`). Nov 2003: "I am not going to tell you what I think of that now" (`p2/02:372 [cut in voice pass; device only]`).
- **Physical state:** Slept "maybe two hours" in his clothes and then the coat (`p2/01:58`, `p2/01:71`); walked the Bricks and
  back, about four miles; cold hands at the fire (`p2/03:289-290`); drank the chicory (`p2/03:248`). Nothing injured.
- **Knowledge update:** see ledgers/knowledge.md, K-1208-00 to K-1208-34. New: Rachel's case, heard and refused (K-1208-13 to
  -19); the Bricks and the hole (K-1208-11, -12); Arcadia's "something" (K-1208-17); the Board's folder and the quiet
  (K-1208-04, -08); "where they take everybody" still unknown (K-1208-23); Lamar's thermos (K-1208-27). Not known: that Pete is
  gone; where Lamar was Sat night or Sun; who killed Arcadia; what the girl in the name is.
- **Pending decision:** The two things on the shelf, Vance's list and Rachel's case, unopened (`p2/02:242-251`; `p2/04:77`). The
  Dec 4 folder unopened (`p2/03:11-14`). The name from Saturday held and unwritten (`p2/04:125-127`). He has not told Lamar the Bricks
  (`p2/04:68-78`). The ring untouched (`p2/04:40`). Rachel's Friday words he did not hear (`p2/02:275-282`; `22:272-274`).
- **Plans:** None stated (Nov 2003: "I am not going to tell you which one yet", `p2/04:143`).
- **Open with:** Rachel: red-bricked; he gave her nothing at the last brick and she said "Okay" twice (`p2/02:324-346`;
  `p2/01:338`). Lamar: she is in his bed, calm; he has not asked where she was (`p2/04:56-60`, `p2/04:109-113`). Pete: expects
  him at the dock "tonight" (`p2/02:265`); unfulfilled, unremarked. Matt, Kennedy: Sunday at the fire, "Night, Clay. You good?"
  Fake, Whitney, Ron, Dev, Mrs. Zanaty: left in the kitchen, "Clay —" (`p2/01:349`).
- **Notes:** Nose to the thing twice, never the bare verb: Mrs. Zanaty's bread, "let it through my nose once" (`p2/01:175`); the wall
  inside the hole, "I put my nose to it once" (`p2/02:142`). Counts: boats, eleven and fourteen (`p2/01:104`; `p2/02:142`); bricks "by
  tens" (`p2/02:188-190`); "I am a boy who counts" (`p2/04:108-109`). Opens every scene "Joel." (`p2/01:9`; `p2/02:7 [cut in voice pass; device only]`; `p2/03:7 [cut in voice pass; device only]`;
  `p2/04:145`); one restart ("Strike that", `p2/01:96`; "Let me go", `p2/02:15 [cut in voice pass; device only]`); cusses twice, as self-judgment (`p2/01:263`, `p2/02:358`).
  Lays the fire "badly" the way Pete taught him (`p2/03:32`). Cannot find "the minute she went out of the frame" (`p2/01:38-41`).

### Lamar Artare — as of Ep 8 / Scene 4 (Clay's bed, asleep)

- **Location:** Clay's bed, the first to sleep, "the real one. Heavy on the exhale", her face turned into his neck (`p2/04:93-110`).
  Her boat is at the Brun dock, tied inside the dinghy (`p2/03:174`).
- **Emotional state:** As Clay sees it: "calm", "kind", present, "a beat too long" at each face (`p2/03:234-243`; `p2/04:82-86`).
  Her voice asking after Rachel: "the kindest voice I have ever heard her use ... steady" (`p2/04:84-86`).
- **Physical state:** Hood up at the dock, a thermos in both hands; "got out of her clothes in the dark" (`p2/03:174-176`; `p2/04:50-51`). Drank
  from the thermos lid (`p2/03:241`). Not hurt. Her side of the bed was "Cold" at dawn (`p2/01:50-52`).
- **Knowledge update:** Not shown learning anything. She says and does K-1208-25 to -31. She learns from Clay only "She walked. She needed to
  walk." (K-1208-30).
- **Pending decision:** None stated. "She did not say *not tonight*" (`p2/03:277`). She did not ask where Clay had been all day (`p2/04:56-60`).
- **Plans:** None stated.
- **Open with:** Clay: the sheets, "How is she", "Good", "Come in. It's cold." (`p2/03:285`; `p2/04:54-66`). Rachel: both hands above her elbows, "three or
  four words", "Thank you" (`p2/03:209-224`). Arcadia: she asks after "Arcadia's sister" and does not say his name on the page (`p2/04:82-86`). Matt,
  Kennedy: the dock "rearranged itself" (`p2/03:180-202`).
- **Notes:** Takes the stairs "one at a time" (`p2/04:9-10`); the sheets "corner by corner, the order she carries" (`p2/04:45-46`; K-1203-17, Dec 3). Ties "at the inside of the dinghy" (`p2/03:174`). Engine small, heard down the Limerock at idle (`p2/03:149-159`). She was in the Brun
  kitchen at some hour that day: chicory behind the flour in his mother's thermos (`p2/03:225-230`). Looks at each face "a beat too long" (`p2/03:240`).
  No tell shown; "eighteen" not on the page.

### Rachel Snyder — as of Ep 8 / Scene 3 (leaving Clay's dock in Matt's boat at seven, bound for South Cove)

- **Location:** In Matt's boat with Kennedy, going out the mouth of the Brun water with no light on it (`p2/03:255-273`). Arrival at South Cove is not shown.
  Earlier: the Snyder kitchen, the Bricks, the dock walk. The Snyder house: no parent on the page (Q15).
- **Emotional state:** Has said it and not been answered; "Okay" twice, in the kitchen (as Clay's word) and on the last brick (`p2/02:342-346`); at the fire
  "holding to it" (`p2/03:54-56`). Stood Lamar's hands and said "Thank you" "in a voice I have never heard Rachel Snyder use before or since" (`p2/03:217-223`).
  Looks back at the fire "the way you look at a room you are leaving and expect to see different the next time you walk into it" (`p2/03:259-262`).
- **Physical state:** No sleep; "crying for six hours and has finished"; boots, her father's old canvas coat, hair wet, no gloves (`p2/01:289-293`, `p2/01:293`).
  Sleepwalked to the end of her dock at four, shoes in her hand, "looking for his boat" (`p2/01:154-156`). Walked about four miles (`p2/02:326`).
- **Knowledge update:** see ledgers/knowledge.md, K-1208-13 to -18, -26, -28. She learns nothing on the page; she gives Clay her case (hers: the fall, "I asked
  him", the engine, the Monday meetings, Arcadia's Friday words). She does not say *killed* (`p2/02:299-302`).
- **Pending decision:** None stated. She did not ask Clay for the ride (`p2/03:255-257`).
- **Plans:** Home with Matt (`p2/03:255`).
- **Open with:** Clay: she red-bricked him; "You count things ... you have never in three years looked at her" (`p2/02:192-196`); "you are going to go home tonight
  and she is going to be in your bed and you are not going to look either" (`p2/02:304-305`). Lamar: "Thank you" (K-1208-26). Pete: "Pete's giving me room. He
  does that. He knows I can't — he knows me." (`p2/02:260-261`). Arcadia: dead; "I know he said *Saturday*. I know he's dead." Dev: found her at four.
- **Notes:** Sleepwalks, "worse when something is wrong", eyes open and answering when very wrong (`p2/01:146-149`). Comes "*through*" a stair, two at a time
  and then three (`p2/01:284-286`). "Don't. I know what you're doing with your mouth" (`p2/02:192`). Cannot sit still: walks the bench perimeter (`p2/03:56-59`,
  `p2/03:117-125`). Stopped walking for Lamar's engine, "which Rachel does not do" (`p2/03:166-170`).

### Matt Smith — as of Ep 8 / Scene 3 (his boat, leaving Clay's dock at seven)

- **Location:** At the wheel of his boat with Rachel and Kennedy aboard, going out the mouth of the Brun water, "no light on it"; bound for home with Rachel and Kennedy
  (`p2/03:255-273`).
- **Emotional state:** Quiet; says little; "stick in the fire". Does not look at Kennedy at either of her lines (`p2/03:82`, `p2/03:142-143`). Asks Clay "You good?"
- **Physical state:** Fleece and shorts, bald head pink, bare-legged in the cold; "his skin had an agreement with the weather" (`p2/03:43-46`).
- **Knowledge update:** Not shown learning anything. He does not know where the Board takes the dead: "I thought you'd know" (`p2/03:100-105`).
- **Pending decision:** None stated.
- **Plans:** Takes Rachel and Kennedy home (`p2/03:255-257`).
- **Open with:** Kennedy: does not look at her; she does not look at him (`p2/03:135-143`). Clay: "Night, Clay. You good?" "I'm good." Rachel: Rachel asked him, not Clay.
- **Notes:** Boat "out of the dark of the Limerock with no running light because Matt does not believe in them" (`p2/03:39-41`). Shorts in December (`p2/03:39-46`;
  `22:113-114`). Arrives "a little after five"; his father is on the Board (K-1205-04), not on the page.

### Kennedy Votolato — as of Ep 8 / Scene 3 (stepping down into Matt's boat)

- **Location:** Matt's boat, leaving Clay's dock at seven; "stepped down" with her hair in her mouth (`p2/03:268-269`). The tin is on the bench (`p2/03:65`); it is not mentioned going with her.
- **Emotional state:** Quiet; "looking at the fire and not at anything" (`p2/03:49-50`). "She didn't ask where I was going." Said at a quarter past six, to the fire, "I have to be
  home before my parents notice I'm gone" (`p2/03:135-143`).
- **Physical state:** Hair "in her mouth, chewing it slow" on arrival, "took the hair out of her mouth" to speak, back in at "Thank your mother" (`p2/03:79-81`, `p2/03:79`, `p2/03:79`).
  She came home "at four in the morning with a face on her" (`p2/03:74-75`; Clay's picture of what Kennedy's mother saw).
- **Knowledge update:** Not shown learning anything. She brings the shortbread her mother "made this morning" for a boy "she had never met" (`p2/03:65-75`).
- **Pending decision:** None stated. "Thank your mother" is Clay's (`p2/03:268`).
- **Plans:** Home.
- **Open with:** Matt: "did not look at Matt, and Matt did not look at her" (`p2/03:142-143`). Clay: "Tell her thank you."
- **Notes:** Puts the lid back on the tin when Lamar arrives (`p2/03:185-186`). Her father is on the Board (K-1205-04), not on the page. She says the line she said on Dec 1 at 10 or 11 at "a quarter past
  six" (`p2/03:135-141`; K-1201-04).

### Dev Lavoie — as of Ep 8 / Scene 1 (the Snyder kitchen, the dark end of the table)

- **Location:** Last on the page at the end of the long table "where the light did not reach", in Arcadia's coat, a cup in front of her she is not drinking; hands out of the sleeves and flat on the table
  when Rachel says "the Bricks" (`p2/01:186-195`, `p2/01:315-316`). After 9:25 not stated.
- **Emotional state:** Silent; "did not look up" (`p2/01:315-316`). Looked at Clay "and did not say anything and did not have to" (`p2/01:192-195`).
- **Physical state:** Sleeves down over her hands, the coat "too big across the shoulders" (`p2/01:191-193`). Was in the stern of the Fon Brun at three; found Rachel at four (`p2/01:192-193`; `p2/01:192`). No
  sleep stated.
- **Knowledge update:** Not shown learning anything. Says nothing on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Arcadia: "his girl", wears his coat (`p2/01:191`). Rachel: found her sleepwalking. Clay: "We had been in a boat together at three in the morning." Canon: tells Clay on Wed Dec 11
  (`characters/supporting.md:13`).
- **Notes:** The coat is the one Arcadia wore "in his older sister's coat" on the first (`p2/01:189-191`; `02:219`; `22:84`; Q94 item 7). "On the first of the month Arcadia had come onto my dock ... and I had flagged the
  coat" (Ep 1 mentions it and does not flag it; Q110). The superintendent's daughter (`22:86`).

### Whitney Taylor — as of Ep 8 / Scene 1 (the Snyder kitchen, a cup in each hand)

- **Location:** In the kitchen at the stove side, "with a cup in each hand" when the room goes still (`p2/01:312-313`); "from the stove, not turning around" when she answers Fake (`p2/01:244-245`).
  After 9:25 not stated. Not at the dock fire.
- **Emotional state:** "Making coffee for people who had not asked for it"; "she did not sing" (`p2/01:199-206`).
- **Physical state:** Not stated beyond movement.
- **Knowledge update:** Not shown learning anything. Tells Clay Ron has been on the dock "since seven" (`p2/01:210-211`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: puts a cup in his hand (`p2/01:208`). Fake: "You rode over with Whitney" (`p2/01:244`). Ron: his dock, her silence. Rachel/Arcadia: her kitchen for the day.
- **Notes:** Lends a hand; "Snyders' good cups" (`p2/01:202-204`). Humming expected, absent (`p2/01:203-206`; `22:49-52`, K-1206-14).

### Ron Zanaty — as of Ep 8 / Scene 1 (the far end of the Snyder dock)

- **Location:** The far end of the Snyder dock, away from Page and the boats, "on his heels with his hands in his pockets", turned toward the fog where the Board launch went (`p2/01:213-217`).
  Not at the fire.
- **Emotional state:** Listening; his head "very slightly moving, the way a man's head moves when he is following a sound none of the rest of us can hear" (`p2/01:215-218`). "Ron does not want to be gone
  out to. He wants to be let listen" (`p2/01:220-221`).
- **Physical state:** Earphones in, "No music in them. There has never been music in them" (`p2/01:215`). Out on the dock "since seven" (Whitney).
- **Knowledge update:** Not shown learning anything. Not spoken to.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: Clay does not go out to him. Whitney: she reports him. Mrs. Zanaty: his mother is at the Snyders' stove.
- **Notes:** Silent on the page. His mother Mrs. Zanaty is on the Board's Dec 2 list (K-1202-03, K-1204-23); not remarked. The earphones carry nothing (`p2/01:215-218`; `06:27`).

### Fake Wittle — as of Ep 8 / Scene 1 (the kitchen, "Clay —")

- **Location:** In the Snyder kitchen; last on the page saying "Clay —" as Clay goes out to the dock after Rachel (`p2/01:349`). After that not stated. Not at the fire.
- **Emotional state:** Warm, rattled; "You okay. You're not okay. I'm not okay" (`p2/01:232-233`); "looked relieved, and then looked at the ceiling, where Rachel was, and stopped" (`p2/01:247-248`).
- **Physical state:** Lost "the boat keys ... I came in on the boat"; searches both coat pockets, back pockets, coat again; "did I ride over with Whitney?" (`p2/01:238-247`).
- **Knowledge update:** Not shown learning anything. "You got her home. Dev said" (`p2/01:232-233`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: hugs him from behind, "longer than you hold on to a man", stands "about four inches from my face" (`p2/01:227-236`). Whitney: rode over with her. Rachel: "Fake, who does not close his mouth on things, closed his mouth."
- **Notes:** "Arrives the way weather arrives" (`p2/01:227`); loses things, stands too close, both on the page. His father, Mr. Wittle, is not on the page.

### Mrs. Zanaty — as of Ep 8 / Scene 1 (the Snyder stove)

- **Location:** At the Snyders' stove, three loaves out on the board and a fourth in (`p2/01:171-173`). Her spoon stops when Rachel comes down and "did not start the spoon again" until Clay leaves (`p2/01:312-313`, `p2/01:312`,
  `p2/01:351`).
- **Emotional state:** Not stated; she "has fed half of South Cove out of kitchens that were not hers" (`p2/01:172-174`).
- **Physical state:** Sleeves up (`p2/01:171`). Oven runs hot on the left (`p2/01:176-177`).
- **Knowledge update:** Not shown learning anything. Says nothing on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the bread and the spoon. Ron: her son on the dock.
- **Notes:** The Board's list names her (K-1202-03). Bakes for other people's houses (Ep 2 continuity).

### Page Pinker — as of Ep 8 / Scene 2 (the last piling of the Snyder dock, noon)

- **Location:** On the Snyder dock "back to the last piling" with her eyes on the mouth of the cove, at nine and again at the walk's end, when "Page Pinker on the last piling lifted two fingers" (`p2/01:129-133`, `p2/02:375-376`).
- **Emotional state:** Watchful; "she saw me before I saw her" (`p2/01:132-133`).
- **Physical state:** Coat buttoned to the throat (`p2/01:131-132`).
- **Knowledge update:** Not shown learning anything. She tells Clay "She's up. She hasn't been down", "She walked last night" (`p2/01:139-156`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: two fingers, two back, "I did not ask her whose habit had put her on a dead boy's dock" (`p2/01:134-135`). Rachel: she guards the dock.
- **Notes:** "The Pinkers' only girl" (`p2/01:133`; `characters/supporting.md:58`). First time on the page. Stands where she can see the way in. Alone, not with the Board's launches.

### The two Board men — as of Ep 8 / Scene 1 (the grey launch)

- **Location:** In the stern of a grey Board launch backing off the end of the Snyder dock, then up the cove into the fog (`p2/01:112-118`).
- **Emotional state:** Silent; "not looking at the house they had come out of" (`p2/01:115-116`).
- **Physical state:** Grey coats, a leather folder between them (`p2/01:114-115`). Board canopy, "the engine note that costs money to make quiet" (`p2/01:113-114`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: one "looked at the dinghy, and at me in it, and looked away" (`p2/01:116-117`).
- **Notes:** Unnamed; not Pinkers on the page. CANON?-flagged (`p2/01:125`; Q97).

### Walk-ons — as of Ep 8

- **Location / notes:** The women of the Park in the Snyder kitchen, "finding where everything was kept and putting it somewhere better" (`p2/01:169-170`); the owners of eleven then fourteen boats on the Snyder
  dock, among them "a runabout I did not know" Clay ties to (`p2/01:137-139`, `p2/01:137-138`, `p2/02:373`). None carries state forward.

### Mentioned only: Pete Mart, Arcadia Snyder, Sophie Laswell (unnamed), Mr. Snyder, Mr. and Mrs. Brun, Kennedy's mother, Vance, the Board, the Junior Board

- **Pete Mart:** Not on the page. Clay "thought he had probably been here at dawn and gone again" (`p2/01:274-278`); "Pete's giving me room" (`p2/02:260`); Clay lays the fire as Pete taught him (`p2/03:32`) and banks it "the
  way Pete would have wanted" (`p2/03:289`); the first Sunday's legend is Pete's (`p2/03:88-91`). Gone since Fri Dec 6 (writer-side; FS-35). Unnoticed.
- **Arcadia Snyder:** Dead; body with the Board; "his sister" upstairs; Dev in his coat; named in narration only (`p2/01:75-76`, `p2/01:189-191`; `p2/03:100`). Nobody in the kitchen says his name (`p2/01:252-258`).
- **Sophie Laswell:** Not named, not mentioned except as "a name" from a drunk's story about "a girl in middle school who never came to parties" (`p2/04:118-124`); "the top of the hill" above South Cove not looked for
  (`p2/01:99-102`).
- **Mr. Snyder:** "her father's old canvas coat" (`p2/01:290`); no father on the page (Q15).
- **Mr. Brun (Clay's father):** the Bricks' rules, "when I was eleven" (`p2/02:55-60`); "false springs" (`p2/01:69`). Dead since May 2002. **Mrs. Brun:** her flour and thermos
  (`p2/03:227-228`). Dead since May 2002.
- **Kennedy's mother:** baked shortbread "this morning" for "a dead boy she had never met" (`p2/03:67-75`). Not on the page.
- **Vance:** "A boy from the Board had said *hours* to me on my own boat on the second" (`p2/02:242-243`; K-1202-03). Unnamed.
- **The Board / the Junior Board:** the folder (`p2/01:112-123`); "the Junior Board" has no Monday-morning meeting (`p2/02:229-235`). Not on the page.
- **Not on the page and not mentioned:** Hark, Eve Laswell, Van Buuren, Huron, Andrew, Graham, Evan, Shin, Ben, Mr. Wittle, Mr. Taylor, the Pinkers' launches on the water.

## Ep 9 — Mon Dec 9 (end of day; last scene 08-dec-09-the-artare-suite)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay and Lamar all day (scenes 1-4 and the list); the Rabbit Island man (scene 1), the Rock Cafe proprietor
(scene 2), the stick-boat man and the Bridgewater dock boy (the list, scene 3), and the other boats at the drive-in (scene 4) as walk-ons. Four named or grouped characters carry state. Rachel, Pete, Arcadia (dead), Whitney, Ron, Matt, Kennedy, Fake, Sophie and Hark are not on the page. Recorded as shown; nothing is projected into
Dec 10. Forward hints are Nov-2003 Clay's and are marked. **Clay now wears the ring** (`p2/08:109-131`; ruling 3, R-a).

### Clay Brun — as of Ep 9 / Scene 4 (the east room of the Artare Suite, Lamar asleep against him, about eleven and after)

- **Location:** The east room of the Artare Suite, in the bed under his mother's blue quilt, the blinds up on the lake, Lamar's face in his neck (`p2/08:160-168`). The bag with the folder is on the floor under the window of his own room across the landing, unopened (`p2/08:94-96`). The Fon Brun is not placed after the drive-in ("home, across the black lake, low,
  with nobody on it", `p2/08:25`); Lamar's own boat was last seen tied inside the dinghy on Dec 8 (`p2/03:174`) and is not mentioned Dec 9. The chart is on its nail (`p2/05:74`). The lamp in the Suite he moved back (`p2/08:75-76`).
- **Emotional state:** "Let it be the last good day for as long as it would hold, and it held until the light" (`p2/08:173-175`); "a girl having the best day of her life" is all he saw in fourteen hours (`p2/07:163-173`); glad to have gone and not able to make that one thing with the guilt (`p2/05:92-93`); "I do not know what I am flagging" (`p2/05:271-272 [cut in voice pass; fact not in current prose]`).
  He did not cry at the clasp (`p2/08:125`). Nov 2003: "I know what the next entry has in it. You do not" (`p2/08:179`).
- **Physical state:** Up since half past four (`p2/05:26`); about fourteen hours on the water and on foot by his own count (`p2/07:163`); fed (coffee at five, the balcony breakfast at nine, a late lunch, a thermos at the drive-in). Cold hands at the beach (hers; his coat round both, `p2/07:93-95`, `p2/07:208-209`). **The ring is on its chain on his chest under his shirt**
  (`p2/08:122-123`; "cold, and then it was not"). Not hurt. Not asleep.
- **Knowledge update:** see ledgers/knowledge.md, K-1209-00 to K-1209-33. New: nothing told him; his own readings of the Rock Cafe's back wall, its warm water, its tool marks, and Bridgewater's sand (K-1209-12, -13, -17, -20); Lamar's "sit on this side", "Don't sell the house", "Before —", "There." (K-1209-15, -23, -27, -31). Not known: that Pete is gone; where Lamar was Sat night or Sun; who killed Arcadia; what the girl in the name is;
  that the ring opens anything.
- **Pending decision:** The folder, unopened, chosen against in a dark room (`p2/08:96`, `p2/08:104-107`). The column of warm water with the line "not drawn" (`p2/06:95-107`). The column under *why this house* now holds "Stay in it" (`p2/07:148-149`). The column of her small sentences has "there" (`p2/08:153-156`). Rachel's case still shelved: he "looked" and saw nothing
  (`p2/07:159-173`). He does not tell Lamar the tool marks (`p2/06:180-182`).
- **Plans:** None stated beyond sleeping in the Suite; Lamar's own "Nine. One more. Then home" (`p2/07:211`) is met. "Goodnight, brother. Sleep in the east room with us. It is warm" (`p2/08:184`).
- **Open with:** Lamar: slept in her named room with her for the first time; she watched the clasp and said "There."; the rest "is ours" (`p2/08:135-160`). Rachel: not seen; Lamar says she will not be at school (`p2/05:44-45`); he answers her last line "I looked" (`p2/07:159`). Pete: named once as the legend's teller (`p2/07:51`); not asked for.
  The Rabbit Island man: "Brun", two cups, a refill (`p2/05:162`, `p2/05:241-242`). The Rock Cafe man: says "Miss Artare" "and nothing to me" (`p2/06:117-119`). Graham Canova: recalled at the beach, "I did not think of Graham Canova once until I was writing this page" (`p2/07:63-64`).
- **Notes:** Nose to the thing once on the page, "let it through my nose once" at the Rabbit Island mat (`p2/05:158-160`); refused and named at the Rock ("I did not put my nose to it ... because she was watching me", `p2/06:98-105`); declined at the ring ("I did not put it to my nose", `p2/08:110`). Counts: nine places, nine boats, forty buoys, "six hundred words" (`p2/05:63`; `p2/08:110`;
  `p2/08:12`; `p2/07:36 [cut in voice pass; device only]`). Opens every scene "Joel." (`p2/05:9`; `p2/06:7 [cut in voice pass; device only]`; `p2/07:7 [cut in voice pass; device only]`; `p2/08:7 [cut in voice pass; device only]`); one restart per scene at most: "That was mood. Back down to the fact" (`p2/05:117`); the Rabbit Island burst stops on the page (`p2/05:182-188`); "Let me put it down plainer" (`p2/07:119`). Cusses once, as self-judgment: "That is the fucking pattern" (`p2/06:184`).
  "I am sorry. I have been doing so well" (`p2/07:145 [cut in voice pass; device only]`). Flags and columns: the column of warm water, *the wall is what they built*, *the edge nobody built*, *stay in the house*, *there*. Does not sniff the ring (`p2/08:110`). His coat goes under them on the sand (`p2/07:93`) and round his shoulders after she shakes it out (`p2/07:208-209`); her hand is in its pocket on English Lane (`p2/06:44`).

### Lamar Artare — as of Ep 9 / Scene 4 (the Artare Suite bed, asleep, her face in his neck)

- **Location:** The Artare Suite, the east room, "the room they made her", in the bed under the blue quilt with Clay, her face in his neck over the ring (`p2/08:160-168`). Where her own boat is: not placed (tied inside the dinghy at the Brun dock on Dec 8, `p2/03:174`; she rode in the Fon Brun all day).
- **Emotional state:** As Clay sees it: happy, present, "a girl having the best day of her life" (`p2/07:171`); finishing every sentence (`p2/05:227-236`; `p2/07:171-173`) except the one at the Suite door, "Before —" (`p2/08:47-49`); her face "did not do anything" at the clasp (`p2/08:139-143`). "She looked at all of it ... slowly" (`p2/05:205-207`). Looks "at home long after there was nothing to see"
  (`p2/07:195-200`). Nothing is shown of what she feels about any of it.
- **Physical state:** Up before four (`p2/06:17`; `p2/05:69-71`); cold hands at the beach, hood up (`p2/07:92-94`, `p2/07:129-130`); drank coffee and ate bread she tore (`p2/05:219`; `p2/07:26`); hands in her lap on the bed's edge at the clasp (`p2/08:137-138`); sleeps "the real one, heavy on the exhale" (`p2/08:164-165`). Not hurt.
- **Knowledge update:** Not shown learning anything. Does and says K-1209-02, -03, -07, -10, -15, -16, -21, -23, -25, -27, -31. Watches the ring go on (K-1209-30). She knows the Rock Cafe by name and is known there (K-1209-14).
- **Pending decision:** None stated. "Nine. One more. Then home" is done (`p2/07:211`). She said "One night. Before —" and did not finish it (`p2/08:47-49`).
- **Plans:** None stated.
- **Open with:** Clay: slept first in "the room they made me", said "There" at the clasp, held his hand on the stairs "one at a time" while he took two (`p2/08:29`); coat round his shoulders on the sand (`p2/07:208-209`); "When you come here without me, sit on this side" (`p2/06:143-144`); "Don't sell the house" (`p2/07:127-143`). The Rock Cafe man: "Miss Artare" (`p2/06:117-119`); she leaves "a bill ... that would have bought the table"
  (`p2/06:160-162`). The Rabbit Island man: ties the boat, hand on the ring, up the dock "ahead of me into the light" (`p2/05:151-154`); he does not call her by name on the page.
- **Notes:** Her hand flat on things all day: the Rabbit Island ring (`p2/05:153`), the Five Points door ring (`p2/06:11-12`), the Rock Cafe wall (`p2/06:122-127`), the glasshouse glass (`p2/07:16-17`); Clay lists them. Pays everywhere (`p2/06:157-164`). Always has a plan and acts as if events just happen: the breakfast before four, the nine in her head, the chart left on its nail (`p2/05:57-78`). Takes the stairs "one at a time" (`p2/08:29`); does the sheets "corner by corner"
  (`p2/08:80`; K-1203-17; K-1208-29). Eats bread she tore (`p2/07:26`). Ties the boat herself and "wanted to" (`p2/05:151`). Stands in the cabin doorway with a mug "where she stands" (`p2/05:107`). The "eighteen" tell is not on the page; she is not asked her age. Not stated: her clothes beyond a coat and a hood.

### The Rabbit Island man — as of Ep 9 / Scene 1 (the dock end, refilling the coffee)

- **Location:** Rabbit Island, the nameless building and the one dock, off Tuxedo's shore (`p2/05:135-147`), after he fills Clay and Lamar at the dock's end and goes back up (`p2/05:241-243`).
- **Emotional state:** Not shown; silent but for "Brun." "I have thought about that man more than he would believe" (`p2/05:165-166`, Clay).
- **Physical state:** Not described beyond "a man I have known the face of since I was eight and never once the name of" (`p2/05:157-158`). The window lit "at five" (`p2/05:143-157`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated.
- **Plans:** None stated; he keeps the light on "every morning".
- **Open with:** Clay: calls him "Brun", never "Mr." (`p2/05:162-165`). Lamar: puts two cups down without being asked and does not speak to her on the page.
- **Notes:** Unnamed; "he is the only adult on the water who never did [say *Mr.*], before or after" (`p2/05:164-165`). Coffee, bacon fat, woodsmoke (`p2/05:158-164`). Six stools, a stove, a counter (`p2/05:156-164`).

### The Rock Cafe proprietor — as of Ep 9 / Scene 2 (behind the counter, the table left with a bill under the cup)

- **Location:** The Rock Cafe, English Lane, English Rock: a room "the width of a boathouse" with the living rock for a back wall; fills the pot from the iron pipe (`p2/06:54-87`).
- **Emotional state:** Not shown. He says "Miss Artare" and "nothing to me"; he "did not say anything" when she leaves the bill (`p2/06:164-166`, `p2/06:162-164`).
- **Physical state:** Not described.
- **Knowledge update:** Not shown learning anything; he knows her name and, by implication, her (`p2/06:117-120`; CANON?, Q134).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Lamar: "Miss Artare"; "He's been here a long time" (`p2/06:162`, `p2/06:162`). Clay: nothing said to him.
- **Notes:** Unnamed. Runs the place; Clay's father brought Clay at twelve (`p2/06:89-90`). Clay "has thought about" the silence (`p2/06:118-119`).

### Walk-ons — as of Ep 9

- **Location / notes:** The stick-boat man who poles from the stern, "an hour" round Five Points (`p2/07:22-25`); the Bridgewater dock boy "I did not know", who looks at the Fon Brun and then at Clay "and then went back inside" (`p2/07:89-91`); the people in the eight other boats in the drive-in lagoon, not seen (`p2/08:18`). None carries state forward.

### Mentioned only: Rachel Snyder, Pete Mart, Arcadia Snyder, Graham Canova, Mr. and Mrs. Brun, the grandmother, the Zirconia boy, the Board

- **Rachel Snyder:** "Rachel is not going to be at school" (Lamar, `p2/05:44-45`); "his sister had walked me two miles on red brick the morning before and laid her whole case down" (`p2/05:86-88`); her last-stair line recalled and answered (`p2/07:156-159`). Not on the page.
- **Pete Mart:** "Pete's legend says the whole place is man-made" (`p2/07:51-52`). Gone since Fri Dec 6 (writer-side; FS-35). Unnoticed: nobody asks for him all day.
- **Arcadia Snyder:** "A boy was dead a day and a half" (`p2/05:86`). Dead; the Board has him.
- **Graham Canova:** "a boy from Bridgewater" and "*Mine have been across the water watching you for a hundred years.*" (`p2/07:37-42`; `08:61`). Not on the page.
- **Mr. Brun (Clay's father):** brought Clay to the Rock Cafe at twelve (`p2/06:89-90`); "built her to take water into the lower hull" (`p2/05:99`); the chart "My father's chart" (`p2/05:74`); the Suite's index card (`p2/08:45-47`); "the way my father said it when a stone sat true" (`p2/08:149-150`). Dead since May 2002. **Mrs. Brun:** the fig preserve "from the back of the pantry" (`p2/06:19-20`); the good quilt, the blue one
  (`p2/08:66-67`); the clasp "every morning for twenty years" (`p2/08:120`; Q144); "the way my mother said it over a finished seam" (`p2/08:149`). Dead since May 2002. **Clay's grandmother:** slept in the east room at Christmas (`p2/08:149-151`).
- **The Zirconia boy:** the source of the train rumour, "if a Zirconia boy was to be believed" (`p2/05:113-114`; `13:13-93`).
- **The Board:** "Board launches somewhere; men in grey on docks" (`p2/05:111-113`). Not on the page.
- **Not on the page and not mentioned:** Whitney, Ron, Matt, Kennedy, Fake, Dev, Sophie, Hark, Eve Laswell, Van Buuren (but "a hand I know", `p2/08:102-103`), Huron, Vance, Andrew, Evan, Shin, Ben, Mr. Wittle, the Pinkers, Page Pinker, Mr. Snyder.

## Ep 10 — Tue Dec 10 (end of day; last scene 12-dec-10-the-count)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/09` to `p2/12`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay and Lamar all day; Matt, Kennedy, Fake, Whitney, Ron, Rachel (the eight; scenes 1-4, Kennedy and Fake gone by scene 3); Page Pinker and two brothers (scenes 1, 2, 4); Mr. Smith (scenes 1, 2, silent); Mr. and Mrs. Votolato (scene 3); Mr. Wittle (scene 3); a nurse (scene 3); Huron by telephone (scene 4, four words in, "yes sir" out). Twelve character blocks carry state; walk-ons are grouped. Recorded as shown; nothing is projected into Dec 11. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring all day (second night). Q10.1 (a), Q10.2 both, Q10.3 (a), Q10.4 (a) are taken.

### Clay Brun — as of Ep 10 / Scene 4 (the east room of the Artare Suite, in his clothes under the quilt, Lamar asleep against him, after midnight)

- **Location:** The east room of the Artare Suite, in the bed under his mother's quilt (not turned down: "we got under it in our clothes"), the lake "black in the window", Lamar's face in his neck over the ring (`p2/12:217-224`). The bag and the folder are on the floor of his own room across the landing, unopened; he did not look left at the door (`p2/12:212-216`). The Fon Brun is at the dock (`p2/12:191`, not re-placed after the landing). His coat: last placed folded under Fake's head (`p2/10:140-143`); not placed after.
- **Emotional state:** "I had not counted my best friend" (`p2/12:106-107`); "That is the fucking arithmetic" (`p2/12:109`); the story he could tell himself has stopped holding ("Everything below the line, I could not", `p2/12:253`); the register fails on the page twice and he counts instead (`p2/09:97-105`; `p2/10:169-173`; `p2/11:50-57`). "I did not have the sentence and I did not reach for it" (`p2/12:198-199`). He hates that his theory holds (`p2/09:133`). Of Monday: "I did not think of Pete Mart once ... I cannot find him in it" (`p2/12:75-79`). "Fake, you —" never finished (`p2/10:226-232`).
- **Physical state:** Up since ten past seven (woke at the engine, `p2/09:20-32`); awake and up all day; coffee and eggs made and not eaten (`p2/09:112-117`); no food noted after. **Fake's blood** dried brown to the wrist, washed by Lamar at the sink, still "in the creases of my knuckles where the sink had not got it" (`p2/11:36-48`; `p2/12:197-198`). Knelt on a dock; no injury. **The ring is on its chain on his chest under his shirt** (`p2/09:26-32`; `p2/12:196`, `p2/12:197`). He does not sleep (`p2/12:197-200`). Frost on the grass at seven.
- **Knowledge update:** see ledgers/knowledge.md, K-1210-00 to K-1210-35. New: Mrs. Smith is dead, found at five (Matt); Fake and Kennedy shot and alive (saw it; nurse; Rachel); Pete not seen since Friday (Rachel, Ron, his own count, the Mart house); Wittle says *unprecedented* (second Board man). Not known: whom the shot was for, who shot, who took Pete, what Wittle's look meant, what Lamar knows.
- **Pending decision:** The folder unopened "on the worst day of the month any more than on the best one" (`p2/12:212-214`). The question *where did she learn it*, on the page without a flag, and the flag *eleven* under it (`p2/09:104-107`; `p2/11:57-58`). *He did not ask who* under *the Board* (`p2/11:123`). *Mr. Smith does not look*, "moving it. I do not know where to" (`p2/09:232-233 [cut in voice pass; device only]`). Huron's search; Page's word to the Board; Fake's bed; Matt's house; Rachel's two losses; Wittle's "Go home" broken.
- **Plans:** None stated. "Turn the page slowly. I did not get to." (`p2/12:255`).
- **Open with:** Lamar: asleep against him "almost at once, as if the day had cost her something too" (`p2/12:218-221`); every hour of her accounted for. Rachel: taken to South Cove by Page (`p2/12:219`). Matt: the Smith house with Whitney and Ron. Huron: "yes sir" and a click (`p2/12:219`). Wittle: "the Board will be saying so tonight" (`p2/11:156-157`). Pete: nobody has him.
- **Notes:** Nose to the thing: **refused twice and the refusal named** (`p2/09:183-186` "I did not let it through my nose on purpose, Joel, I breathed through my mouth like a boy"; `p2/11:23-24` "I did not let it through my nose. I am telling you I noticed it. I am telling you I turned my face from it"). No "to my nose, once" this day (sheet; Q152). Counts: eight of us; eleven things; eleven minutes; four days; nine places; "Four of us, and then five, and I did not count the sixth" (`p2/12:71-73`). Opens every scene "Joel." (`p2/09:9`; `p2/10:7 [cut in voice pass; device only]`; `p2/11:7 [cut in voice pass; device only]`; `p2/12:7 [cut in voice pass; device only]`); restart moves: "And it did not hold" (`p2/09:97`); "I am going to do this one in short lines" (`p2/10:9 [cut in voice pass; device only]`). Cusses once, as self-judgment (`p2/12:109`). "I am sorry": none. Flags: *adults with chairs. Still holding*; *Mr. Smith does not look*; *eleven*; *he did not ask who*; the question *without a flag*. Does the thing Fake would do: puts his arms round Matt (`p2/09:62-65`). The President's chair: "that is what the chair at the end of the table is for" (`p2/11:68-69`). Draws a line across the page (`p2/12:7-8`, `p2/12:241-253`).

### Lamar Artare — as of Ep 10 / Scene 4 (the east room, asleep, her face in his neck over the ring)

- **Location:** The Artare Suite, the east room, under the blue quilt in her clothes with Clay, her face in his neck over the ring (`p2/12:217-221`). She drove the Fon Brun to and from the Smith house and home from the hospital water (`p2/09:144-150`; `p2/12:191-196`). Her own boat is not mentioned Dec 10 (last placed tied inside the dinghy at the Brun dock Dec 8, `p2/03:174`; she is not on the page in it Dec 9 or 10).
- **Emotional state:** As Clay sees it: composed; steady; the still thing; "composed and useful and kind" (`p2/11:196-198`). Her face with Matt's hands in hers: not described. A voice he "did not know she had" with the Pinkers (`p2/10:149-150`). Her sleep "as if the day had cost her something too" (`p2/12:219-221`). Nothing is shown of what she feels about any of it.
- **Physical state:** Up before Clay at ten past seven (`p2/09:34`), the quilt round her, at the window; "in my shirt" for the eggs (`p2/09:115`); standing, then kneeling, on the dock for Fake and Kennedy (`p2/10:140-155`); washed Clay's hands at the sink (`p2/11:45-48`). Drove all day (`p2/12:196`). Not hurt; no injury or blood on her is noted. Sleeps "the real one, almost at once" (`p2/12:218-219`).
- **Knowledge update:** Not shown learning anything. Does and says K-1210-03, -05, -13, -17, -19, -23, -33, -34. She knew the engine at once ("It's Matt"). She is not shown reacting when Rachel asks "Where's Pete?" (`p2/11:216-226`).
- **Pending decision:** None stated. She has not been asked anything on the page.
- **Plans:** None stated.
- **Open with:** Clay: held in the east room all night; "every hour of her accounted for" (`p2/12:236-237`). Matt: held both hands at the dock (`p2/09:79-85`). Fake: her coat strip and pressure on his chest (`p2/10:140-155`). Kennedy: "Look at me, Kennedy. You're going to be fine." (`p2/10:157-161`). Mr. Wittle: one short look at her (`p2/11:152`). Rachel: did not look at her at the Smith house (`p2/09:223-224`).
- **Notes:** Her small sentence of the day: *It's Matt* (`p2/09:38`; `p2/12:204-205`). Ties a line "properly" (`p2/09:78-79`). Drives: "Lamar drove. I want that on the page." (`p2/09:146-148`). Takes the stairs "her one and me two" (`p2/12:210`). Does the sheets (`p2/12:217`). Always has a plan and acts as if events just happen: coffee on "before we were up the bank" (`p2/09:112`); the chair for Whitney, water for Matt, the sink (`p2/11:41-48`). Standing, not kneeling, when she takes the coat (`p2/10:140`). Never in the building before and knows where the sink is (`p2/11:41-43`). Eats nothing noted (eggs she does not eat, `p2/09:115-117`). The "eighteen" tell is not on the page.

### Matt Smith — as of Ep 10 / Scene 4 (the bench, then home to the Smith house with Whitney and Ron)

- **Location:** The Smith house at midnight, with Whitney and Ron "who would not let him go alone" (`p2/12:189-190`); his father in the chair by the window when he left (`p2/10:22-23`); his mother taken by the medical launch earlier (`p2/10:20`). His boat: tied at the Brun dock at ten past seven with the engine running (`p2/09:43-45`), run back "for her" (Rachel) by someone unnamed (`p2/09:221-223`), at the Smith dock at dusk (`p2/10:100`); not placed after.
- **Emotional state:** Level and warm at seven: "My mother." "They found her at five ... I didn't know where else to go" (`p2/09:71-73`); "his face did the thing it had not done for me" when Lamar takes his hands (`p2/09:82-83`); "isn't he with —" and stops (`p2/12:20-22`); "He'd have been the first one up the bank" (`p2/12:177-179`). Clay: "I am going to leave his face alone" (`p2/09:85`). Looks at the water "like his father" (`p2/10:185-188`).
- **Physical state:** In the fleece and shorts of Sunday, bald head bare, in frost, "as warm as a stove" and not shivering (`p2/09:67-72`, `p2/09:65-69`); still in shorts at dusk and in the corridor (`p2/10:22`; `p2/11:34`). Came to the hospital on the launch "because nobody could make him stay on his own dock" (`p2/11:34-36`). Not hurt.
- **Knowledge update:** Mrs. Smith is dead (his own telling). Fake and Kennedy hurt (saw it). Pete missing (the corridor, K-1210-25, -32). Not known: who shot; where Pete is.
- **Pending decision:** None stated.
- **Plans:** None stated beyond going home.
- **Open with:** Clay: held him on the bank, "Here. Here's where." (`p2/09:75`). Kennedy: his arm round her on the boards, her face in his shoulder (`p2/10:184-186`). Fake: stood four inches from his face all morning and Matt "let him do" it (`p2/09:210-211`). Lamar: held both his hands. Rachel: held him and said something into his shoulder "that made him nod" (`p2/09:224-226`). His father: in the window, not looking.
- **Notes:** Cold tolerance (`characters/matt-smith.md:13-16`): shorts, bald head bare, frost, warm. His boat: inboard, "run hard", no light (`p2/09:13-17`; Ep 8 `p2/03:37-38`). Drives hard (`p2/09:15-18`).

### Kennedy Votolato — as of Ep 10 / Scene 3 (the hospital doors, leaving with both parents, about seven)

- **Location:** Walking out of the hospital doors with her mother on one side and her father on the other, "home, before midnight" (`p2/11:118-122`; ruling 12). Home by about seven on the sheet's reckoning; the prose has only "home, before midnight". Her own boat is at the Smith dock (`p2/10:100-101`).
- **Emotional state:** "I'm fine" (`p2/11:96`); "He stepped. He stepped. He stepped in front of me." said over and over until Lamar's "Look at me" (`p2/10:130-132`, `p2/10:132-134`); her face "the color of the corridor" (`p2/11:90-91`); looked back at the dock once, "at the place on the boards where Fake had been" (`p2/10:216-217`) and back at the others once from the doors (`p2/11:120-122`). Her parents "had noticed" (`p2/11:106-108`).
- **Physical state:** **Wound: the outside of her right arm above the elbow, through and out, light** (`p2/10:128-130`, `p2/10:157-159`; Rachel: "Through and through. The outside of the arm. Eleven stitches." `p2/11:93-94`). Left hand clamped over the arm on the dock; Lamar's strip round it above the wound; arm out of the coat sleeve (`p2/10:153-155`). Arm in a sling at 6:45 (`p2/11:89-90`). Walked onto the launch and out on her own feet. **Hair not in her mouth all day**, noted three times (`p2/09:203-205`; `p2/10:215-216`; `p2/11:120-121`). Not hospitalized: treated and released within two hours (ruling 12).
- **Knowledge update:** Not shown learning anything beyond what she saw (Fake stepping, her own wound).
- **Pending decision:** None stated.
- **Plans:** Home with her parents. Nothing on the page of English Lane (Dec 11 is not projected).
- **Open with:** Fake: stepped in front of her; she looked back at where he fell. Lamar: bound her arm. Rachel: with her through the stitches. Matt: his arm round her. Her father: the nod across the Board's table on Thursday, now again; "He did not ask what had happened. He did not ask who." (`p2/11:111-122`). Matt: at eight she put both arms round his middle and "did not say anything about her parents noticing" (`p2/09:203-206`).
- **Notes:** Her line "I have to be home before my parents notice I am gone" (`02:297`; `p2/03:135`) is paid: "they had noticed, and ... it had taken a bullet" (`p2/11:106-108`). Hair-chewing: absent all day, on purpose of the prose. Walks onto the boat instead of being carried (`p2/10:213`). Arrives alone at eight in a boat Clay did not know (`p2/09:203-204`).

### Fake Wittle — as of Ep 10 / Scene 3 (the hospital, behind a door, asleep)

- **Location:** A room off the milk-colored corridor of the hospital, "behind a door", asleep (`p2/11:194-196`). His father sat with him twenty minutes at about seven (`p2/11:128-140`). His own boat: not placed; he came to the Smith house in a borrowed one (`p2/09:208-210`).
- **Emotional state:** Last words on the page: "Clay. I think I dropped —" (`p2/10:116-120`) and, on the board, "Clay, where's my —" (`p2/10:209-211`). Not seen after the board; "My son tells me you kept your hand on him" is Mr. Wittle's report of what Fake said (`p2/11:148`). Nothing of his feeling is on the page.
- **Physical state:** **Wound: high on the right side of the chest, in and out; "A lung. A great deal of blood. They had him. He was going to live. He was not going to be getting out of a bed for some time, and when he did he was not going to be the same shape for a while"** (the nurse, `p2/11:73-77`; on the dock "one hand on his own chest, high, on the right, and the hand was red", `p2/10:111-114`). Went down at the shots; eyes open; talking; Clay's hand over his on the wound, Clay's coat folded under his head, a blanket from the chest down (`p2/10:107-155`). Taken first onto the board (`p2/10:204`). Lost his own keys "again or still" that morning (`p2/09:208-209`).
- **Knowledge update:** Not shown learning anything.
- **Pending decision:** None stated on the page. "where's my —" unfinished.
- **Plans:** None.
- **Open with:** His father: twenty minutes behind the door. Kennedy: he stepped in front of her. Clay: his hand on his chest; "Fake, you —". Lamar: the pressure and the blanket. Whitney: held his free hand and talked low (`p2/10:196-200`). The nurse: "Then who is with him" (`p2/11:67-68`).
- **Notes:** Stands too close: four inches from Matt all morning, four inches from Kennedy's shoulder at the dock, (`p2/09:209-211`; `p2/10:30-34`; the mechanism of the sacrifice: "Fake knew where the edge of Kennedy was", `p2/10:71`). Loses things: keys, "his lighter and his hat and his dock" (`p2/10:66-68`), and, at the end, "I think I dropped —" (Clay: "I do not know what he was going to say he dropped", `p2/10:124-125`). Hugs: Matt "the whole length of him" (`p2/09:209-210`). Knew where the edge of another person was, once.

### Rachel Snyder — as of Ep 10 / Scene 4 (South Cove, taken home by Page Pinker at midnight)

- **Location:** On the water to South Cove with Page Pinker, "who asked for it" (`p2/12:190`); arrives about midnight or after, not on the page. Her brother's body: "still wherever they take everybody" (`p2/09:228-229`). Her father's canvas coat on (`p2/09:223`; `p2/11:214-215`). Matt's boat was run back from the Brun dock for her (`p2/09:221-223`).
- **Emotional state:** Does not look at Clay or Lamar at the Smith house; holds Matt (`p2/09:223-226`); on the dock with Kennedy "already there with both hands on her" (`p2/10:127-128`); asks: "Where's Pete?" then "Where is Pete." "the sound a thing makes when it goes through a floor" (`p2/11:219-226`); walks the corridor three hours, one flat line each pass (`p2/12:114-147`); stops in front of Clay "waiting for the word I was allowed" and says "Okay" "for the third time in three days" (`p2/12:141-147`; Q151 item 4). "She did not cry. She had cried for six hours on Saturday night" (`p2/12:118-119`).
- **Physical state:** Arms crossed, her father's canvas coat (`p2/09:222-223`); walked the corridor "for three hours the way she walks a bench, end to end" (`p2/11:212-215`). With Kennedy through the stitches at the hospital (`p2/11:212-214`). Not hurt.
- **Knowledge update:** Pete is missing and has been since Friday (her own count, `p2/12:57-63`, `p2/12:127-139`). Not shown learning anything of Lamar.
- **Pending decision:** Two losses. "I *told* Clay he was giving me room" (`p2/12:139`): her own cover is the thing she cannot let go.
- **Plans:** None stated.
- **Open with:** Clay: "She looked at me the way she had looked at me on the last brick, waiting for the word I was allowed, and I did not have it then either" (`p2/12:144-146`). Page: asked to take her home. Matt: held at the Smith house. Kennedy: held on the dock and in the corridor. Lamar: not looked at all day.
- **Notes:** Cannot sit still: walks (`p2/11:212-216`; `p2/12:120-125`). Does not ask whether she is allowed: goes through Kennedy's door (`p2/11:30-32`). Counts: looks at them "all of them, the way she had looked around her kitchen on Sunday, counting" (`p2/11:215-216`). The one who asks (`p2/11:219`). Sleepwalking: not on the page.

### Whitney Taylor — as of Ep 10 / Scene 4 (the Smith house, with Matt and Ron)

- **Location:** The Smith house with Matt and Ron "who would not let him go alone" (`p2/12:189-190`). She and Ron went to the Mart house in the Zanaty boat with a Pinker brother and "were back inside the hour" (`p2/12:156-160`).
- **Emotional state:** "He wasn't at the Smith house. I thought he was coming. I kept thinking he was coming and I'd look up." (`p2/12:24-25`). Put her face in her hands at "He's going to live" (`p2/11:79`). Not singing. "Talking to him low, the way she sings" on the dock (`p2/10:198-200`).
- **Physical state:** On her knees on the boards on Fake's other side with his free hand in both of hers (`p2/10:197-200`); took over the coffee at the Smith kitchen door "without a word" (`p2/09:215-217`). Not hurt.
- **Knowledge update:** Pete missing (the corridor; the Mart house). Not known: who took him.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Ron: his hand on the back of her neck at the news (`p2/11:81-83`). Fake: held his hand. Matt: stays with him. Clay: sent her to the Mart house.
- **Notes:** Lends a hand: the coffee, Fake's hand, a chair from Lamar (`p2/11:44`). Talks low "the way she sings" (`p2/10:198-199`). The Zanaty bread via Mrs. Zanaty (`p2/09:213-215`). Looks up for Pete (`p2/12:25`).

### Ron Zanaty — as of Ep 10 / Scene 4 (the Smith house, with Matt and Whitney; earphones out)

- **Location:** The Smith house with Matt and Whitney (`p2/12:189-190`); the Zanaty boat is his and Whitney's to the Mart house (`p2/12:156`). His earphones: last placed "held them in his fist" (`p2/12:35-36`); whether they are back in his ears is not stated.
- **Emotional state:** "In the kindest voice in the Park": "I haven't seen Pete since Friday." (`p2/12:33-38`). Counted the launch "Eleven" "to nobody" (`p2/10:195-196`). Put his hand on the back of Whitney's neck (`p2/11:81-82`). Stood with Page on the Smith dock, not talking (`p2/09:217-219`).
- **Physical state:** Not hurt; earphones **both out** in the corridor (`p2/12:27-36`).
- **Knowledge update:** Pete missing since Friday (he says it). Not known: who took him. His Dec 11 turn is not on the page.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: his hand on her neck. Clay: sent him to the Mart house. Page Pinker: stood with her at the Smith dock.
- **Notes:** Earphones with nothing in them: "with his earphones in and nothing in them" (`p2/09:218-219`); Clay: "I have stopped telling you it is strange, because it is not, it is Ron" (`p2/09:219`); "dead earphones since the eighth" (`p2/12:35-36 [cut in voice pass; fact not in current prose]`; ruling 73; `06:27`). He takes both out to say Pete's name; Clay says he has "never once seen him take them out in company" (`p2/12:32-33`), against Ep 7's boathouse (`28:75-94`) where both come out and Clay hears the cord: Q149. Watches the water (`p2/09:219`). Counts (the launch).

### Mr. Smith — as of Ep 10 / Scene 2 (a chair by the window of the Smith house, back to the room, in the lit window)

- **Location:** The Smith house front room, in the chair by the window with the lake in it, "his father behind him in the lit window not looking" at dusk (`p2/09:188-194`; `p2/10:22-23`). His wife is under a sheet in the closed kitchen in the morning and gone with the medical launch by dusk (`p2/09:177-181`; `p2/10:20-23`).
- **Emotional state:** Not shown; "the not-looking was not about me. It was how the man was" (`p2/09:194-196`).
- **Physical state:** Seated, hands on his knees, back to the room (`p2/09:188-193`). Found his wife at five in the kitchen (`p2/09:71-72`).
- **Knowledge update:** Not shown.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: stays at the top of the bank with his father behind him. Clay: "He did not look at me on Tuesday either."
- **Notes:** Does not look: at Clay on Thursday (`17:120`, `17:296`) and not at Clay, Matt or the men in grey on Tuesday (`p2/09:191-194`). On the Board.

### Mr. Wittle (Stephen) — as of Ep 10 / Scene 3 (leaving the hospital by the Board's launch, about half past seven)

- **Location:** Left the hospital by the Board's launch after twenty minutes with Fake and a few words to Clay, about half past seven (`p2/11:140-189`; the hour is inferred from "seven" and the twenty minutes). Alive. Where he goes is not stated; "the Board will be saying so tonight" (`p2/11:156-157`).
- **Emotional state:** "Still and exact, a tall man in a dark coat who had never lost a key" (`p2/11:135-137`); "the voice from the table" (`p2/11:155`). He stands in front of Clay "Not the others. Me." (`p2/11:142-143`). Nothing of his feeling is shown.
- **Physical state:** Tall, dark coat; walked past the five "as though we were the furniture" (`p2/11:136-138`). Came by the Board's launch at seven (`p2/11:128-137`).
- **Knowledge update:** Not shown learning anything on the page beyond what Fake told him ("My son tells me you kept your hand on him").
- **Pending decision:** None stated.
- **Plans:** "The Board will be saying so tonight." (`p2/11:156-157`).
- **Open with:** Clay: "Mr. Brun." / "Sir." / "My son tells me you kept your hand on him." / "Lamar told me where to put it." Lamar: he gave her a short look (`p2/11:150-152`). Fake: twenty minutes. Clay's break of his rule: "He went. The launch went. I did not go home." (`p2/11:189`).
- **Notes:** Still, exact, "never lost a key" (`p2/11:135-137`; Ep 5 continuity). Says *unprecedented* "to me. In the voice from the table" (`p2/11:155-156`), "on purpose, as a thing he had decided" (`p2/11:171`). Restates the after-dark rule: "The water after dark is not the Machine's this week. I said that to you at a table and I am saying it to you here." (`p2/11:184-185`). Seen once in the building; Clay has known him all his life as Fake's father (`p2/11:130-134`). Ruling 51: the short look at Lamar is a plant.

### Mr. and Mrs. Votolato — as of Ep 10 / Scene 3 (leaving the hospital doors with Kennedy)

- **Location:** The hospital doors, then home with Kennedy (`p2/11:100-122`).
- **Emotional state:** Coats open, "their faces undone" (`p2/11:105-106`). Mr. Votolato "stood with his hands at his sides" a yard short of Kennedy (`p2/11:111-113`).
- **Physical state:** Not described beyond coats and faces.
- **Knowledge update:** Not shown learning anything on the page.
- **Pending decision:** None stated.
- **Plans:** "We're going home." (`p2/11:118`).
- **Open with:** Clay: the nod, "the nod he had given me across the Board's table on Thursday. A father's nod." (`p2/11:113-115`). Kennedy: her good shoulder, a hand on it.
- **Notes:** Mr. Votolato does not ask what happened or who (`p2/11:117-118`); Clay files it under *the Board* (`p2/11:123`). Mrs. Votolato reaches Kennedy first (`p2/11:111`). Writer-side Votolato is ETA (ruling 74's VOTOLATO box, Dec 17); not on the page.

### Page Pinker and two brothers (unnamed) — as of Ep 10 / Scene 4 (Page taking Rachel to South Cove; a brother at the Mart house)

- **Location:** Page: the water to South Cove with Rachel at midnight (`p2/12:189-190`). One brother went with Whitney and Ron to the Mart house (`p2/12:156-159`). The other: not placed after the dock (`p2/10:149-152`).
- **Emotional state:** Page on the piling "with her back to the house" (`p2/09:157-159`); came off it before Clay understood the engine was wrong (`p2/10:47-52`); fired four times (`p2/10:89-93`). Not shown after.
- **Physical state:** Armed; coat open on the dock (`p2/10:50`). Not hurt.
- **Knowledge update:** Told by Clay that Pete is missing, and "told the Board, I suppose" (`p2/12:171`). Not shown what she knew of the shooter.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Rachel: asked for Page to take her home (`p2/12:190`). Ron: stood with her on the Smith dock. Clay: told her.
- **Notes:** Page "understands engines the way Rachel does" (`p2/10:49-52`); stands on the end piling with her back to the house (`p2/09:157-159`; "the way she had stood on the Snyder dock two days before"). One of her four hit "something that was not water" (`p2/10:92-94`; FS-54). The Pinkers "hold the Park" and "had not been able to keep a woman alive in her own kitchen" (`p2/09:169-171`).

### Walk-ons — as of Ep 10

- **Location / notes:** The two men in grey at the Smith kitchen door (`p2/09:179-180`); the Board's launch crew and the medical launch's men (the launch with its light off at the Smith dock; later "two men in white" with a board, `p2/09:156-157`; `p2/10:202-203`); the woman in white (the nurse) who asks for Fake's family (`p2/11:62-69`); the Pinker brother's radio (`p2/10:150-152`); the men on the Park's docks at midnight who do not stop the Fon Brun (`p2/12:193-194`); the unnamed hands who run Matt's boat back to the Smith dock (`p2/09:221-223`). None carries state forward. **Huron** (by telephone, "yes sir", `p2/12:166-168`): at his house; off the page after the click.

### Mentioned only: Mrs. Smith, Pete Mart, Arcadia Snyder, Sophie Laswell, Mrs. Zanaty, Mr. Snyder, the Board, Fisher, Mr. and Mrs. Brun

- **Mrs. Smith:** Dead, found at five in the kitchen by her husband; Clay has known her all his life, "had put a plate in front of me on more Fridays than I could name" (`p2/09:122-124`); under a sheet, then taken by the medical launch (`p2/10:20`). Not on the page.
- **Pete Mart:** Missing since Fri Dec 6 (the page: "Four days", `p2/12:84`); the Mart house dark, boat not in the slip, Friday's coffee in the pot (`p2/12:156-163`); "the Captain" (`p2/12:53`, `p2/12:94`); lives alone, parents dead (`p2/12:90-100`; Q148). Not on the page.
- **Arcadia Snyder:** "A boy in a white shirt on a boathouse floor three nights before" (`p2/09:135-137`); left out of the count (ruling 53); his body "wherever they take everybody" (`p2/09:228-229`).
- **Sophie Laswell:** "the girl from the porch ... Sophie. On the spot, with the blanket" (`p2/11:161-180`). Named once. Not on the page.
- **Mrs. Zanaty:** "feeds the dead's houses" and had been up since five; the bread (`p2/09:213-215`).
- **Mr. Snyder:** the "father's canvas coat" Rachel wears (`p2/09:223`; Q15).
- **The Board / Fisher:** "Fisher in a dinner jacket over Arcadia" (`p2/11:161-163`); the Board's grey launch and its table (`p2/09:165-172`); no police (`p2/12:172`).
- **Mr. and Mrs. Brun:** the smell "in May, in my own house" (`p2/09:183-186`); his mother washing clay off him (`p2/11:47-48`).
- **Not on the page and not mentioned:** Hark, Eve Laswell, Van Buuren (but "the folder ... with her name on it", `p2/12:212-214`), Andrew, Vance, Evan, Shin, Ben, Graham, Dev, Mr. Taylor, Mrs. Taylor.

## Ep 11 — Wed Dec 11 (end of day; last scene 16-dec-11-the-room-over-the-canal)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/13` to `p2/16`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Kennedy, Matt, Ron and Whitney (scene 1; Whitney until she is killed); Evan, Graham, Ben Lee, Shin, Matt Aurthur, the freshmen and the forty along the wall (scenes 2-3); Dev (scenes 2-3, to the launch); Juztin Pinker (scene 3); Rachel (scene 4); Page Pinker a shape on the dock outside the kitchen window (scene 4), her brothers named in the boathouse. Lamar is not on the page. Thirteen character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 12. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring all day (third night). 11-A (A), 11-B (A), Q11.1 (a) to Q11.4 (a), Q11.5 (ruling 38), Q11.6 (a) and Q-W4 (a) are taken.

### Clay Brun — as of Ep 11 / Scene 4 (his own room over the canal, in his bed, boots off, clothes on, asleep, Rachel's hand closed on his wrist, grey in the window)

- **Location:** His own bed in the room over the canal where he grew up, "not the Suite" (he went left at the fork, `p2/16:118-124`); Rachel on top of the blankets facing him (`p2/16:126-130`). Whether he is under or on the blankets is not stated. His coat is over the back of his father's chair in the kitchen, Whitney's blood on it (`p2/16:108-112`, `p2/16:199-200`). The dinghy is in the slip at his dock with the Pinkers' launch (`p2/16:7-15`); Ron's earphones were last "in my fist in my pocket" at the boathouse (`p2/15:319-320`), i.e. in the coat now on the chair; not placed after. The folder and bag are on the floor of his own room (recalled `p2/16:185-188`: "in the back pocket of a bag, behind a chemistry book, with a grey rubber band around it"); the page does not place the bag in the room he now lies in, which is his own. The Fon Brun is at his dock "where she had left it" (`p2/16:12-13`).
- **Emotional state:** The story he could tell himself ended Dec 10 (`p2/12:253`); on the eleventh he "did the flags" on her for the first time and "hated it" (`p2/16:146-181`); "I did not have a where" (`p2/16:89`); "I am not drawing the line ... That is the eleventh" (`p2/15:162-164`); relief at the struck theory and shame at the relief (`p2/14:84-94`); "Where is she" in "the voice that arrives early, the one I do not trust" (`p2/15:273-276`); "I was wrong both times" (`p2/14:142-143`). He sets down Ron's *them* and the Pinker's sentence "the way you set down a thing too hot to hold" (`p2/15:271-273`). Nov 2003: "I fell asleep" (`p2/16:196`).
- **Physical state:** Woke grey before sunrise, about six (`p2/15:289`); awake and moving all day; Whitney's blood "drying on my sleeve" (`p2/14:266`) and on the coat; Ron's wound under his hand on English Lane (`p2/13:291-293`); no injury noted. **The ring is on its chain on his chest**, "warm all day" (`p2/14:271-272`), "moved once" at the door (`p2/15:98-100`). Boots taken off by Rachel (`p2/16:126-128`). He slept about six hours (`p2/16:207-209`; the sheet's "by about one" is not on the page). The coat is off him (`p2/16:108-111`). Last meal not noted.
- **Knowledge update:** see ledgers/knowledge.md, K-1211-00 to K-1211-45. New: Whitney dead and Ron wounded (saw); Ron "with them" since the summer (Ron); Mr. Wittle and Sam Lovato dead (Evan); Arcadia told Dev to trust only Clay (Dev); the door opened and the first room (saw); a Pinker says Lamar murdered Arcadia and the Pinkers stood down on Arcadia's order (Juztin); Lamar left at 4:45 a.m., unlit (Juztin; Rachel). Not known: who the three men were, what *them* is, where Lamar is, what the ring has to do with the door, where Sam Lovato fits, that Mr. Wittle was Sacred Society.
- **Pending decision:** The Pinker's sentence "where I keep the papers ... Not believed. Not refused. Kept" (`p2/16:183-188`). The column on Lamar, "I did not finish the column" (`p2/16:190`). The folder unopened. Fake does not know his father is dead (as Clay believes, `p2/16:190-202`). The door open with Evan at it (`p2/15:306-307`). Ron's words, unread and unshared. The standing order (boats with lights, two to a boat, `p2/14:136-141`). Huron's search; Pete. Whether to go looking for her (Rachel's hold).
- **Plans:** None stated that night beyond "I'm going home to find out which one I am" (`p2/15:322-324`). Nov 2003 sign-off: "I am going to go and look at what the column says in daylight." (`p2/16:234`).
- **Open with:** Rachel: her hand on his wrist, "you are not going anywhere, Clay Brun" (`p2/16:136-140`). Lamar: gone; "She'll come back to the house" (`p2/15:294-297`). Dev: "I don't know if I do" (`p2/14:210-211`); the launch. Evan: stays at the door. Juztin and the Pinkers: "Yes sir"; at his house. Kennedy, Matt: at the hospital with Ron. Fake: asleep; Clay did not go. Ron: "I've got you."
- **Notes:** Nose to the thing, Ep 1 form, **twice**: the Tuesday's smell on English Lane (`p2/13:178-184`) and "iron, and under it old oil and something warm" at the door (`p2/15:63-68`). Counts: the eighth to the eleventh in his socks (`p2/13:43-46`); eleven of us; eleven minutes (Kennedy's); eight hours; nine nights; nine days; four lines; a quarter to five; six hours of sleep. Opens every scene "Joel." (`p2/13:9`; `p2/14:7 [cut in voice pass; device only]`; `p2/15:7 [cut in voice pass; device only]`; `p2/16:236`); "Say it" three times (Vance, Evan, Juztin; `p2/14:55-60`, `p2/15:219`); restart moves: one per scene or none. Cusses once, as self-judgment (`p2/16:211`). "I am sorry": none; "I regret" once (`p2/15:242-243`). Flags: *the eleventh, gone before I woke* (beside the eighth); *they went up the passage*; *adults with chairs* struck; *I was wrong both times*; *not the Board, not his sister, not her father*; *oil, under the iron*; *she never asked*; *Rachel's hand on my wrist*. Hands in his pockets at the door (`p2/15:80-86`). The President of the Machine "being the chair" (`p2/14:106-107`, `p2/14:106`). Stands with his hands at his sides on the Lane (`p2/13:247-253`).

### Rachel Snyder — as of Ep 11 / Scene 4 (Clay's bed, on top of the blankets in her clothes, asleep, her hand closed on his wrist, grey in the window)

- **Location:** In Clay's bed in the room over the canal, on top of the blankets on the other side, facing him, her hand "still closed on" his wrist (`p2/16:208-212`, `p2/16:207-208`). Page is on the dock and her brothers in the boathouse (`p2/16:137-138`). Her father's canvas coat: taken off beside the boots, place not stated (`p2/16:127-128`). The cup of coffee she made and did not drink is on his mother's table (`p2/16:27-29`, `p2/16:97-99`).
- **Emotional state:** Afraid; "I am not losing one more person on that water tonight. I'm not. I can't." Her voice "did the thing, the first time, the only time" (`p2/16:103-106`). "That's what I've got, Clay. That's the whole thing I've got about Wednesday." (`p2/16:49-51`). She did not say *her* and Clay "saw her not say it" (`p2/16:41-43`). "It was the cruelest thing anyone said to me in December and she said it quietly" (`p2/16:97-99`).
- **Physical state:** Sat four hours at his table "with the lights on so you'd see them from the water" (`p2/16:38-41`); in clothes, boots off, no coat; asleep by light (`p2/16:40-41`). Cannot sit still but sat. Not hurt.
- **Knowledge update:** Whitney dead (Page, "At six", `p2/16:34`); Page told her "what her brother was going to tell you" before he went down (`p2/16:64-66`); Lamar left "at a quarter to five" in the dark with no light (Page's brother, via Page, `p2/16:98-101`); Arcadia dead; Pete gone (`p2/16:102-103`). Not shown: what she believes of Lamar ("I don't care what she did or didn't do"); that Ron said *them*.
- **Pending decision:** Hold him until it is light; "if you get up I'm getting up" (`p2/16:136-140`).
- **Plans:** "I'm going to hold on to you until it's light" (`p2/16:136`).
- **Open with:** Clay: she takes his coat off the way Lamar put it on (`p2/16:108-112`), takes his boots off, "Go to sleep" / "Then lie there. I don't care." (`p2/16:132-140`). Page: on the dock where she can see the way in. Dev: "the Snyder word" (*Okay*) is Rachel's (`p2/14:223-224`). Lamar: not named; "*her*" unsaid.
- **Notes:** Her father's canvas coat on (`p2/16:27`; Ep 10 `p2/09:223`). *Okay* as her word is Dev's observation (`p2/14:223-224`). Does not look away. Whitney's coffee on Sunday (`p2/16:47-51`; Ep 8). **Sleepwalking: not on the page** (held to Dec 12, ruling 59). Page Pinker's closeness carries her to the house (`bible/factions.md:289`).

### Whitney Taylor — as of Ep 11 / Scene 1 (dead, English Lane, the narrow place two hundred yards short of the English Rock passage; final state)

- **Location:** On her back on the shine of the stone, head in Matt's lap, eyes open, the thermoses on the fingers of her left hand (`p2/13:274-277`); taken after Ron, "a different way" (`p2/13:350-351`), by the launch crew or others; the page does not say where.
- **Emotional state:** Last on the page alive: singing, "the low thing with no words ... not for anyone" (`p2/13:196-198`); "Let's go up" (`p2/13:141`); "I don't want to do it alone and I don't want to go home yet, and neither does he" (`p2/13:145-147`).
- **Physical state:** Dead at about a quarter past four (`p2/14:112-113`); one flat sound; down "the way a coat slides off a chair" (`p2/13:218-225`). Clay did not look for the wound (`p2/13:225-227`).
- **Knowledge update:** None; dead.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Matt: her arm through his; "Matt was still holding her arm. He went down with it." (`p2/13:227`). Ron: not shown with her except "Not her." (`p2/13:227-228`). Clay: sets the thermoses "in a row" (`p2/13:277`).
- **Notes:** Coffee for forty out of four thermoses, "a hand on the back of a neck here and a shoulder there" (`p2/13:91-94`); a coat on Matt "because he had not thought to" (`p2/13:374`); the singing "does not go on a page" (`p2/13:372`). "That is the last day of her ... and the Park buried the rest" (`p2/13:377-378`). Her Godrick role is not on the page.

### Ron Zanaty — as of Ep 11 / Scene 1 (on a board on the medical launch from English Lane; the hospital by inference)

- **Location:** Taken from English Lane on a board by two men in white (`p2/13:346-348`); "at the hospital, through the side, alive at six; Kennedy and Matt with him" per the table (`p2/14:114-115`). The hospital's name and ward are not on the page.
- **Emotional state:** "I'm done. Tell them I'm done. Whoever you tell." (`p2/13:323`); eyes shut for the last of it, his hand on Clay's wrist (`p2/13:325-331`); "Not this. Not her." (`p2/13:317-318`).
- **Physical state:** Hit once by the second sound; down in the gutter, on his side then on his back (Kennedy turned him), breathing "with a catch in it"; blood going dark on the stone under him; Kennedy's hand and Clay's below the ribs (`p2/13:291-297`, `p2/13:283-293`). "Through the side" (`p2/14:114`). Earphones out on the stone, now in Clay's coat (`p2/13:291-292`, `p2/13:291-292`). Conscious through the last words.
- **Knowledge update:** Whitney dead: he "read" it from Clay's face (`p2/13:306-309`). He tells Clay what he was (K-1211-13).
- **Pending decision:** "Tell them I'm done." (`p2/13:323`).
- **Plans:** None stated.
- **Open with:** Clay: his hand on Clay's wrist; "I've got you" (`p2/13:304`). Kennedy: her hand over Clay's. Matt: "his eyes going past me to where Matt was and coming back" (`p2/13:299-300`). Whitney: "a girl he had loved since before he could say so" (Nov-2003 Clay, `p2/13:335-336`).
- **Notes:** Earphones: with nothing in them; "I had them in the whole time. I heard everything anybody said." (`p2/13:329-331`; FS-56). Goes at three men "with nothing in his hands and his earphones still in" (`p2/13:233-234`). "Ron was the one who counted" the launch's minutes (`p2/13:343-344`). Dead earphones since the eighth grade (ruling 73). Clay: "who allows everything, who says *mine too* and puts his mother to bed before he sneaks out" (`p2/13:231-232`; Q163).

### Kennedy Votolato — as of Ep 11 / Scene 1 (on the medical launch with Matt, to the hospital)

- **Location:** On the launch with Matt after Ron (`p2/13:353`); "with him" at the hospital per the table at about eight (`p2/14:114-115`).
- **Emotional state:** "I'm done waiting for people to notice me. I noticed him. That's what I've got." (`p2/13:122-124`). On English Lane: pulling Matt by the collar, then at Ron with her weight on the wound; "Clay. Here. Your hand here." (`p2/13:289-291`, `p2/13:289`).
- **Physical state:** Right arm in a sling under her coat, the sleeve pinned (ruling 12; the eleven stitches); "walked up the bank holding the arm against her like a thing she was carrying for someone else" (`p2/13:87-90`); one-handed. Her hair is out of her mouth, second day: "Her good hand came up, and went down again, because the hair was out of reach, or because she had decided" (`p2/13:122-124`). Not hurt again.
- **Knowledge update:** Whitney dead; Ron wounded (witnessed). Within reach of Ron's words (K-1211-13), not shown reacting. Fake: she sat an hour with him that morning (`p2/13:118-121`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Matt: "Kennedy told him to" board the launch (`p2/13:353`); she stood beside him at the Bend, "and they stood there" (`p2/13:126-127`). Ron: her hand. Clay: her hand on his. Fake: "He asked for you. On the boat." (`p2/13:118`).
- **Notes:** "Told her parents she was going to school" (`p2/13:87-89`; her parents saw her shot on Dec 10, K-1210-20; Q162). "Walks like she is late" (`p2/13:188-189`). Learned the pressure "on a dock twenty-four hours before" from Lamar (`p2/13:285-286`). Counted the launch's eleven minutes (`p2/13:342-344`). Hair chewing: not on the page.

### Matt Smith — as of Ep 11 / Scene 1 (on the medical launch with Kennedy; Whitney's body behind him on English Lane)

- **Location:** On the launch to the hospital (`p2/13:353`), with Ron and Kennedy per the table (`p2/14:115`). Whitney's body is taken after, "a different way". His father is "in the chair by the window" at the Smith house (`p2/13:76-78`; not on the page).
- **Emotional state:** "Making a sound I will not write down" (`p2/13:271-272`); he looks at Whitney "the way he had looked at the water from the Smith bank" (`p2/13:149-150`). His mother died Dec 10; Whitney is dead the next afternoon.
- **Physical state:** Bareheaded and bald, in a coat Whitney put on him (`p2/13:86-87`); went down with Whitney's arm through his and held her; Kennedy pulled him by the collar (`p2/13:227`, `p2/13:244-246`). Not hurt; Whitney's blood on him is not stated.
- **Knowledge update:** Whitney dead (witnessed); Ron wounded.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Whitney: arm through his; her head in his lap. Kennedy: stood beside him at the Bend; told him to board. Clay: sets the thermoses down beside him.
- **Notes:** "Matt would not be in the Smith house with the Board's men in the kitchen" (`p2/13:76-77`). "Where Matt was, we were" (`p2/13:78`). Matt's cold tolerance and his father (K-1210-14; orphan).

### Dev Lavoie — as of Ep 11 / Scene 3 (the Flat Rock boathouse, stepping into the Pinkers' launch)

- **Location:** At the Flat Rock boathouse, getting into the Pinkers' launch coming round the point with no light (`p2/15:310-312`, `p2/15:326-327`). How she came across the lake and where her own boat is are not stated; where the launch takes her is not on the page.
- **Emotional state:** "She did not cry and she did not sit" (`p2/14:182-183`); "I don't know if I do [trust only Clay]" (`p2/14:210-211`); "I don't know if that's a good thing, Clay. I think he thought it was." (`p2/15:326-328`). Said one thing under the mountain: "He'd have wanted to see this." (`p2/15:193-195`).
- **Physical state:** In Arcadia's sister's coat "too big for her with the collar up" (`p2/14:156-158`); hands came out of the pockets "empty" (`p2/14:156-157`); "Arcadia's sister's coat ... she was not going to take it off for the Board or for anybody" (`p2/14:223-227`). Walked the corridor with the eleven, six feet from Juztin when he spoke (`p2/15:239-242`).
- **Knowledge update:** Whitney dead; Clay did not ask if it was true (she asked). She has heard Juztin say Lamar murdered Arcadia and that the Pinkers watched. Not shown what she believes.
- **Pending decision:** Whether she trusts Clay (open on her own words).
- **Plans:** None stated.
- **Open with:** Clay: gave him Arcadia's instruction; "You didn't ask him if it was true." Arcadia: "He'd have wanted to see this." Rachel: "Everybody says you're hers"; "the Snyder word" (`p2/14:199`).
- **Notes:** Says less than Arcadia did (`p2/14:159`); sentences "rehearsed across a lake" (`p2/14:184-186`). The first girl ever down the basement stairs during the table (`p2/14:186-188`). The only person not Machine to walk the corridor, Clay "that I know of" (`p2/15:16-18`). "Superintendent's daughter" (`p2/14:160`).

### Juztin Pinker — as of Ep 11 / Scene 3 (the Flat Rock boathouse; then behind Clay's dinghy up the Limerock at eleven in the Pinkers' launch)

- **Location:** In the Pinkers' launch coming round the point with no light (`p2/15:310-311`), and "behind" the dinghy up the Limerock at eleven (`p2/16:7-8`). Whether he is at Clay's house or on the dock is not stated; Page is on the dock and "her brothers are in the boathouse" (`p2/16:137-138`).
- **Emotional state:** Flat: "The flat voice the Pinkers have for a thing they have decided to say" (`p2/15:234-235`); his face "did not do anything" at the open door (`p2/15:211-213`); "like weather" (`p2/15:212-213`). Did not look away (`p2/15:212`).
- **Physical state:** "A man with a gun under his coat," boots; came a quarter mile down the corridor unheard (`p2/15:203-207`). Stands "the way Page stands, where he can see every way in" (`p2/15:209-211`).
- **Knowledge update:** Told Clay what the Pinkers saw (K-1211-33). Knows the 4:45 sighting and "I do [know whose]" (`p2/15:285-286`). Took an order from a boy: "Yes sir" (`p2/15:299-301`).
- **Pending decision:** Coming to Clay's house "all of you the Board can spare" (`p2/15:294-295`).
- **Plans:** Stay with Clay; the Board has the Pinkers on the Park (`p2/15:286-287`).
- **Open with:** Clay: "Say it." / "I really don't know how to tell you ..." Page: his sister. Dev: stood six feet from her. Huron: "Yes sir" "the way Huron says it".
- **Notes:** "The oldest of them" (`p2/15:209`). "I don't know what *it* is, Clay." (`p2/15:253-254`). The ring and way-down lines are cut (ruling 59); "somebody told me a long time ago" is not on the page. He said the sentence "in front of the Machine ... on purpose" (`p2/15:260-261`).

### Page Pinker and her brothers — as of Ep 11 / Scene 4 (Page on Clay's dock where she can see the way in; brothers in the boathouse)

- **Location:** Page: on Clay's dock behind Rachel's window, "where she had put herself to see the way in" (`p2/16:29-30`, `p2/16:30`). Her brothers: in Clay's boathouse (`p2/16:30-31`; the page does not show them). Juztin is among "her brothers" only by inference.
- **Emotional state:** Not shown. Told Rachel at six (`p2/16:34`); told Evan at the Flat Rock boathouse at six about Mr. Wittle (`p2/14:69`): "she didn't say".
- **Physical state:** Armed (Ep 10). Not described.
- **Knowledge update:** Mr. Wittle and Sam Lovato dead (via the Board); Whitney dead; what Juztin would say to Clay before he went down (`p2/16:64-66`); the 4:45 sighting ("Page's brother told Page", `p2/16:99`).
- **Pending decision:** None stated.
- **Plans:** Stay on the dock through the night (`p2/16:137`).
- **Open with:** Rachel: brought her to Clay's house and told her at six (`p2/16:34`, `p2/16:38-39`); Evan: told at six (`p2/14:69`). Clay: no dialogue.
- **Notes:** "Page Pinker's shape outside the window" (`p2/16:29`). She "put herself" on the dock; stands where she can see the way in (Ep 10). Page told Evan and Rachel "at six", one at the Flat Rock boathouse and one at South Cove: Q162.

### Evan Stone — as of Ep 11 / Scene 3 (the open vault door, with Shin and two freshmen)

- **Location:** At the open door of the vault under Flat Rock, the room dark behind it, with Shin Fisher and two freshmen, "because somebody had to" (`p2/15:306-307`). Hour not given (after nine).
- **Emotional state:** "Evan Stone, who says *you did well* and means it, who had nothing to say to me the Wednesday before" (`p2/14:50-52`); "I thought it should be you. And you were on English Lane" (`p2/14:100`); "very quietly, 'Clay'" at the door (`p2/15:168`).
- **Physical state:** Hands in his lap at the oak (`p2/14:70`); lantern in the corridor. Not hurt.
- **Knowledge update:** Mr. Wittle dead (Page, at six, `p2/14:69`); the door opened for Clay; Juztin's sentence in front of him (`p2/15:221-226`).
- **Pending decision:** The open door: who guards it, the table's leave to the freshmen (`p2/14:249-254`).
- **Plans:** None stated.
- **Open with:** Clay: "What did you do." / "Nothing. I walked up to it." Shin, the freshmen: at the door with him. Graham: at the oak.
- **Notes:** Looks at the empty Seat Member's chair first (`p2/14:48`). Gave the freshmen leave to go down since Dec 2 (`p2/14:249-253`). "You did well" withheld (`p2/14:50-53`). Sits at Clay's right (`p2/14:40`).

### Shin Fisher — as of Ep 11 / Scene 3 (the open vault door, with Evan and two freshmen)

- **Location:** At the open door of the vault with Evan and two freshmen (`p2/15:306-307`). The Flat Rock house is his: "He is Flat Rock, it is his house, and he has manners" (`p2/14:242-243`).
- **Emotional state:** "had the grace to look at the floor" (`p2/14:249-250`); "could not hold it" (`p2/14:249-261`): "It hums, Clay."
- **Physical state:** Carried an unlit lantern to the stair-top at nine (`p2/14:237-240`). Not hurt.
- **Knowledge update:** The door opens for Clay; Juztin's sentence.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: at the stair-top ("They want to show you something"). Evan, freshmen: at the door.
- **Notes:** The Basement Table's host; manners; says the true thing he cannot hold in. Sat at the oak at Clay's table (`p2/14:40`).

### Graham Canova — as of Ep 11 / Scene 3 (the vault corridor, going up with Clay; not placed after)

- **Location:** In the corridor party of eleven (`p2/15:11`); "We went up. Evan stayed at the open door with Shin and two freshmen" (`p2/15:306-307`): Graham is not at the door; he goes up with Clay by inference. Not placed after.
- **Emotional state:** "That's two days." / "That's not a list of adults with chairs." (`p2/14:119-123`); "He did not say *I told you*" (`p2/14:127-128`). Clay: "He was right, and he let me find it out myself, and it cost two days." (`p2/14:130`).
- **Physical state:** Put his hand on the door an hour before the table and "took it off like a stove" (`p2/14:261-263`). Not hurt.
- **Knowledge update:** The door opens; Juztin's sentence; Mr. Wittle dead.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: the first person to say the true thing at the table, and let him find it out himself. Evan, Shin: at the oak.
- **Notes:** Says the true sentence once and does not repeat it (`p2/14:119-128`).

### Ben Lee and Matt Aurthur — as of Ep 11 / Scene 2 (the oak at Flat Rock; not in the corridor party)

- **Location:** At the oak (`p2/14:40-42`). Not named among the eleven in the corridor (`p2/15:10-14`): they are not at the door.
- **Emotional state:** Ben Lee "had his hands flat on the oak in front of him, the way the old woman had put hers, and did not know he was doing it" (`p2/14:41-42`; `08:91`). Clay looks at his hands during the dock fund (`p2/14:41-42`).
- **Physical state:** Seated; not hurt.
- **Knowledge update:** Mr. Wittle dead; Whitney dead; the standing order (`p2/14:136-143`). Not shown what either said.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: at the oak. Evan: next to Clay.
- **Notes:** Matt Aurthur is named once (`p2/14:40`).

### Walk-ons — as of Ep 11

- **Location / notes:** The forty at Cherokee Bend, "in coats, with thermoses and nothing to say" (`p2/13:78-81`), "going home by twos and threes" by four (`p2/13:136-137`); the three men on English Lane, "in coats", "not Park", "stood wrong", who went up the passage toward the Red Hills "not running" (`p2/13:208-212`, `p2/13:259-262`); a woman's voice from a mountain kitchen and "a woman with her hands under her apron looking at me" (`p2/13:355-356`, `p2/13:355-356`); somebody "in a kitchen" with a radio (`p2/13:342`); two men in white with a board (`p2/13:346`); the forty boys along the wall at the Captive Mind (`p2/14:33-38`, `p2/14:174`); the four freshmen who found the door (the one who knocked on Dec 2 answers "We needed to know if it was the same all over", `p2/15:40-41`) and two more who have come since (`p2/15:40-41`), two of whom stay at the open door; a Board man who "saw a small boat with no light go out the mouth of the Limerock at a quarter to five" (reported, `p2/15:283-285`); the Board's men "on every dock" at eleven (`p2/16:8-10`). None carries state forward.

### Mentioned only: Lamar Artare, Fake Wittle, Mr. Wittle, Sam Lovato, Huron, Pete Mart, Arcadia Snyder, Mrs. Smith, Mr. Smith, Hark, Sophie, Vance, the Taylors

- **Lamar Artare:** Not on the page. Gone before Clay woke; quilt turned back, boots and coat gone, lamp on the far side, her small boat gone from inside the dinghy (`p2/13:16-39`); a small boat with no light out the mouth of the Limerock at 4:45 a.m. per a Board man (`p2/15:282-287`); "the morning after she slept in the room with her name on it" (`p2/16:101-102`). Her quilt "turned back on one side, and a lamp on the wrong side of a table" at the Suite door (`p2/16:121-123`).
- **Fake Wittle:** Asleep in the hospital when Clay stood at his door twenty minutes (`p2/13:57-59`); Kennedy sat an hour with him, "I looked at his face a whole hour" (`p2/13:120-121`); "where's Clay" and "where's my" on the launch Dec 10 (`p2/13:118-119`). "In a bed with a hole through him" and not told (`p2/14:104-106`); at midnight Clay thinks he does not know (`p2/16:200-202`).
- **Mr. Wittle (Stephen):** Dead; "found him at four" by the Board's men (`p2/14:62-63`); "had the President's chair before any of us" (`p2/14:81`). His corridor words to Clay on Dec 10 recalled (`p2/14:77-80`).
- **Sam Lovato:** Dead, found with Mr. Wittle; "nobody at this table knows" who he is (`p2/14:71-73`).
- **Huron:** Out "since eleven the night before with three of the Abyss and nothing" (`p2/14:116-117`); "Yes sir" "the way Huron says it" (`p2/15:300`).
- **Pete Mart:** "Pete was not anywhere" (`p2/13:99`); "Pete Mart, since Friday" (`p2/14:116`); "Pete's gone" (`p2/16:102-103`).
- **Arcadia Snyder:** Dead; his October words to Dev (`p2/14:188-194`); "he was a Snyder, and he asked right" (`p2/15:251`).
- **Mrs. Smith, Mr. Smith:** "A woman under a sheet the day before" (`p2/13:81-82`); "his father in the chair by the window" (`p2/13:77`).
- **Hark, Sophie, Vance, the Taylors:** Not mentioned except Vance's list (`p2/15:262-264`, `p2/16:171`). Sophie: not named.
- **Not on the page and not mentioned:** Mrs. Zanaty, the Votolatos, Eve Laswell, Van Buuren, Andrew, Mr. Bruce (by name), the Board's president, the train.

## Ep 12 — Thu Dec 12 (end of day; last scene 20-dec-12-kennedy)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/17` to `p2/20`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Rachel (scenes 1-2, to the Snyder dock; silent while sleepwalking); Page Pinker (scene 2 a voice and the end of the Pinkers' line, scene 4 a shape at the end of the dock and in the launch behind); Kennedy (scene 2 in her parents' boat, scene 4 at his dock and in the Fon Brun); Mr. Votolato (scene 2 on the Board's dock, scene 4 at his dock and at Vestavia); Mr. Fisher and Eve Laswell (scene 2, speaking and reading); Matt (scene 2, alone in the Smith boat). Lamar is not on the page; she is the letter. Eight character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 13. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring (fourth night) and carries the letter against it from Dec 12 on (`p2/17:283-285`). 12-A (A), 12-B (A) as rendered, Q12.3 (a), Q12.4 (a), Q12.5 (a), Q12.6 (b), Q12.7 (a) are taken.

### Clay Brun — as of Ep 12 / Scene 4 (his own bed over the canal, the letter and the ring on his chest, nobody's hand on his wrist, not sleeping well)

- **Location:** His own bed in the room over the canal, "nobody's hand on my wrist" (`p2/20:266-268`); before that, at eleven, on his father's stool in the office with the ROYAL box on the drafting table under the lamp, unopened (`p2/20:267-271`). The Pinkers' launch at the dock, Page on the end of it "where she lives now" (`p2/20:219-220`). The letter is "in my shirt" all day (`p2/17:283`) and on his chest at night. His coat is on Kennedy at the Votolato dock (`p2/20:220-222`), so it is not on him or in the house. The Fon Brun is at his dock (last placed `p2/20:219`). The folder and bag: on the floor of his bedroom, unopened since Dec 4 (`p2/19:151-155`). The office wall is shut and the mother's desk back against it (`p2/19:278-283`). Ron's earphones were last placed "in my fist in my pocket" at the boathouse on Dec 11 (`p2/15:319-320`; K-1211-15; ruling 87); if the coat he puts on Kennedy is that coat they are on her, and the page does not say (Q180 item 16).
- **Emotional state:** "I felt *held*. ... and I knew what I was feeling was wrong, and I felt it" (`p2/17:240-245`); "I have stopped believing in good reasons" (`p2/18:69-70`); the voice "early, the one I do not trust" (`p2/20:225`); "I was done with that" (`p2/20:241`); "It is a coward's reason" (`p2/20:213-214`); "glad" he did not sleep well, "the first thing all week I have been glad of that I should be" (`p2/20:267-269`). Not drawing the line "for the second day running" and "I was not drawing the line, for the second day running, and it was harder than the day before" (`p2/17:246-247`).
- **Physical state:** Woke at six; on his feet and on the water from morning to about nine at night; "cold" on the dock at dusk (`p2/20:26-27`); no injury noted. The ring on its chain on his chest; the letter on top of it. The coat off him since the Votolato dock (`p2/20:185-187`). Last meal not noted. Slept "not well".
- **Knowledge update:** see ledgers/knowledge.md, K-1212-00 to K-1212-52. New: Lamar's farewell, dated Saturday (Lamar); her May 9 account (Lamar); the train is in and the Board's day (Page); Fisher is president and told Fake (Page); the five names (Eve Laswell); his parents' room, the lake ledgers, ROYAL, the man on the sheet (found); Whitney's file is one sheet (found); no ARTARE box (found); Kennedy's evidence (Kennedy). Not known: where Lamar is, that she is ETA, who *them* is, who the girl is (a name he does not write), what the man on the sheet is to *them*.
- **Pending decision:** The VOTOLATO box: "I will open the box tomorrow" (`p2/20:214`). The ARTARE folder, unopened (`p2/19:163`). The SNYDER file he put back and will not give Joel "before it is hers" (`p2/19:116-118`). The ROYAL box on the drafting table (`p2/19:278-279`). The man on the sheet: his two theories on the back (`p2/19:254-270`). Kennedy under Neko's watch (`p2/20:89-110`). The column: *Saturday* at the top, the line undrawn (`p2/17:246-247`). Fake and Ron unvisited, "Two days" (`p2/18:67-70`). Pete (Huron's work). The question for Mr. Panorama, which he does not have (`p2/20:247-248`).
- **Plans:** "Friday I am going to find Mr. Panorama." (`p2/20:271`): by asking Juztin Pinker where he is (`p2/20:271-275`). Open the VOTOLATO box tomorrow. Rachel returns in the morning "to find out who *them* is" (`p2/18:218`). Nov 2003 sign-off: "Goodnight." (`p2/20:273`).
- **Open with:** Rachel: she folds his fingers over the letter; "Not her. *Them.*"; she has gone home with a man in a coat at her dock (`p2/17:274-279`; `p2/18:222-227`). Kennedy: "Fine"; Neko on her; her father's door shut on them (`p2/20:112`, `p2/20:188-191`). Lamar: a letter; *Saturday*. Page: on the dock; she followed the scout unasked. Fisher: "He wants you there" and Clay went. Fake: unvisited, told by Fisher. Sophie: the empty stern (`p2/18:46-48`).
- **Notes:** Nose beat: refused in the office ("I did not put anything to my nose", `p2/19:35-37`); used once, in the Ep 1 form, on the clothier's ticket (`p2/20:73-77`). Counts: three hundred boats, eleven coats, the five names, four minutes at the plan, thirteen boxes, twenty ledgers, "the second day", "two nights", forty minutes under the willow, a quarter to seven, a quarter to nine, "two hours". Opens every scene "Joel." (`p2/17:9`; `p2/18:7 [cut in voice pass; device only]`; `p2/19:7 [cut in voice pass; device only]`; `p2/20:7 [cut in voice pass; device only]`); the last "Goodnight." "I am sorry": none in his voice (the letter's "I am not going to say I am sorry" is Lamar's). Cusses once, on himself (`p2/19:85`). "Say it": absent. Flags drawn: *Saturday.*; *the train. Thursday.* (not added to); *two lines of coats that do not look at each other*; *Samuel Lovato* ("a space ... the size of a man"); *I turned round.*; *Whitney's sheet.*; *no ARTARE*; *they kept the lake*; *the girl* (a box with nothing in it); *the man on the sheet*; *he looked at the boat, not at her*; *Mr. Panorama* ("turning it face up"). Restart move: none noted. Rachel's sentence in his mouth (`p2/20:99-101`).

### Rachel Snyder — as of Ep 12 / Scene 2 (the Snyder dock, put off by Clay in the afternoon; the page leaves her there)

- **Location:** The Snyder dock at South Cove, going home "to sit in my kitchen" (`p2/18:209-219`); a man in a long coat stands at the foot of the dock, "not Park" and not a Pinker (`p2/18:23-25`, `p2/18:222-223`). She has her father's coat on (`p2/18:104`). Not placed after "Go through your parents' things" (`p2/18:225-227`); not at Clay's house that night (`p2/20:266-268`).
- **Emotional state:** Level: "Her voice was very level" (`p2/17:203`); the Snyder look (`p2/17:203`); arms crossed at the Mourning and when Arcadia is not read (`p2/18:166-168`). "It was not cruel. It was the thing she had decided on the water, said level." (`p2/18:215-216`). "That's what I've got, Clay. Pete's gone and my brother's gone and I've got *them*." (`p2/18:218-220`).
- **Physical state:** Slept (as the page has it) from about midnight Dec 11 to six; sleepwalked at six in her clothes and socks, eyes open, arms at her sides, did not hear her name, woke standing "all at once" (`p2/17:32-99`). Not hurt. Did not eat on the page.
- **Knowledge update:** see K-1212-03, -05, -14, -17, -29. She reads the letter (over his shoulder, then standing, then "again in my head"); knows it was written Saturday, "the night Arcadia died", and that Lamar stayed four days; hears nothing from Clay about Ron's *them*. She does not remember the sleepwalk (K-1212-03). She does not know the Brun room exists, or that her own file is in it (K-1212-35).
- **Pending decision:** Come back tomorrow "and we're going to find out who *them* is" (`p2/18:217-218`).
- **Plans:** Sit in her own kitchen and read the letter again in her head; return in the morning (`p2/18:217-218`).
- **Open with:** Clay: she tells him "You'll sleep. You did last night" and does not stay (`p2/18:213-215`); the letter folded into his hand (`p2/17:274-279`); "Go through your parents' things" (`p2/18:225-227`). Lamar: "She wrote you goodbye on Saturday" (`p2/17:203-208`); "That's not a girl saying a thing either" (`p2/17:259`). Page: her brother's loss; Page's shape on the dock is Clay's. Kennedy: in her parents' boat at the Mourning, not near the Fon Brun (`p2/18:105-108`); not on the page together this day.
- **Notes:** Sleepwalking: **on the page**, first seen by Clay at the fork (`p2/17:32-62`; ECHO `p2/17:59`); told Dec 8 (`p2/01:144-154`; Q180 item 1). Arms crossed all day; uncrossed once (`p2/17:274-276`). "Rachel sees everything a person does with their hands" (`p2/17:196-197`). Says "Okay": none this day. Her father's canvas coat (`p2/18:104`). She says "Arcadia" once, at the arithmetic: "The night Arcadia died" (`p2/17:205`).

### Kennedy Votolato — as of Ep 12 / Scene 4 (the Votolato dock, going up it with one arm, Clay's coat on her, her father at the lit kitchen door)

- **Location:** Her own dock, the kitchen door opening before she reaches it, her father "in the light of it", who "looked past her at the Fon Brun on the water, and at me ... and shut the door" (`p2/20:185-191`). The Votolato boat she took to Clay's dock at dusk (`p2/20:191-197`) is not placed again (Q180 item 5).
- **Emotional state:** Hair in her mouth for the evening telling; "I'm not sorry, and I'm not going to be" (`p2/20:70-71`); "Fine" (`p2/20:70`); at the water: "I hate that one ... Because it's probably the true one" (`p2/20:176-181`); not chewing her hair in the willow's forty minutes ("watched her father's house the way Ron watches a thing", `p2/20:136-138`). "Did not look back" (`p2/20:188-189`).
- **Physical state:** Right arm in a sling, sleeve pinned, eleven stitches (`p2/20:11`); ties a line with her left hand and teeth (`p2/20:8-16`); cold; in Clay's coat, hood up in the Fon Brun (`p2/20:124-125`). Nothing else.
- **Knowledge update:** K-1212-45, -46, -49. She knows her father lied; has the ticket and the key; saw him at Vestavia (the scout shows it); does not know the Brun room exists or that her family has a box (K-1212-50).
- **Pending decision:** To watch her father; Clay's order of "someone on you" accepted (`p2/20:89-112`).
- **Plans:** Not stated beyond going in; "the second thing" was the scout (`p2/20:113-115`).
- **Open with:** Clay: "I need you to find something out"; "Fine"; his coat on her. Mr. Votolato: "My father has never once looked at me while he told me a thing" (`p2/20:53`). Matt: not on the page together this day (he is alone in the Smith boat, `p2/18:105-106`). Neko: unseen, "from tonight". Page: behind the scout.
- **Notes:** **Hair in her mouth** at the Mourning (`p2/18:107`) and at the dock (`p2/20:33-39`); out of her mouth at "He said the Board" (`p2/20:51-52`) and "On *him*" (`p2/20:91`), in again at the key and the dock's end (`p2/20:79`, `p2/20:176-177`). Pushes through one-armed, takes the boat. "Home before my parents notice" inverted: she goes through her father's coat (`p2/20:68-71`). At the Mourning she looks at the dock and not at her father (`p2/18:107-108`; flag Q180 item 4). Sophomore (`p2/20:98`, `p2/20:125`).

### Mr. Votolato — as of Ep 12 / Scene 4 (the kitchen door of the Votolato dock, in the light, after two hours at Vestavia)

- **Location:** The lit kitchen door of his own house; his dock light went off and his kitchen light came on at a quarter to nine (`p2/20:159-160`); he "stood in the light of it" as Kennedy reached the door, looked at the Fon Brun and shut the door (`p2/20:189-191`). Earlier: the Board's dock at the school at noon, right-hand end, "hands behind him" (`p2/18:99-100`, `p2/18:142-144`); Vestavia from about 6:45 to 8:45 p.m., "two hours with Fisher and the others" (`p2/20:142-160`).
- **Emotional state:** Face "did nothing" when Mr. Wittle's name was read (`p2/18:143-144`); "did not check anything" (`p2/20:191`). Not otherwise shown.
- **Physical state:** In a coat at his dock at a quarter to seven (`p2/20:142-144`). Nothing else.
- **Knowledge update:** None on the page. He has "looked at the boat, not at her" (`p2/20:195`); the page does not say he knows she took it, scouted him, or has the ticket. Writer-side: ETA (not on the page).
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Kennedy: shuts the door. Fisher and the Board: Vestavia, two hours. Clay: he looks at him and "did not check anything".
- **Notes:** Out Tuesday night Dec 10 for four hours in the family boat and in at two (Kennedy; `p2/20:41-47`); a clothier's ticket in his coat, a brass key on his ring (`p2/20:60-82`); "has never once looked at me while he told me a thing" (`p2/20:53`). Nothing confirmed (Votolato revealed Dec 17).

### Page Pinker — as of Ep 12 / Scene 4 (the end of Clay's dock, "where she lives now")

- **Location:** On the Brun dock's end, in front of the Pinkers' launch (`p2/20:219-220`); earlier, in the Pinkers' launch "a hundred yards back" behind the Fon Brun on the scout, then "further back than us" (`p2/20:148-149`, `p2/20:148`); at the end of the Pinkers' line at the school dock (`p2/18:93-94`).
- **Emotional state:** Not shown; "She did not turn round" (`p2/18:16`); "She looked at me the way she looks at a way in" (`p2/18:50`).
- **Physical state:** On the dock "all night" Dec 11-12 with her back to the house, facing the Limerock (`p2/18:7-9`). Armed (Ep 10); not described.
- **Knowledge update:** The train (she brought it); the Board's day; Fisher president and told Fake at eight, and sat an hour; Fake asked about his keys (`p2/18:12-65`). Not shown: what she knows of Votolato, Lamar, or Hark.
- **Pending decision:** None stated.
- **Plans:** Stay at the dock; followed the scout "not asked, not refused" (`p2/20:126-127`).
- **Open with:** Clay: gives him the news on the dock "when we came down"; follows him unasked; "where she lives now". Rachel: Page speaks in her hearing (`p2/18:7-21`; Rachel is present, `p2/18:209`); no exchange. Juztin and the brothers: Clay's plan is to ask Juztin where Mr. Panorama is (`p2/20:242-246`); they are not on the page.
- **Notes:** "stands where she can see the way in" (`p2/18:50`; Ep 10). Page "had been all night" on the dock (`p2/18:7`; Ep 11 `p2/16:137`). She is not at the hospital, the Mourning's Board dock (she is at the end of the Pinkers' line, `p2/18:93-94`), or the room.

### Mr. Fisher — as of Ep 12 / Scene 2 (the school dock, the Board's front, after "Go home before dark")

- **Location:** The Board's dock at the school at noon, in front, "in the dinner jacket's daytime brother", with Eve Laswell beside him (`p2/18:98-101`). After noon not placed on the page except by the scout: at Vestavia with Votolato "and the others" from about 6:45 to 8:45 p.m. (`p2/20:155-159`). At eight a.m. at the hospital, with Fake for an hour (Page's account, `p2/18:50-65`).
- **Emotional state:** Said what he was handed: "The Board has done this before" (`p2/18:173`); "Go home before dark. Stay there." (`p2/18:180-182`). He "stood" at Mr. Wittle's name (`p2/18:180`). "He had done it right, Page said." (`p2/18:64-65`).
- **Physical state:** Not described beyond the coat; "the dinner jacket he had worn on Saturday" is Clay's image, not what he wore (`p2/18:59-64`; ruling 83).
- **Knowledge update:** None on the page. Board president "as of six this morning" (Page).
- **Pending decision:** The Board's word: the men "will stay until it is finished" (`p2/18:178-180`).
- **Plans:** None stated.
- **Open with:** Eve Laswell: beside him with the paper. Votolato: the right-hand end; later Vestavia. Clay: "He wants you there" (`p2/18:46-50`). Fake: sat an hour.
- **Notes:** Breathes through his mouth (Ep 5, Ep 7; not on the page this day). Is "the Board's vice president" again in Ep 17 (`p3/11:121`; Q180 item 11). Dies Dec 17 (ruling 25), not on this page.

### Eve Laswell — as of Ep 12 / Scene 2 (the Board's dock at the school, folding the paper after the names)

- **Location:** Beside Fisher on the Board's dock "with a sheet of paper" (`p2/18:100-101`); after reading, "when she had folded the paper" (`p2/18:173`). Not placed after.
- **Emotional state:** Not shown; she reads in order and does not read Arcadia or the four from November (`p2/18:166-171`).
- **Physical state:** Not described.
- **Knowledge update:** None on the page.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Fisher: beside him. Clay: she is "the Board's treasurer" (`p2/18:156-157`). Sophie: not named on the page; the LASWELL box is in the room (`p2/19:103`).
- **Notes:** Reads the names: "Thomas McWaters." ... "Samuel Lovato." (`p2/18:125-148`). "the Board's treasurer" is Clay's identification.

### Matt Smith — as of Ep 12 / Scene 2 (alone in the Smith boat at the school water, bareheaded, in Whitney's coat)

- **Location:** The Smith boat, two boats over from the Fon Brun, in the second row (`p2/18:105-106`); not placed after the boats untie.
- **Emotional state:** "did not move" at his mother's name (`p2/18:131-133`). Not otherwise shown.
- **Physical state:** Bareheaded "with the coat Whitney had put on him still on" (`p2/18:105-106`). Nothing else.
- **Knowledge update:** None shown. He hears his mother's and Whitney's names read.
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: two boats over; he is "alone". Kennedy: she is in her parents' boat; "Matt and Kennedy" is not on the page together this day.
- **Notes:** "He looked at the dock the way he had looked at the water from the Smith bank and he did not move" (`p2/18:131-133`; Ep 10 `p2/09`). Mr. Smith is not named; "No Smith" on the Board's dock (`p2/18:131`).

### Walk-ons — as of Ep 12

- **Location / notes:** The three hundred boats at the school water, "every boat in Laurel Park and most of Flat Rock and a line of Five Points launches" with their lights on (`p2/18:79-88`); the forty to sixty Pinkertons posted one to a Board family's dock, and the eleven on the school dock (`p2/18:80-85`, `p2/18:80-94`); the man in a long coat at the foot of the Snyder dock, "not Park and ... not a Pinker" (`p2/18:23-25`); Whitney's parents "in a boat I did not know", one sound from her mother (`p2/18:109-111`, `p2/18:109-110`); Mrs. Zanaty alone in the Zanaty boat with bread under a cloth, her hand on the cloth at Whitney's name (`p2/18:110-113`, `p2/18:138`); Mrs. Votolato in the Votolato boat (`p2/18:106-107`); Dev "somewhere behind us in the cat; I heard the Mercury" (`p2/18:108-109`); a Pinkerton at the foot of the Votolato dock and the Board's launch men on every dock (`p2/20:12-13`, `p2/20:129-130`); the Pinkers' own line with Page at the end (`p2/18:93-108`). None carries state forward.

### Mentioned only: Lamar Artare, Fake Wittle, Ron Zanaty, Pete Mart, Sophie Laswell, Hark, Mr. Panorama, Neko, Huron, Billy, Dash, Juztin Pinker, Arcadia Snyder, Mr. Wittle, Sam Lovato, Mrs. Smith, Thomas McWaters, the Bruns, the Machine and the Board's others

- **Lamar Artare:** Not on the page. The letter (`p2/17:108-181`); *Saturday*; "Lamar not anywhere" (`p2/18:115`); "the girl who watched him put the ring on" (`p2/17:287`); the east room's wardrobe (`p2/17:288-296`); "Three years in this house with her name on a door upstairs and no box" (`p2/19:148-149`).
- **Fake Wittle:** In a bed (`p2/18:115`); told by Fisher at eight, asked where his keys were (`p2/18:50-65`); Clay did not go (`p2/18:67-70`).
- **Ron Zanaty:** "in a bed" (`p2/18:111-115`); "the thing Ron was with" (`p2/19:267-268`); "a boy in a gutter had said *them*" (`p2/17:266-268`). Not visited.
- **Pete Mart:** "Pete not anywhere" (`p2/18:115`); "Pete's gone" (`p2/18:219`); "Billy and Dash were on the Pete work with Huron" (`p2/20:108`); "Pete's legend" (`p2/19:260`); the MART box (`p2/19:103`).
- **Sophie Laswell:** Not named in Clay's voice. The empty stern (`p2/18:197-199`); "a girl on a porch" (`p2/20:229-231`); *the girl* (`p2/19:218-230`); the LASWELL box (`p2/19:103`).
- **Hark; Mr. Panorama:** *Hark* written on the back of the sheet (`p2/19:254-270`); the card "turned face up" (`p2/20:264-265`).
- **Neko, Huron, Billy, Dash:** Neko "from tonight" on Kennedy (`p2/20:89-91`); Huron with Billy and Dash on Pete (`p2/20:108`). None is seen.
- **Juztin Pinker:** "whose oldest had come down a quarter mile of corridor to tell me what they saw, and had said *Yes sir* to a boy" (`p2/20:243-245`); the man Clay will ask where Mr. Panorama is.
- **Arcadia Snyder, Mr. Wittle, Sam Lovato, Mrs. Smith, Thomas McWaters:** Dead; Arcadia "read on Saturday" and not today (`p2/18:166-169`); the other four read (`p2/18:125-148`).
- **The Bruns:** the father's drafting table, plan, stool, capitals; the mother's desk, hand, note (`p2/19:24-55`, `p2/19:237-252`); "the royals of the Park" (`p2/19:196-200`).
- **Not on the page and not mentioned:** Mr. Smith (by name), Graham Canova, Shin Fisher, Ben Lee, Matt Aurthur, Mr. Snyder, Mr. Bruce, Vance, Van Buuren (the folder's tab hand only, `p2/19:156-157`), Andrew, Oasii, Bishop. Evan Stone is named once, at the oak table the night before (`p2/18:153`); "the boys at the oak" is Lamar's phrase in the letter (`p2/17:175`).

## Ep 13 — Fri Dec 13 (end of day; last scene 24-dec-13-the-telling)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/21` to `p2/24`); Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day. On the page: Clay all day; Rachel (all four scenes: the kitchen, the Fon Brun's stern, the front room, the hall, the telling); Page Pinker (the dock, the slab, the chase's rear, the front-room door, the telling); Juztin Pinker (the launch, the slab, the Fon Brun, the grey boat, the hall, the dock); Hark (the cove and the telling); the partner (silent, scene 4); Sophie (from the grey boat on); Kennedy (the Votolato dock seen, the kitchen, the telling); Huron and Lamar (scene 3); the grey man (scene 2); Neko (a shape on the dock; in the kitchen at midnight). Eleven character blocks carry state; walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 14. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring (fifth night) and carries the letter against it (`p2/21:31-32`). 13-A (A), 13-B (A), 13-C (A), Q13.1 (b), Q13.2 (b), Q13.3 (a), Q13.4 (a), Q13.5 per ruling 39, Q12.7 (a) carried. The scene-24 chairs: Kennedy sat in the father's chair at three (`p2/23:28-30`); at the telling Hark is "in my father's chair" and Rachel and Kennedy in "the two chairs" (`p2/24:16-20`); at one a.m. Clay is in "my father's chair" (`p2/24:190`, `p2/24:199`, `p2/24:250`).

### Clay Brun — as of Ep 13 / Scene 4 (the front room, in his father's chair at one in the morning, the coat across his knees, the line drawn, awake)

- **Location:** The front room of the Brun house, in his father's chair, facing Sophie asleep on his mother's couch by the fire (`p2/24:190-191`, `p2/24:250-255`); Rachel and Kennedy in his bed in the room over the canal; Neko in the kitchen; Page on the end of the dock; three Pinker launches off the dock with no light (`p2/24:165-181`). The Fon Brun: at the dock or off it, last placed at South Cove's landing for the run home (`p2/22:225`); the page does not tie it to the dock again. The letter against the ring on his chest or in his shirt: "under it against the ring" in the morning (`p2/21:31-32`); not mentioned at night. The coat: in his hands at one a.m., "my coat ... on the back of my father's chair where Rachel had put it on Wednesday night, and I had worn it on Friday over everything" (`p2/24:215-218`; Q183 item 1). His phone was in the coat in the morning (`p2/21:264`). Ron's earphones: not mentioned (they are in "the coat" per ruling 87 and K-1211-15). Kennedy had the coat at her dock on the night of Dec 12 (`p2/20:185-187`). The ROYAL box on the drafting table, the ARTARE folder in the bag on his bedroom floor, the VOTOLATO box on its shelf: none mentioned.
- **Emotional state:** "I am going to do this one badly" (`p2/23:9 [cut in voice pass; device only]`); "the one with the least of me in it" (`p2/23:12-13 [cut in voice pass; device only]`); on the bottom stair: "I did not count. I did not flag ... I did not do the arithmetic and I did not refuse the arithmetic" (`p2/23:227-229`); "I hated him for it ... and then I stopped, and I do not know when" (`p2/24:37-38`); the one warm thing "in the chair, on the worst night of my life" (`p2/24:203-206`); at one: "I did not feel clever" (the morning, `p2/21:199`), the line drawn "in the dark" and told to nobody (`p2/24:250`). "I am not going to say goodnight. I did not sleep" (`p2/24:277-278`).
- **Physical state:** Up since before seven; on the water and the stone from about nine; carried Sophie's weight across the water once (`p2/22:162-164`); held Lamar's head on the floor and was lifted off it "with my hands still reaching" (`p2/23:147-181`); sat on the bottom stair; no injury noted; wrote *Alignment* on the back of his hand (`p2/24:140`: "that night"). No food noted. Slept: "I did not sleep".
- **Knowledge update:** see ledgers/knowledge.md, K-1213-00 to K-1213-57. New: Mr. Panorama = Hark = the man on the sheet = the grey man (Hark; the nose); the safe question's other half is Hark's (Hark); Sophie is the girl and "the thing they are here for" (Hark); Lamar killed Arcadia and "is what they are" (Huron; Lamar); she fell and he never saw her again (own eyes); the ETA, Born Curious, Bishop, the Oust, five thousand years, time, Alignment (Hark); his parents were Godricks (Hark); the Pinkers have known the question since before he was born (Hark). Not known: who the men in no coats were, where Lamar was taken, who Hark is beyond the name, what the Godricks guard, what Sophie is, the name Van Buuren, who took Pete, what the ring opens.
- **Pending decision:** To keep Sophie in the house (Hark's order). The line "the same man", told to nobody (`p2/24:250`). *Alignment* on the back of his hand. The VOTOLATO box, promised "tomorrow" on Dec 12 (`p2/20:214`) and not opened or mentioned. The ARTARE folder, unopened. The ROYAL box. The column on Lamar: "I did not count. I did not flag" (`p2/23:227-229`): not finished. Fake and Ron unvisited, third day (not mentioned on the page; ruling 77). Pete (Huron's work; Huron found nothing). The question for Hark he never had (`p2/20:247-248`): he asks none in the room beyond "How do you know about the sheet", "You're Mr. Panorama", "And you're the man on the sheet", "They call him Hark".
- **Plans:** None stated. "I have asked since" where Lamar was taken (`p2/23:215`). Nov 2003 sign-off: "Turn the page." (`p2/24:25`).
- **Open with:** Sophie: "You came." / "He said you would."; he did not ask (`p2/22:201-217`); "No. Here."; the chair. Rachel: she holds his wrist twice, puts her coat on Sophie, "Take us home, Clay." Lamar: the confession; "Don't —"; his hand on her head. Hark: "Clay Brun." / "Sir."; "I am the card on the table." Juztin: "Let them. Come away." Page: lets the men in. Kennedy: "Okay" and both hands over her mouth. Huron: "having been right."
- **Notes:** Nose beat: used once, on the coat (`p2/24:220`), and deferred from the room (`p2/21:164-167`), in the Ep 1 form. Counts: pages on both sides, three nights, "eleven ways ... the twelfth", the five Pinkers, three men, four men, "a fourth man", "forty minutes", "I had counted three ... on the step ... down the Limerock ... through every turn" (`p2/22:123-125`), "four of them" in no coats, "the eight", "eleven months", "for an hour", "one in the morning". Opens every scene "Joel." (`p2/21:9`; `p2/22:7 [cut in voice pass; device only]`; `p2/23:7 [cut in voice pass; device only]`; `p2/24:7 [cut in voice pass; device only]`); the last closes "Turn the page." Cusses once, at the setting-down: "That is the fucking cost of it" (`p2/23:74-75`). "I am sorry": Hark's, not Clay's. "Say it": not used. Flags drawn: *Kennedy on the dock as we went up*; *she will. Not today.*; *the fourth man.*; *right.*; *where they take everybody.* ("the third time"); *Royals and Godricks.*; *Alignment.*; *the chair.* ("three now"); the first drawn line (`p2/24:246-248`). Restart move: "I have tried this one eleven ways" (`p2/23:11 [cut in voice pass; device only]`).

### Lamar Artare — as of Ep 13 / Scene 3 (Clay's front room, on the floor at about four p.m., eyes open, carried out by four men; the last on-page sight is her open hand on the boards)

- **Location:** What the page shows: the floor of the Brun front room, by the couch, "her head, and my hands ... warm ... her eyes were open and looking at a place over my shoulder where there was nothing" (`p2/23:147-152`); then "I saw her hand once, on the boards, open, and then I saw four backs" (`p2/23:181`); then the room empty, "not a mark on the boards" (`p2/23:209-213`). Where the men took her is not on the page (`p2/23:215`). Before: she came by the front door, the path and the pine (`p2/23:211-217`), from nowhere the page names; absent since 4:45 a.m. Dec 11 (Ep 11; K-1211-35).
- **Emotional state:** "Flat. Not frightened." (`p2/23:123`); she says the confession "the way she had said *there*. A thing done, said by the one who had done it" (`p2/23:117-118`); "I can't live with it." The look at Sophie "the length of a breath" (`p2/23:99-101`). Nothing after "Don't —".
- **Physical state:** What the page shows: she stands, speaks in sentences, her right hand closed at her side; then "Her hand opened. Something fell out of it ... small, bright, and rang once on the boards, the way a pin rings ... A needle. Not a sewing needle. The other kind. And she went down." (`p2/23:126-143`); eyes open; warm; a name said to her in the ordinary voice and then not. The page does not say she is dead and does not say what the needle did (ruling 77); Clay calls the room "a room where a girl had died at four o'clock" (`p2/24:180-181`) and later "the last time I saw Lamar Artare" (`p2/23:189`). Not recorded here as dead as fact: writer-side she lives (rulings 4, 13-C (A)); Clay does not know.
- **Knowledge update:** see K-1213-35 to -41. On the page she says: she killed Arcadia; he saw her go into a house and come out; he was going to tell Clay; she is "what they are"; "theirs since before the dam"; "sent here"; "not sent for you"; she cannot live with it or with Clay knowing. Not said: where, when, how, whose house; the Bruns; Hark; Sophie; the ETA by name; why now.
- **Pending decision:** None shown after the fall.
- **Plans:** None shown.
- **Open with:** Clay: "Clay." / "Lamar."; his last "Lamar —"; "the way she brought bread" (`p2/23:130-132`). Sophie: "looked at her once"; Sophie's face "did nothing". Rachel: stands up off the arm (`p2/23:94-99`); the killer of Rachel's brother says his name in her hearing. Page, Kennedy, Huron: see their blocks. Juztin: "Let them. Come away." (her phrase from the Smith dock, `p2/10:206-207`).
- **Notes:** Quirk: finishes every sentence until the last one, "Don't —" (`p2/23:135`; Q13.4 (a)); the closed hand "the way she holds a thing she is about to give you" (`p2/23:129-130`). The needle is an object on the page (ruling 77); the mother's needle-tin on the mantel is untouched "since May" (`p2/23:211-213`); the needle that rang "was not anywhere" afterward. She wears no coat or anything specified. After Dec 13 the page's entries on her go quiet (`voice/register-arc.md`). The confession's ECHO to Ep 3 `11:188` makes "before the dam" three years (`p2/23:119`).

### Sophie Laswell — as of Ep 13 / Scene 4 (Clay's mother's couch in the front room, asleep lightly by the fire, in Rachel's coat under Kennedy's folded blanket)

- **Location:** The couch in the Brun front room, "in a room where a girl had died at four o'clock" (`p2/24:179-181`); she refused the east room: "No. Here." (`p2/24:180-188`). Earlier: the grey boat (hands tied, mouth taped) from the step under the leaning pine to the Fairway; the Fon Brun's stern deck; the Brun front room from three; the hall door at the fall.
- **Emotional state:** "Not fear. Not relief." (`p2/22:193`); the long look; "Ask me something else" (`p2/22:212`); at the front room "saying nothing, looking at the fire" (`p2/23:26-27`); at Lamar's entrance "her face did nothing" (`p2/23:99`); in the hall door "with her back to the room and her face to me" and "did not come to me and did not look away" (`p2/23:234-236`, `p2/23:233-235`); at Hark's line Eight "she looked at him, and did not look away, and did not say anything" (`p2/24:148-149`).
- **Physical state:** Cord-marks on both wrists "red" then "dark" (`p2/22:216`; `p2/23:26`; `p2/24:201`); her grey sweater; Rachel's coat over her and a blanket on top; asleep "lightly. The way a person sleeps who has slept in rooms where things happened before" (`p2/24:193-196`). Hair over her face when handed across (`p2/22:161-162`). Not hurt otherwise on the page.
- **Knowledge update:** On the page: "He said you would" (who not said); she hears Hark's eight lines and the confession; "Ask me something else". Not on the page: how she was taken, what she knows (sophie-laswell.md:200-204); Hark's order is to her face: "she has known it every day of her life" (`p2/21:234`).
- **Pending decision:** Stays in this house under the Pinkers (Hark's line Eight; she says nothing).
- **Plans:** None stated.
- **Open with:** Clay: "You came." / "Yes." / "He said you would." / "Who." / "Ask me something else."; the weight across the water; "No. Here."; he watches her sleep; Nov 2003: "she had known the line before I drew it" (`p2/24:250-255`; his inference). Rachel: her coat over her; "Take us home, Clay." Lamar: looked at once; Sophie's face does nothing. Hark: line Eight said to her; he did not look at her at line Two. Kennedy: folds the blanket. The grey man: hands her across.
- **Notes:** Quirks: the long look; takes the tape off "slowly, the way she does everything" (`p2/22:182-184`); does not answer the second question (`p2/22:182-187`). Ruling 46: oddness, not foreknowledge; the Nov-2003 undertow once per scene (`p2/22:182-190`; `p2/24:250-255`). In "four years" (`p2/22:182`; `p2/21:232`); never carried by Clay before (`p2/22:230-234`). Cuss: none. Sophie in Clay's own voice by name from `p2/22:159` ("Sophie."); Hark says it first (`p2/21:230`).

### Rachel Snyder — as of Ep 13 / Scene 4 (in Clay's bed over the canal with Kennedy, at midnight)

- **Location:** In Clay's bed in his room over the canal, "because I put them there ... Rachel had said *then she's at Rachel's* and had taken her upstairs" (`p2/24:172-176`). Her father's canvas coat is on Sophie (she put "her coat over Sophie's shoulders", `p2/22:220-221`; the coat "on her" at `p2/23:9-10`); if that is the father's coat (`p2/21:21-22`), Rachel is without it tonight; the page does not say (Q183 item 10).
- **Emotional state:** "She did not laugh" (`p2/21:26`); "uncrossed her arms and put her coat over Sophie's shoulders" (`p2/22:220`); at the confession "Rachel stood up off the arm of the couch" (`p2/23:94-95`) and says "*Clay*" "from somewhere" (`p2/23:94`); in the hall "holding my wrist again, the same wrist ... not crossing her arms" (`p2/23:196-197`); at line Four "Rachel made a sound" (`p2/24:79`). Her reaction to the killer of her brother is not written (ruling 76; Ep 14's opening).
- **Physical state:** Went down in the stern at the collision "and came up" (`p2/22:111-112`); both hands on the rail, "not a sound out of her" (`p2/22:60-61`). No injury noted.
- **Knowledge update:** She hears the confession (Arcadia), the eight lines, and "I am the card on the table"; she sees the grey man and Sophie handed across; she does not know the line Clay drew. She knows the name Mr. Panorama (the card). She does not know what Clay found in the room (K-1212-35 holds).
- **Pending decision:** None stated.
- **Plans:** None stated; she came at seven for "who *them* is" (Ep 12 `p2/18:217-218`); that is now "the ETA".
- **Open with:** Clay: unasked in the Fon Brun; in the door of Hark's room "with her arms crossed" (`p2/21:169-170`); "Take us home, Clay." Sophie: the coat. Lamar: stood; no word. Kennedy: both are in Clay's bed. Page, Juztin: in the Fon Brun with Juztin; Page behind.
- **Notes:** Arms crossed at the door, uncrossed twice (Sophie's shoulders; the hall) (`p2/22:220`; `p2/23:196-197`). Sleepwalking: not on the page Dec 13. "Okay": none this day (Kennedy says "the Snyder word", `p2/24:97`). Her brother: "the Snyder boy" in Hark's mouth (`p2/24:84-85`), "Arcadia" in Lamar's.

### Kennedy Votolato — as of Ep 13 / Scene 4 (in Clay's bed with Rachel, at midnight)

- **Location:** Clay's bed, upstairs, with Rachel (`p2/24:172-176`); told her father she was at Rachel's; Neko in the kitchen below (`p2/24:176-177`). Earlier: on the Votolato dock with a Pinkerton at nine (`p2/21:50-68`); in Clay's kitchen by three, Neko on the dock (`p2/23:15-22`); in the father's chair in the front room (`p2/23:28-30`); in the kitchen door at the fall; in one of "the two chairs" at the telling (`p2/24:16-17`).
- **Emotional state:** "her hair came out of her mouth and she did not wave" (`p2/21:70-71`); "Kennedy's hair came out of her mouth" at Lamar's entrance (`p2/23:94`); "both hands over her mouth, which I had never seen her do" (`p2/23:197-198`); at the year "Kennedy's hair went into her mouth" (`p2/24:79-80`); "took her hair out of her mouth and said, 'Okay,'" to five thousand years (`p2/24:97-98`).
- **Physical state:** Right arm in a sling (Ep 12 `p2/20:11`; "with her arm", `p2/21:68`; `p2/23:17`). No other detail.
- **Knowledge update:** Sees the Fon Brun go up the cove at nine; hears the confession and the eight lines; knows Clay's house has Sophie in it. She does not know the line Clay drew. Her father is not told; her evidence on him (the ticket, the key) is not mentioned Dec 13.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "told her father she was going to Rachel's and come" (`p2/23:20-21`); "I did not ask her how long she had been sitting in my kitchen" (`p2/23:21-22`). Rachel: upstairs. Neko: on the dock, then the kitchen. Hark: the old man "looked at her for the first time" at "Okay" (`p2/24:98-99`). Mr. Votolato: "her father's boat in the slip" (`p2/21:69`); she lies to him.
- **Notes:** Quirk: hair in and out (five times). A sophomore "and a force" (`p2/24:96-97`). She calls Sophie by no name on the page.

### Page Pinker — as of Ep 13 / Scene 4 (the end of Clay's dock "where she lives", after the telling)

- **Location:** The end of the Brun dock (`p2/24:176-177`: "Page on the end of the dock where she lives"); earlier, the front-room door "where she could see the kitchen and the stairs and the front door at once" (`p2/23:30-31`); at the slab at the cove; "behind in hers" in the chase (`p2/22:8`).
- **Emotional state:** "looked at me the way she looks at a way in" (`p2/21:39-40`); "her face did a thing I had never seen a Pinker's face do, and then it stopped doing it" (`p2/23:12-13`); at Lamar's entrance "Page's hand went inside her coat and stayed there"; "her hand came out of her coat empty" when the men came (`p2/23:167-168`, `p2/23:166-167`); at the foot of the stairs "not looking at the front room, looking at me" (`p2/23:198-199`).
- **Physical state:** Armed (hand in the coat); no other detail.
- **Knowledge update:** Page knew: "He's been waiting since Wednesday"; the five at the stone; "the names Page gave me afterward"; she let the four men in (`p2/23:166`); on the page she says nothing at the telling. Not on the page: what she knows of the men or of Lamar.
- **Pending decision:** None.
- **Plans:** Stays at the dock (`p2/24:165`).
- **Open with:** Clay: "Tell Juztin." / "He knows." Sophie: the face. Lamar: the hand in the coat, then out. Hark: stands on his slab; Clay does not see her speak to him. Juztin: the Pinkers' line.
- **Notes:** Laughs "with her hand over her mouth" at the safe question's answer (`p2/21:153-154`). Gets to Clay's dock before the Fon Brun without being seen (`p2/23:9-11`). "where she lives now" (Ep 12 `p2/20:219-220`).

### Juztin Pinker — as of Ep 13 / Scene 4 (on Clay's dock or the Pinkers' launch, with the launches off the dock; "Juztin stayed")

- **Location:** Stayed (`p2/24:165`): the Brun dock or the launch off it; the page does not place him more exactly. Earlier: the launch at nine; the slab; the Fon Brun; the grey boat; the hall; the door ("He's here").
- **Emotional state:** "put his head back" laughing at the slab (`p2/21:152-153`); "did not look round for him" (`p2/22:169-171`); "Let them. Come away." in Clay's ear (`p2/23:172-174`).
- **Physical state:** Went over the side into the Flat Rock canal (`p2/22:112`); in the grey boat with a man with his hands up and a man in the bottom (`p2/22:169-170`); lifted Clay "off the floor ... with my hands still reaching" (`p2/23:176-181`). No injury noted.
- **Knowledge update:** Knows the way through Flat Rock; knows Hark; knew the question; saw the shape; did not look for the grey man. Not on the page: what he knows of the men in no coats.
- **Pending decision:** None shown.
- **Plans:** Stays; Pinkers around the house "until it is over" (`p2/24:151-152`).
- **Open with:** Clay: "Bring your own boat. You'll want it after." Hark: "He'll come" and "He's here" (`p2/23:32-33`, `p2/23:238`). Page: the line. Lamar: "Let them" (hers, repeated). The grey man: does not look for him.
- **Notes:** "who is the oldest of them and the strongest" (`p2/23:176-178`). Called Flat Rock's turns "a half-second before" (`p2/22:91-95`). Ruling 59: no minor-character foreshadowing; the "way down" line is Nov-2003 Clay's (`p2/22:92-98`; Q183 item 4).

### Hark / Mr. Panorama — as of Ep 13 / Scene 4 (gone from Clay's front room by the front door and the path at the end of the eight, with the partner)

- **Location:** Left "by the front door ... the path through the pine, not the water" (`p2/24:158-162`); where he goes is not on the page. Earlier: the slab and door of the house at the head of Panorama Cove; his room (books, a fire); Clay's front room, in the father's chair, from dark.
- **Emotional state:** "careful. Patient. A little tired" (`p2/21:127-129`); "something moved in the face" at "Hark" (`p2/21:209-213`); "He did not raise his voice. He had not raised it once." (`p2/21:230-231`); to the fire at "Time is a god" (`p2/24:109`); at Kennedy's "Okay" "something in his face did the thing it had done when I said *Hark*" (`p2/24:98-99`). "I am sorry about the girl" (`p2/24:33`).
- **Physical state:** "Old the way the stone was old. Not frail. A man who had been tall and had decided at some point to be less so. White hair cut short ... Grey clothes, good, plain, of no year. Hands folded." (`p2/21:106-111`); stood up out of the chair for line Eight (`p2/24:147`). The "unfolded his hands" at the unanswered call (`p2/21:278`).
- **Knowledge update:** On the page: knows the safe question; the sheet; the box ROYAL and *sworn to the girl*; the door's opening; Sophie; the Pinkers' answer; that the Pinkers let the men in. Says he lived about five thousand years. Does not say: Melancholia, the ark, the founder, the catastrophe, who Clay is, what the ETA wanted, where Lamar went, the ring.
- **Pending decision:** Sophie stays in Clay's house under the Pinkers "until it is over" (`p2/24:151`).
- **Plans:** None stated beyond his leaving.
- **Open with:** Clay: "Clay Brun."; "I am the card on the table."; "Come inside."; Clay: "Sir." The Pinkers: they laugh; "They knew." Sophie: line Eight to her. Rachel, Kennedy: "Okay". The partner: with him; silent. Lamar: "I am sorry about the girl ... That is all I am going to say about her tonight."
- **Notes:** Takes Pete's line "word for word" (`p2/21:215-219`; ECHO `p2/21:217`). Does not sit in the cove house; sits in Clay's father's chair at the telling. "stand where it is going to be" (`p2/24:119-120`). Same man as the grey man (Clay's inference; K-1213-54).

### The partner (Hark's, unnamed) — as of Ep 13 / Scene 4 (left with Hark; "I did not see him go")

- **Location:** By the window "where the light was not" in the front room (`p2/24:22-24`); left with Hark by the front door and the path, unseen going (`p2/24:22-24`).
- **Emotional state:** Not shown; "He did not sit. He did not speak." (`p2/24:24-25`).
- **Physical state:** Undescribed: "I am not going to describe, because I could not then and I cannot now" (`p2/24:23-26`). No white suit, no green tie (CANON? `p2/24:22-27`; Q193).
- **Knowledge update:** None on the page.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Hark: "a partner", "in the voice that does not take a second question" (`p2/24:25-27`). Clay: "I have been told *a partner*".
- **Notes:** Q13.3 (a). Canon (writer-side, never on the page): Andrew Copeland (ruling 10, 39).

### Huron — as of Ep 13 / Scene 3 (Clay's front room, at the fall, "standing over us with his mouth open, having been right")

- **Location:** The front room, over Clay and Lamar (`p2/23:155-157`); not placed after the men come or in the hall (`p2/23:196-204` lists Juztin, Rachel, Kennedy, Page, Sophie; not Huron).
- **Emotional state:** "breath going", "coat open" (`p2/23:47-48`); "I'm sorry" (`p2/23:61-62`); at Lamar's entrance he "stopped talking" (`p2/23:93`); "having been right".
- **Physical state:** Ran up the bank; out of breath. No injury noted.
- **Knowledge update:** The Pinkers' public word at the school dock "this morning" (`p2/23:57-60`); he has no eyewitness and no place for Lamar on Dec 11-12 (ruling 74; ruling 1). Three days looking for Pete, nothing found on the page (`p2/23:57`).
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: "a boy I had sent after someone else" (`p2/23:71-72`). Page: she says his name at the dock (`p2/23:72-73`). Lamar: "Lamar's in danger" and then she stands in the room.
- **Notes:** Runs up the bank with the sentence as on Dec 2 (`p2/23:49-51`; ECHO to Ep 2 `08`'s McWaters run). He is not at the telling (the page puts the front room with Rachel, Kennedy, Page, Sophie, Hark, the partner, `p2/24:14-27`).

### The grey man ("the fourth man"; Van Buuren, writer-side; not named on the page) — as of Ep 13 / Scene 2 (gone from the grey boat at the Fairway bend before Clay looked up)

- **Location:** Gone: "when I looked up the grey man was not in the grey boat ... not in the water that I could see ... not on the barge" (`p2/22:165-169`); unplaced after. At one a.m. Clay places him as the old man (`p2/24:238-248`).
- **Emotional state:** Not shown; "He looked at me for the length of a breath" (`p2/22:148`).
- **Physical state:** "A man of no age. Grey ... a face that could have been fifty and could have been seventy ... Not tall." (`p2/22:139-142`); killed one of the three men with a forearm across the throat; his hand gripped Clay's coat on the right shoulder "as he passed a girl across water" (`p2/24:227-228`; not planted in scene 22: Q183 item 9).
- **Knowledge update:** None on the page; "Take her. Go home. Don't stop." (`p2/22:155`).
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: the one look; "Take her." Sophie: hands her across; "He said you would" is hers about someone. Juztin: does not look for him. The grey boat's three men: kills the one who was fighting.
- **Notes:** Canon: "the only time he shows his face" (`bible/factions.md:140-144`). Not named; the Van Buuren alias is not on the page (Q198).

### Walk-ons — as of Ep 13

- **Location / notes:** **Willason, Roytoy, Tinanthony Pinker**: on the slab at the cove in a row, coats open, laughing at the answer; the three "I knew by shape and had never had a name for", named by Page "afterward" (`p2/21:91-100`, `p2/21:95-98`); in the launch(es) "with four in it" ahead of the Fon Brun (`p2/22:7-8`); the Pinkers on the dock at three (`p2/23:32`); the launches off the dock at night, three boats (`p2/24:165-167`). **Neko**: on Clay's dock behind Kennedy "looking at the water as if he had happened to be passing, which is what Neko is for" (`p2/23:17-18`); "in the kitchen with coffee" at midnight (`p2/24:176-177`). **The three men in the grey boat**: one at the wheel then with his hands up, one in the water "not swimming", one killed by the fourth man and "in the bottom of the boat" (`p2/22:36-39`, `p2/22:117-129`); in Juztin's keeping; unnamed and unplaced. **The four men in no coats**: "four of them, who had come up the path through the pine and not the water" (`p2/23:163-167`); in and out of the front room in minutes; unnamed; Page lets them. **The man with the mop** in a Flat Rock boathouse door "who did not have time to be surprised" (`p2/22:83-85`). **The Pinkerton at the foot of the Votolato dock** (`p2/21:68-70`) and **at the Snyder dock** (`p2/22:84-85`). None carries state forward.

### Mentioned only: Pete Mart, Fake Wittle, Ron Zanaty, Matt Smith, Mr. Votolato, Eve Laswell (as "her aunt"), Arcadia Snyder, Whitney Taylor, Clay's parents, the old woman at Mondamin, Bishop, the Board

- **Pete Mart:** Huron "looking for Pete for three days" (`p2/23:57`); Pete's legend: "They call him Hark" (`p2/21:203-207`; `p2/21:207-219`); "Pete tells it at fires". Not seen.
- **Fake Wittle, Ron Zanaty:** not mentioned Dec 13 (third day unvisited; ruling 77). **Matt Smith:** "Matt's boat has waited at her dock a hundred nights" (`p2/21:59-60`). Not seen.
- **Mr. Votolato:** "her father's boat in the slip" (`p2/21:69`); "told her father she was going to Rachel's" (`p2/23:20`; `p2/24:174-175`). Not seen.
- **Eve Laswell:** "Her aunt knows" (`p2/24:151-152`). Not seen.
- **Arcadia Snyder:** "the Snyder boy" (`p2/24:84-85`); "Arcadia" in Huron's and Lamar's mouths (`p2/23:61`, `p2/23:116`); "I have asked since" is not about him. **Whitney Taylor:** "what killed Whitney Taylor" (`p2/24:84`); "Whitney Taylor's thermoses off her fingers" (`p2/22:231`).
- **Clay's parents:** the safe question taught "in the kitchen when I was seven" (`p2/21:136-140`); "Your father asked me a question once" (`p2/21:124-127`); "Your parents were Godricks" (`p2/24:42`); the mother's needle-tin on the mantel "since May" (`p2/23:211-213`); the father's knife in the Fon Brun's cabin (`p2/22:179`); the father's chair and the mother's couch; "my father's chair" (`p2/24:20`).
- **The old woman at Mondamin:** "the way the old woman at Mondamin had looked at the water" (`p2/21:117-118`; Ep 2 `07:27-29`). **Bishop:** "A man named Bishop took it" (`p2/24:82`). **The Board:** "what your Board means *protected*" (`p2/24:113`); the Board's launches' grey (`p2/22:28-31`); "the Board's table" and the card (`p2/21:63-66`).
- **Not on the page and not mentioned:** Dev, Evan, Shin, Graham, the Machine, Vance, Mr. Fisher, Mrs. Zanaty, the Smiths, Van Buuren (by name), Andrew, Oasii, Mr. Bruce, the Pinker mother (cut).

## Ep 14 — Sat Dec 14 (end of day; last scene 28-dec-14-the-door-again)

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/25` to `p2/28`: `25-dec-14-the-house-full.md`, `26-dec-14-the-table-in-the-front-room.md`, `27-dec-14-the-midnight-ball.md`, `28-dec-14-the-door-again.md`); Week 1 files are cited bare `NN:lines`; Week 3 `p3/NN:lines`. Line numbers are the current text after the #97 reopen (ruling 89) and the freeze (ruling 102); no CANON? comment and no ECHO marker remains in the four files; the sheet is `ledgers/episodes/s2e07-dec-14.md` (its cites and scene-table wording are two to eight lines off the prose, and its scene-table rows for 25 and 26 carry pre-fix wording; the prose is the record). Each character as of their last scene that day. On the page: Clay all day; Sophie (the kitchen at dawn, the couch at noon, the front room at three); Rachel and Kennedy (the kitchen, the kitchen door; Rachel to the Ball and the tunnel; Kennedy asleep upstairs at the end); Page (the hall, the piling); Fake and Ron (the hospital); Evan, Graham, Ben Lee, Shin Fisher, Matt Aurthur and Huron (the noon meeting; Evan and Shin again at the door); Kango and Kongo (the meeting; the door); Fisher, Eve Laswell, Mr. Votolato (the Ball); Neko (asleep at dawn). Seventeen character blocks carry state (the twins in one, Ben Lee and Matt Aurthur in one); walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; nothing is projected into Dec 15 except where the page does it. Forward hints are Nov-2003 Clay's and are marked. Clay wears the ring (sixth night) with the letter against it (`p2/26:124-126`; `p2/28:87-88`). 14-A (A), 14-B (A), Q14.1 (b), Q14.2 (a). Dec 14 is a Saturday; the last stretch of the page runs past midnight into Sunday Dec 15 (Q239 item 10).

### Clay Brun — as of Ep 14 / Scene 4 (the front room floor, back against his mother's couch, his father's jacket still on, Sophie's hand just come off his head, about three in the morning)

- **Location:** The Brun front room, on the floor with his back against the couch; Sophie on it under the blanket; the fire "gone to coals"; Rachel gone up, Kennedy asleep in his bed (`p2/28:167-201`). The Fon Brun: tied at his dock since three (the page gives the run home, `p2/28:159-163`); the dinghy: at his dock since the hospital run (`p2/25:115`). The ring on its chain with the letter against it (`p2/26:124-126`; `p2/28:87-88`). The coat with Ron's earphones in it is not placed (it was "my coat" on Dec 13; the Ball garment is "my father's jacket", `p2/27:73`).
- **Emotional state:** "Quietly, because that is how it came" (`p2/25:13-15`); "tired of columns" (`p2/25:51-52`); at the Ball "there was nothing in me on the fourteenth for it to touch" (`p2/27:110-111`); at the dark "a *not yet*, plain, in no words" and "have stopped being ashamed of" (`p2/28:141-147`); at Sophie's "Good", the one thing in two weeks "I have not had to turn over" (`p2/28:188-189`); the hand: "It was there. I am leaving it there." (`p2/28:201`).
- **Physical state:** Unslept (a second night; "I had not slept", `p2/25:19`); up since before first light; in the dinghy at eight, at the Club by half past eleven, in the corridor at two; walked the length of the corridor and the room in his boots; no injury noted. *Alignment* still on the back of his hand ("a word on the back of a hand", `p2/28:229`). Fed on one coffee (`p2/25:42-48`). Burnt-wire smell in his nose (`p2/28:228-235`).
- **Knowledge update:** see ledgers/knowledge.md, K-1214-00 to K-1214-50. New: the door shut itself and was opened by current across one cold square; he has been inside; a dark past the machine; the Machine now has the ETA, Bishop, the Oust and Mr. Panorama from him; the Board closed ranks; Fake awake, Ron guarded; Rachel's reading of Lamar's look; "Good". Not known: who he is, Melancholia, the ark, Andrew's name, that Lamar lives, that Votolato is ETA, who the partner is, the name Van Buuren, the Sunday rule.
- **Pending decision:** The VOTOLATO box, promised "tomorrow" on Dec 12 (`p2/20:220`), not mentioned Dec 14; the ARTARE folder and the ROYAL box unopened. Pete (Huron's only task). The dark past the machine ("not yet"). "I'm going to tell them you're done" (`p2/25:155-157`). The drawn line told to nobody. The Machine's list in force (K-1214-16). Fisher's "I see that it did". Eve Laswell and he both knowing where Sophie sleeps. Rachel "going home tomorrow". The funerals (not on the page; Dec 15).
- **Plans:** None stated; "I am not going to tell you what is on the other side. I did not know." (`p2/28:232-233`).
- **Open with:** Sophie: "You didn't sleep." / "I did. I always do, after."; "Yes." "Yes." "Good."; the hand. Rachel: "Don't let go"; the window; "No" to the boat; shoes on the step. Kennedy: "Fine." Fake: "Where's my —"; the hand on the sleeve. Ron: the door, not entered. Evan: "After what"; "It shut." Graham: "The ball's still on." Huron: "Pete." / "Yes sir." Fisher: "The chair came." / "I see that it did." Eve: the look across the floor. Kango and Kongo: "Finally."
- **Notes:** Nose beat: twice, in the fixed form (the chicory, `p2/25:42-48`; the corridor, `p2/28:47`). Counts: the thirteen, the six chairs, five launches, the dresses (named as empty habit), "three of the five", "six of us", "the count" at the end. Flags drawn: *she had the coffee on* (`p2/25:50-52`); *Go* (`p2/26:248-249`); *the Pinkers outside, the Pinkertons at the doors* (`p2/27:25`); *it did not move* (`p2/28:62-95`). One cuss, on himself: "I counted the fucking dresses." (`p2/27:118`). "I am recording" used and not remarked. Opens every scene "Joel."; closes "Goodnight, brother. This is the end of the second part." Forward hints: "I knew it by the next Saturday" (`p2/28:226-227`); "I have not been back to the Club since" (`p2/27:244`).

### Sophie Laswell — as of Ep 14 / Scene 4 (the couch in the Brun front room, awake in the coal-light, three a.m., her hand just taken off Clay's head)

- **Location:** The couch, under the blanket, "with her hair back and her eyes open in the coal-light" (`p2/28:169-175`); Clay on the floor against it. Earlier: the kitchen at dawn; the couch at noon "under the folded blanket" (`p2/26:30-31`); not at the Ball, not in the tunnel.
- **Emotional state:** "I did. I always do, after." (`p2/25:38`); at the meeting "who had not been asked to leave the room and had not offered to" (`p2/26:30-31`), not looking up; "Go." to Rachel (`p2/26:30`); the long look; "Good." Not shown otherwise.
- **Physical state:** Rachel's coat; hair back; cord-marks "the color of a bruise" (`p2/25:26-28`); slept ("I did"); awake at three; no injury beyond the wrists. Fed: she made coffee for two at dawn and poured for Rachel.
- **Knowledge update:** Not on the page what she knows. She answers "Yes." to "It was open" and "Not for me. They opened it." and says "Good." to "There's a dark past it. I didn't go." (`p2/28:177-191`). She hears Clay tell the Machine Lamar is dead and what Lamar was (`p2/26:49-57`), and hears him not say "the girl" (`p2/26:69-74`).
- **Pending decision:** Stays in the Brun house (Hark's order, Dec 13, line Eight). Her move to the fortress is Dec 16 noon (ruling 33).
- **Plans:** None stated.
- **Open with:** Clay: the kitchen, the pushed mug, "You didn't sleep"; the three answers; the hand. Rachel: the cup, "Go." Kennedy: not shown. Page: not shown.
- **Notes:** Quirks: does not look up (the kitchen, the meeting); pours and pushes a cup across without looking (`p2/25:29-32`, `p2/25:84-88`); one-word answers; the long look (`p2/28:187`). Rooms with her in them are "*attentive*" (`p2/25:64-73`). Her Ep 5 porch line is recalled by Clay, not spoken (`p2/26:172-184`). Flags in Clay's column for her: *she had the coffee on*, *Go*, and the unnamed hand (K-1214-48).

### Rachel Snyder — as of Ep 14 / Scene 4 (the stairs of the Brun house, going up to Clay's room at three in the morning in her mother's black dress and her father's coat)

- **Location:** The Brun house, going up; Kennedy asleep in Clay's bed (`p2/28:193-194`). Earlier: the kitchen at seven; the kitchen door at noon; the Club; the corridor and the room; the boathouse step. Not South Cove: "Home" is Clay's (`p2/28:159-160`).
- **Emotional state:** Arms crossed at the kitchen table and at "I'm coming" (`p2/25:82-83`; `p2/26:227`); a hand closed on the door frame at "she killed Arcadia Snyder" (`p2/26:52-54`); dry eyes at the window (`p2/27:187-190`); "I wanted her dead ... I don't have anything" (`p2/27:174-183`); "I'm going to hate her for that longer than I hate her for Arcadia" (`p2/27:193-195`); "No." to the boat (`p2/28:14-16`).
- **Physical state:** Her mother's black dress, her father's coat (canvas) over it, hair down (`p2/27:42-46`); shoes carried on the metal floor and put on again on the boathouse step (`p2/28:118-121`, `p2/28:157-159`); stockings on the warm metal; up since seven; no sleep stated. Head on Clay's shoulder once (`p2/27:198-199`).
- **Knowledge update:** Lamar is "dead" and told the Machine so (`p2/26:49-57`); her own reading of Lamar's last look; the vault room (she has been inside, `p2/28:100-125`). K-1214-35.
- **Pending decision:** "I'm going to go home tomorrow and find out." (`p2/27:195-196`): not kept tonight (she goes to Clay's). The Snyder dock has a Pinkerton (`p2/25:92-93`).
- **Plans:** Home to South Cove "tomorrow" (Sun Dec 15).
- **Open with:** Clay: "Don't let go."; the arm; the window; up the steps ahead of him; "Home." Sophie: the cup; "Go."; something "passed between the two of them". Kennedy: the kitchen door, "Fine".
- **Notes:** Arms crossed at the table and at "I'm coming", uncrossed at "Go" (`p2/26:242-243`), not crossed at the Ball (her arm is through his, `p2/27:45-46`). First time she has taken his arm (`p2/27:47-49`). Sleepwalking: not on the page Dec 14. "Take us home, Clay" is Ep 13; "Home" here is hers to say.

### Kennedy Votolato — as of Ep 14 / Scene 4 (asleep in Clay's bed with her hair out of her mouth, three in the morning)

- **Location:** Clay's bed in the room over the canal (`p2/28:193-194`). Earlier: the kitchen at seven; the kitchen door at noon; not at the Ball.
- **Emotional state:** "Fine." (`p2/25:104`), "the second *fine* of the week that meant it" (`p2/25:106`); silent in the kitchen door at noon; asleep.
- **Physical state:** Hair into her mouth at "Fine" (`p2/25:101-104`); out of it asleep (`p2/28:193-194`). Her arm (the Ep 10 wound; "one arm" in Ep 12) is not mentioned Dec 14.
- **Knowledge update:** Lamar is "dead" and was ETA, from Clay (`p2/26:49-57`); she does not speak. Her father: at the Ball and does not know where she is (Clay's knowledge, `p2/27:80-83`).
- **Pending decision:** "I have to go home" is overruled (`p2/25:87-99`); she stays at Clay's.
- **Plans:** None stated.
- **Open with:** Clay: "You're not going home today." Rachel: the kitchen. Fake: "Kennedy came ... She didn't put her hair in her mouth once." (`p2/25:138-140`).
- **Notes:** Quirk: hair in her mouth around "Fine"; out in sleep (FS-102). Her father thinks she is at Rachel's (Ep 13). Neko is with her (asleep in the kitchen chair at dawn).

### Page Pinker — as of Ep 14 / Scene 4 (the end piling of Clay's dock at three in the morning)

- **Location:** On the end piling (`p2/25:60-61`; `p2/28:163-165`); in the hall at noon among the thirteen (`p2/26:33`).
- **Emotional state:** "looked at Rachel's dress and at my face and did not say anything" (`p2/28:164-165`).
- **Physical state:** Not described; on the piling at dawn and at three.
- **Knowledge update:** Hears Clay tell the Machine Lamar is dead and what she was (`p2/26:49-57`); not shown reacting.
- **Pending decision:** Stays with the house.
- **Plans:** None stated.
- **Open with:** Clay: said nothing at three. Rachel: the dress.
- **Notes:** Silent all day on the page; "Page's shape on the end piling where it lives" (`p2/25:61`).

### Fake Wittle — as of Ep 14 / Scene 1 (a hospital bed, shutting his eyes after "Good", about nine in the morning)

- **Location:** A hospital bed, propped up, in the long low building on the water (`p2/25:122-139`); the room's place on the corridor is not stated (Ron's is "the far end").
- **Emotional state:** His face "did the thing it does when he has lost something, and then it did not" (`p2/25:124-126`); "He almost laughed. It cost him." (`p2/25:131`); "Good" (`p2/25:131-139`).
- **Physical state:** "a thing taped to his chest under the gown and his face the wrong color and his hair flat" (`p2/25:122-124`); "I think I dropped —" is Ep 10; here "Where's my —".
- **Knowledge update:** Kennedy came to see him; "Nobody does" know where his thing is. Whether he knows his father is dead (told Dec 12 at eight, Ep 12 `p2/18:51`) is not spoken.
- **Pending decision:** None shown.
- **Plans:** "a boat he was going to buy in the spring with money he did not have" (`p2/25:133-135`).
- **Open with:** Clay: "Clay. Where's my —" / "I don't know, Fake."; the hand on the sleeve. Kennedy: "She didn't put her hair in her mouth once."
- **Notes:** Quirks: loses things even in bed; "he stood too close to me even lying down, I do not know how, his hand kept finding my sleeve" (`p2/25:136-138`). His father unspoken (ruling 43: the cost is Week 3's).

### Ron Zanaty — as of Ep 14 / Scene 1 (a hospital bed at the far end of the corridor, grey, a Pinkerton outside the door, about nine in the morning)

- **Location:** A bed "at the far end of the corridor with a Pinkerton outside the door" (`p2/25:143-145`). Clay stands in the door and does not go in.
- **Emotional state:** Not shown (insensible or asleep: "a boy who could not hear me", `p2/25:155`).
- **Physical state:** "grey, and breathing with the catch still in it" (`p2/25:145-146`); "his earphones were not on the table beside him" (`p2/25:146-149`): they are in Clay's coat since English Lane on Wednesday.
- **Knowledge update:** None on the page. Clay has his sentence (K-1211-13).
- **Pending decision:** "Tell them I'm done" (Ep 11) is Clay's to carry (`p2/25:155-157`).
- **Plans:** None.
- **Open with:** Clay: the door; "I'm going to tell them you're done."
- **Notes:** A Pinkerton at his door is new and unexplained on the page (ruling 85 Q11: the Board watches the wounded boy). Earphones carry no music, since the eighth grade (ruling 73); not on his body. Ep 20 `p3/25:43-49` places the room; ruling 90.

### Evan Stone — as of Ep 14 / Scene 4 (the corridor floor with the twins by the battery, the door open, about three in the morning)

- **Location:** Stayed below with the twins when the others came up (`p2/28:153-154`); earlier the Basement Table with a lantern (`p2/28:25-30`); in the room with Clay and Rachel (`p2/28:102`); at noon in the front room.
- **Emotional state:** "Evan said, 'Clay —'" (`p2/26:188`); reports what he saw and refuses to interpret it ("I'm not saying anything about that", `p2/26:120-122`).
- **Physical state:** Not described.
- **Knowledge update:** The door shut Dec 11; he goes in Dec 14 (K-1214-17, -43). Told the Machine's assignments; "After what" (`p2/26:152`).
- **Pending decision:** Holds the door (his assignment, `p2/26:107`).
- **Plans:** Stays with the twins and the battery.
- **Open with:** Clay: "My house. Noon."; "The twins don't come to the table." / "They do today."; the sentence. The twins: stays with them.
- **Notes:** "stayed at an open door under a mountain because somebody had to" (`p2/25:189-190`); "all right" (`p2/25:191-194`). Does not say *the ring*.

### Graham Canova — as of Ep 14 / Scene 2 (the front room at noon; at the Ball in the evening, not shown)

- **Location:** At the table (`p2/26:16`); "you're at the ball too, you've got a chair" (`p2/26:195-196`); not shown at the Club.
- **Emotional state:** "his face did the thing a face does when it has been waiting a long time to be told a thing and has decided not to enjoy it" (`p2/26:103-105`).
- **Physical state:** Not described.
- **Knowledge update:** Lamar is dead and what she was; the ETA, Bishop, the Oust; "Graham knew who had been on English Lane" (`p2/26:78-79`). Brought the news of the Ball.
- **Pending decision:** Bridgewater and the Board (`p2/26:100-105`).
- **Plans:** At the Ball.
- **Open with:** Clay: "He had been right about the Board since the second of December and I said so in front of the table."
- **Notes:** "Graham Canova said it. 'The ball's still on.'" (`p2/26:156-158`).

### Ben Lee and Matt Aurthur — as of Ep 14 / Scene 2 (the front room at noon, then to the docks)

- **Location:** At the table (`p2/26:16-17`); sent to "every dock in Valley Hill and Five Points" (`p2/26:95-98`); "two to a boat, with lights" (`p2/26:215-216`). Matt Aurthur is named among the Ball's families (the Aurthurs, `p2/27:86`); Ben Lee's family too (the Lees).
- **Emotional state:** Silent.
- **Physical state:** Not described.
- **Knowledge update:** The ETA, Bishop, the Oust, Mr. Panorama a man, Lamar dead, "one of ours was theirs and is done".
- **Pending decision:** "Watching for *ours*. Who goes out at night. Who comes back." (`p2/26:95-98`).
- **Plans:** The docks.
- **Open with:** Clay: the assignment; "put the boys to the Abyss" (`p2/26:97-98`).
- **Notes:** Neither speaks on the page.

### Shin Fisher — as of Ep 14 / Scene 4 (the Basement Table, then the bunk rooms, three a.m.)

- **Location:** At the Basement Table with Evan and two freshmen (`p2/28:25-27`); earlier the noon meeting with "a ring of keys on his belt I had never seen him wear" (`p2/26:16-17`). The freshmen go to "the bunk rooms, where Shin had their beds made" (`p2/28:154-155`).
- **Emotional state:** Not shown; "slowly, Shin said, and unwillingly" (`p2/28:58-59`).
- **Physical state:** A ring of keys.
- **Knowledge update:** The door shut; the door open (`p2/26:114-118`; `p2/28:52-62`).
- **Pending decision:** "The bunk rooms open tonight and stay open." (`p2/26:91-93`).
- **Plans:** The bunk rooms, "a house people live in now".
- **Open with:** Clay: the keys. Evan: stood at the door Dec 11.
- **Notes:** Whether Mr. Fisher is his father is not stated on this page; neither is shown with the other.

### Huron — as of Ep 14 / Scene 2 (the front-room window, "Yes sir", noon)

- **Location:** Standing by the window where the partner had stood (`p2/26:21-22`, `p2/26:199-211`). Not at the tunnel: the runner "Not Huron" (`p2/27:209`).
- **Emotional state:** "Huron said, 'Yes sir,' the way he says it." (`p2/26:211`).
- **Physical state:** Not described.
- **Knowledge update:** The Machine's new shape; Pete is the Abyss's only work; "Not her. Not the man on the sheet. Pete." Told by Clay that Lamar is dead.
- **Pending decision:** Pete, eight days (`p2/26:205-209`).
- **Plans:** Find Pete.
- **Open with:** Clay: "Pete." / "I know." / "I know you know. I'm saying it at the table so that it's said at the table."
- **Notes:** The Ep 13 line "you found her instead" is gone (ruling 89 (1)).

### Kango and Kongo — as of Ep 14 / Scene 4 (sitting on the corridor floor either side of their battery, faces black to the eyebrows, the door open behind them, about three in the morning)

- **Location:** On the stone floor of the corridor in front of the threshold, either side of the boat battery (`p2/28:64-70`); at noon in the hall door of the front room (`p2/26:24-28`). They stay by their battery and do not go in (`p2/28:102-106`).
- **Emotional state:** "Finally" (`p2/28:79-80`); "a courtesy I had not earned" (their silence on the ring, `p2/26:146-148`).
- **Physical state:** "faces black to the eyebrows" (`p2/28:69-70`); the same coat in two sizes; down since nine (`p2/28:70`).
- **Knowledge update:** The method (the one cold square, a current across it); the ring's role by inference (K-1214-18). They do not say it.
- **Pending decision:** Stay with the battery.
- **Plans:** None stated.
- **Open with:** Clay: "We'll show you. Tonight." Evan: stays with them.
- **Notes:** "moved like two halves of the same thought ... Kongo spoke Kango's mouth moved with the words" (`p2/26:130-133`). First time at a table (`p2/26:131-132`; "since we were twelve", `p2/28:79-80`). The Ep 15 `p3/03:30-34` "had gone down at seven" is Q239 item 1.

### Mr. Fisher — as of Ep 14 / Scene 3 (the far end of the Club ballroom, in the dinner jacket, receiving)

- **Location:** The ballroom at the Club, the far end (`p2/27:76`); one crossing to Clay (`p2/27:141-147`).
- **Emotional state:** "looked at me a long moment" (`p2/27:144-145`).
- **Physical state:** Dinner jacket.
- **Knowledge update:** "The Board is glad you came." / "Yes. I see that it did." Nothing else on the page.
- **Pending decision:** Hosts the ball; "closing ranks".
- **Plans:** None stated.
- **Open with:** Clay: "Mr. Brun." / "Sir." / "The chair came."
- **Notes:** Board president since six on Thursday (Ep 12 `p2/18:51-54`). "the Board's whole conversation with the Machine on the fourteenth of December" (`p2/27:146-147`).

### Eve Laswell — as of Ep 14 / Scene 3 (beside Fisher in grey, the only one not in black, one hand at her collar)

- **Location:** The ballroom, beside Fisher (`p2/27:76-78`); looks at Clay once across the room (`p2/27:149-151`).
- **Emotional state:** Not shown; the look.
- **Physical state:** Grey dress among black.
- **Knowledge update:** Clay's inference: "she knows where her niece is" (`p2/27:151-153`).
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: the long look across the floor; neither crosses.
- **Notes:** "with the same long look" as Sophie (`p2/27:150-151`). No Eve-Lamar contact (ruling 64).

### Mr. Votolato — as of Ep 14 / Scene 3 (the right-hand end of the ballroom, hands behind him, his wife beside him)

- **Location:** The right-hand end of the ballroom "where he stands" (`p2/27:79-81`).
- **Emotional state:** Not shown; Clay "looked for Kennedy's face in his and did not find it" (`p2/27:80-81`).
- **Physical state:** Hands behind him.
- **Knowledge update:** Does not know where his daughter is (Clay's claim, `p2/27:81-83`).
- **Pending decision:** None shown.
- **Plans:** None stated (Dec 15: Flat Rock Village, Ep 15).
- **Open with:** Clay: "I knew where Kennedy was and he did not, and I held that the way you hold a card."
- **Notes:** Not seen speaking. Clay sees only a father (ruling 2; Votolato is ETA on Dec 17).

### Neko — as of Ep 14 / Scene 1 (asleep in the chair by the stove with his coat over him, dawn)

- **Location:** "Neko asleep in the chair by the stove with his coat over him" (`p2/25:61-62`).
- **Emotional state:** Asleep.
- **Physical state:** Coat over him.
- **Knowledge update:** None on the page.
- **Pending decision:** None.
- **Plans:** None.
- **Open with:** Clay: not addressed.
- **Notes:** The Abyss's boy on Kennedy; not on the page after dawn.

### Walk-ons — as of Ep 14

- **Location / notes:** **The Pinkers:** three launches off Clay's dock with no lights (`p2/25:59-60`; `p2/28:163`); one launch behind the dinghy to the hospital (`p2/25:115-116`); watching the Machine go (`p2/26:217-218`); five launches off the Club point with no lights and "not one Pinker in the building" (`p2/27:22-25`); a launch behind the Fon Brun at the Captive Mind slip (`p2/28:13-14`). **The Pinkertons:** at the Board docks "who checked nothing" (`p2/25:117-118`; `p2/28:162-163`); one outside Ron's door (`p2/25:117-118`); "two to a door, in the long coats" at the Club (`p2/27:21-22`); one looked at Rachel's father's coat and "did not make her" take it off (`p2/27:21-22`). **The runner:** fourteen, in a coat too big, "in the Board's black", from the wall at the Captive Mind, unstopped (`p2/27:207-222`). **The two freshmen:** the one who knocked on Dec 2 and the one with the stethoscope; the first "looked at the floor" when the twins said the chalk was wrong (`p2/28:76-77`; `p2/28:75-76`). **The Ball:** about two hundred, "all old"; Mr. Bruce; the Stones with Audrey Stone and an older man "who was not young"; Mrs. Zanaty, "alone, with no bread"; Whitney's parents, "who had come"; the Fishers, Canovas, Lees, Aurthurs; Mrs. Votolato; a dozen of the girls who had walked, at the edges, with their mothers; the music "on the boat outside" (`p2/27:226-245`, `p2/27:124-139`). **The Machine's boys in the bunk rooms** "along the wall, who were not along the wall" (`p2/28:22-23`).

### Mentioned only: Lamar Artare, Pete Mart, Hark, the partner, Arcadia Snyder, Whitney Taylor, Matt Smith, Mr. Panorama, Bishop, Clay's parents, Juztin

- **Lamar Artare:** "Lamar Artare is dead. She died in this room yesterday afternoon." (`p2/26:49-51`); "the girl was dead on my floor" (`p2/27:113`); Rachel's window speech (`p2/27:113-121`); "a dead girl's letter" (`p2/28:88`). Not seen. Clay does not know where they took her.
- **Pete Mart:** "gone eight days" (`p2/26:206`); "Not her. Not the man on the sheet. Pete." (`p2/26:208-209`). Not seen.
- **Hark / Mr. Panorama / the man on the sheet:** "the old man's partner" (`p2/26:21-22`); "the fire where the old man had sat" (`p2/26:45`); "of course she does, the old man said so" (`p2/27:152-153`); "a man who was five thousand years old and had been handed to me across a canal by the same man in a different coat" (`p2/25:174-177`); Clay tells the Machine "Mr. Panorama was a man" (`p2/26:65-67`). Not seen; not named.
- **Arcadia Snyder:** "she killed Arcadia Snyder" (`p2/26:50-51`); "my brother was under the floor" (`p2/26:229-231`). **Whitney Taylor:** Whitney's parents at the Ball (`p2/27:85`). **Bishop:** "a man called Bishop" (`p2/26:63`).
- **Matt Smith:** "No Smith." (`p2/27:90`). **Clay's parents:** "my parents had kept a room"; "My parents had had the Board in it once" (`p2/26:35-37`, `p2/26:36`). **Juztin:** not mentioned Dec 14 (only Page and "the Pinkers").
- **Not on the page and not mentioned:** Dev, Vance, Andrew, Oasii, Fake's father (by name), Mr. Wittle (as "No Wittle"), the Snyder parents, Mrs. Smith, Mr. Smith.

## Ep 15 — Sun Dec 15 (end of day; last scene 04-dec-15-flat-rock-village)

Ep 14 (Sat Dec 14) not yet folded; its fold goes before this block. (Ep 14 folded 2026-12-10, above.) Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/01` to `p3/04`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Each character as of their last scene that day, on-page only; nothing is projected into Dec 16. On the page: Clay all day; Sophie (burial, dock, front room); Rachel, Matt, Kennedy and Page (the dock; Matt, Kennedy and Page the tail; Rachel the house); Evan, Huron, Kango, Kongo, one Pinker and Oasii (the Brook); Mr. Votolato and the figure (seen from a doorway); Lamar (the closed box, the stone, addressed). Fourteen character blocks carry state (Clay, Sophie, Kennedy, Matt, Rachel, Page, the Pinker brothers, Lamar, Oasii, Evan Stone, Huron, Kango and Kongo, Mr. Votolato, the figure); walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown; the sheet's `ledgers/episodes/s3e01-dec-15.md` end-of-day list is the cross-check.

### Clay Brun — as of Ep 15 / Scene 4 (his room over the canal, on the edge of the bed, the folder read and put back in the bag, awake)

- **Location:** His bedroom in the Brun house, the room he turns left to (`p3/04:273-274`), the edge of the bed with the school bag on his knees (`p3/04:285-289`); Kennedy and Rachel upstairs (Rachel took Kennedy up); Sophie in the front room below; three Pinker brothers on the bank; Page not placed after the landing (`p3/04:261-274`). The ring on its chain against his chest "through the shirt" (`p3/04:184-185`); the bag with the folder back in its back pocket behind the chemistry book (`p3/04:337-340`). His own hulls (the Fon Brun, the dinghy) have sat at the dock since Saturday (`p3/02:9-10`); he travelled in the Pinkers' launch, Evan's boat, the Brook's boat and Matt's runabout.
- **Emotional state:** Angry at Lamar and says so on the page ("You fucking let me", `p3/01:195`); "I am seventeen and I am angry" (`p3/04:352`); wants Sophie's hand and says so (`p3/01:299-311`); "I did not go to her then either" (`p3/04:272-274`); hearing *I'm sorry about the girl* "every night since" (`p3/03:332`); "I do not know what to do with that" about the folder (`p3/04:352`). The two places he cannot find the lie (`p3/01:203-208`, `p3/03:294-304`).
- **Physical state:** Two hours on a cold slope; forty minutes each way across open water; about an hour in the Brook; a doorway in Flat Rock for about an hour and a half; the cold off the lake "so hard my face stopped being mine" (`p3/03:14-15`); stood with his back against the Brook's outside wall with his eyes shut "until my face was mine again" (`p3/03:309-310`). No food noted (the cafe's coffee he did not drink, `p3/04:89-94`). No injury.
- **Knowledge update:** see ledgers/knowledge.md, K-1215-00 to K-1215-58. New: the Sunday rule and the burying ground (Page); three funerals, closed casket, the stone; the Brook's Oasii and his seven lines (the ETA near, Bishop real and close, the list and "reading", the door, "She was ours"); that Lamar probably carried Pete's legend to the ETA (arithmetic); Votolato's four-o'clock Sunday, the figure, the clothier's; the ARTARE folder's eleven pages and THERE IS NO BEFORE. — V.B.; his statement that the hand is Hark's. Not known: that Lamar lives; who he is; Melancholia; the ark; Andrew; where Pete is; who the figure is; what the list or the door is for; that Votolato is ETA.
- **Pending decision:** The folder kept, not burned ("Not this week"). Oasii held at the Brook ("Hold him. Nobody touches him. Somebody feed him"). Votolato vanished: nobody sent after the figure; the clothier's alley door cold. Kennedy under his roof ("You're staying at mine"). "Tomorrow there is a meeting across the water ... I should not have gone alone" (`p3/04:357-358`). The VOTOLATO box and the ROYAL box not mentioned. Fake and Ron unvisited (not mentioned).
- **Plans:** "Tomorrow there is a meeting across the water, and I am going to it" (`p3/04:357-358`); nothing else stated.
- **Open with:** Sophie: wants her hand; has not touched her; "He's gone." / "Yes." Lamar: addressed once, directly, in the notebook (K-1215-10). Kennedy: "You're staying at mine"; "Wait." Matt: Matt's boat; "He's being fitted". Rachel: she took Kennedy up and asked nothing. Page: "Four of you is a boat"; "I know the walk." Evan, Huron: the Brook. Oasii: "Mr. Brun"; "That stops."
- **Notes:** Nose beat three times, rendered not named: the open clay cut (`p3/01:256-259`), Votolato passing (`p3/04:163-164`), the alley door (`p3/04:218-221`). Counts: boxes, the row ("three, and three, and one, and four"), the dock ("Six on the dock. Nine on the property"), the seven lines, the minutes (four, eleven, 5:06, forty, a quarter to six, six, ten), the eleven pages, eleven days. Opens every scene "Joel." (`p3/01:9`; `p3/02:7 [cut in voice pass; device only]`; `p3/03:7 [cut in voice pass; device only]`; `p3/04:7 [cut in voice pass; device only]`); closes "Goodnight." (`p3/01:349 [cut in voice pass; device only]`), "That is the dock, Joel. ... Goodnight." (`p3/02:223-224`), "Goodnight, Joel." (`p3/03:334`), "Goodnight, brother." (`p3/04:357`). One cuss, at Lamar. Flags drawn: *my eye went past her* ; *the row* ; *nothing* (the space left); *the fire laid by a Pinker* ; *she watched the ring all the way out* ; *he read it off my face* ; *good.* ; *he doesn't drink coffee* ; *the hand flat on the table*.

### Sophie Laswell — as of Ep 15 / Scene 4 (the chair by the window in the Brun front room, the lamp off, a book she is not reading)

- **Location:** The front room of the Brun house, "the chair by the window" (`p3/04:267-270`). She is under Clay's roof (15-B (B): to the fortress "tomorrow", not on the page); Pinker brothers on the bank; Rachel in the kitchen.
- **Emotional state:** On the slope "behind", "did not move" (`p3/01:129-137`); stillness at the wall; at the graves "Okay" after "a long time. Not a question" (`p3/01:313`); on the dock, humming without knowing it (`p3/02:122-125`), the "long look" at Clay with "something I had not seen on her before and am not going to guess at" (`p3/02:205-209`); at night "looked up, the long look" (`p3/04:269`). No words beyond "Walk with me", "Okay", "Go" and "Yes".
- **Physical state:** Small, "smaller than the bench", coat buttoned to the chin, the top button come undone and rebuttoned after the hit (`p3/02:28-30`, `p3/02:29-31`); chain at her throat not mentioned today. No injury noted. Not on the tail; not at the Brook.
- **Knowledge update:** see ledgers/knowledge.md. On the page: Clay's "He's gone" (Votolato) and her "Yes" "as if I had told her the time" (K-1215-52); what she knows of the staging, the figure or the list is not on the page. Not on the page: Hark, the fortress.
- **Pending decision:** None stated; the spine has her moved to her fortress "tomorrow, when Clay is taken" (15-B (B)).
- **Plans:** None stated.
- **Open with:** Clay: stands "a step back and a half step to my left", "Walk with me", "Okay"; the coats touch at the shoulder on the bench; "Go."; "He's gone." / "Yes." Lamar: the stone she walks past; her half-beat at the wall past Arcadia's stone; her hand flat on Whitney's stone (ruling 52). Rachel, Page: Page: "I have them. Go." Eve Laswell: Eve stands apart on the slope (Sophie's aunt; they do not speak on the page).
- **Notes:** Quirks: the long look; the half-beat; embeds (his eye goes past her twice, `p3/01:139-145`); holds the club "the way she holds a cup" (`p3/02:120-121`); the hum (a tune "I did not know", `p3/02:124`); "Yes" as if told the time. Ruling 46: oddness, not foreknowledge. Cuss: none. The dock bench: Sophie sits on it today (ruling 97 (e): "four times on Dec 15", Ep 20 `24:120-124`).

### Kennedy Votolato — as of Ep 15 / Scene 4 (upstairs in the Brun house, taken up by Rachel, her hands' prints fading from a shop window in Flat Rock Village)

- **Location:** The Brun house, upstairs with Rachel (`p3/04:265-266`); "You're staying at mine" (`p3/04:253`). Her father last seen entering a clothier's at 5:06 and not out by 6:10 (`p3/04:253`, `p3/04:253-255`). Her own house: not placed.
- **Emotional state:** Hair in her mouth, held and not chewed, most of the day (`p3/02:60-63`; chewing not stated); "He goes out Sundays ... Four o'clock. He says it's the Board" (`p3/02:67-68`); "He doesn't drink coffee ... What's he doing, Clay" (`p3/04:98-104`); at the glass "she did not cry" (`p3/04:231-232`); "I'm not going home ... I don't care if they notice" (`p3/04:246-251`; the Ep 1 line inverted); "a voice I had not heard her use before" (`p3/04:243-244`).
- **Physical state:** Fifteen (`p3/04:232`); the arm (Dec 10 shot; eleven stitches) not mentioned today; coat buttoned wrong (`p3/04:12-13`). Both hands flat on the clothier's dark window, "going from white to nothing" (`p3/04:227-241`).
- **Knowledge update:** see ledgers/knowledge.md, K-1215-21, -46, -48 to -51. New: her father walks into a shop and does not come out; the figure; his habits (gas, coffee). Not on the page: what he is.
- **Pending decision:** She will not go home. The clothier's ticket and brass key (Ep 12) not mentioned.
- **Plans:** Stays under Clay's roof.
- **Open with:** Clay: "Four o'clock" / "We'll be there"; "Wait"; "You're staying at mine." Matt: his hand on her back at the glass. Mr. Votolato: her father at the glass; Rachel: takes her up, asks nothing.
- **Notes:** Hair quirk alive (in, held, out, not in). Told Clay "on Thursday" (Dec 12) of the evidence (`p3/02:65`). At the slope Matt "did not look at me once, or at Kennedy" (`p3/01:67-69`). Would not hit a ball ("Rachel did not ask twice", `p3/02:114`).

### Matt Smith — as of Ep 15 / Scene 4 (the landing and the dark street, with his hand on Kennedy's back; then the house or his own boat, not stated)

- **Location:** Last on the page "with Matt's hand still on her back" crossing from the clothier's to the landing (`p3/04:239-242`, `p3/04:242-257`); the Brun house's inside is not shown with him (the sheet places him at Clay's dock; the page does not). Matt's grey runabout tied "at the bottom of [the Village street] among forty other boats" (`p3/04:72-73`).
- **Emotional state:** Does not look at Kennedy when she speaks of her father (`p3/02:70`); looks at nothing else when she is at the glass (the sheet); "He's being fitted," once, around forty minutes (`p3/04:191-192`). Buried his mother in the morning.
- **Physical state:** Dark suit and bald head bare on the slope, "the only man on the slope not shivering" (`p3/01:67-70`); shorts on the dock "the only one of us it was not touching" (`p3/02:54-58`); long pants for the tail, "which told me more about how he had read the afternoon" (`p3/04:14-15`); hit the first ball badly, forty yards (`p3/02:106-109`); keeps the time by his watch all evening (`p3/04:14`, `p3/04:133`, `p3/04:172`).
- **Knowledge update:** see ledgers/knowledge.md. On the page: the figure, the clothier's, the glass; his father's grief is on the slope. Not on the page: what he thinks of Votolato.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Kennedy: "the boy who loved her" (`p3/04:44`); his hand on her back. Clay: "Matt's boat. Not mine." Mr. Smith: beside his father at the grave.
- **Notes:** Cold tolerance quirk (bald and unbothered, `characters/matt-smith.md:13-15`) kept alive. His mother is buried today (ruling 42). "Whitney's coat" not mentioned.

### Rachel Snyder — as of Ep 15 / Scene 4 (the Brun kitchen, then upstairs with Kennedy)

- **Location:** The kitchen, the radio on the sill "turned down to nothing, the way my mother kept it"; she takes Kennedy upstairs (`p3/04:264-266`). In the morning: the slope, for Whitney and Mrs. Smith, "arms crossed and nobody's arm around her" (`p3/01:81-84`); the dock, walking the bench (`p3/02:43-52`).
- **Emotional state:** "she has never once said *I told you*" (`p3/02:49-52`); "looked at Kennedy's face when we came in and did not ask one question" (`p3/04:266-267`); on the dock "She was not listening for a boat this time. She was looking at the water the way you look at a road somebody has gone down" (`p3/02:45-47`).
- **Physical state:** Hit a ball "like she meant to kill something. Far enough that the ring was small" (`p3/02:111-113`); touches Pete's stick with two fingers on every circuit (`p3/02:111-113`). No injury.
- **Knowledge update:** see ledgers/knowledge.md. On the page: Pete is "somewhere" to her too; her brother Arcadia "already in the ground a row over". Not on the page: what Clay told the Machine.
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Pete: the stick. Clay: "Walk with me" is her phrase from the Bricks (`p3/01:147-153`). Kennedy: takes her up. Sophie: in the house.
- **Notes:** Cannot sit still (walks the bench). Takes the club from Matt "without a word" (`p3/02:108-109`); "Pete was not there to say *who's up*" is Clay's line (`p3/02:101-102`). The radio turned down "the way my mother kept it" is Clay's likeness, not Rachel's habit.

### Page Pinker — as of Ep 15 / Scene 4 (the landing or the Brun dock, back from the Flat Rock tail)

- **Location:** On the tail she is with Clay, Kennedy and Matt; the last on-page placement is "four kids" going down the dark street to the landing (`p3/04:255-257`); "My brothers have the house" (`p3/04:16-17`). Earlier: the Pinkers' launch at the wheel (`p3/02:7-11`); the top of the dock "with her back to the house" (`p3/02:29-32`).
- **Emotional state:** "Four of you is a boat. Three of you is three kids. I'm coming." (`p3/04:21-22`); "I know the walk." (`p3/04:21`); "She did not say more and I did not ask. A Pinker's eye is a Pinker's eye." (`p3/04:150-151`).
- **Physical state:** Hand inside her coat all day (`p3/02:170-171`); tried the clothier's door, the window and the alley (`p3/04:209-221`); no injury.
- **Knowledge update:** see ledgers/knowledge.md, K-1215-47. New (hers): she knows the figure's walk and not whose. She told Clay the field that morning (`p3/01:31-32`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "I have them. Go." (the dock, as Clay leaves with Evan); "Four of you is a boat." Evan: names his boat by its engine. The Pinker brothers: "My brothers have the house."
- **Notes:** Quirk: stands where she can see the way in (the dock head; the doorway "back to the street, watching the other way, because somebody has to", `p3/04:182-183`); knows boats by engine ("Walk boat. One man. Stone."). She sits nowhere.

### The Pinker brothers (three on the bank; one at the Brook) — as of Ep 15 / Scene 4 (the bank of the Brun house, "three shapes with their coats open")

- **Location:** The bank above the dock, "three shapes with their coats open" (`p3/04:263-264`); one at the Brook by the door (`p3/03:73-75`).
- **Emotional state:** The three on the bank "stood up together" at Evan's wake, "their coats came open" (`p3/02:165-168`); the Brook's Pinker, "the one who does not talk", looked at Clay "a long time and then lifted his chin a quarter inch, which from a Pinker is a treaty" (`p3/03:109-110`).
- **Physical state:** "the shapes under the coats that are the reason the Board keeps Pinkers" (`p3/02:33-34`); one laid the Sunday fire at noon "badly" (`p3/02:33-35`); one let (or did) hit Oasii before Clay arrived (`p3/03:89-91`; implied).
- **Knowledge update:** see ledgers/knowledge.md. New: Oasii's seven lines (the one at the Brook).
- **Pending decision:** The Brook's Pinker is under Clay's "That stops".
- **Plans:** Hold the house.
- **Open with:** Page: "My brothers have the house." Clay: the chin lift.
- **Notes:** None named on the page (the sheet calls the Brook's "Roytoy", CANON? `p3/03:76`, accepted by ruling 94 C). Juztin, Willason and Tinanthony are not named or placed today.

### Lamar Artare — as of Ep 15 / Scene 1 (in the closed box and the ground at the end of the new row; the stone LAMAR ARTARE standing; the last on-page "presence" is Clay's address to her)

- **Location:** What the page shows: the closed casket carried by six boys of the Machine to a hole at the end of a row, the stone already up beside Whitney's (`p3/01:90-125`, `p3/01:157-177`); then "in the ground up the Limerock under a stone I would not read" (`p3/04:353-354`). Canon, never on the page: alive, with Andrew (rulings 4, 13-C).
- **Emotional state:** Not shown; Clay addresses her once: "You knew ... You fucking let me" (`p3/01:182-215`).
- **Physical state:** Unseen: the lid down, nobody says why, Clay: "I have not seen her face since" the fall (`p3/01:115-119`). Not recorded here as dead as fact (canon: she lives).
- **Knowledge update:** none on the page.
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: "I do not know why you held my face." Sophie: stands behind Clay and walks past her stone. Oasii: "She was ours ... I'm sorry about the girl."
- **Notes:** The stone: LAMAR ARTARE and two dates, neither written (`p3/01:165-177`); Park granite "with the black fleck" (`p3/01:161-163`); CANON? `p3/01:161-165`, accepted. After Dec 13 the page's entries on her go quiet (`voice/register-arc.md`); no wink (spine). The Dec 1 fire's "hood" and the dam's "it sounds like it knows something" are what the page turns over (`p3/03:168-169`, `p3/04:345-346`).

### Oasii — as of Ep 15 / Scene 3 (the Brook, tied to a chair with dock line, hands open on the arms, "to be fed")

- **Location:** A room built around a chair at the Brook, a shore and a door forty minutes from Clay's dock by Evan's boat (`p3/03:13-15`, `p3/03:62-70`); at seven that morning, the vault corridor's door (`p3/03:36-40`). The last on-page glimpse: seated, hands open on the arms of the chair, eyes on the floor, mouth not moving (`p3/03:324-330`).
- **Emotional state:** Calm; "He didn't run ... looked round at them like they were late" (`p3/03:42-44`); "the way you look at a boat you have been waiting on" (`p3/03:91-92`); smiled "with the cut side of his mouth" (`p3/03:213`); said his piece "to the floor, not to me" (`p3/03:276-279`).
- **Physical state:** About fifty, dark Board-style coat with the collar turned down neat, grey at the sides, bald on top, an outdoor face; hands tied with dock line, palms up then palms down once; mouth cut at the corner, dried blood on the collar, "he had not asked anyone to wipe it" (`p3/03:82-92`, `p3/03:90-91`). Hit by someone before Clay arrived; "Nobody touched him again" (`p3/03:109-113`).
- **Knowledge update:** Nothing of the page's own; his lines are K-1215-34 to -40. What he does not give: why the list, what the door is for, Votolato, his own side, Melancholia, the ark, the boy, Andrew, the ring.
- **Pending decision:** "Hold him. Nobody touches him. Somebody feed him." (`p3/03:308-309`).
- **Plans:** Unknown. "You're going to need to not do anything stupid for a while yet" (`p3/03:266-268`).
- **Open with:** Clay: "Mr. Brun"; "You tell me, Mr. Brun. You're the president."; "I'm sorry about the girl, Mr. Brun." Evan, Huron, the twins: in the room. Bishop: "I am the one who sits nearest."
- **Notes:** Quirks: palms up; "Mister, if you were raised that way"; says "son" (`p3/03:117`, `p3/03:117`). Writer-side: a Godrick doubling as Bishop's right hand; "captured" is Bishop's read (`characters/supporting.md:41-45`); "I did not understand it then. I am leaving it there" (`p3/03:57`). Never mentions the ring (ruling 89).

### Evan Stone — as of Ep 15 / Scene 3 (the Brook, in the room; stayed when Clay left)

- **Location:** The Brook, in the chair room with Huron and the twins (`p3/03:72-75`); "Evan looked at his watch and did not look at it" (`p3/03:306-307`). Earlier: Clay's dock; Evan's boat, "a walk boat" (`p3/02:171-179`).
- **Emotional state:** "Evan talks when he is frightened, in short sentences, like a man reading a list" (`p3/03:27-29`); came in "too fast", "had his hands on my gunwale, breathing like he had run the whole of Plantation Walk on foot" (`p3/02:175-190`); "lowered his voice, which is the most Evan thing he did all day" (`p3/02:198-200`).
- **Physical state:** Breathing hard on the dock; no injury.
- **Knowledge update:** see ledgers/knowledge.md, K-1215-26, -27, -29, -39. New (his): Oasii found, taken to the Brook, the seven lines. He asked Clay that morning, "carefully", whether the Machine could carry Lamar (`p3/01:105-108`).
- **Pending decision:** Hold Oasii.
- **Plans:** None stated.
- **Open with:** Clay: "Who's dead." / "Nobody. We've got one."; the ask; the boat. Huron, the twins: the Brook.
- **Notes:** Quirk: the watch ("Evan looks at his watch and then does not look at it", `p3/02:181-183`; `p3/03:306-307`); never runs fast until today. Plantation Walk Rep, VP.

### Huron — as of Ep 15 / Scene 4 (put Clay on the Brun dock at a quarter to four from the Brook's boat; not placed after)

- **Location:** The Brook, then "Huron ran me back in the Brook's own boat" (`p3/04:7-8`); his boy on the Votolato dock "since noon by my order" (`p3/04:47-49`). Not placed after 3:45.
- **Emotional state:** Silent: "Huron came out after a minute and stood beside me and did not say anything. That is Huron." (`p3/03:313-315`); "Sir?" (`p3/03:313-318`).
- **Physical state:** Not described.
- **Knowledge update:** see ledgers/knowledge.md. Heard Oasii's seven lines in the room (`p3/03:72`).
- **Pending decision:** Nothing stated; his boy has the Votolato dock.
- **Plans:** None stated.
- **Open with:** Clay: "Who was at the fire on the first" / "Sir?" / "Nothing. Get me home."
- **Notes:** Quirks: comes and goes unnoticed; says "Sir". Huron's boy ("a kid from the Walk whose name you are not getting", jon boat, unused rod) is a walk-on.

### Kango and Kongo — as of Ep 15 / Scene 3 (the Brook, against the wall of the chair room)

- **Location:** The chair room "against the wall, Kango with the wrench still, Kongo with his arms folded" (`p3/03:72-75`). At seven: the vault corridor with lanterns and "a wrench the size of a leg" (`p3/03:30-34`).
- **Emotional state:** Kango "wanted to hit him with the wrench. Kongo wouldn't let him" (`p3/03:48-49`); Kongo's look "which was *shame*" (`p3/03:48`); "Kango looked at the floor" at "Who hit him" (`p3/03:104-105`); at "Bishop" they "came off the wall half an inch" (`p3/03:200-201`).
- **Physical state:** Farm boys "from the Hill", "loud" (`p3/03:30-31`); no injury.
- **Knowledge update:** see ledgers/knowledge.md. New: Oasii at the door; the seven lines.
- **Pending decision:** Nothing; under Clay's "Nobody touches him".
- **Plans:** None stated.
- **Open with:** Oasii: they walked him up the quarter mile. Clay: "It was before you —" (Kongo).
- **Notes:** The names are canon (`bible/factions.md:136-139`). They opened the door Saturday night "with a boat battery and a coil and the one cold square on the whole door" (`p3/03:31-33`).

### Mr. Votolato — as of Ep 15 / Scene 4 (inside a Flat Rock Village men's clothier's, the lights off at six, not out by 6:10; the front door locked, the back door cold)

- **Location:** Last seen entering "four doors down" from Clay's doorway at 5:06 p.m.; the shop dark at six; door locked; the alley door with no outside handle "cold" (`p3/04:166-221`). Not seen leaving. Earlier: at the burial at Fisher's shoulder, hat in hands (`p3/01:62-64`); the Flat Rock fuel dock (gas); the tobacconist; the bookseller's bench; the cafe at the top of the street.
- **Emotional state:** Not shown: "did not look up" at the figure; "did not look at us" at the doorway (`p3/04:162`, `p3/04:163`).
- **Physical state:** Hat and collar up; left money by the untouched cup; "cold wool and the pipe tobacco he had not bought, and under it nothing. No coffee." (`p3/04:163-164`).
- **Knowledge update:** none on the page.
- **Pending decision:** None shown.
- **Plans:** None shown. (Kennedy: "He goes out Sundays ... Four o'clock. He says it's the Board.")
- **Open with:** Kennedy: father and daughter; she looks for him in the dark glass. Clay: Clay sat "at a table with me on the fifth and nodded to me like a father" (`p3/04:38-40`). The figure: four minutes, a hand flat on the table.
- **Notes:** Canon: ETA (Cherub; reveal Dec 17); "never comes out" (spine). The Board's burial role: stands at Fisher's shoulder. No coffee, a pipe, gas never needed, a city paper not turned: the page's four "small ones".

### The figure — as of Ep 15 / Scene 4 (going up the Village street "past the top of it where the shops stop and the dark starts")

- **Location:** Last seen leaving the cafe after the four minutes and walking up the street into the dark (`p3/04:139-143`); not followed.
- **Emotional state:** None shown.
- **Physical state:** Long coat, hat; height, face and age not given ("because the street slopes ... the hat and the collar and the lamp behind him took it"); "walked like a man who had decided how to walk"; one hand flat on the table, lifted (`p3/04:123-143`).
- **Knowledge update:** none on the page.
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Mr. Votolato: stood beside his table, did not sit; neither looked at the other.
- **Notes:** Page: "I know the walk ... I don't know whose" (ruling 52). Unnamed in every file (`plot/part-3-forever-in-time.md:32-33`). Clay's flag counts the flat hand as the fourth.

### Walk-ons — as of Ep 15

- **Location / notes:** **Mr. Fisher** reads the three names (`p3/01:62`); **Eve Laswell** stands apart with her hands in her coat (`p3/01:63-64`); **Mr. Smith** buries his wife with Matt beside him (`p3/01:67`); the **Park**, "a thousand people" in a crescent; the **six boys** of the Machine who carry Lamar (`p3/01:105-106`); **two men with shovels** working slow (`p3/01:233-235`); **the Taylors** (not described); **Huron's boy**, a kid from the Walk, jon boat, unused rod, on the Votolato dock since noon (`p3/04:47-51`); the **Village's crowd** with collars up, **forty boats** at the landing (`p3/04:66-73`); a **woman with a box** and a **boy with a bag** who go into the clothier's and out again (`p3/04:187-189`); the **cafe's radio** (the girl at the piano, `p3/04:92-95`).

### Mentioned only: Pete Mart, Ron Zanaty, Fake Wittle, Whitney Taylor, Mrs. Smith, Arcadia Snyder, Mr. Wittle, Sam Lovato, McWaters, Hark / Van Buuren, Bishop, the old woman at Mondamin, Vance, Mrs. Zanaty, Clay's parents

- **Pete Mart:** "somewhere" (`p3/01:83-86`); his stick on the bench (`p3/02:150-155`); his legend (`p3/03:158-164`); his father's seven-iron (`p3/02:88-89`). "I had him back before the next sunset" (`p3/02:157`). Not seen.
- **Ron Zanaty:** in a hospital bed with a hole in him (`p3/01:72-79`); his telling on the stone in English Lane carried. **Fake Wittle:** in a bed, "had not seen the stone" (`p3/01:237-240`). Not seen.
- **Whitney Taylor:** buried today (box and stone, Sophie's hand on it, `p3/01:221-231`); her Dec 4 question at the Five Points door (`p3/01:224-227`). **Mrs. Smith:** buried today (`p3/01:233-235`). **Arcadia, Mr. Wittle, Sam Lovato, McWaters and four more:** stones (`p3/01:233-247`).
- **Hark / Van Buuren:** "the face of a man a legend on my dock says cannot leave this water" (`p3/04:296-298`); the hand on the tab (K-1215-53). **Bishop:** "closer to you than you'd like" (`p3/03:205-209`). **The old woman at Mondamin:** her flat hand on the deck, her name said to the water (`p3/03:278-279`; `p3/04:140-141`). **Vance:** "Mr. Brun" corrected on the second; "the before" (`p3/03:96-97`; `p3/04:332-333`). **Mrs. Zanaty:** "the woman with the bread" is the keeper-3 B. SMALL's reading, not named (`p3/03:228`). **Clay's parents:** the stones (`p3/01:271-297`); "my father was Mr. Brun"; "my father said [good] when I tied a knot right" (`p3/03:190`).
- **Not on the page and not mentioned:** Andrew Copeland, Dev, Graham, Shin, Mr. Bruce, Juztin, Willason, Tinanthony, Neko, Billy, Dash, Mrs. Votolato, Mr. Votolato's side, Simone Westgrey.

## Ep 16 — Mon Dec 16 (end of day; last scene 09-dec-16-pete)

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/05` to `p3/09`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #62 and #54 reopens, the #119 read-through and ruling 98 (4) (one CANON? comment remains, `p3/08:49`). Each character as of their last scene that day, on-page only; nothing is projected into Dec 17. On the page: Clay all day; the first man and the woman (the white room); Simone Westgrey (the cell, the shore); Pete, Mr. Taylor, Mr. Bruce, Juztin and Tinanthony Pinker (the breakout); Page Pinker, three Pinker brothers, Rachel and Kennedy (the Brun house); Sophie (reported by Page only; not on the page in person). Thirteen character blocks carry state (Clay, Pete, Simone, the woman, the first man, Mr. Taylor, Mr. Bruce, Juztin, Tinanthony, Page, Sophie, Rachel, Kennedy); walk-ons are grouped; one "Mentioned only" block follows. Recorded as shown, not as the spine plans.

### Clay Brun — as of Ep 16 / Scene 5 (his room over the canal, awake, the ring on its chain, the blinds up; Pete and Rachel across the house in the Artare Suite, Kennedy in the house, Pinkers on the bank)

- **Location:** His bedroom in the Brun house (he turns left at the fork at the top of the stairs, `p3/09:236-238`; "The ring on its chain. The blinds up. The canal grey." `p3/09:241-242`). Earlier the same day: his dock, the Limerock, Five Points, the open channel, a white room, a cell, a shore, a boat, the dock, the kitchen. The folder is under the stern floorboards of the dinghy in the open channel (`p3/05:189-192`); the bag (father's school bag, the chemistry book) went with him under the hood and is not placed again.
- **Emotional state:** The knowledge nadir, said: "I did not know what was in my own life. I am writing that sentence at the bottom of the hill and I am leaving it there." (`p3/06:285`). Self-judgment: "I was so fucking *sure* of myself." (`p3/06:120`). Simone's death held as his: "I want one entry in this notebook where Simone Westgrey is alive at the end of it" (`p3/07:210-211`); "I have decided what they were. I am not going to tell you" (`p3/08:196`). Pete a stranger: "I did not know him, Joel" (`p3/08:225-226`). Wants Sophie in the house "so badly that I had to put my hand on the back of a chair" (`p3/09:79-80`). Has closed "the boy" as Pete and shelved it (`p3/09:203-210`). "My hands are not steady." (`p3/09:246`); "I should have left her there" (`p3/09:254-255`).
- **Physical state:** Hit once on the side of the head in the dinghy (`p3/05:219-221`); beaten in the white room: open hand across the face, then the other hand, "after a while not with his hand" (`p3/06:80-84`); mouth "bleeding by the second hour" and cut (`p3/06:95`, `p3/09:230`); "bled on my own coat" (`p3/06:128`); head hurting where it was hit (`p3/06:128`); **boots taken, coat left; in wet socks** from the white room on (`p3/06:36-39`, `p3/08:33-34`, `p3/08:216-217`); lap wet from the channel (`p3/06:41`); no sleep since Saturday night (`p3/05:15`); not eaten on the page; hearing gone "for a while" after Mr. Taylor's shotgun beside his head (`p3/08:131-132`); "a dead girl's blood still on his sleeve" (`p3/09:229`); Kennedy washed his face with a cloth (`p3/09:51-55`). Wrists were tied behind him to the pole (injury not noted).
- **Knowledge update:** see ledgers/knowledge.md, K-1216-00 to K-1216-66. New: the ETA wants the old man and the girl; the ETA says Lamar reported the girl and withheld a boy, and did not take Pete; Simone, Hark's agent, with six lines (the ETA's house; they do not know the girl's face; "He said you matter"; Bishop Hark's student and partner, gift against weapon; Lamar "two things at once"; "never just one"); Simone's death; Pete's account (the white suit, the name Andrew Copeland, the ways of a traveler, ten days, "Protect Clay and Sophie"); Sophie at her house. Not known: that he is the boy; where Pete was; that Lamar lives; Melancholia; the ark; the woman's name; where the white room is; who cut the dinghy's line.
- **Pending decision:** The questions he did not put to Pete (where; what he can do; what Andrew looks like; whether he spoke of Clay's parents or the old man; whether he saw Lamar, last) (`p3/09:217-231`). Sophie: "Tomorrow I went and found her" (`p3/09:254`). Simone's burial ("I will come to her stone", `p3/09:42 [cut in voice pass; fact not in current prose]`). The meeting at the Walk never held; Oasii at the Brook not mentioned.
- **Plans:** None stated beyond going up the hill tomorrow (a Nov-2003 line, not a plan of the night).
- **Open with:** Pete: across the table at the end; did not ask; "No."; the Suite. Sophie: "She's right," I said. "You were right." (to Page); "where you could find her". Kennedy: "Jesus, Clay"; the cloth. Rachel: past her into the dark kitchen. Page: "Captain" / "Page"; "You were right." / "I know." Simone: dead in his arms; "Say yes." / "Yes." Mr. Taylor: "I could not look at him."
- **Notes:** Nose beat rendered, not named: the cowling (`p3/05:62-64`), the cell's rust (`p3/07:14-20`), the lake "down a stone throat" (`p3/08:94-96`), his own chimney smoke (`p3/09:12-18`). Counts: three hundred (`p3/05:117`), ninety steps (`p3/08:91-95`), forty feet, pages ("written on three pages"), "eleven months". One cuss, at himself (`p3/06:171`). Flags drawn: *the first president to move the table*; *matched me*; *under three Pinkers*; *a boy. Possibly Pete.*; *he said you matter*; *Pete deciding*; *where you could find her* (not boxed); *so that's the boy* (neither boxed nor underlined). Opens every scene "Joel."; closes "Goodnight." (`p3/05:244 [cut in voice pass; device only]`), "Goodnight, Joel." (`p3/06:319 [cut in voice pass; device only]`), "Goodnight, brother." (`p3/07:247 [cut in voice pass; device only]`), "Goodnight." (`p3/08:253 [cut in voice pass; device only]`), "Goodnight, brother." (`p3/09:256`). Coffee standing up "the way she used to" (`p3/05:19-20`).

### Pete Mart — as of Ep 16 / Scene 5 (the Artare Suite at the end of the right-hand hall, with Rachel; the door closed)

- **Location:** The Artare Suite, "The door at the end of the right-hand hall closed behind the two of them", Rachel with him (`p3/09:235-236`; CANON? comment at `p3/09:235-246` stripped, ruling 94 C accepted: no file assigns the rooms). Earlier: the cell door and corridor (`p3/08:12-34`), the shore, the boat's tiller, the Brun dock, the kitchen table "in the coat he had come back in".
- **Emotional state:** Changed; "his eyes doing a thing Pete's eyes had never done ... *check the corners*" (`p3/08:24-25`); "his voice did not have the smile on the back of it" (`p3/08:27-28`); nothing on his face at the tiller (`p3/08:28-30`); on the dock Rachel: "She did not run. He did not say *of course you did*" (`p3/09:47-48`); at the table he "told it looking at the coffee, in pieces, with the smile left off the back of every one", stopped and decided (`p3/09:94-106`); says "No" to "Where" (`p3/09:107-111`); "I don't know why I went" (`p3/09:129-132`); "Then she did her job" (`p3/08:233`).
- **Physical state:** "bigger than I remembered him, which is not possible, thinner in the face, which is, with ten days of beard on him" (`p3/08:22-25`); a flashlight and "something in the other hand that was not a stick" (`p3/08:20-22`), "the thing in his hand" up on one knee on the shore (`p3/08:135`); a coat Clay does not know (`p3/09:97-98`); both hands around a cup of coffee he does not drink (`p3/09:99-100`). No injury noted.
- **Knowledge update:** see ledgers/knowledge.md, K-1216-38, -53 to -59. On the page he gives: the island, the white suit and bright green tie, the whole name said "the way the Board says it", "I'm sorry about the party", "Andrew Copeland", "the ways of a traveler" (he does not know what it means), ten days, the shore "last night", "*Protect Clay and Sophie.*" He does not give: where, what he saw, anything of Lamar (Clay does not ask).
- **Pending decision:** The telling "was mine to do when it was time and it isn't" (`p3/09:158-160`). "I know what I can do now that I couldn't do on the sixth" (`p3/09:160-161`), not said.
- **Plans:** None stated.
- **Open with:** Clay: "You're late, Mr. President."; "Can you walk." / "Socks."; "She the one who got you down?"; the table; "No." Rachel: the yard that closed (`p3/09:45-50`); she takes him up. Page: "Captain." Mr. Taylor, Mr. Bruce: "waiting like they'd been told where to stand".
- **Notes:** Quirks: the natural leader deferred to (Page's "Captain"); jovial baseline shown by its absence; "Socks is walking." The legend-teller who "tells a story the way other men lay tile" does not (`p3/09:106`). Cusses: none beyond "piss" (`p3/09:116`). His father's seven-iron is still in Clay's boathouse (Ep 15); his stick on the bench since Dec 1 is not mentioned.

### Simone Westgrey — as of Ep 16 / Scene 4 (dead; her body in the bottom of the boat on somebody's coat, then lifted at the Brun dock by the Pinkers and Mr. Taylor and taken to a place Clay withholds)

- **Location:** Last seen carried off the Brun dock by "the Pinkers and Mr. Taylor", destination withheld (`p3/09:33-37`). Died on the shore outside the underground, on the stones, in Clay's arm (`p3/08:181-203`).
- **Emotional state:** Alive: quick, "pleased with herself", unafraid ("a girl who had done the arithmetic on being afraid and found it did not pay", `p3/07:50-53`); "Of him being disappointed in me? Yes" (`p3/07:193`); humming "to tell the dark you are still in it" (`p3/07:215-216`); "I outrank you down here" (`p3/07:204`); at the last, her face "did not know yet", "still nearly laughing" (`p3/08:182-185`).
- **Physical state:** About Clay's age "or a year on it"; small; dark hair cut short, shorter than Sophie's; a long plain quick face; an older bruise on the cheekbone; boots kept (`p3/07:45`, `p3/08:63-67`); hands tied in front of her, cut loose by Tinanthony (`p3/08:58-59`). **Dead**: shot on the shore diving onto Clay; "There was blood. I am not going to tell you where" (`p3/08:185-186`); eyes open; hand closed once on his sleeve and let go (`p3/08:185-203`). Her last words unheard; Clay "decided" them.
- **Knowledge update:** see ledgers/knowledge.md, K-1216-28 to -37, -41, -45, -46. What she gave (six lines) is Clay's; what she knew of Hark's reasons, of "how" (she knew where Clay would be on the Walk) she kept: "Not from me in a hole. It's not mine."
- **Pending decision:** None (dead). "He's going to be very dry about this with me, if there's a later." (`p3/07:84-85`).
- **Plans:** None (dead).
- **Open with:** Clay: "Say yes, Mr. President." / "Yes."; her hand flat between his shoulders for ninety steps; "She hit me." Pete: "Which way out."; "Then she did her job." Hark ("the old man"): her sender. Mr. Taylor, the Pinkers: "Her too."
- **Notes:** "The vowels were ours and the speed was not" (`p3/07:46-47`); "new at this" (`p3/07:46-62`); "Told you. Never just one." (`p3/07:225`, `p3/08:71`). Dies Mon Dec 16; the page promises her stone "in its day" (`p3/07:9`; the Dec 20 burial is Ep 20's). Cuss: none.

### The woman (unnamed, the ETA's) — as of Ep 16 / Scene 2 (left the white room by the door behind the pole; never seen again)

- **Location:** Last "behind me, heels on the stone, and I heard the door do its thing, and she was gone" (`p3/06:262-264`). Not seen again that day "and not any day" (`p3/06:263-265`; Q16.3 (a)).
- **Emotional state:** "Not sorry" (`p3/06:158`); "She did not sound pleased ... the voice of a person who has checked a thing off a list and did not want it checked off" (`p3/06:238-240`).
- **Physical state:** "Fifty, or past it. Grey hair worn long and pinned up hard ... A dark coat, buttoned. A face that had been handsome and had let it go without regret", eyes that "*take* the second" (`p3/06:148-152`); heels; hands in her coat; wipes Clay's chin with her thumb, then the thumb on a handkerchief (`p3/06:163-166`).
- **Knowledge update:** none on the page (she learns that Clay does not know about a boy).
- **Pending decision:** None shown.
- **Plans:** None shown.
- **Open with:** Clay: "I ask who. Who doesn't move."; "No. You don't." The first man: "He asks the wrong questions. He always has."
- **Notes:** Not Eve Laswell (the hair, sheet Reopen #62). Unnamed in every file (`plot/part-3-forever-in-time.md:48`). The page: "I do not know her name and I am not going to give her one" (`p3/06:264-265`).

### The first man (unnamed, faceless) — as of Ep 16 / Scene 2 (went out behind Clay after two hours of two questions)

- **Location:** "he went out behind me" (`p3/06:126-127`); off the page after.
- **Emotional state:** "He did not enjoy it. That was the worst of him" (`p3/06:82-83`).
- **Physical state:** "Forty. Fifty. A jaw. The kind of face you are built not to remember" (`p3/06:51-52`); hit with the open hand, then the other, "and after a while not with his hand" (`p3/06:80-83`).
- **Knowledge update:** none on the page; "Where is the old man. / Where is the girl."
- **Pending decision:** None shown. **Plans:** None shown.
- **Open with:** Clay: two questions for two hours; "the same trick worn two ways" (with Sophie's unremarkable face, `p3/06:52-54`).
- **Notes:** Not in the cell or on the shore on the page.

### Mr. Taylor — as of Ep 16 / Scene 5 (the Brun dock; lifting Simone with the Pinkers)

- **Location:** The Brun dock, with the Pinkers, taking Simone's body away to a place Clay withholds (`p3/09:33-37`). Earlier: the corridor, the shore.
- **Emotional state:** "He nodded to me. That was all." (`p3/08:40-41`); "put his hand on the top of her head once before they lifted her, the way you put your hand on a child's head going past" (`p3/09:34-36`). "I thought about Whitney under the clay since yesterday and could not look at him, and he did not need me to."
- **Physical state:** A shotgun, "in the coat he had worn on the slope the morning before to bury his daughter" (`p3/08:38-40`); fired beside Clay's head; took Simone's shoulders.
- **Knowledge update:** none on the page (he was "told where to stand", by Pete's report, `p3/09:169-170`).
- **Pending decision:** Simone's body; "not going to give you where".
- **Plans:** None stated.
- **Open with:** Clay: the nod; "I could not look at him." Pete: waited on the shore for him.
- **Notes:** Whitney buried Dec 15 (Ep 15). Cuss: none.

### Mr. Bruce — as of Ep 16 / Scene 4 (at the water line, hauling the boat's line, not looking back; not placed at the house)

- **Location:** Last at the shore, "with the boat's line in his fist, hauling it in, not looking back" and later "Mr. Bruce had the line" as they carried Simone (`p3/08:213-215`, `p3/08:213-214`); not shown at the Brun house.
- **Emotional state:** "his face was the face he wears at assemblies" (`p3/08:45`).
- **Physical state:** A ring of keys in one hand and a pistol in the other "held the way a man holds a thing he knows how to hold" (`p3/08:42-45`); went out first (`p3/08:44`).
- **Knowledge update:** none on the page. "He had the key" (`p3/08:53-54`).
- **Pending decision:** None. **Plans:** None.
- **Open with:** Clay: "Mr. Bruce had the key. I have thought about that." Pete: "waiting like they'd been told where to stand".
- **Notes:** The superintendent of Clay's schools "the man who signs the thing that says you have graduated" (`p3/08:43-44`); canon: a traveler (`characters/supporting.md:74-77`); not on the page.

### Juztin Pinker — as of Ep 16 / Scene 4 (the Brun dock, with the Pinkers who took Simone)

- **Location:** The Brun dock with the Pinkers (`p3/09:33-37`); earlier at the shore with his coat open facing the bank "not moving" while the others carried Simone (`p3/08:213-215`). At noon he took Sophie "up the hill" (`p3/09:63-64`).
- **Emotional state:** "Juztin said one word that I am not going to write down" at the light (`p3/08:123`).
- **Physical state:** Coat open, a weapon in hand in the corridor (`p3/08:46-47`). No injury noted.
- **Knowledge update:** none on the page.
- **Pending decision:** None. **Plans:** None.
- **Open with:** Clay: the escort at noon (Page reports); the breakout. Page: her call.
- **Notes:** CANON? `p3/08:49` accepted (ruling 94 C): Juztin and Tinanthony as the breakout's "couple of Pinkers".

### Tinanthony Pinker — as of Ep 16 / Scene 4 ("the young one"; pushed the boat off; at the dock with the Pinkers)

- **Location:** The shore, then the Brun dock with the Pinkers (`p3/08:217`, `p3/09:33-37`).
- **Emotional state:** None shown.
- **Physical state:** Coat open, a weapon in hand; cut the line off Simone's wrists (`p3/08:58-59`). No injury noted.
- **Knowledge update:** none on the page. **Pending decision:** None. **Plans:** None.
- **Open with:** Clay: pushed the boat off.
- **Notes:** "Juztin and the young one, Tinanthony" (`p3/08:46-47`).

### Page Pinker — as of Ep 16 / Scene 5 (the Brun kitchen door, behind Clay)

- **Location:** First at the end of the Brun dock, hand "not in her coat", then "at the door" of the kitchen "behind me" (`p3/09:22-25`, `p3/09:62-63`).
- **Emotional state:** "she did not say anything, and then she looked at Pete at the tiller for a long time, and said, 'Captain.'" (`p3/09:24-25`); "'Mine.' Page did not move." (`p3/09:71`); "'I know.'" (`p3/09:71`).
- **Physical state:** Standing; no injury noted.
- **Knowledge update:** none on the page. She made the noon call "when you weren't on the Walk and Huron couldn't raise you" (`p3/09:63-64`).
- **Pending decision:** Sophie at her house (done). **Plans:** None stated.
- **Open with:** Clay: "Whose call." / "Mine."; "You were right." / "I know." Pete: "Captain." / "Page." Sophie: moved; "She didn't argue."
- **Notes:** She knows boats by the engine ("They had known the engine", `p3/09:21`); makes the call and does not make a speech.

### Sophie Laswell — as of Ep 16 / Scene 5 (reported at her house on the rock above South Cove since noon; not on the page in person)

- **Location:** "The hill. Her house, on the rock above South Cove, with the maroon window the whole Park has been looking at for four years" (`p3/09:66-67`; ruling 94 (2)); there since noon (Page; Juztin took her up). Not on the page in person.
- **Emotional state:** "She didn't argue." (`p3/09:73`).
- **Physical state:** Not on the page.
- **Knowledge update:** On the page only that she knew Clay was gone and the ETA was "asking for the girl" (Page).
- **Pending decision:** None stated. **Plans:** "She'd be where you could find her" (`p3/09:73-74`).
- **Open with:** Clay: the message; he wants her in the house "so badly" (`p3/09:79-80`).
- **Notes:** The Dec 15 front-room chair (Ep 15) is where she was last on the page. "Her house", not "fortress", in Clay's mouth.

### Rachel Snyder — as of Ep 16 / Scene 5 (the Artare Suite with Pete, the door closed)

- **Location:** The Artare Suite (`p3/09:235-236`); earlier in the kitchen door "with her arms crossed and her face doing nothing" (`p3/09:43-44`); on the dock with Pete "theirs" (`p3/09:43-50`).
- **Emotional state:** "She did not run" (`p3/09:47`); "a yard apart for the length of a breath and then there was no yard" (`p3/09:48-49`).
- **Physical state:** No injury noted; her sweater is on Kennedy.
- **Knowledge update:** none on the page (Pete is back).
- **Pending decision:** None. **Plans:** Takes Pete up (`p3/09:235`).
- **Open with:** Pete: the yard that closed. Clay: "left them the dark." Kennedy: her sweater.
- **Notes:** Arms crossed, face doing nothing; "takes the stairs" as her way. Not at Pete's telling.

### Kennedy Votolato — as of Ep 16 / Scene 5 (the Brun kitchen, by the stove, in Rachel's sweater)

- **Location:** The Brun kitchen (`p3/09:51-55`, `p3/09:99-100`, `p3/09:165`).
- **Emotional state:** "Jesus, Clay" (`p3/09:52`); "Kennedy had stopped moving by the stove" at "a dead girl in the boat" (`p3/09:165`).
- **Physical state:** Fifteen; hair "out of her mouth" (`p3/09:51`); in Rachel's sweater; the arm not mentioned.
- **Knowledge update:** She hears Pete's account (the white suit, the name, "Protect Clay and Sophie") and sees a dead girl's blood on Clay's sleeve. Her father is not mentioned.
- **Pending decision:** None. **Plans:** None.
- **Open with:** Clay: washed his face herself with a wet cloth (`p3/09:52-55`). Pete: put coffee in front of him "without asking" (`p3/09:99`).
- **Notes:** Quirk: hair out of her mouth (not in, not chewed). "the way the woman had with her thumb": Clay's association, not hers.

### Walk-ons — as of Ep 16

- **Location / notes:** **The seven men of the three dark boats** (`p3/05:197-206`): three men in the first boat, two in each other; dark clothes, no letters, no names; silent; one steps onto the gunwale; one hit Clay once on the head. **The two men who moved Clay** from the white room "in my socks down a corridor" (`p3/06:287-289`). **The three (or more) Pinker brothers on the bank** at the Brun dock "with their coats open ... did not stand up together this time. They had known the engine" (`p3/09:20-22`). **Whoever lit the Brun chimney** ("somebody was in my house keeping it warm", `p3/09:14-16`; not named). **The ETA's shooters** on the shore bank: two firing positions, a hand light, one position goes out (`p3/08:120-141`); not seen. **The men on the Walk**, if any, at nine (not on the page).
- **Not placed:** the boat Pete and the others came in (not Clay's; "a boat I did not know", `p3/08:213`).

### Mentioned only: Hark ("the old man"), Bishop, Lamar Artare, Oasii, Huron, Andrew Copeland, Whitney Taylor, Mr. Fisher, Vance, Clay's father

- **Hark ("the old man"; named once, `p3/07:94`):** the white room's first question; Simone's sender ("He sent me", "He never sends just one of anything", "very dry about this"); "He said you matter" (`p3/07:120-123`). Not on the page.
- **Bishop:** Hark's "student ... partner ... and they broke" (`p3/07:131-142`); not on the page.
- **Lamar Artare:** "I knew her longer than you did" (`p3/06:178`); "sent to find a girl ... and she told us"; "looking for something else too ... A boy" (`p3/06:185-199`); "the best I ever saw at being two things at once" (`p3/07:164`); the coffee "the way she used to"; Lamar's hand on the passage steps (Ep 3) and the fork (Ep 3). Clay does not ask Pete whether he saw her (`p3/09:225`).
- **Oasii:** "good" (`p3/06:95-99`); "she was ours" (`p3/06:179`); at the Brook (not mentioned Dec 16).
- **Huron:** "couldn't raise you" (`p3/09:63`).
- **Andrew Copeland:** "His name is Andrew Copeland" (`p3/09:149`); a white suit, a bright green tie, "my whole name ... the way the Board says it".
- **Whitney Taylor:** "Whitney under the clay since yesterday" (`p3/09:36`). **Mr. Fisher:** "the way Mr. Fisher read names on a slope" (`p3/06:83`). **Vance:** "the way Vance had said" (`p3/05:168`). **Clay's father:** the rule, the bag, "the place my father cut for the spare line" (`p3/05:190`); "Not my father's hand" (`p3/05:213`); "my father's rule" (`p3/06:105`).
- **Not on the page and not mentioned:** Mr. Votolato, Matt Smith, Fake Wittle, Ron Zanaty, Evan Stone, Eve Laswell, Dev Lavoie, Kango and Kongo, Mrs. Votolato, Graham Canova.

## Ep 17 — Tue Dec 17 (end of day; last scene 13-dec-17-the-passage)

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/10` to `p3/13`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #55 reopen (ruling 94 Ep 17), the ruling 96 rider, ruling 93 N1, ruling 68 and the #119 read-through; two CANON? comments remain (`p3/10:143`, `p3/11:40`). Each character as of their last scene that day, on-page only; nothing is projected into Dec 18. On the page: Clay all day; Sophie (the hill, the house, the landing); Page, Rachel, Pete, Kennedy, Matt; the four Pinker brothers (Juztin, Roytoy, Tinanthony; Willason until the second wave); Mr. Taylor, Mr. Bruce, Mr. Fisher (until the second wave), Eve Laswell, two unnamed Royals, Huron; Mr. Votolato (the bow of the lead boat, one beat). Seventeen character blocks carry state (Clay, Sophie, Page, Rachel, Pete, Kennedy, Matt, Eve, Mr. Fisher, Willason, Juztin, Roytoy, Tinanthony, Mr. Bruce, Mr. Taylor, Huron, Mr. Votolato); walk-ons are grouped; one "Mentioned only" block follows (nineteen blocks in all). Recorded as shown, not as the spine plans.

### Clay Brun — as of Ep 17 / Scene 4 (inside the passage behind the Brun cellar's back wall, the wall shut behind him, his hand flat on the inside of it; the ring in his fist)

- **Location:** In the passage behind the cellar wall of the Brun house, "my father's stone, and it was shut" (`p3/13:267-270`), thirteen in all with him; the house above him breached. Earlier the same day: his dock at five; South Cove; Sophie's room on the rock; the Fon Brun; the dock, the dining room, the front room, the kitchen, the cove-side kitchen window; the fourth step of the stairs; the cellar. The passage's route and mouth are withheld to Dec 19 (`p3/13:274-275`).
- **Emotional state:** The vow unpaid: "she was the cost I had said *all* about, and I had not paid it" (`p3/13:252-254`); "I was so fucking *proud* of the speech" (`p3/13:291-292`); stopped in the wall "and it is not courage" (`p3/13:248`); Sophie admitted at the hill: "I was *glad*" (`p3/10:221`); "I have not decided what that means" of "She did not call my name" (`p3/13:296`); two sentences shelved unopened ("he said you'd have the ring", "that's what this is for", `p3/13:264-265`); the Kennedy kitchen "exactly as it was" (`p3/12:261`); the plan-sentence caught (`p3/10:207-210 [cut in voice pass; device only]`); "I did not feel anything about that, and I am recording that I did not" of a man gone over the side (`p3/12:57-59`).
- **Physical state:** No sleep: "That is three nights" at five a.m. (`p3/10:20`), and the page shows him asleep nowhere after it; cut at the corner of the mouth, "the side of the head" marked, "my face the colors it was" (`p3/10:82`, `p3/10:82-98`); needles on his coat (`p3/10:81`); his father's boots, a size too big, from the boathouse (`p3/10:82-83`); **no weapon**: he "had refused the thing Pete had tried to give me that morning" (`p3/13:120-122`); the ring on its chain out from under his shirt and "warm in my fist" (`p3/13:121`, `p3/13:121-122`); Pete's hand pulled him down four steps by the coat (`p3/13:121-123`). No new injury on the page.
- **Knowledge update:** see ledgers/knowledge.md, K-1217-00 to K-1217-66. New: Votolato is ETA, by sight; the three letters written on the ETA's coats; Sophie, Rachel and Page taken, and why all three; Willason and Fisher dead; the house can be come at from the Snyder bank and the balcony; the cellar wall opens to the ring and Pete knew it would; Pete says "the other side". Not known: where the girls are taken; who told the ETA the bank; who "he" is; where the passage goes; that Lamar lives; Melancholia; the ark; who he is.
- **Pending decision:** The girls: "You get her from the other side" (`p3/13:261-262`); "Tomorrow is where a passage goes when you walk it in the dark with twelve people and nothing to say." (`p3/13:299`, a Nov-2003 line); the two shelved sentences; what Sophie's look meant; the column.
- **Plans:** None stated beyond tomorrow's passage (Nov 2003 vantage); "I went back in by it two days later" (`p3/13:274-275`).
- **Open with:** Sophie: "You came yourself."; two fingers at his mouth; her hand back for his on the steep path; the long look; "She did not call my name." Pete: "Cellar."; "Clay." (twice); "Ring."; "That's what this is for." Kennedy: the kitchen door; "I am leaving the kitchen exactly as it was." Page: "You're going up the hill."; "Then I'm in the boat"; "I have not asked her" (Willason's name). Eve: "Sit down. You look like a boy who hasn't slept in three days and is about to make a speech." Rachel: stood still at the dock. Matt: "he did not touch her, because he had learned what I had learned about the one thing."
- **Notes:** Nose beat rendered: the wall "smelling of nothing" (`p3/10:62`, `p3/10:62`), wet slate (`p3/10:62-63`), lavender before Eve's face (`p3/11:139`), "stone and iron and the dark" (`p3/13:226-227`). Counts: three nights, "twelve hours", "Two", thirteen, "four steps". The day's one cuss, on himself, `p3/13:291` (ruling 69). Opens every scene "Joel."; closes "Goodnight, brother." (`p3/10:250 [cut in voice pass; device only]`), "Goodnight, Joel. Hold Willason on the bank." (`p3/11:288`), "Goodnight." (`p3/12:285 [cut in voice pass; device only]`), "Goodnight, brother." (`p3/13:317 [cut in voice pass; device only]`). Flags drawn: *she washed the wall*; *the aunt at my mother's table, unexplained*; *she was checking*; *both ways at once. Somebody drew the house.*; *three letters on a chest*; *(Flag: nothing.)* for Votolato; *they knew the bank*. Vantage: Nov 2003, "eleven months" (`p3/12:259`), after Dec 20 (`p3/12:228`).

### Sophie Laswell — as of Ep 17 / Scene 4 (taken: hooded, held by the arm by a man in a dark coat on the landing at the Artare Suite door; last seen going left down the hall toward Clay's room and the balcony)

- **Location:** Last seen "three hoods going left, toward my room, toward the balcony, toward the way in" (`p3/13:192-193`); taken "Out of the room with Lamar's name on it, down the left-hand hall, toward my room and the balcony ... That is as far as I saw them go" (`p3/13:280-284`). Where to: not seen (ruling 68). Her bag is on the floor of the Artare Suite behind where she stood (`p3/13:280-281`). Earlier: her house on the rock above South Cove (fog, the lamp, the washed wall); the Fon Brun's cabin doorway; the Brun dock; the bottom step of the front-room stairs at noon; the kitchen door at three; the Suite.
- **Emotional state:** Gave nothing: "her face was the face, the one that gives you nothing" (`p3/10:155-156`); "All right." (`p3/10:156`, `p3/11:57`); at the Suite door, "not surprise ... the face of a girl watching a boy see a thing she had already seen" (`p3/13:174-176`); no word, no call. At the hill she said "I've done this before." to the cove (`p3/10:213`).
- **Physical state:** Dark coat buttoned to the chin all day "as it had been at six that morning on a mountain" (`p3/13:154-156`); hair up, boots on (`p3/10:79-80`); a small bag, left behind; **hooded**; held by the arm by one man; "did not fight"; no injury shown; "a small girl on a step" (`p3/11:216-218`). Hands at her sides (`p3/13:158`).
- **Knowledge update:** none on the page (Clay's eye only). Writer-side: she "knows what she is to them" (spine). She asked "Where's your boat ... The other one." (`p3/11:259-264`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "You came yourself."; "The bag's packed."; "You ask once."; the half-beat given to her own house; "At all costs." (she nodded once, *checking*); the long look; no name called. Rachel: "You're in the east room. With me." Page: "Morning." / "Morning, Page." Eve: "my niece".
- **Notes:** Quirks shown: the half-beat at the wall (withheld on the path, `p3/10:180-186`; given to the house, `p3/10:206-207`); hand flat on stone (`p3/10:149-151`); the long look (`p3/11:222`, `p3/13:166-169`); "All right"; coat buttoned to the chin; her question about "the other" boat; the washed chalk wall (`p3/10:113-122`); the lamp off (`p3/10:158-163`). Cuss: none.

### Page Pinker — as of Ep 17 / Scene 4 (taken: hooded; down under two men on the floor of the right-hand hall, a boot on her open hand)

- **Location:** Last seen on "the floor of the right-hand hall" with a man's boot on her open hand (`p3/13:194-195`); then taken, hooded, with Rachel and Sophie, "toward my room and the balcony" (`p3/13:281-296`, `p3/13:280-284`). Earlier: the Brun dock and the Fon Brun (the hill), the bow of the boat at the landing, the dock beside Clay at 4:15, the bank (her brother Willason), the foot of the stairs at noon, the upstairs, the right-hand hall door.
- **Emotional state:** Silent on Willason: "she did not say one word, and she has not said his name to me since, and I have not asked her to" (`p3/12:140-143`); "That one shouldn't be on the water." (`p3/11:284`); "They've started." (`p3/11:284`); on the landing, "no sound at all" (`p3/13:145`).
- **Physical state:** Coat buttoned to the throat (`p3/10:27`); "her hand out of her coat at last", used what was in it (`p3/13:141-143`); down under two men; "a man's boot on Page's hand where it had gone open" (`p3/13:194-195`); hooded; no wound shown.
- **Knowledge update:** none on the page (she knew Sophie's move; Willason's death witnessed, `p3/12:136-140`).
- **Pending decision:** None stated.
- **Plans:** None stated.
- **Open with:** Clay: "You're going up the hill." / "Then I'm in the boat."; "Inside."; she "did not run" to her brother (`p3/12:136`). Willason: her brother, her hands on his legs. Sophie: "Morning, Page."
- **Notes:** She "plays guard" (`p3/13:105-107`): "Page had gone up after Willason" (`p3/13:103-105`; ruling 94 Ep 17 (2)); never runs (`p3/12:136-137`); looks "a long time" (`p3/10:37-41`). She is Willason's sister (`p3/12:136-138`, "her brother's legs"; ruling 26's one brother).

### Rachel Snyder — as of Ep 17 / Scene 4 (taken: hooded, carried off her feet by a man's arm out of the Artare Suite door)

- **Location:** Last "coming out of the door at a run ... *through* it, and a man's arm, and her feet off the floor" on the landing (`p3/13:147-150`); taken hooded left down the hall toward Clay's room and the balcony (`p3/13:147-155`). Earlier: the top of the Brun dock (took Sophie's bag), the front room at noon (walking "two steps and back"), upstairs with Sophie (the Artare Suite).
- **Emotional state:** "who does not stand still, stood still" at the dock (`p3/11:54-55`); "Rachel Snyder who will not be talked over making a sound I am not going to write" (`p3/13:148-150`).
- **Physical state:** Feet off the floor; carried; boots on (`p3/13:114`); hooded; no wound shown.
- **Knowledge update:** none on the page.
- **Pending decision:** None stated.
- **Plans:** Claimed the east room for Sophie, "With me" (`p3/11:56-57`); the plan was the girls down "on Pete's word" (`p3/13:108-109`).
- **Open with:** Sophie: "You're in the east room. With me." Pete: not on the page together (the Ep 16 yard that closed; the Suite). Clay: "Rachel, who does not stand still, stood still."
- **Notes:** Quirks: does not stand still (stands still once, `p3/11:54-55`); walks "the only space the furniture had left her" (`p3/11:192-193`); "comes down a stair" as her way (`p3/13:147-148`); her "Arcadia" on Dec 1 is the model for Juztin's "Willason" (`p3/12:115-118`). The room: the Artare Suite ("the east room with Lamar's name painted on the door").

### Pete Mart — as of Ep 17 / Scene 4 (in the passage behind the cellar wall; he spoke to Clay "very low" from the other side of the opening)

- **Location:** The passage behind the cellar's back wall, "in the dark on the other side" (`p3/13:258-259`), with eleven others and Clay. Earlier: the front room (furniture moved), the cove door (the table on its side), the kitchen door behind Clay at the arming, the stairs below Clay with his hand in Clay's coat, the cellar.
- **Emotional state:** "Hear him" low at the vow (`p3/11:231-232`); "looking at the room the way he used to look at a field before a game" (`p3/11:95-96`); "Cellar." (`p3/13:39`); "Clay." twice (`p3/13:186-190`); "*Go*." (`p3/13:227`); "very low, so the others would not hear it" (`p3/13:259-260`); did not say no to Kennedy's hand (`p3/12:254-255`).
- **Physical state:** A "thing" he was loading (`p3/11:94-95`); "his hands empty for once" at noon (`p3/11:190`); backing from the cove door "a yard at a time" (`p3/13:82-85`); no injury noted; the coat Clay does not know is not mentioned today.
- **Knowledge update:** On the page he knows the wall opens to the ring and that Clay wears it ("He said you'd have the ring", `p3/13:209`); he gave everyone a place (`p3/11:239-242`). "he" is unnamed (ruling 68).
- **Pending decision:** The girls: "You get her from the other side. That's what this is for." (`p3/13:261-262`).
- **Plans:** "That's what this is for." (the passage, the other side).
- **Open with:** Clay: "Cellar."; held him on the stairs (twice: holding, then pulling); "Ring."; "I did not ask who." Kennedy: gave her one. Matt: looked at him before giving it. Rachel, Sophie, Page: not on the page with him.
- **Notes:** "one-word commands" (`p3/13:39`, `p3/13:227`); "Your mother'd kill me." / "Good. Means she'd've been here." (`p3/11:96-98`); weapons unnamed ("a thing", "one"). Cuss: none.

### Kennedy Votolato — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, Matt's hand on her arm, a weapon in her other hand, hair out of her mouth)

- **Location:** The passage behind the cellar wall; "Kennedy going without being pulled, with the thing in her hand and her eyes on the stair above us and the hair out of her mouth" (`p3/13:234-236`). Earlier: the kitchen (coffee), the stairs at noon, the cove-side kitchen window at a quarter to six (`p3/12:190`).
- **Emotional state:** "Still. Kennedy does not stand still." (`p3/12:187-188`); "She did not make a sound" (`p3/12:231`); flat to the glass: "Okay." (`p3/12:231-244`); "Give me one." (`p3/12:251`); "her face doing nothing" (`p3/13:68`). She does not say "Daddy" (`p3/12:167-169`).
- **Physical state:** Sophomore; in Rachel's sweater "still" (`p3/11:83`); hair taken out of her mouth with two fingers and "did not put it back for two days, not once" (`p3/12:222-229`; ruling 93 N1); a weapon Pete gave her; by Matt's hand on her arm; no injury.
- **Knowledge update:** She saw her father in the bow of a boat, bareheaded, three letters on his chest (`p3/12:196-213`). "Okay": it is decided.
- **Pending decision:** The word is decided; what follows is not on the page ("Once it's confirmed: kill him", `characters/kennedy-votolato.md:27-28`, not on the page).
- **Plans:** None stated.
- **Open with:** Matt: beside her, not touching. Pete: "Give me one." Clay: "I am leaving the kitchen exactly as it was." Mr. Votolato: the boat, the glass.
- **Notes:** Quirk: hair in her mouth at noon (`p3/11:191-192`) and at the window (`p3/12:181`), out from `p3/12:222` on; "a sophomore" (`p3/12:234`). Cuss: none.

### Matt Smith — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, Kennedy by the arm)

- **Location:** The passage; "Matt, with Kennedy by the arm" (`p3/13:234-235`). Earlier: the kitchen beside Kennedy; on one knee in the kitchen in the first wave; the stairs at noon.
- **Emotional state:** "not touching her" (`p3/11:86`); "he did not touch her, because he had learned what I had learned about the one thing" (`p3/12:231-233`); looked at Pete across the kitchen before giving her one (`p3/12:231-232`).
- **Physical state:** "bald head bare and no coat and the cold coming in through the broken cove window across him like water, not shivering" (`p3/12:66-68`); long pants (`p3/11:85`); a weapon Pete gave him, "held the way Pete had shown him in an afternoon" (`p3/12:65-66`). "Matt Smith who had buried his mother on Sunday" (`p3/12:64`).
- **Knowledge update:** He saw Kennedy's father in the boat with her.
- **Pending decision:** None stated. **Plans:** None stated.
- **Open with:** Kennedy: at her side. Pete: the looked-at permission. Clay: the kitchen.
- **Notes:** Cuss: none. His mother's death (Mrs. Smith) is the third funeral of Sunday.

### Eve Laswell — as of Ep 17 / Scene 4 (in the passage behind the cellar wall; went in, looking at the opened wall "the way you look at a door in your own house", and did not look at Clay)

- **Location:** The passage. "Eve Laswell, walking, who looked at the opened wall as she went into it the way you look at a door in your own house, and did not look at me." (`p3/13:230-232`). Earlier: at the end of Clay's mother's table in her chair; the dining room after Fisher; the hall at the foot of the stairs.
- **Emotional state:** Dry, "amused in the way a person is amused who has read the last page" (`p3/11:133-135`); proud at the vow, "Not of me. I do not know of whom" (`p3/11:236`); face "doing nothing" over Fisher (`p3/12:167`); "Not yet." to nobody, looking up the stairs toward the right-hand hall (`p3/13:73-77`).
- **Physical state:** Glasses pushed up in her hair, then folded in her hand through the day (`p3/11:146-147`, `p3/12:166`, `p3/13:72`); one hand flat on the table's wood after Fisher (`p3/12:166-167`); no injury.
- **Knowledge update:** none on the page; "He read the names on Sunday." (`p3/12:168`); "You've brought my niece into a war." (`p3/11:141-142`).
- **Pending decision:** None stated. **Plans:** None stated.
- **Open with:** Clay: "Mr. Brun."; "Sit down."; "The old man said to." Sophie: "my niece". Fisher: "He read the names on Sunday."
- **Notes:** The glasses in/out of her hair; lavender "before I had her face" (`p3/11:139`); not placed in the taking on the page. "Not yet" is not explained (Q17.2 (a); the sheet's open question 8).

### Mr. Fisher — as of Ep 17 / Scene 3 (DEAD on the floor of the dining room under the cove window; left)

- **Location:** On the dining-room floor under the cove window "with the glass over him", the Flat Rock man kneeling beside him (`p3/12:156-163`); left in the house.
- **Emotional state:** (alive, earlier) stood when Clay came into the dining room, "I do not know why he stood up" (`p3/11:121-123`).
- **Physical state:** **Dead**; a pistol "I did not know he owned" (`p3/12:158-159`); "breathes through his mouth" (alive, `p3/11:121-122`; `p3/12:157`); no wound described.
- **Knowledge update:** none. "had read three names on a slope on Sunday" (`p3/11:122-123`).
- **Pending decision:** None (dead). **Plans:** None (dead).
- **Open with:** Clay: he stood up when Clay entered. Eve: "He read the names on Sunday." Mr. Bruce: told Clay.
- **Notes:** The Board's president "since the twelfth" (`p3/11:121`; Q169, ruling 96); ruling 25 (a Mr. Fisher, not Shin Fisher); ruling 90 (second dead). Buried Dec 20 (spine; not on the page).

### Willason Pinker — as of Ep 17 / Scene 3 (DEAD on the floor of the boathouse slip, eyes closed by Juztin; left)

- **Location:** "on the floor of the slip where the dinghy should have been" (`p3/12:139`); left in the boathouse. Earlier: the bank at the landing, the end of the dock with Juztin.
- **Emotional state:** (alive) "a face like a man checking the weather" (`p3/11:36-37`); nodded to Clay; "went back to looking at the mouth of the water" (`p3/11:38`).
- **Physical state:** **Dead**: "Willason's weather face turned up to the sky with the weather gone out of it" (`p3/12:131-132`); "his boots going over the courses of my great-grandfather's stone" (`p3/12:132-134`); coat open before, held by Juztin by its front after; eyes closed with Juztin's thumb (`p3/12:140`). The wound is not seen.
- **Knowledge update:** none. **Pending decision:** None. **Plans:** None.
- **Open with:** Juztin: "*Willason.*"; Page: took his legs. Clay: "I had never spoken to him." (`p3/11:37-38`); "I want you to hold Willason on the bank."
- **Notes:** The brother "who looks the most like their father" (`p3/11:35-40`; CANON? `p3/11:40`). Seen once before, on the Dec 13 slab (`p3/11:31-40`; Ep 13 `p2/21:90-98`). Ruling 26: the one named brother; ruling 90: first dead. Buried Dec 20 (spine).

### Juztin Pinker — as of Ep 17 / Scene 4 (in the passage behind the cellar wall; looked back toward the slip where his brother lay)

- **Location:** The passage. "Juztin, who came down the stair and stopped and looked back up it, toward the boathouse, toward the slip where his brother was on the floor, and Pete said his name, once, and Juztin came." (`p3/13:240-242`).
- **Emotional state:** Said "*Willason*" once, "not loud" (`p3/12:115-120`); "with his own weapon slung and his back to the water and the light from the lead boat finding him and him not caring" (`p3/12:129-131`); looked back (`p3/13:240-242`).
- **Physical state:** Dragged the dead attacker by the collar and Willason by the front of the coat (`p3/12:82-87`, `p3/12:127-131`); closed his brother's eyes "with his thumb" (`p3/12:140`); no injury noted.
- **Knowledge update:** none. **Pending decision:** His brother left in the slip. **Plans:** None stated.
- **Open with:** Willason: "his brother"; Page: laid him in the slip. Pete: said his name once. Clay: the escort ("Juztin took her up", `p3/10:33`).
- **Notes:** On the dock end with Willason "like the men in the dock-fire legend" (`p3/12:29-33`). Cuss: none.

### Roytoy Pinker — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, through first, backward, firing up the cellar stair)

- **Location:** The passage, "Roytoy and Tinanthony first, backward, firing up the cellar stair" (`p3/13:229-230`). Earlier: the kitchen corner (the first wave), the bank (the third wave's first word, `p3/13:229-230`).
- **Emotional state:** None shown. **Physical state:** Armed (a weapon from Pete, `p3/12:63-64`; the thing in hand); no injury noted.
- **Knowledge update:** "saying a word up the side of the house" (`p3/13:31-33`). **Pending decision / Plans:** None stated.
- **Open with:** Tinanthony: at the kitchen corner and through the wall first.
- **Notes:** Named by Clay only in the list (`p3/12:63`, `p3/13:31`, `p3/13:229`). His brother Willason is dead.

### Tinanthony Pinker — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, through first with Roytoy)

- **Location:** The passage (`p3/13:229-230`). Earlier: the kitchen corner (`p3/12:63`), "back through the house firing behind them" (`p3/13:65-66`).
- **Emotional state:** None shown. **Physical state:** Armed; no injury noted.
- **Knowledge update / Pending decision / Plans:** none on the page.
- **Open with:** Roytoy.
- **Notes:** The young one; his brother Willason is dead.

### Mr. Bruce — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, with the two unknown Royals)

- **Location:** The passage: "Mr. Bruce with the two I did not know" (`p3/13:230`). Earlier: the dining room (the Bunker proposal; the door of the dining room after Fisher fell).
- **Emotional state:** "with the assembly face gone off him at last" (`p3/12:153-154`); "the assembly face" at the table (`p3/11:125`).
- **Physical state:** No injury noted; a weapon not mentioned today (the Ep 16 pistol is not shown).
- **Knowledge update:** On the page he told Clay what happened to Fisher (`p3/12:152-154`). "who had had the key" (`p3/11:125`).
- **Pending decision:** The Captive Mind's Bunker: proposed (`p3/11:160-162`). **Plans:** None stated.
- **Open with:** Clay: "Open it." Eve: through the wall after. Fisher: told Clay of his death.
- **Notes:** Writer-side: a traveler (`characters/supporting.md:74-77`); not on the page. The superintendent; "the assembly face" (`p3/11:125`; `p3/12:153`).

### Mr. Taylor — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, last of the grown men, coat torn, shotgun)

- **Location:** The passage; "Mr. Taylor, last of the grown men, coming down the cellar stair with the shotgun and his coat torn and nothing on his face, who had been on the balcony when they came up it, and who had come down through them, and I have not asked him how." (`p3/13:236-239`). Earlier: the Brun dock, the balcony in Clay's father's chair.
- **Emotional state:** "nothing on his face" (`p3/13:238`).
- **Physical state:** The shotgun; the coat torn; "the same coat" (`p3/11:78`; the burying coat, Ep 16 `p3/08:38-40`). No injury noted; hearing not mentioned today.
- **Knowledge update:** none. **Pending decision / Plans:** None stated.
- **Open with:** Clay: "I let him have" his father's chair (`p3/11:253-254`); has not asked how he got down.
- **Notes:** His daughter Whitney buried Dec 15 (Ep 15). Cuss: none.

### Huron — as of Ep 17 / Scene 4 (in the passage behind the cellar wall, sixteen, white in the face)

- **Location:** The passage; "Huron, who had come down from the boathouse by a way I did not see, white in the face, sixteen." (`p3/13:232-234`). Earlier: the boathouse door, the gravel beside the dead attacker, the hall door at noon.
- **Emotional state:** "white in the face" (`p3/13:233`); "Sir" (`p3/12:107`).
- **Physical state:** Sixteen (`p3/11:81`, `p3/13:234`); no injury noted.
- **Knowledge update:** On the page he gave the 4:15 word (`p3/11:270-272`); told "Huron sends the word" for the Bunker (`p3/11:169-170`).
- **Pending decision:** The Bunker's word, not shown done. **Plans:** None stated.
- **Open with:** Clay: "Huron sends the word."
- **Notes:** "who had come up the Limerock at some hour in the night and had not said how" (`p3/11:78-80`); the Abyss's Huron (Ep 13 relationship). CANON? on his age stripped (ruling 94 C accepts `p3/11:78-84`).

### Mr. Votolato — as of Ep 17 / Scene 3 (in the bow of the lead boat on the cove side at the mouth of the Brun water, bareheaded, hand up flat, with the ETA)

- **Location:** "A man standing in the bow of it ... in the dark coat with the three white letters on it ... and no hat" (`p3/12:196-202`), the boat "into the edge of its own light" at the cove side; "holding the boats behind him *off*, waiting" (`p3/12:209-211`). Not seen after.
- **Emotional state:** None shown. "a man who had done this before" (`p3/12:198-199`).
- **Physical state:** Standing, legs apart, head bare, hand "up, flat, palm out" (`p3/12:197-210`); coat with three white letters, hand-sized, on the chest (`p3/12:209-211`, same coat).
- **Knowledge update:** none on the page. **Pending decision:** None shown (the boats behind "held off, waiting"). **Plans:** None shown.
- **Open with:** Kennedy: the glass and the boat; "Okay." Clay: knew "the stance before I knew the face".
- **Notes:** Seen Dec 15 on the slope, at the cafe window, through the bell door (`p3/12:202-207`). He does not speak on the page.

### Walk-ons — as of Ep 17

- **Location / notes:** **The two unknown Royals at the table** (`p3/11:127-129`): "A woman my mother's age in a coat I had seen on the slope. A man with a Flat Rock look to him who did not meet my eye." The Flat Rock man knelt by Fisher (`p3/12:162-163`); both went through the wall with Mr. Bruce (`p3/13:230`, `p3/13:71-72`). **The dead attacker** on the boathouse gravel: "Thirty. A jaw." "nobody" (`p3/12:82-107`). **The ETA's boat crews** and the man who went over the side of the third boat (`p3/12:57-59`); six hulls, more on the cove side (`p3/12:13-18`). **The ETA men on the landing**: "Three. Four. Dark, with the letters" (`p3/13:138-145`), and the man who held Sophie by the arm; the hoods. **The men who walked the Snyder bank** (`p3/13:138-143`). **The three unknown boats at the Brun dock in the morning** (`p3/11:20`); the **Board launch** (grey, canopy down; its crew not shown, `p3/11:18-20`, `p3/11:277-278`). **The Machine's under-sixteens** and **Shin Fisher**: not on the page (the Bunker's key).
- **Not placed:** the boats at the Brun dock after the landing; the Fon Brun (at the dock, left); the Board launch (at the dock, left); the three unknown boats.

### Mentioned only: Lamar Artare, Hark ("the old man"), Oasii ("a man in a chair across the lake"), Simone Westgrey, Whitney Taylor, Mrs. Smith, Arcadia Snyder, Shin Fisher, Clay's parents, Clay's great-grandfather, "he" (Pete's), Bishop

- **Lamar Artare:** the passage hand (`p3/10:175-176`), the room with her name on the door (`p3/11:58-61`, `p3/13:280`), the fork (`p3/13:134-136`), "somebody else in that doorway" on Dec 1 (`p3/10:222-225`), "the clasp in the Suite eight days before ... she was in the ground" (`p3/13:217-218`). "Lamar's hand ... in the passage" is Ep 3 (`11:286-287`). Dead on the page; nothing else.
- **Hark ("the old man"):** "The old man said to." (`p3/11:144`); the iron ring "worn to a shine by the old man's hand, whose age I now knew" (`p3/10:54-55`); "the old man in his house" (`p3/11:110-112`). Not on the page.
- **Oasii:** "a man in a chair across the lake who told me to my face they are not a boat" (`p3/11:209-210`). Not named. **Simone Westgrey:** "Simone had said so in the dark" (`p3/13:183`); her hand "open on the shore" (`p3/13:183-195`). **Whitney Taylor:** the stone Sophie touched (`p3/10:150-151`); "Whitney's job" (`p3/11:84`). **Mrs. Smith:** Matt "had buried his mother on Sunday" (`p3/12:64`). **Arcadia Snyder:** "Arcadia's cat-engine" (`p3/10:48`); Rachel's "Arcadia" across the fire on Dec 1 (`p3/12:116-118`). **Shin Fisher:** "Shin has the key" (`p3/11:169`). **Clay's parents:** the preserves label, the ring "they handed me" (`p3/13:293`), the cellar (`p3/13:46-57`), his mother's chair, chairs, table, radio. **Clay's great-grandfather:** the dock stone and the 1908 balcony (`p3/12:32`, `p3/13:89-91`). **"he":** Pete's "He said you'd have the ring" (`p3/13:209`); unnamed (ruling 68). **Bishop:** not mentioned.
- **Not on the page and not mentioned:** Fake Wittle, Ron Zanaty, Evan Stone, Dev Lavoie, Kango and Kongo, Mrs. Votolato, Graham Canova, Billy Pond, Audrey Stone, Mr. Panorama as Hark's alias.

## Ep 18 — Wed Dec 18 (end of day; last scene 17-dec-18-the-meeting)

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/14` to `p3/17`: `14-dec-18-into-the-woods.md`, `15-dec-18-the-count.md`, `16-dec-18-kennedy.md`, `17-dec-18-the-meeting.md`; `p3/14` here is Ep 18's cold open, not Ep 14); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #56 reopens (ruling 75; ruling 94 Ep 18 (1)-(3), 94 C), the #119 read-through (ruling 96) and the freeze (ruling 102); two CANON? comments remain (`p3/14:71`, `p3/16:61`); no ECHO marker remains. Each character as of their last scene that day, on-page only; nothing is projected into Dec 19. On the page: Clay all day; Pete, Kennedy, Matt Smith, Juztin, Roytoy, Tinanthony, Eve Laswell, Mr. Taylor, Huron; Mr. Bruce, the woman from the slope and the Flat Rock man until nine; Laila and Illene (the hosts); Billy Pond and Neko (from eleven); Dash with nineteen Park boys (from three); the five reps (Evan Stone, Ben Lee, Matt Aurthur, Shin Fisher, Graham Canova, from dark); Kango and Kongo; Oasii. Twenty-four character blocks carry state (Clay, Pete, Kennedy, Matt Smith, Eve, Juztin, Roytoy, Tinanthony, Mr. Taylor, Huron, Mr. Bruce, Laila, Illene, Billy Pond, Neko, Dash, Evan Stone, Ben Lee, Matt Aurthur, Shin Fisher, Graham Canova, Kango, Kongo, Oasii); walk-ons are grouped; one "Mentioned only" block follows (twenty-six blocks in all). Recorded as shown, not as the spine plans.

### Clay Brun — as of Ep 18 / Scene 4 (lying on a made bed upstairs in the Valley Hill house, at about midnight, the ring in his fist)

- **Location:** "I lay down on a made bed in a dead house on the Hill" (`p3/17:293`), the Valley Hill house, upstairs ("when I went up past them at midnight", `p3/17:290-291`); Kennedy and Matt below him on the back step. Earlier the same day: the passage (a place not named); the shore; the creek; the hardwood; the hall, the long room, the back porch; the foot of the steps; the head of the long table. The route and place of the night are withheld (`p3/14:17-18`).
- **Emotional state:** The count owned ("the itemised bill", `p3/15:38-39`); anger at Lamar said outright, first time ("You knew the bank, Lamar", `p3/15:187`); Simone put back on the list "with my own hand" (`p3/15:27-29`); "I nearly did [cry] and she saw me nearly do it and looked away to let me not" (`p3/16:78-79`); "the only entirely honest thing I did on the eighteenth of December ... by shutting up" (`p3/16:180-181`); "what the thing was that I had been President of ... the people who would go back into my house with me" (`p3/17:267-270`); "the air was air" (`p3/14:126-130`); "I have not opened any of it" (Oasii, `p3/17:239`).
- **Physical state:** No sleep: "Four nights" at first light (`p3/14:27`), "which is five" at midnight (`p3/17:295`); the ring on its chain in his fist (`p3/14:29`, `p3/17:293-294`); **no weapon** on the page (the Dec 17 refusal stands, `p3/16:169-172`; the page does not show him armed); "leaves on everyone's boots" (`p3/17:272`); no injury or cut is mentioned today (the Dec 17 cut at the mouth is not mentioned). Did not eat for an hour at the arrival (`p3/14:184-185`); "the bread under the cloths" was eaten (`p3/15:88-89`).
- **Knowledge update:** see ledgers/knowledge.md, K-1218-00 to K-1218-70. New: the Hill house, kept and unnamed; the girls are in his house and "he" will be there; there is a way in "they don't" know; the reps and the Park are in; the Bunker holds eleven; the school knows "the girl". Not known: the trap; Bishop's face; who keeps the house; Oasii's side; where the passage came out in his own telling; that Lamar lives; Melancholia; the ark; who he is.
- **Pending decision:** None stated on the page; the plan is drawn and withheld ("you will have it ... when it did or did not work", `p3/17:8-10`).
- **Plans:** "We're going back tomorrow" (`p3/15:222`); two ways in (the one they used, the one they do not know); depart at four (`p3/17:279-283`); "tomorrow I went home" (`p3/17:295`, a Nov 2003 line).
- **Open with:** Pete: "Four."; "Hear him." Kennedy: "Don't put yourself between us."; "Not like that." Oasii: "Mr. Brun."; "Because you're sitting here." Laila: "We've got a wall too, Mr. Brun." Mr. Bruce: "The Board will want to know where you are." / "Tell them the Hill." Billy: "I'm in it." Juztin: "You'll ask in the morning. They'll answer." Ben Lee: "You're sitting in the answer, Mr. President." Eve: not looked at, not spoken to; "nobody had asked her who she was and nobody did". Matt Smith: "She wants you. Not me."
- **Notes:** Nose beat rendered: beeswax, lemon polish, woodsmoke, bread, "the absence of the smell of dust" (`p3/14:166-173`); cut stalks, cold and oil on her hands (`p3/16:36-39`); "the Brook's stone and lamp oil" on Oasii (`p3/17:127`). Counts: four, five, thirteen, fourteen, nineteen, "forty steps", "eleven", "two hours". The day's one cuss: `p3/15:206` ("fucking *slept*", at Lamar; ruling 69 as extended). Scenes open "Joel."; close "Goodnight, Joel. I am going to count them in the morning." (`p3/14:230`), "Goodnight, Joel. I have said them." (`p3/15:275`), "Goodnight, Joel. She did not put it back." (`p3/16:196`), "Goodnight. Four." (`p3/17:297`). Flags drawn: *she knew the house. The column.*; *Your father'd have done the same.*; *don't put yourself between us*; *he knew what the house was*; *Not Bishop's face.* Vantage: "I am sitting at a table in November" (`p3/16:75-76`); "a year" (`p3/15:269-270`).

### Pete Mart — as of Ep 18 / Scene 4 (in his chair by the window of the long room, facing the door; "Four.")

- **Location:** "Pete in his chair by the window with the door in his eye, not the table" (`p3/17:112-113`); he gave the hour "from the window, with his eyes on the door" (`p3/17:177-178`). Earlier: the passage, beside Clay on stone (`p3/14:29-30`); the back of the line through the wood (`p3/14:120-121`); every floor, the cellar, the attic, the porch; the pantry's third door; the window of the long room.
- **Emotional state:** The face "The face was not sad. It was *gone*." (`p3/15:103-104`); "She'll be sleepwalking" to the dark (`p3/14:31`); did not say Rachel's name on the page (`p3/15:94-98`); eyes "came off the door, to Kennedy, and went back" at her "Rachel Snyder." (`p3/15:259`); "Hear him." (`p3/17:182`).
- **Physical state:** A "thing across his knees" for nine hours (`p3/15:102-103`); sat in a chair facing the door, "ate standing up, and sat down again" (`p3/15:91-92`); no injury noted; no smile seen (`p3/15:91-104`).
- **Knowledge update:** On the page: the house's three doors; "who's that" as a word, not a person; the hour. Nothing else of his knowledge is shown.
- **Pending decision:** None stated.
- **Plans:** "Four." (`p3/17:283`); the twins and Clay "work out tonight" the ways in (Kennedy, `p3/16:134-135`).
- **Open with:** Clay: "Clay." (a word on his list); "eat something". Kennedy: arming (Dec 17); made her put oil on the weapon (`p3/16:38`). Rachel: his word, unsaid on the page by day, said once to the dark.
- **Notes:** He turns every forty steps "and looked back the way we had come" (`p3/14:120-124`): Clay's reading, "a man who has been walked somewhere before". The words he said on Dec 18, listed (`p3/15:94-98`); the fourteenth chair is cut (ruling 94 C; the paragraph at old `p3/15:94-97` is gone). "Hear him" thrice in Clay's life (Ep 4 `14:172`; Ep 17 `p3/11:232`; `p3/17:182`).

### Kennedy Votolato — as of Ep 18 / Scene 4 (on the second back step with Matt Smith on the step below, the weapon across her knees; midnight, hair on her cheek)

- **Location:** "Kennedy stayed on the step she was on, and Matt below her" (`p3/17:289-290`); in the long room earlier "on the stairs in the hall door, three steps up, with Matt below her" (`p3/17:113-115`); the back porch's second step from four until dark (`p3/16:30`). Earlier: the line through the wood behind Matt (`p3/14:117-118`); the stairs at the noon names (`p3/15:254`).
- **Emotional state:** Flat; "She almost did something with her face, and did not." (`p3/16:93`); "Don't say all right like that." (`p3/16:89`); the hair lifted an inch and put back "the second one taking the first one's hand away from her face" (`p3/16:102-123`); "I'm not asking." (`p3/16:121`); "that was the worst of it" (her eyes, `p3/16:141`); "the last version" of her getting-home worry about her mother (`p3/16:141-143`).
- **Physical state:** The weapon "the thing Pete had given her" across her knees, "both hands on it", "the way you hold a cat that is not yours"; oil on her hands; boots on the first step; hair "down by her mouth ... not in her mouth"; hair "on her cheek and not in her mouth" at midnight (`p3/16:30-39`, `p3/17:290-291`); a hand on Matt's bald head at dusk. Sophomore. No injury noted.
- **Knowledge update:** Heard Oasii on the stairs ("did not move", `p3/17:215-216`): the girls in Clay's house, "he" there. Told Clay where she will be (K-1218-44).
- **Pending decision:** The route: "a way they're not watching, and that's mine" (`p3/16:134-135`).
- **Plans:** "Tomorrow. When we go in." / "I'm going in by the other way." (`p3/16:129-135`); she did not come to the table and watched the pencil go to the second way (`p3/17:254-256`).
- **Open with:** Clay: "Don't put yourself between us."; "All right." / "Not like that." Matt: "She wants you. Not me."; her hand on his head. Pete: the weapon, the oil. Mr. Votolato: "He taught me to fish." (her father); her mother, "will have noticed by now".
- **Notes:** Quirks: hair reached for and put back (`p3/16:102-116`); "okay"-flat delivery; the getting-home worry, its last version. Said "Rachel Snyder." from the stairs, "Flat. With the hair out of her mouth." (`p3/15:254-257`). Cuss: none. CANON? `p3/16:61` (fishing; accepted).

### Matt Smith — as of Ep 18 / Scene 4 (on the back step below Kennedy, bare arms in the cold, his back to her knees; midnight)

- **Location:** "Matt came out when the light was gone ... sat down on the step below hers" (`p3/16:188-190`); "Matt below her" at midnight (`p3/17:289-290`). Earlier: in the hall telling Clay "She's out back. She wants you. Not me." (`p3/16:23-24`); where he "could see the back door and not the porch" (`p3/16:25-27`); the stairs, below Kennedy, at the meeting.
- **Emotional state:** "in the voice he uses for weather" (`p3/16:23-24`); "learned that in a day" (`p3/14:118`); "Matt Smith shut his eyes" (`p3/16:192`).
- **Physical state:** Bare arms in the cold, bald head (the crown under her hand); no coat on the page (`p3/16:189-190`). No injury noted.
- **Knowledge update:** None on the page beyond Kennedy's sending him away.
- **Pending decision / Plans:** None stated.
- **Open with:** Kennedy: her hand on his head; "Not me." Clay: "how near to be and how far".
- **Notes:** Does not look back at Kennedy in the wood (`p3/14:117-118`). His mother, Mrs. Smith, is on the count (`p3/15:25`). Cuss: none.

### Eve Laswell — as of Ep 18 / Scene 4 (upstairs; went up the oiled stairs "without a word to anyone", the room not seen)

- **Location:** "went up the oiled stairs without a word to anyone and I did not see which room" (`p3/17:287-288`). Earlier all day at "the end of the long table in the chair that was pulled out furthest" (`p3/14:200-202`; `p3/17:107-109`).
- **Emotional state:** At home: "looked down the hall at the lamps the way you look down your own hall at your own lamps" (`p3/14:197-200`); at the names her face "did the thing it had done on Tuesday in my mother's chair" (`p3/15:268-270`), unnamed; "nobody had asked her who she was and nobody did" (`p3/17:108-109`); she and Oasii never looked at each other (`p3/17:94-96`).
- **Physical state:** "an old woman in a good coat with her glasses folded in her hand" on the shore (`p3/14:65-66`); glasses on in the hall (`p3/14:65-66`), "with her glasses on now" at the meeting (`p3/17:108`); hands folded on the wood. No injury noted.
- **Knowledge update:** Writer-side only (she knows the house). On the page she said nothing.
- **Pending decision / Plans:** None stated.
- **Open with:** Clay: not looked at at the names; "Sophie Laswell." said twice by him, not by her. Oasii: no look either way.
- **Notes:** Quirk: glasses off on the shore, on in the house. Silent all day (no line on the page). Dec 21 (21-D (B)): an aunt on the page; Clay does not know she is Sophie's future self. FS-30; FS-100; FS-106.

### Juztin Pinker — as of Ep 18 / Scene 4 (against the wall of the long room with Roytoy and Tinanthony, Billy Pond in Willason's place)

- **Location:** "The Pinkers along the wall with their coats open, the three of them, with the space where the fourth would have stood, and Billy Pond in it" (`p3/17:109-112`). Earlier: by the hall door "with his back to the wall" (`p3/15:150-152`).
- **Emotional state:** Said "Willason Pinker." after Clay (`p3/15:228-230`); "lifted his chin a quarter inch" to Billy (`p3/15:153-155`); "You'll ask in the morning. They'll answer." (`p3/17:250-251`).
- **Physical state:** Coat open; no injury noted.
- **Knowledge update:** The girls' location (the room, `p3/17:206-213`). He tells the table the Pinkers will be asked and will answer.
- **Pending decision:** The morning's ask (Dec 19, `p3/18:30-39`).
- **Plans:** "You'll ask in the morning." **Open with:** Billy Pond: the shared claim on Page. Clay: "Willason Pinker."
- **Notes:** The one who says a Pinker's brother's name at the names. Cuss: none.

### Roytoy Pinker — as of Ep 18 / Scene 4 (outside the pantry door, over Oasii)

- **Location:** "Oasii was put in the pantry with the third door, with Roytoy outside it, who does not talk" (`p3/17:286-287`). Earlier: against the wall of the long room.
- **Emotional state:** Silent; lifted his chin at "Willason Pinker." ("that is a Pinker saying a name", `p3/15:230-232`).
- **Physical state:** Coat open; no injury noted. **Knowledge update / Pending decision / Plans:** None on the page.
- **Open with:** Oasii: the door. **Notes:** "does not talk" (`p3/15:231`; `p3/17:287`); silent on the page.

### Tinanthony Pinker — as of Ep 18 / Scene 4 (against the wall of the long room)

- **Location:** In the count (`p3/15:15`) and "the three of them" along the wall (`p3/17:109-111`). Silent; no line.
- **Physical state:** Coat open; no injury noted. **Emotional state / Knowledge update / Pending decision / Plans:** None on the page.
- **Notes:** Unquoted all day; three Pinkers on the page (ruling 26: one brother, Willason, died).

### Mr. Taylor — as of Ep 18 / Scene 4 (in a corner of the long room with the shotgun and his coat)

- **Location:** "Mr. Taylor in a corner with the shotgun and his coat, who had come to every meeting of this week and had not said a word at any of the reps' tables" (`p3/17:115-117`). Earlier: in the passage ("Sit down, all of you, you'll want your legs tomorrow", `p3/14:19-21`); the shore with the shotgun (`p3/14:65`); the noon names (`p3/15:234-239`).
- **Emotional state:** Not read; "who had not spoken since the balcony" (`p3/14:19-20`) until the passage; said "Mr. Fisher." "like a man paying a debt" (`p3/15:236-239`); silent at the meeting.
- **Physical state:** The shotgun; "his coat" (the coat torn on Dec 17 is not mentioned; "in the same coat for a week", `p3/15:236-237`). No injury noted.
- **Knowledge update:** None on the page. **Pending decision / Plans:** None. "Mr. Taylor stays" at the Hill (`p3/15:53`).
- **Open with:** Mr. Fisher: the name said. Clay: "Mr. Taylor stays." Mr. Bruce: "Mr. Taylor does as he likes."
- **Notes:** His daughter Whitney is on the count (buried Dec 15). Cuss: none.

### Huron — as of Ep 18 / Scene 4 (at the Hill house; his word went out at six)

- **Location:** In the count (`p3/15:15`); at the noon room (ten). Earlier: out of the passage at four, back at five: "Hill" (`p3/14:21-25`). Not named in the meeting scene.
- **Emotional state / Physical state:** Not described on the page today.
- **Knowledge update:** The Valley Hill rep reached; boats by five. "Huron's word had gone out at six by whatever way Huron's word goes" (`p3/15:117-118`).
- **Pending decision / Plans:** None stated.
- **Notes:** "by a way I did not watch" (`p3/14:21-22`); sixteen (Ep 17). Quirk: his word travels by a way Clay does not see.

### Mr. Bruce — as of Ep 18 / Scene 2 (in a Hill boat with the two Royals, bound for the Board, left at nine)

- **Location:** Left "at nine ... in one of the Hill's boats, now" (`p3/15:43-49`) for the Board; not at the meeting. Where the Board met him: not on the page.
- **Emotional state:** "his assembly face back on"; "said it the way a man says a thing he has already decided" (`p3/15:45-50`); "He looked at me the way he looks at the whole school from the stage ... and he nodded, once, and went" (`p3/15:65-67`).
- **Physical state:** Hat on ("He had kept his hat. Through all of it.", `p3/15:56`); no injury noted.
- **Knowledge update:** Carries Mr. Fisher's death to the Board and "the Hill" as Clay's place (`p3/15:57-63`).
- **Pending decision:** What the Board does. **Plans:** The Board must be told.
- **Open with:** Clay: "Tell them the Hill." / "That's what they get." Mr. Taylor: "does as he likes". The woman and the Flat Rock man: with him.
- **Notes:** Vestavia's President of the Board's assembly face (`p3/15:45`, `p3/15:65`); the key (Dec 16). Cuss: none.

### Laila — as of Ep 18 / Scene 4 (host: in the kitchen door with Illene at the meeting)

- **Location:** "The two Hill girls in the kitchen door with their arms folded, who had made this room and were not going to be sent out of it" (`p3/17:121-123`). Earlier: at the first boat's tiller; the walk; the fires; the noon room, in the door (`p3/15:218-220`).
- **Emotional state:** "her face did something for the first time, which was get tired" (`p3/14:221-222`); "All right ... Sit low." (`p3/14:69`).
- **Physical state:** Barn coat (on at the shore; hung on a hook, `p3/14:209`, `p3/14:215`); hair tied back; no injury noted.
- **Knowledge update:** Ben's sentence for Clay (`p3/14:215-217`). **Pending decision / Plans:** None. **Open with:** Clay: "Who keeps it." / "It's kept."; "We've got a wall too, Mr. Brun."
- **Notes:** "of about my age"; speaks; "walks it in the dark" is Illene's. CANON? `p3/14:71` (accepted, ruling 94 C).

### Illene — as of Ep 18 / Scene 4 (host: in the kitchen door with Laila at the meeting)

- **Location:** Kitchen door (`p3/17:121-123`); earlier at the second boat's tiller; first through the wood; opened the front door and shut it behind the last; went to the railroad ties with a lantern "and brought them up the hour through the wood in parties" (`p3/17:16-19`).
- **Emotional state:** Face "doing nothing at all" (`p3/14:54-55`); silent. **Physical state:** Barn coat; hair tied back; no injury noted. **Knowledge update / Pending decision / Plans:** None on the page.
- **Notes:** Does not speak on the page; "never once looked at the ground ... she had walked it in the dark" (`p3/14:113-115`). CANON? `p3/14:71`.

### Billy Pond — as of Ep 18 / Scene 4 (standing in the Pinkers' line in the fourth's place)

- **Location:** "Billy Pond in it, standing, because somebody had to" (`p3/17:110-112`). Earlier: the hall at eleven; "on the floor beside" Juztin (`p3/15:155-156`).
- **Emotional state:** "Where's Page?"; "I'm in it." (`p3/15:127-146`); hands "hung at the ends of his arms" (`p3/15:139-140`). **Physical state:** Face blue from cold on arrival; no other injury noted.
- **Knowledge update:** Page taken, fighting (Clay's telling, without the boot). **Plans:** "Tomorrow ... I'm in it."
- **Open with:** Juztin; Clay. **Notes:** Billy and Page are a pair (`characters/supporting.md:59`). Quirk: "does not hide what he has come for" (`p3/15:129-131`).

### Neko — as of Ep 18 / Scene 4 (in the house; on the Park side)

- **Location:** In the noon room (`p3/15:218`); carried Dash's word. Earlier: at the tiller of Billy's father's skiff; in the hall door: "Dash is bringing more." Not named in the meeting scene (named in Dash's chain, `p3/17:26-27`).
- **Emotional state:** "a plain boy and he said the next thing plainly" (`p3/15:162-163`). **Physical state:** No injury noted. **Knowledge update:** "They came to the President's house and took the girl" (`p3/15:168`). **Plans / Pending decision:** None.

### Dash — as of Ep 18 / Scene 4 (at the Hill house with nineteen Park boys; among them round the walls)

- **Location:** Arrived "first, at three, before dark" (`p3/17:23`) with nineteen boys in six boats; at the meeting the Park stands "round the walls and in the hall and up the stairs, in their school jackets" (`p3/17:119-120`). Not individually described.
- **Notes:** "Dash is bringing more" (`p3/15:158`); no line; Clay "knew every one of them by name" (`p3/17:24-25`). **Other fields:** none on the page.

### Evan Stone — as of Ep 18 / Scene 4 (at the table with the reps; "The Walk.")

- **Location:** The reps' table. Earlier: crossed to the Brook for Oasii (off-page, `p3/17:72-76`); arrived last, "my vice president, who talks when he is frightened and did not talk, because he was not alone" (`p3/17:65-66`); took Oasii in (`p3/17:65`).
- **Emotional state:** "his voice did not shake" (`p3/17:153`). **Physical state:** No injury noted. **Knowledge update:** The ask; the plan. **Plans:** The Walk is in.
- **Open with:** Clay: "The Walk." **Notes:** Brought Oasii "in the one boat I would trust him with" (`p3/17:72-73`).

### Ben Lee — as of Ep 18 / Scene 4 (at the kitchen end of the long table, hands folded)

- **Location:** "Ben Lee at the kitchen end with his hands folded" (`p3/17:106-107`); in the house since noon, "the kitchen with his farm hands folded on the table" (`p3/17:33-36`).
- **Emotional state:** "Mr. President" and "The Hill's yours" and nothing else; "the Hill waits" (`p3/17:37-39`). **Physical state:** Farm hands; palms flat, both, down on the table once, then folded again (`p3/17:38-40`). **Knowledge update:** The ask. **Plans:** "You're sitting in the answer, Mr. President."
- **Notes:** Sent Illene and Laila (`p3/14:215-217`); Ben's sentence to Clay is delivered by Laila. Whether he is the keeper: not on the page.

### Matt Aurthur — as of Ep 18 / Scene 4 (at the reps' table in a suit)

- **Location:** The reps' table; came "up an hour of wood with leaves to the knee, in a suit and city shoes, with his tie on" (`p3/17:41-45`). **Emotional state:** Straightened his tie at "Five Points." (`p3/17:41`). **Physical state:** Suit, tie, city shoes; no injury noted. **Knowledge update:** The ask; the plan. **Notes:** Five Points; distinct from Matt Smith.

### Shin Fisher — as of Ep 18 / Scene 4 (at the reps' table)

- **Location:** The reps' table; came from Flat Rock. **Emotional state:** "the way a host reports a house" (`p3/17:50-51`); no word of "the other Fisher" (`p3/17:51-53`). **Physical state:** No injury noted. **Knowledge update:** The Bunker: eleven under sixteen below since Tuesday night, sealed, "the twins' lamps and a week of food" (`p3/17:47-50`).
- **Notes:** "And the Brook. And the eleven under the floor, when they're old enough to be told you asked." (`p3/17:165-166`). Ruling 25: not kin to Mr. Fisher.

### Graham Canova — as of Ep 18 / Scene 4 (at the reps' table)

- **Location:** The reps' table; "two hours across the open lake in the dark in December", "spray frozen on his coat" (`p3/17:56-63`). **Emotional state:** "Clay. Sorry about the house." / "and that was Bridgewater" (`p3/17:62-63`). **Physical state:** Frozen spray on the coat; no injury noted. **Notes:** "Bridgewater's two hours out, and it's here." (`p3/17:157`).

### Kango — as of Ep 18 / Scene 4 (at the table's middle with the butcher's paper and pencil)

- **Location:** "The twins at the table's middle with a sheet of butcher's paper and a pencil, Kango's leg going under the table" (`p3/17:117-119`). **Notes:** Quirk: the leg. Silent; the pencil is Kongo's in the drawing scene. No line. Valley Hill's twin (`bible/factions.md:136-139`).

### Kongo — as of Ep 18 / Scene 4 (at the table's middle; the pencil)

- **Location:** "Kongo still as a post" (`p3/17:119`); drew the house "from what I told him, in pencil, for us" (`p3/17:192-196`); the pencil went to the second way (`p3/17:195`). **Notes:** "a farm boy from the Hill" (`p3/17:193`). Silent; the second-way pencil is withheld.

### Oasii — as of Ep 18 / Scene 4 (in the pantry with the third door, hands tied, Roytoy outside the door; side unreadable)

- **Location:** "Oasii was put in the pantry with the third door, with Roytoy outside it" (`p3/17:286-287`). Earlier: the foot of the long table, hands tied in front of him on the wood, palms up, in a chair with a cushion (`p3/17:286-289`); the foot of the steps (`p3/17:286-290`); the Brook (brought by Evan across the lake, creek and wood). 
- **Emotional state:** "his face do nothing, carefully, the way a man's face does nothing when he is making sure it does nothing" (`p3/17:89-91`); "stopped" talking after "Because you're sitting here." (`p3/17:231-233`); asked nothing: not where he was, where the Brook was, where the girl was kept, what would be done with him (`p3/17:231-237`).
- **Physical state:** Hands tied in front of him, palms up (`p3/17:126`); turned palms down once, "the second time" (`p3/17:222-225`); good coat buttoned; smelling "of the Brook's stone and lamp oil" (`p3/17:127`). No injury mentioned today.
- **Knowledge update:** On the page, he gave the girls' location and Bishop's presence and a way in; nothing else (ruling 75).
- **Pending decision:** With the group for Dec 19 (ruling 27). **Plans:** Not stated.
- **Open with:** Clay: "Mr. Brun." / "Mr. Oasii."; "Where are they."; "Which door." (the look). Eve: they never looked at each other. Kennedy on the stairs: did not move.
- **Notes:** The four lines pulled (the sheet): "In it." / "In your house ... He doesn't move what he takes." / "He'll be there himself ... He has wanted to see her for a very long time." / "You know a way into your own house they don't. Use it." / "Because you're sitting here." "Mr. Brun" (`p3/17:231`). FS-83; FS-84; FS-109.

### Walk-ons — as of Ep 18

- **Location / notes:** **The woman from the slope and the Flat Rock man**, the two unknown Royals, left at nine with Mr. Bruce (`p3/15:67-72`); the Flat Rock man said "Your father'd have done the same." (`p3/15:72`). **The nineteen Park boys** (six boats; "I knew every one of them by name", `p3/17:23-26`): round the walls, in the hall and up the stairs "in their school jackets, with the leaves on their boots" (`p3/17:119-121`); sent up to the fourteen beds and the floor (`p3/17:120-121`). **The two Machine boys** who brought Oasii (`p3/17:73-75`). **The Hill's farm boats** (two at the shore; the creek's boats for the reps; `p3/14:47-49`, `p3/17:16-17`).
- **Not placed:** the Hill boat that took Mr. Bruce; the Park's six boats (on the creek or at the railroad ties); Billy's father's skiff; the farm boats after the shore.

### Mentioned only: Sophie Laswell, Rachel Snyder, Page Pinker, Willason Pinker, Mr. Fisher, Mr. Votolato, Mrs. Votolato, Bishop, Lamar Artare, Simone Westgrey, Whitney Taylor, Fake Wittle, Ron Zanaty, Arcadia Snyder, Mrs. Smith, Clay's mother, Clay's parents

- **Sophie, Rachel, Page:** "Not here, and alive, and in my house" (`p3/15:21`); per Oasii "in your house" (`p3/17:210-213`); "She'll be sleepwalking" (Pete, `p3/14:31`, Rachel); "She was in my house" (`p3/14:130`, Sophie); "the girl" (the school's word, `p3/15:168`); their names said at noon (`p3/15:243-270`). Nothing of their day on the page; nothing projected.
- **Willason Pinker, Mr. Fisher:** "Willason Pinker, in the slip. Mr. Fisher, under the window." (`p3/15:23-24`); the names said; left where they fell. **Mr. Votolato:** Kennedy's father, "his office" (`p3/16:81-85`), "to find her father" (`p3/16:156-157`); Oasii's "he" is not named. **Mrs. Votolato:** "My mom" (Kennedy; no name, no appearance, `p3/16:51`, `p3/16:65`). **Bishop:** not named by Oasii; Clay's own "Bishop's face" (`p3/17:240-243`). **Lamar Artare:** "You knew the bank, Lamar" (`p3/15:187-209`); "in the ground". **Simone Westgrey:** put back on the list (`p3/15:26-29`). **Whitney Taylor, Arcadia, Mrs. Smith, Mr. McWaters, Mr. Wittle, Sam Lovato:** the count (`p3/15:25-26`). **Fake Wittle, Ron Zanaty:** "in a bed across the lake" (`p3/15:33-34`). **Clay's mother:** the beeswax and the dining-room table (`p3/14:166-168`), her chair (`p3/15:33`), the front room ("my mother's front room", `p3/16:168`; `p3/17:177-178`), the door she painted (`p3/15:192-193`). **Clay's parents:** not named otherwise.
- **Not on the page and not mentioned:** Hark ("the old man"), Andrew Copeland, Dev Lavoie, Audrey Stone, Mr. Panorama, Sam Lovato's family, the Board's other members.

## Ep 19 — Thu Dec 19 (end of day; last scene 22-dec-19-valley-hill)

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/18` to `p3/22`: `18-dec-19-the-passage.md`, `19-dec-19-the-front-room.md`, `20-dec-19-kennedy.md`, `21-dec-19-out.md`, `22-dec-19-valley-hill.md`; `p3/18` here is Ep 19's cold open); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #86 reopen (ruling 81), the #88 finale pass (ruling 97 (d), (f), (g)), the #119 read-through (ruling 96), #129 (ruling 100 (5)) and the freeze (ruling 102); one CANON? comment remains (`p3/18:117`); no ECHO marker remains. Each character as of their last scene that day, on-page only; nothing is projected into Dec 20 (the sheet's "to the slope tomorrow" is the page's own forward line, `p3/22:34`, `p3/22:153`, and is not state). On the page: Clay all day; Pete, Juztin, Tinanthony and Oasii through the cellar; Sophie, Rachel and Page Pinker from the front room; Bishop and Mr. Votolato in the front room until they die; Kennedy and Matt Smith (named at the boat, the stair and the dock); Roytoy, Billy Pond, Mr. Taylor, Graham Canova, Evan Stone; Willason Pinker and Mr. Fisher dead and carried; Illene, Laila and Eve Laswell at Valley Hill in the last scene. Twenty-two character blocks carry state (Clay, Pete, Sophie, Rachel, Page Pinker, Kennedy, Matt Smith, Bishop, Mr. Votolato, Oasii, Juztin, Tinanthony, Roytoy, Billy Pond, Mr. Taylor, Eve, Illene, Laila, Willason Pinker, Mr. Fisher, Graham Canova, Evan Stone); walk-ons are grouped; one "Mentioned only" block follows (twenty-four blocks in all). Recorded as shown, not as the spine plans. Huron, Ben Lee, Neko, Shin Fisher, Matt Aurthur, Kango and Kongo (as persons), Fake, Ron, Hark, Lamar are not on the page in person (Huron, Ben Lee, Neko, Shin and Matt Aurthur are not named at all; the twins are "the twins").

### Clay Brun — as of Ep 19 / Scene 5 (on the floor of a hall in the Valley Hill house, back to a wall, Sophie's left hand in his right, "a foot of floor between us")

- **Location:** "the floor of a stranger's hall" at the Valley Hill house (`p3/22:112-115`); earlier the same day: the Hill house at half past three; the wood and the creek; the lake; the Park's south canals and the quarry; the passage; the cellar, kitchen, hall and front room of his own house; the dock; the Fon Brun at the wheel (`p3/21:250-251`, "I turned the boat"); the Hill; a pantry door.
- **Emotional state:** "shaken" by Bishop and says so (`p3/19:296-297`); "I wanted her off that step more than I wanted to be out of that room" (`p3/19:96`); "I was *listening*" (`p3/19:265-266`); "I wanted her hand" (`p3/19:318`); stops being afraid at the iron seam and "I am not proud of what replaced it" (`p3/18:230-231`); the Lamar belief and "I am done being sorry on this page" (`p3/18:187-194`); no anger tonight, "*tired* ... anger is a thing you can stand on and this was not" (`p3/22:93-95`); "I had her back" (`p3/21:258`); "I don't know what this is. I am writing it down anyway." (`p3/22:136`).
- **Physical state:** No sleep: "I did not sleep ... I had stopped counting" (`p3/18:17-18`); five by Wed midnight (`p3/17:295`), so the page's sixth night is not counted. The ring on its chain under his shirt, warm in the passage ("always warm now", `p3/18:17-18`); Sophie's hand in his "cold still" (`p3/22:122`); father's boots ("the needles under my father's boots", `p3/18:88`); **no weapon**: refused again at the landing (`p3/18:136-144`); took Pete's knife handle first (`p3/21:12-17`) and still held it on the dock ("Pete's knife still in my hand", `p3/21:140-141`); on the floor under Pete's arm, plaster down on him (`p3/20:28-31`, `p3/20:169-170`); no injury is stated; he knelt, cut, held hands, "saw to Page's" hand (`p3/21:140`).
- **Knowledge update:** see ledgers/knowledge.md, K-1219-00 to K-1219-81. New: Bishop's face and seven lines; "the two of you"; the parents line, unread; the passage's quarry end; Oasii's side and "Godrick" said by Juztin; Kennedy killed her father and Bishop (the aftermath and the dead); the girls back; "Not today". Not known: why the two of them; what the verdict or crime is; Melancholia; the ark; who he is; who killed his parents; that Lamar lives; who untied Oasii; who keeps the Hill house.
- **Pending decision:** None stated on the page; "the dead are tomorrow. I will be on the slope." (`p3/22:153`; the page's own line, not a plan stated that night).
- **Plans:** None beyond the slope line.
- **Open with:** Sophie: "Is Page's hand broken." / "Then see to Page's hand."; "Clay. I heard him." / "I know."; her hand placed. Pete: "Down."; the knife. Kennedy: "Don't." / "I wasn't going to." / "I know. Don't anyway." Oasii: "You wanted to be caught." / "I wanted to be *brought*."; "Mister, if you were raised that way." Juztin: "He's a Godrick, Mr. Brun. Like your father was." Bishop: "Mr. Brun. Sit down." / "Bishop." Eve: not followed to the table. Page: "Rachel first."
- **Notes:** Nose beat rendered: the passage's one smell (`p3/18:165-171`); his house through the iron seam (`p3/18:218-231`); Sophie's smell under his house's (`p3/21:50-56`); wax, polish, the right smoke (`p3/22:24-27`). Counts refused: "I did not count them" (`p3/18:35-38`, `p3/19:68`, `p3/21:109`, `p3/22:31`), yet "twenty men" is stated (Q234). The day's one cuss: `p3/18:35` ("You fucking knew every step on this water, Lamar", ruling 69). Scenes open "Joel."; close "Goodnight, brother. Hold the girls on the step." (`p3/18:258-259`), "... The next one is Kennedy's" (`p3/19:341`), "Goodnight. The house is next" (`p3/20:215`), "Goodnight, brother. One more" (`p3/21:262`), "Goodnight." (`p3/22:155`). Flags drawn: *his hands were not tied.* (boxed); *one smell.*; *prolonged the crime.*; *he cleared the stairs.* (boxed); *not today.*; *I'm the one who sits nearest.*. Vantage: "eleven months" (`p3/19:190`, `p3/20:71`); "I read the third day again tonight" (`p3/22:86`; November, K-1219-74).

### Pete Mart — as of Ep 19 / Scene 4 (on the dock and in the second hull with Rachel; "nothing between them that was not his coat")

- **Location:** In the second hull with Rachel, leaving Clay's water (`p3/21:226-227`); earlier the front-room floor and the dock; not seen at Valley Hill on the page (no line places him there).
- **Emotional state:** "Pete goes first now" (`p3/18:122-123`); "I watched him not like it" (`p3/19:32-33`); "Clay, don't." from his knee (`p3/19:32`); nothing said of Rachel on the page except what Clay gives ("through me ... to where Pete was, and I am not giving you that", `p3/21:30-32`).
- **Physical state:** On one knee in the hall door (`p3/19:112`); his whole arm across Clay's back from "Down" until the fight (`p3/20:28-31`); then "up and gone into it" (`p3/20:173-174`); no injury stated; the knife handed away; the gun in Kennedy's hands since Dec 17 (`p3/20:86-87`); his own weapon is not described ("Juztin had his out. Tinanthony. Pete ...", `p3/19:112`).
- **Knowledge update:** On the page: the passage's other end is Clay's cellar (he went through first); "Too easy" is Tinanthony's.
- **Pending decision:** None stated. **Plans:** None stated.
- **Open with:** Clay: "Then you stay behind me, and when I say down you are down before I finish the word."; "Down."; the knife handle first. Oasii: "I believe the old man does. That's not the same and I know it isn't." Rachel: the boat. Kennedy: his gun (Dec 17).
- **Notes:** "Down" as a word with an arm (`p3/18:147-149`, `p3/19:101`, `p3/20:28-31`). He told Clay "the old man" and Oasii apart (`p3/18:63-64`). He lifted the lantern "shuttered to nothing" (`p3/19:22`). FS-91; FS-102.

### Sophie Laswell — as of Ep 19 / Scene 5 (on the floor of the Valley Hill hall beside Clay, her left hand in his right, coat unbuttoned)

- **Location:** The Valley Hill house, "the floor of a stranger's hall" beside Clay, "a foot of floor between us", back to the same wall (`p3/22:106-115`); earlier the front-room bottom step; the dock; the Fon Brun's cabin doorway; Eve's end of the long table (`p3/22:107-108`).
- **Emotional state:** "There you are" (`p3/19:93-94`); gave Bishop "nothing" and a long look (`p3/19:161-163`); "Is Page's hand broken." (`p3/21:71`); "Clay. I heard him ... Not today." (`p3/21:83-87`); the half-beat to the house (`p3/21:247-249`); put her hand in his and looked at the door, not at him (`p3/22:119-126`).
- **Physical state:** Two days bound with dock line on the bottom step and around the post (`p3/21:50-52`, `p3/21:61-62`): wrists "raw, in a pattern I could read like courses on a dock", hands "cold the way the ring is cold" (`p3/21:61-63`); at night "her wrists wrapped in something clean that Laila had found, and her hair down" and "her coat *unbuttoned* ... for the first time since a mountain at six in the morning" (`p3/22:108-110`); the ring on its chain "under her coat" (`p3/22:108-123`; Q234); coat buttoned to the chin until then (`p3/19:85`, `p3/21:243`). Otherwise unhurt on the page.
- **Knowledge update:** She "heard every word that man said about the two of us" (`p3/19:305-307`); she says nothing of it (19-D, ruling 81) beyond "Not today".
- **Pending decision:** The silence: "when she did say it, it was not to answer him" (`p3/19:307-309`, Nov 2003 audience). **Plans:** None stated.
- **Open with:** Clay: "I know." / "I know that too."; the long look; the air "did the thing" (`p3/19:311-318`; `p3/20:183-185`); her hand placed "where it goes". Eve: "Sophie went to her" (`p3/22:22`). Bishop: looked at her first. Page: "see to Page's hand".
- **Notes:** Quirks: the checking ("checking again, and this time I had passed", `p3/21:92-93`); the half-beat; the long look; coat buttoned. She spoke three lines on the page all day. FS-26; FS-28; FS-88; K-1219-57, -58, -75.

### Rachel Snyder — as of Ep 19 / Scene 4 (in the second hull with Pete, leaving the Brun dock)

- **Location:** The second Pinker hull beside Pete (`p3/21:226-227`); earlier the bottom step, left end.
- **Emotional state:** "Rachel Snyder cannot sit still with her hands tied in a house with twenty men in it" (`p3/19:79-81`); her head down during the fight (`p3/20:181`); "looked at her hands as though they were somebody else's and then she was up, off the step, *through* me the way she comes through a door" (`p3/21:29-32`).
- **Physical state:** Bound two days; boots "two inches and back" (`p3/19:79`); no injury stated; her wrists are among "three pairs of raw wrists" (`p3/22:148`).
- **Knowledge update:** None shown. **Pending decision:** None. **Plans:** None.
- **Open with:** Pete: "nothing between them that was not his coat." Clay: freed first by Page's order. Page: "Rachel first."
- **Notes:** Not seen at Valley Hill on the page. She says no line today. FS-64.

### Page Pinker — as of Ep 19 / Scene 4 (in the first Pinker hull beside her brother, her good hand on his coat)

- **Location:** The first hull, "in the bottom, beside her brother, with her good hand on his coat" (`p3/21:227-228`); earlier the middle of the bottom step; the boathouse slip's fourth corner.
- **Emotional state:** "very straight ... her face doing what a Pinker's face does, which is weather" (`p3/19:82-84`); "Rachel first." (`p3/21:24`); "Where's Juztin." / "Willason." / "I know." (`p3/21:39-41`); "She did not run. She has never run in my sight." (`p3/21:41`).
- **Physical state:** **Right hand** "wrapped in a dish towel of my mother's" (`p3/19:82-83`), "gone a color I am not describing under the towel" (`p3/21:35-36`); "I think so" broken (`p3/21:35-36`); Clay "went and saw to Page's" (`p3/21:94`); left held out behind her for the knife; did not rub her wrists; two days bound; she carried Willason's fourth corner "with her good hand" (`p3/21:131`).
- **Knowledge update:** Willason is dead ("I know", Juztin's; she says his name once, `p3/21:40`; FS-105). **Pending decision:** None. **Plans:** None.
- **Open with:** Juztin: "Where's Juztin." Billy Pond: in the door behind Juztin; "I am not giving you that one either." Clay: "see to Page's hand."
- **Notes:** Not seen at Valley Hill on the page. FS-105; Q222 item 3.

### Kennedy Votolato — as of Ep 19 / Scene 5 (on the third step of a back stair off the Valley Hill pantry, knees up, hands between them, back to the wall; Matt's head against her boot)

- **Location:** "a back stair, narrow, that went up from a pantry to nowhere I had been, and she was sitting on the third step of it" (`p3/22:52-55`); earlier the dock (Evan's boat, the bow); the third step of the stairs in Clay's front hall; the Snyder bank, the 1908 rail, Clay's bedroom and landing (`p3/20:19-26`).
- **Emotional state:** "her face doing nothing ... the furniture face" (`p3/20:134-136`); nothing said to her father; nothing said at all after "Kennedy." until "Don't." (`p3/20:134-141`, `p3/22:73`); "the only thing she said to me that night, flat, in the voice from the kitchen window" (`p3/22:69-71`).
- **Physical state:** Fifteen, "in Rachel's sweater still", hair "out of her mouth" in the hall (`p3/20:88`); her hand to her hair "stopped halfway, and came down" three times (boat, `p3/18:132-133`; after, `p3/20:204-206`; stair, `p3/22:66`). **The weapon**: Pete's, in both hands on the stairs (`p3/20:86-87`); "gone out of her hands at last, I did not see where" on the dock (`p3/21:229-230`); not shown at Valley Hill. No injury stated.
- **Knowledge update:** She killed her father and Bishop (acts shown; K-1219-51, -52). **Pending decision:** None. **Plans:** None.
- **Open with:** Clay: "Don't." / "I wasn't going to." / "I know. Don't anyway." Matt: his hand flat on her back; his head against her boot. Mr. Votolato: "Kennedy." (`p3/20:104`). Bishop: not surprised.
- **Notes:** "Okay" is the word she did not say today ("She had said it on Tuesday", `p3/20:117-119`). FS-06; FS-102; FS-110; Q19.3 (a); ruling 97 (g).

### Matt Smith — as of Ep 19 / Scene 5 (on the pantry floor at the foot of Kennedy's back stair, his bald head against her boot)

- **Location:** "sitting on the floor of the pantry below her with his back against the bottom post and his bald head against her boot, not looking at her, looking at the door" (`p3/22:55-58`); earlier Evan's boat; one step behind Kennedy on the hall stairs.
- **Emotional state:** "his hand *not* on her" while she came down (`p3/20:90-91`); "did not touch her now, because there is a kind of standing a person does that you do not walk into" (`p3/20:198-200`); did not look up when Clay left (`p3/22:79-80`).
- **Physical state:** "his bald head bare and no coat and the cold off the balcony coming down over him and him not shivering" (`p3/20:88-90`; `p3/21:231-232`); no injury stated.
- **Knowledge update:** None shown. **Pending decision:** None. **Plans:** None.
- **Open with:** Kennedy: "Matt put his hand on her back. Flat." (`p3/20:207-209`); "she let him". Clay: did not look up.
- **Notes:** Quirks: the flat hand, the bare head, not shivering; learning "how near to be" (Ep 18 `p3/16:25-27`). FS-102.

### Bishop — as of Ep 19 / Scene 3 (dead, by implication, in Clay's mother's chair in the front room; left where he fell)

- **Location:** Clay's mother's chair in the front room of the Brun house, "the other one in the chair" (`p3/20:192`); "Two dead in my mother's front room whom I did not ask about and will not" (`p3/22:34-35`); the body is not seen after the fight (Clay does not look at "the chair", `p3/21:19-20`).
- **Emotional state:** Calm; "not surprised" (`p3/20:150`); smiled "a little, at nothing" (`p3/19:335`); "No matter."
- **Physical state:** "A man of sixty, or a good fifty, in a dark suit without a coat over it ... Grey. Not tall" (`p3/19:143-146`); hands on his knees (`p3/19:143-150`, `p3/19:143`); his death is never written (ruling 81: implied); Kennedy's "Once." and "Two." carry it.
- **Knowledge update:** On the page: he expected Clay by the cellar (Oasii told him) and "so few"; he looked at Sophie first. **Pending decision:** None (dead). **Plans:** None.
- **Open with:** Clay: "Mr. Brun. Sit down." / "Bishop."; the seven lines. Oasii: "you told me they would come by the cellar." Sophie: looked first. Kennedy: looked at her, did not lift a hand.
- **Notes:** CANON? on his appearance accepted (ruling 97 (g)) and stripped; the face is the page's. Not named as the killer of Clay's parents (ruling 76). FS-76; FS-79; FS-109.

### Mr. Votolato — as of Ep 19 / Scene 3 (dead at the foot of Clay's stairs, hat on the floor, hand open)

- **Location:** "on my mother's floor at the foot of my stairs with his face toward the cove" (`p3/20:132-133`); "a dead man at the foot of them" (`p3/21:64`); "Two dead in my mother's front room" (`p3/22:34-35`).
- **Emotional state:** "hat off ... his hand up, flat, palm out, *holding them off*" (`p3/20:51-54`); "He said her name ... in the voice you use at a kitchen door when the child has come in late" (`p3/20:108-110`).
- **Physical state:** Hat off, "the letters on his chest" (`p3/20:51-52`); hat "on the floor already, and it moved, when he did" (`p3/20:131-132`); the hand "came down off the air ... and it was *open*" (`p3/20:110-113`); killed by one shot (shown as "Once.").
- **Knowledge update:** None shown. **Pending decision:** None (dead). **Plans:** None.
- **Open with:** Kennedy: "Kennedy." (his only word on the page). The girls: kept the men off them two days (Clay's inference, `p3/20:55-57`). Clay: stepped "over a hat" (`p3/21:20`).
- **Notes:** The flat hand "the way he had held the boats off on Tuesday" (`p3/20:53-54`; Ep 17 `p3/12:207-211`). FS-06; FS-87.

### Oasii — as of Ep 19 / Scene 4 (in the Pinker hull with Juztin, leaving Clay's dock; his boot space made by Juztin)

- **Location:** The Pinker hull with Juztin (`p3/21:236-237`); earlier the dock beside Clay; the front room (the dining-room door, then the stairs); not on the page at Valley Hill (no line places him there).
- **Emotional state:** "Not unkind" at the iron (`p3/18:246-248`); "the chair face" (`p3/21:165-166`); "I wanted to be *brought* ... this morning I got up" (`p3/21:180-183`); looked at the water when Juztin said "Godrick" (`p3/21:216`).
- **Physical state:** A man "of fifty moving like a man of thirty" (`p3/20:62`); hands untied "by the morning" (`p3/18:50-53`); good dark coat, collar turned down; "the cut side of his mouth healed to a line" (`p3/21:166-167`); the weapon taken off the stair man "held loose in one hand and pointed at the ground" (`p3/21:150-151`).
- **Knowledge update:** On the page: told Bishop "the cellar", not "the balcony" and not "the girl with the gun" (`p3/21:165-168`). **Pending decision:** None stated. **Plans:** Not stated.
- **Open with:** Clay: "You walked across my mother's room to stand beside him." / "I did." Bishop: "you told me they would come by the cellar." / "I did." Juztin: "He's a Godrick, Mr. Brun. Like your father was." Pete: "I believe the old man does."
- **Notes:** "Mr. Brun"; "son"; "*Mister*, if you were raised that way." (`p3/21:218`). Hands: did not touch the iron door (`p3/18:125-127`). FS-83; FS-84; FS-109; K-1219-64 to -66.

### Juztin Pinker — as of Ep 19 / Scene 4 (on the boards of the first Pinker hull beside Willason on a coat, coat open, face to the mouth of the water)

- **Location:** "sat on the boards beside him with his coat open and his face to the mouth of the water" (`p3/21:132-133`); "from the bottom of a boat with his dead brother beside him on a coat, looking up at me on the dock" (`p3/21:194-196`); not on the page at Valley Hill.
- **Emotional state:** Looked at Oasii "for a long time and then looked at the open lake" (`p3/18:52-54`); "Here" (`p3/21:39`); "I know" (`p3/21:40`); chin "a quarter inch" (`p3/21:43`); did not look at Oasii on the boat but "moved his boot an inch so the man could sit" (`p3/21:236-237`).
- **Physical state:** Coat open, "the shapes out of them" (`p3/18:123-125`); weapon out in the hall (`p3/19:112`); "went through [the cellar] without looking down" (`p3/19:18-19`); carried Willason; no injury stated.
- **Knowledge update:** On the page: named Oasii a Godrick (source not given). **Pending decision:** None. **Plans:** None.
- **Open with:** Page: "Where's Juztin." Oasii: the boot; "He's a Godrick". Clay: "Mr. Brun."
- **Notes:** "had hit the water with his brother's name two days before" (`p3/18:52-53`). FS-97; FS-105.

### Tinanthony Pinker — as of Ep 19 / Scene 2 (in the hall door of the front room, weapon out; later at the fight)

- **Location:** In the hall door with Juztin and Pete (`p3/19:108-112`); in the cellar party (`p3/18:123-124`); not placed after the fight on the page.
- **Emotional state:** "Too easy." (`p3/19:35`).
- **Physical state:** "coat open and the shapes out of them" (`p3/18:124-125`); weapon "out" (`p3/19:112`); no injury stated.
- **Knowledge update / Pending decision / Plans:** None on the page.
- **Open with:** Pete: "Too easy" was said "with his head turned" in the kitchen door.
- **Notes:** "The first thing I had ever heard Tinanthony Pinker say. He was right." (`p3/19:35-36`). Three Pinkers on the page (ruling 26: Willason is the dead brother).

### Roytoy Pinker — as of Ep 19 / Scene 1 (in the second boat with Kennedy, Matt and Mr. Taylor's shotgun; not seen after)

- **Location:** "in the second boat with Matt and Roytoy and Mr. Taylor's shotgun" (`p3/18:129-131`); named in Kennedy's party (`p3/20:20`); not placed after.
- **Emotional state / Physical state / Knowledge update / Pending decision / Plans:** None on the page. Not placed at the dock or the Hill.
- **Open with:** Kennedy and Matt: the boat.
- **Notes:** The brother who guarded Oasii's pantry door in Ep 18 (`p3/17:286-287`) is in Kennedy's boat by morning; who untied Oasii: not on the page (Q234). The page says "His brothers carried him out" (`p3/21:126-127`); which brothers is not itemized.

### Billy Pond — as of Ep 19 / Scene 4 (in the cove door behind Juztin)

- **Location:** "Billy Pond was in the door behind him and had been since the room went" (`p3/21:42`); in Kennedy's party (`p3/20:20`).
- **Emotional state:** Not given ("that one is theirs too", `p3/21:43`). **Physical state:** No injury stated.
- **Knowledge update / Pending decision / Plans:** None. **Open with:** Page ("the three of them", Juztin's chin).
- **Notes:** Not placed at the boats or the Hill on the page. FS-105.

### Mr. Taylor — as of Ep 19 / Scene 4 (at the wheel of the Board's launch with Mr. Fisher's body, his hand on the coat as he passes)

- **Location:** "off the balcony last of the grown men, to the wheel of the Board's launch" (`p3/21:232-234`); earlier the Snyder bank and the landing ("Mr. Taylor's gun from the landing", `p3/20:169`); the balcony "in my father's chair, with the shotgun across his knees" (`p3/21:114-116`).
- **Emotional state:** "put his hand on the coat once, going by, the way you put your hand on a child's head" (`p3/21:234-235`); "which was right, and which nobody had to decide" (`p3/21:137-138`).
- **Physical state:** The shotgun across his knees; the plaster coming down from the landing; no injury stated; not placed at Valley Hill on the page.
- **Knowledge update / Pending decision / Plans:** None. **Open with:** Mr. Fisher's body (Dec 18 names, Ep 18 `p3/15:234-239`).
- **Notes:** Did not speak on the page today.

### Eve Laswell — as of Ep 19 / Scene 5 (at the end of the long table in the Valley Hill house, glasses on)

- **Location:** "at the end of the long table, where she had been, with her glasses on" (`p3/22:21-22`); not on the porch at four (`p3/18:20-22`).
- **Emotional state:** Not given. **Physical state:** Glasses on; no injury stated.
- **Knowledge update:** On the page: none. **Pending decision / Plans:** None.
- **Open with:** Sophie: "Sophie went to her, and I did not follow." (`p3/22:22`). Clay: not asked about the porch.
- **Notes:** Eve says no line. FS-30; FS-100; FS-106.

### Illene — as of Ep 19 / Scene 5 (ahead of the party on the way up to the house)

- **Location:** "Illene and Laila ahead of us" up through the bare wood "in the last of the light" (`p3/22:14-16`); the lantern before dawn (`p3/18:22`, "the Hill girls' lantern").
- **Emotional state / Physical state:** "did not ask one question" (`p3/22:18`). **Knowledge update / Pending decision / Plans:** None.
- **Notes:** One block with Laila for the page; "two Valley girls who had walked thirteen strangers into the trees on Wednesday and walked a small army back" (`p3/22:15-17`). CANON? `p3/14:71` accepted (Q224).

### Laila — as of Ep 19 / Scene 5 (host; found the clean wrappings for Sophie's wrists)

- **Location:** The Valley Hill house; "something clean that Laila had found" (`p3/22:109-110`). **Emotional state:** Not given.
- **Physical state:** No injury stated. **Knowledge update / Pending decision / Plans:** None.
- **Notes:** FS-106.

### Willason Pinker — as of Ep 19 / Scene 4 (dead, in the bottom of a Pinker hull on a coat; Juztin beside him)

- **Location:** Carried "out of the slip where they had laid him on Tuesday" by his brothers, Page at the fourth corner, down the dock "the way the long coats carried Arcadia out of a boathouse on the seventh", "put him in the bottom of a Pinker hull on a coat" (`p3/21:125-132`); "Two dead on a coat and a door, going somewhere I was not told" (`p3/22:32-33`).
- **Emotional state / Plans:** Dead. **Physical state:** Laid in the slip Tuesday, "two days on a boathouse floor in December while the men who had killed him slept over his head" (`p3/21:126-129`).
- **Notes:** "the Board will stand on a slope for tomorrow" (`p3/22:33-34`; forward, not state). FS-97; FS-105.

### Mr. Fisher — as of Ep 19 / Scene 4 (dead, on a door with a coat over it in the Board's launch)

- **Location:** Brought "out of my dining room on a door ... with a coat over it, and the Board's launch take it, with Mr. Taylor at the wheel" (`p3/21:135-138`).
- **Physical state:** Dead since Dec 17 in the dining room "under the window" (Ep 18 `p3/15:23-24`).
- **Notes:** Canova and two Bridgewater boys carried the door. The Board's president (Ep 12); FS-69.

### Graham Canova — as of Ep 19 / Scene 4 (on the Brun dock, having carried Mr. Fisher's door with two Bridgewater boys)

- **Location:** "Graham Canova and two Bridgewater boys brought Mr. Fisher out of my dining room on a door" (`p3/21:135-136`); Bridgewater's two boats at the creek mouth (`p3/18:39`); "Bridgewater in one door" (`p3/20:172`).
- **Emotional state / Physical state:** None given; no injury stated. **Knowledge update / Pending decision / Plans:** None.
- **Notes:** No line.

### Evan Stone — as of Ep 19 / Scene 4 (in his walk boat with Kennedy and Matt aboard, leaving the Brun water)

- **Location:** "Evan's boat, the one that could be anybody's" (`p3/21:228-229`); the walk boat behind the Pinkers at the creek mouth (`p3/18:38-39`).
- **Emotional state / Physical state:** None given; no injury stated. **Knowledge update / Pending decision / Plans:** None.
- **Notes:** No line.

### Walk-ons — as of Ep 19

- **Location / notes:** **The ETA's men**, "about twenty" ("twenty men", `p3/19:109`, `p3/19:313`, `p3/20:144-145`; "I did not count them", `p3/19:68`), in dark coats with the letters (`p3/19:68`), against the back wall, the dining-room door and the hall door; they move when Bishop lifts his hand; "dark coats on my gravel and on my granite and one in my canal, face down" (`p3/21:105-109`); "A room of twenty men whose two reasons for standing in it were on the floor, and it did not last" (`p3/20:173-175`). **The man at the foot of the stairs** whom Oasii put down and disarmed (`p3/20:61-66`). **The Pinkers' hulls** at the creek mouth and the bank ("the Pinkers had the bank", `p3/21:105`). **Forty boys** down the wood (`p3/18:22-23`); **Dash's six Park boats with nineteen boys** (`p3/18:39-40`); **Bridgewater's two boats**, **the Walk**, **the Park** (`p3/20:21-22`); **the twins** ("the twins' lantern shuttered to a slit", `p3/18:88-89`; "the twins' wrench", `p3/20:173`); **the Hill** in the kitchen door (`p3/20:172`). **The Board's launch**, **the Fon Brun** and the boats at the dock (`p3/21:113-115`, `p3/21:241-243`). **A heron** in the Snyder shallows (`p3/21:117-119`).
- **Not placed:** the ETA's dead (not counted); where the Pinker hulls go; Dash's six after the creek mouth; the weapon Oasii took (put down or kept: not said after the dock); Kennedy's gun.

### Mentioned only: Hark, Lamar Artare, Simone Westgrey, Arcadia Snyder, Fake Wittle, Ron Zanaty, Clay's father, Clay's mother, Joel

- **Hark ("the old man"):** Pete: "I believe the old man does" (`p3/18:63-64`); Bishop: "Your old man has been spitting for five thousand years" (`p3/19:250-251`); Oasii: "the one who sits nearest ... the old man" (Clay's gloss, `p3/21:185-187`). Not named. **Lamar Artare:** the quarter-mile address; "You knew the Snyder bank ... I believe they came up the bank because you told them you could. I have no paper." (`p3/18:187-191`); "where Lamar had turned her head a quarter turn" (`p3/20:25-26`); the boy's "thought he was recording a girl who was good at stairs" (`p3/18:184-185`). Alive canon-side; never on the page. **Simone Westgrey:** "held that *yes* beside Simone's" (`p3/18:148-149`). **Arcadia Snyder:** carried "out of a boathouse on the seventh" (`p3/21:129-131`). **Fake, Ron:** "two across the water in beds, Fake with a hole in him from the tenth and Ron with a hole in him from the eleventh" (`p3/22:41-44`). **Clay's father:** "a drain, Clay" (`p3/18:107-109`); "keeping a hinge" (`p3/18:205-206`); "Godrick ... That is what my father was." (`p3/21:210-212`); his boots. **Clay's mother:** the chairs, the preserves, the dish towel, "*peach, August*". **Joel:** the audience, addressed in every scene.
- **Not on the page and not mentioned:** Huron, Ben Lee, Neko, Shin Fisher, Matt Aurthur, Mr. Bruce, Mrs. Votolato, Andrew Copeland, Dev Lavoie, Mr. Panorama, the Board's other members, the Hill's keeper.

## Ep 20 — Fri Dec 20 (end of day; last scene 26-dec-20-the-fairway)

Ep 14 (Sat Dec 14) is folded above; its fold sits before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/23` to `p3/26`: `23-dec-20-the-slope.md`, `24-dec-20-the-dock.md`, `25-dec-20-ron.md`, `26-dec-20-the-fairway.md`; `p3/23` here is Ep 20's cold open); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #87 / #91 reopen (rulings 88 and 90), the #88 finale pass (ruling 97 (e)), the #119 read-through (ruling 96; review #126), #129 (ruling 100 (6)-(7)), ruling 101 (1) and the freeze (ruling 102); no CANON? comment and no ECHO marker remains. Each character as of their last scene that day, on-page only; nothing is projected into Dec 21 (the page's own forward lines, "Tomorrow." `p3/26:219`, "Take me tomorrow" `p3/25:169`, "I am going to walk under it tomorrow" `p3/24:51-52`, "we will get to it on Sunday" `p3/24:98-99`, are what the characters say, not state). **Opens on the Ep 19 end state: match** (K-1220-00): Clay on the Valley Hill hall floor, Sophie's hand in his, the lamps going down (`p3/22:104-155`); Ep 20 wakes him there after four hours (`p3/23:11-18`). On the page: Clay all day; Sophie (the boat, the slope, the bench, the Fairway, her room); Pete, Rachel, Kennedy and Matt Smith at the slope, on the dock and on the Fairway (Matt also at the hospital); Page Pinker, Billy Pond, Juztin and Tinanthony; Hark at the burying ground's wall; Mr. Bruce, Eve Laswell and Mr. Taylor at the slope; Shin Fisher and Evan Stone at the Bunker; Fake Wittle in his hospital bed; Ron Zanaty, Simone Westgrey, Mr. Fisher and Willason Pinker dead (Ron's body in a bed; the three in boxes, buried). Twenty-one character blocks carry state (Clay, Sophie, Pete, Rachel, Kennedy, Matt Smith, Page Pinker, Billy Pond, Juztin, Tinanthony, Hark, Mr. Bruce, Eve Laswell, Mr. Taylor, Shin Fisher, Evan Stone, Ron Zanaty, Fake Wittle, Simone Westgrey, Mr. Fisher, Willason Pinker); the dead are as last seen, the silent are blocked (Billy Pond, Tinanthony, Eve, Evan Stone); walk-ons (the nurse, the woman in white, the eleven, the Board's and the Trust's men, the thousand) are grouped in one block; one "Mentioned only" block follows (twenty-three blocks in all). Recorded as shown, not as the spine plans. Roytoy, Huron, Ben Lee, Neko, Matt Aurthur, Oasii, Dash (as a person), Bishop and Mr. Votolato (as bodies), Mrs. Votolato, Ron's mother, Lamar and Andrew are not on the page in person.

### Clay Brun — as of Ep 20 / Scene 4 (in Sophie's low bed against the rock above South Cove, asleep after waking once, her back against his chest, music on, the lamp)

- **Location:** Sophie's room in her fortress above South Cove, night of Dec 20 (`p3/26:254-279`): the lamp, the low bed against the rock, the chalk wall, the warm stone floor, "my father's boots" on it, his coat on "the one chair" with Ron's earphones in the pocket; earlier the same day: the Valley Hill hall floor; the Fon Brun at the wheel across the lake; the slope (Simone's first box, a corner carried; Hark at the wall); the Limerock; his own dock (did not go up the bank); Matt's boat; the hospital's side door, the far-end room and Fake's room; the Fon Brun into Flat Rock at seven; the Captive Mind's Bunker; the Fairway's first rise.
- **Emotional state:** "I slept" (`p3/23:11`); "I counted it ... and I did not like that I had" (`p3/23:23-86`); anger at Lamar back and said ("harder on the twentieth than it was on the nineteenth", `p3/24:62-66`); "*Beside*. Her shoulder an inch off mine in the cold" (`p3/23:149`); "being carried" (`p3/24:238`); Ron's death as his own failing ("I went once ... Six.", `p3/25:23-35`) and as the ETA's answer to the turn (`p3/25:64-68`); "There is nothing in a face ... the corner was empty" (`p3/25:95-97`); the Fairway: "I knew what it was and did not have the word" (`p3/26:103-105`); felt "the largest thing on this water ... *waiting*" and refused the word: "it frightened him more than Bishop had, and that he did not step back" (`p3/26:200-211`); "I had stopped reaching for the shelf" (`p3/26:158`). "Okay." "Okay." (`p3/26:174-176`). Calm in the room: "I did not do anything with it because there was nothing to do" (`p3/26:275-277`).
- **Physical state:** Slept four hours Dec 19-20 on a floor, a full night here (the "the second night in a row", `p3/26:270`); the ring on its chain, "warm" (`p3/23:17`, `p3/26:272`), held flat by Sophie's hand through his coat (`p3/26:269-271`); coat off (hung by her, `p3/26:264-267`); father's boots on her floor; no weapon offered or refused today; he carried Simone's corner (`p3/23:169-185`), tied the Fon Brun, stood in a door with his hands at his sides; frost on the Fairway; the nose: the corridor "sharp over something and iron under both" (`p3/25:17-19`), "chalk, and the burnt-sweet thing" (`p3/26:137-140`). No injury is stated. Pete's knife: "in my hand" Thursday (`p3/24:73`), not placed today.
- **Knowledge update:** see ledgers/knowledge.md, K-1220-00 to K-1220-75. New: the Board's Friday exception; Hark's four lines and the commission ("You will know when you are asked"); Ron dead (Matt's sentence; the room after; the tray); Fake wants the Walk; the Bunker's eleven released; Sophie felt, not told ("Tomorrow"). Not known: who he is; Melancholia's meaning; the ark; the library; that Lamar lives; who came for Ron; what "Tomorrow" holds; the Walk's theme; who will ask him to write.
- **Pending decision:** Sophie's "Tomorrow." (not asked, `p3/26:221-224`); Fake's "Take me tomorrow ... Then carry me." — "I said yes" (`p3/25:169-179`); the Walk ("I am going to walk under it tomorrow with a girl beside me", `p3/24:51-52`); "We will get to it on Sunday" (the seven-iron, `p3/24:98-99`); Ron's burial "the twenty-second" (Clay's inference, `p3/25:185-188`).
- **Plans:** None beyond the above, all said on the page.
- **Open with:** Sophie: "Clay." / "Okay." / "Okay." / "Tomorrow." / "Okay."; "Go."; "What did he say." Hark: "You will know when you are asked." / "She is standing beside you now." / "Yes." / "Good." Matt: "Ron's dead. Somebody went into his room. I was in Fake's." Kennedy: "He hasn't been since the eleventh. You've been once." Fake: "He said you'd come when you had something to say." / "Then carry me." Rachel: "I'll think less of you."; "did not say one word"; Pete: "Hear her."; "Boats." Eve: not met today.
- **Notes:** Nose beats: the corridor once, "I did not turn my face from it this time" (`p3/25:17-21`); the Fairway frost, grass, iron; her: "She smelled like coming back to a place" (`p3/26:136-144`). Counts: the column of the Board's habits (`p3/23:38-39`); the roster of who stood for Simone (`p3/23:164`); "Six on the dock" (`p3/24:120`); "Six." (days); the Sophie column "a page and a half" then "a heading now". The day's one cuss: `p3/24:54-57` ("planned a fucking party", at Lamar; ruling 69). Scenes open "Joel."; close "Goodnight, brother. The dock is next, and a sentence I am going to make you wait for, because I had to." (`p3/23:324`), "... I would rather you did not read it before morning." (`p3/24:252-254 [cut in voice pass; device only]`), "... one more ... the one I have been trying not to want for a week" (`p3/25:203`), "Goodnight." (`p3/26:297`). Flags drawn: *a Friday.*; *the Park does not see Mr. Panorama.*; "(Flag: nothing. There is no flag.)"; *tomorrow.* Vantage: "eleven months" (`p3/23:180`, `p3/26:132`); "in the drawer of this desk" (`p3/25:136`). Refuses the speech at the Bunker (`p3/26:41-45`).

### Sophie Laswell — as of Ep 20 / Scene 4 (her room, in her low bed against the rock with her back against Clay's chest, music on; "her back against my chest")

- **Location:** Her fortress above South Cove (`p3/26:238-279`): up the cut stair "with its iron rail", the maroon window ("Up close, a lamp"), the room as Ep 5 gave it, the one chair with Clay's coat; earlier the Fon Brun's cabin door; the slope at Simone's grave beside Clay; below the slope's top with Rachel; his mother's bench by the boathouse door; the Fon Brun again into Flat Rock; the Fairway's first rise.
- **Emotional state:** The half-beat twice, the second "not turned this time" (`p3/23:53-56`, `p3/26:84-88`); "the short look, the third of the day" (`p3/26:173`); "What did he say." (`p3/23:310`); "She knew I knew. She watched me know it ... and let me do it myself, and did not help" (`p3/26:214-217`); "Tomorrow." (`p3/26:214-219`). Said to Clay today: "What did he say."; "Go."; "Clay."; "Okay."; "Tomorrow." Nothing of the doctrine, Bishop, or herself.
- **Physical state:** Wrists wrapped under the sleeves (`p3/23:52-53`, `p3/26:167-168`); coat buttoned to the chin again for the water and the Fairway (`p3/23:51-53`; `p3/24:115-116`); hair down on the Fairway (`p3/26:118`); hands in her pockets until the kiss; cold mouth; one hand flat on his chain through the coat (`p3/26:163-166`); eyes open (`p3/26:168-169`); the music: "Something old, with a woman's voice in it and a piano" (`p3/26:261-264`); took his coat off him "one sleeve and then the other" (`p3/26:264-267`). No injury beyond the wrists.
- **Knowledge update:** On the page: Hark's four lines, two of them and "good", as Clay gives them; the Ron news by Matt's sentence (`p3/24:230`: "Go"). Writer-side: she is the one he is told "Tomorrow" for (Dec 21's telling, ruling 2).
- **Pending decision:** "Tomorrow." (`p3/26:219`). **Plans:** None stated beyond the word.
- **Open with:** Clay: the long look, the short look, "Okay." Rachel: stayed with her at the slope's foot (`p3/23:212-217`). Hark: stood beside Clay; did not climb to him (`p3/23:212-217`). Eve: not on the page after the slope.
- **Notes:** Quirks: the checking is not shown today; the half-beat (twice); the long look and the new short look (the first at the wall, `p3/23:58-59`); coat buttoned; sleeps with music on ("I had not known that", ruling 90 note 7); hair down; sits for the first time on his mother's bench ("nobody sits on my mother's bench", `p3/24:116-118`; ruling 97 (e)). Spoke five utterances on the page, in three scenes (the cold open, the dock, the Fairway); she is not in the hospital scene. FS-26; FS-28; FS-88; FS-96; FS-114; FS-128.

### Pete Mart — as of Ep 20 / Scene 4 (the Fairway's rise, then "Boats," then the boats; not placed after South Cove)

- **Location:** The top of the Fairway's rise, walking "toward the pines" with Rachel and the stick (`p3/26:95-97`); earlier his own corner of Simone's box on the slope; Clay's dock bench with the stick in his hand; the Fon Brun's stern into Flat Rock (`p3/26:34-36`). Not on the page after "Boats."
- **Emotional state:** "Hear her" "the first time since the sixth I had heard him say it about anything that was not a plan to go into a house ... I heard the old Pete in it for the length of two words and then did not" (`p3/24:145-148`); "Boats." (`p3/26:233-234`); the stick in his hand "and did not seem to know he had picked it up" (`p3/24:105-107`).
- **Physical state:** The stick back in his hand (it lay on the bench Dec 1-15); Rachel's two fingers on his shoulder each pass (`p3/24:107-109`); the corner of Simone's box (`p3/23:173-174`). No injury stated.
- **Knowledge update:** On the page: the Walk decision; Ron's death (on the dock).
- **Pending decision:** "We will get to it on Sunday" is Clay's line about his seven-iron (`p3/24:98-99`). **Plans:** None stated.
- **Open with:** Rachel: her fingers on him; "Hear her." Clay: "on my other side" at the grave (`p3/23:158`); "Boats."
- **Notes:** FS-34; FS-91; FS-102. Pete's father's seven-iron "across the bucket where it has been since the sixth" (`p3/24:97-99`).

### Rachel Snyder — as of Ep 20 / Scene 4 (the Fairway's rise with Pete, then the boats)

- **Location:** The top of the Fairway's rise, walking (`p3/26:95-97`); the Fon Brun's stern; earlier the foot of the slope with Sophie, "with her arms crossed" at the grave (`p3/23:158-159`); Clay's dock, walking it.
- **Emotional state:** "They light them tonight. All of them. To find the dead ones." (`p3/24:33-34`); "I'm going. I'm going to walk the whole thing ... I'll think less of you." (`p3/24:136-141`); "did not say one word, which for Rachel Snyder is a speech" (`p3/26:231-233`); wanted "to see the lanterns from somewhere that was not a dock" (`p3/26:66-68`).
- **Physical state:** Two fingers on Pete's shoulder each pass (`p3/24:107-109`); no injury stated; "walks" (cannot sit).
- **Knowledge update:** On the page: the Walk decision is hers; Ron's death (on the dock).
- **Pending decision:** The Walk (she says she will go and not cry). **Plans:** None else stated.
- **Open with:** Pete: "two fingers on his shoulder" ("the way she had touched the stick when he was gone"). Sophie: stayed with her at the slope. Clay: the speech.
- **Notes:** Quirks: cannot sit still (walks the dock, walks the rise); says the hard thing plainly. FS-64; FS-91.

### Kennedy Votolato — as of Ep 20 / Scene 4 (sitting on the Fairway's frost, boots out in front of her, Matt a yard off)

- **Location:** The Fairway's frost near the range (`p3/26:96-98`); earlier the end of Clay's dock, alone by arrangement; the slope with Matt a step behind; in the grey runabout behind the Fon Brun (`p3/26:35-36`).
- **Emotional state:** "Her hand came up toward her hair ... it got there, and took a piece, and put it in her mouth ... chewing her hair the way she does when she is somewhere else, looking at Panorama Cove" (`p3/24:151-157`); knew Matt's news from the engine, "her hand went flat against her own coat over her stomach" (`p3/24:201-203`); "He hasn't been since the eleventh. You've been once." (`p3/24:171-172`). Her father's death and her mother are not mentioned.
- **Physical state:** Hair out of her mouth at the grave (`p3/23:159`), then in it on the dock; her boots over the water; the hand flat on her stomach; she does not reach for Matt as he passes (`p3/24:207-208`). Whether she still carries the weapon: not on the page.
- **Knowledge update:** On the page: Ron is dead (known from the engine, told nothing).
- **Pending decision:** The Walk (said yes by sitting where she sat). **Plans:** None stated.
- **Open with:** Matt: he sits "a yard off and did not shiver" (`p3/26:97-98`); she did not reach for him on the dock. Clay: the flat statement ("You've been once.").
- **Notes:** Hair quirk: the reach "did not stop halfway this time" (ruling 93 N1; Ep 17 `p3/12:225-230`); the flat delivery; "knows the engine". FS-102.

### Matt Smith — as of Ep 20 / Scene 4 (sitting a yard from Kennedy on the Fairway frost, bald head bare, no coat, "did not shiver")

- **Location:** The Fairway, a yard off Kennedy (`p3/26:97-98`); earlier the hospital (from two; in Fake's room; Fake's door), the Limerock in his grey runabout, Clay's dock, Matt's boat with Clay aboard (`p3/24:235-238`); the slope a step behind Kennedy.
- **Emotional state:** "nothing on his face" ("I had never once in ten years seen Matt Smith's face with nothing on it for the rest of us to carry", `p3/24:211-212`); "had done his part of the day" (`p3/25:39-41`); "the pace you come to breakfast" (`p3/24:196-198`).
- **Physical state:** Bald head bare, no coat, "the cold coming off the water onto him and not shivering" (`p3/24:207-209`); "did not tie off well" (`p3/24:206`); unhurt.
- **Knowledge update:** On the page: Ron dead (he was in Fake's room); saw nothing.
- **Pending decision:** None stated. **Plans:** None stated.
- **Open with:** Kennedy: a yard off, not touching; she did not reach for him. Clay: "Ron's dead. Somebody went into his room. I was in Fake's." Fake: the room beside Ron's.
- **Notes:** The hospital visit since the eleventh is his first (`p3/24:171-172`); grey runabout "the most ordinary boat on this water" (`p3/24:194-195`).

### Page Pinker — as of Ep 20 / Scene 4 (at the edge of the Fairway's range with Billy Pond, "a shape")

- **Location:** The edge of the range on the Fairway (`p3/26:98-99`); earlier the front of the Pinker line at the third cut; the top of Clay's dock "where she lives" with Billy Pond on the bank below (`p3/24:111-113`).
- **Emotional state:** "We'll walk the bank." — "which is a Pinker's yes" (`p3/24:159`); nothing said at the grave; the line moved toward Simone's grave "a yard" (`p3/23:160-162`).
- **Physical state:** Right hand in "a proper" sling (`p3/23:122-124`; Ep 19 `p3/21:35-36`, the dish towel); coat; never runs.
- **Knowledge update:** On the page: the Walk decision; Ron's death (on the dock).
- **Pending decision:** The bank walk (the Walk). **Plans:** None else stated.
- **Open with:** Billy Pond: a step behind her at the slope, on the bank below her on the dock, a shape beside her at the range. Juztin: the Pinker line. Willason: the third box (his brother's).
- **Notes:** Quirks: the sling; hand in coat; never runs. Page's silence on Willason's name (FS-105): not on the page today.

### Billy Pond — as of Ep 20 / Scene 4 (at the range with Page)

- **Location:** The edge of the Fairway's range with Page (`p3/26:98-99`); earlier "one step behind her and not touching her" at the slope (`p3/23:124-126`); on the bank below the dock (`p3/24:113`).
- **Emotional state:** Silent; "I have put those two beside each other. They go." (`p3/23:126`).
- **Physical state:** Unhurt. **Knowledge update:** None on the page. **Pending decision / plans:** None.
- **Open with:** Page: "a step behind"; not touching.
- **Notes:** Placed in Willason's place in the Pinker line since Ep 18 (`p3/17`).

### Juztin Pinker — as of Ep 20 / Scene 1 (carrying Simone's fourth corner at the slope, his brother in the next box)

- **Location:** The slope: a corner of Simone's box, with Willason's box beside (`p3/23:174-176`); not placed after the slope on the page (the Pinkers are "the line", at the dock only by Page and Billy).
- **Emotional state:** Carried "because it was a thing to do with his hands on a morning when his brother was in the next box" (`p3/23:174-176`). Said nothing today.
- **Physical state:** Coat open (the Pinker line "with their coats open", `p3/23:103-104`); unhurt.
- **Knowledge update:** None on the page. **Pending decision / plans:** None.
- **Open with:** Clay: a corner opposite; Mr. Taylor; Pete. Willason: his brother in the next box.
- **Notes:** The one-word yes (carries without speaking); the sheet notes Juztin at Simone's corner is cuttable to a Bridgewater boy (ruling 88 Q9: stands).

### Tinanthony Pinker — as of Ep 20 / Scene 4 (at the top of the Captive Mind's stair as the eleven go up)

- **Location:** The top of the Bunker's stair at Flat Rock (`p3/26:47-48`), the eleven passing him "into a Flat Rock lit for a party".
- **Emotional state:** None said; "coat open" in the Pinker line (`p3/23:103-104`).
- **Physical state:** Unhurt. **Knowledge update:** None. **Pending decision / plans:** None.
- **Open with:** The eleven boys; Clay ("I came up last and stood on the slip").
- **Notes:** Not placed after the Bunker. FS-102 (the Pinkers' side).

### Hark — as of Ep 20 / Scene 1 (gone from the burying ground's wall toward the gate: "at the gate he was not there")

- **Location:** The top of the burying ground by its old wall during Simone's burial, "in plain sight at the top of it with the wall at his back" (`p3/23:190-204`); went "along the wall with his hands behind his back like a man walking a garden" toward the gate (`p3/23:297-299`); not there at the gate. Not on the page after.
- **Emotional state:** "Not a man who did not mind. A man who had learned how to stand, the way you learn to stand in a boat" (`p3/23:252-256`); "I have buried a great many people, Mr. Brun. I have not got good at it. I would like that known by someone." (`p3/23:258-259`); "Something moved in the face" at "Because you count" (`p3/23:277`).
- **Physical state:** An old man in grey, hands folded, standing "the way the Pinkers stand on his slab" (`p3/23:194-195`); turned his head to Clay "the only time on Friday" (`p3/23:268`).
- **Knowledge update:** On the page he names "the boy on the Lane" and "what the man in your mother's chair said to you" (`p3/23:272-273`): he knows Ron and Bishop's words; how, not on the page.
- **Pending decision:** The commission as said: "You will have to put all of this down one day ... In your own hand ... You will know when you are asked." (`p3/23:271-283`). **Plans:** None else stated.
- **Open with:** Clay: four lines; "She said so." / "She would."; "Why." / "Because you count."; "Asked by who." / "You will know when you are asked."; "Yes." / "Good." Sophie: not addressed; "She is standing beside you now."
- **Notes:** Quirks: hands folded; stands as the Pinkers stand; has everyone's voice (Simone's "new at this", Pete's legend on the thirteenth); careful, patient, tired; gone at the gate. Not looked at by the thousand "by arrangement" (K-1220-16). FS-05; FS-25; ruling 27 (20-C); ruling 88 Q4.

### Mr. Bruce — as of Ep 20 / Scene 1 (at the burying ground, hat on after reading)

- **Location:** The slope, reading the three names (`p3/23:109-112`). Not placed after.
- **Emotional state:** None said. **Physical state:** In his hat, "which he took off to read and put back on after."
- **Knowledge update:** On the page: he "had carried the news of the second box to the Board on Wednesday night from a haunted house on the Hill and had not been seen by me since" (`p3/23:112-114`; Ep 18 `p3/15:43-75`).
- **Pending decision / plans:** None. **Open with:** Clay: not seen since Wednesday.
- **Notes:** Quirk: hat off to read, on after. Ruling 88 (Mr. Bruce reads, accepted).

### Eve Laswell — as of Ep 20 / Scene 1 (apart on the slope, hands in her coat)

- **Location:** On the slope "apart, where she had stood on Sunday" (`p3/23:114-115`). Not on the page after; not at Sophie's fortress on the page.
- **Emotional state:** None said. **Physical state:** Hands in her coat. **Knowledge update:** None.
- **Pending decision / plans:** None. **Open with:** Sophie: not on the page together today.
- **Notes:** Ep 19 `p3/22:21-22` (at the table); FS-100.

### Mr. Taylor — as of Ep 20 / Scene 1 (at the second box without his shotgun; carried Simone's third corner)

- **Location:** "beside the second box" (Mr. Fisher's) and at Simone's box carrying a corner (`p3/23:115-117`, `p3/23:115-116`). Not placed after.
- **Emotional state:** "his hands not knowing where to go without it" (`p3/23:116-117`). **Physical state:** No shotgun "for the first time in four days".
- **Knowledge update:** None. **Pending decision / plans:** None. **Open with:** Clay and Pete: corners.
- **Notes:** "who had taken her shoulders on a shore in the dark" (Ep 16 `p3/08:211-216`; ruling 90 note 7).

### Shin Fisher — as of Ep 20 / Scene 4 (at the Bunker door, having opened it on Clay's word)

- **Location:** The Captive Mind's Bunker at Flat Rock: "Shin opened it" (`p3/26:37-39`). Not at his father's burial on the page (kinship untouched, ruling 71).
- **Emotional state:** None said ("as a host reports a house", `p3/26:31-32`). **Physical state:** Unhurt.
- **Knowledge update:** On the page: the Bunker's eleven released. **Pending decision / plans:** None.
- **Open with:** Clay: "I nodded." (Wednesday's report); Evan Stone.
- **Notes:** Mr. Fisher is his father only in the Board's order, not stated; ruling 71.

### Evan Stone — as of Ep 20 / Scene 4 (behind Clay with Shin at the Bunker's door)

- **Location:** "Evan and Shin behind me" going down into the stone at Flat Rock (`p3/26:37-39`); earlier in the flotilla ("Evan's"); not at the slope on the page by name. Not placed after.
- **Emotional state:** None said. **Physical state:** Unhurt. **Knowledge update:** None.
- **Pending decision / plans:** None. **Open with:** Clay: "Evan" at the grave only as the one Clay said no to on Dec 15 (`p3/23:141`).

### Ron Zanaty — as of Ep 20 / Scene 3 (dead, in his hospital bed, sheet to the chin, face to the window, hair combed wrong)

- **Location:** The hospital, the far-end room of the corridor (`p3/25:39-49`); the bed with a cup on the table beside it (`p3/25:131-133`). Killed about four by a woman in white with a tray (`p3/25:57-58`).
- **Emotional state:** None (dead); in Clay's reading "the one who heard you" (`p3/25:190-200`). **Physical state:** "A sheet to his chin, which somebody had done ... His eyes shut. His hair wrong, combed by someone who had not known how he wore it." (`p3/25:74-78`) No wound, no method on the page.
- **Knowledge update:** None (dead).
- **Pending decision:** Burial on "the twenty-second" (Clay's inference, ruling 87). **Plans:** None.
- **Open with:** Clay: the earphones put down and taken up; "I had something." Fake: "He asked for you. Every day."
- **Notes:** Earphones are with Clay (K-1220-46 to -48). FS-56; FS-118; FS-123.

### Fake Wittle — as of Ep 20 / Scene 3 (propped in his hospital bed, hand on Clay's wrist, "Then carry me.")

- **Location:** The hospital, the room first on the corridor, Matt in its door (`p3/25:143-148`).
- **Emotional state:** "Where's my —" and the face that "get out of the way of what was behind it" (`p3/25:154-156`); "I'm not missing the Walk for a hole." (`p3/25:169-170`); "Then carry me." (`p3/25:174`).
- **Physical state:** "Propped, grey, thinner, with a shape under the sheet on the right side that was not the shape of him" (`p3/25:148-149`); "ten days from a bullet, with his father in the ground" (`p3/25:175-177`); reaches "across six feet of hospital air" (`p3/25:150-151`).
- **Knowledge update:** On the page: Ron dead (by his speech, past tense); heard Ron "down the corridor, the doors open" (`p3/25:158-160`).
- **Pending decision:** The Walk, carried. **Plans:** "Tomorrow. Take me tomorrow." (`p3/25:169`).
- **Open with:** Clay: holds his wrist; Clay says yes. Matt: in the door.
- **Notes:** Quirks: stands too close (reaches six feet from a bed); "Where's my —". FS-55.

### Simone Westgrey — as of Ep 20 / Scene 1 (dead, buried in the first box, the Board's ground)

- **Location:** The first box at the front of the crescent; the earth went in (`p3/23:130-185`).
- **Emotional state / physical state:** None; "She did not weigh anything." (`p3/23:178`). **Knowledge update:** None.
- **Pending decision / plans:** None. **Open with:** Clay, Sophie, Pete, Rachel, Kennedy, Matt: the roster at the grave; Hark: "She was new at this."
- **Notes:** FS-89; "her voice in his mouth" (`p3/23:228-233`).

### Mr. Fisher — as of Ep 20 / Scene 1 (dead, buried in the second box)

- **Location:** The second box; Mr. Taylor beside it (`p3/23:115-117`). **Emotional state / physical state:** None. **Knowledge update:** None.
- **Pending decision / plans:** None. **Open with:** Mr. Bruce reads his name second.
- **Notes:** "who had read on Sunday with Mr. Votolato at his shoulder" (`p3/23:109-110`); "Tuesday, under my window" (`p3/23:97`).

### Willason Pinker — as of Ep 20 / Scene 1 (dead, buried in the third box)

- **Location:** The third box, "at the third cut" the Pinker line (`p3/23:102-104`); his brother Juztin carried Simone's corner "in the next box" (`p3/23:174-176`). The boathouse slip where he lay is "washed down, by somebody" (`p3/24:96-97`).
- **Emotional state / physical state:** None. **Knowledge update:** None. **Pending decision / plans:** None.
- **Open with:** Page, Juztin, Tinanthony, Billy Pond: the line.
- **Notes:** Named third by the Board and second dead by Clay's count (`p3/23:99-100`; Ep 17 `p3/12:112-156`). FS-105; FS-97.

### Walk-ons — as of Ep 20

- **Location / notes:** **The thousand** on the slope in dark coats (`p3/23:70-72`, `p3/23:134`), who do not look at Hark, leave a yard of grass on both sides of the Pinker line, and "went down to the boats in the long slow way a crowd goes" (`p3/23:319-321`). **The Board's men** on a scaffold at the Park's water gate (`p3/24:18-21`); **the men on the docks** hanging lanterns and line; **the people wiping brass** on the boats (`p3/24:13-23`); **the Board's or the Trust's men** boarding Clay's cove windows, on his balcony ladder, carrying the chair under a sheet (`p3/24:76-81`). **The nurse** (the woman in white at the end of the corridor), "a face that had already decided not to tell anyone anything" (`p3/25:44-47`); her word that "a woman in white went in with a tray at four" (`p3/25:57-58`). **The woman in white with the tray**, unseen by the page's people but the nurse; "nobody knows her now" (`p3/25:57-58`). **The eleven under-sixteens** in the Bunker, "Eleven faces in lamp light turned up a stair at once" (`p3/26:41-48`). **The Flat Rock lit for a party**, the stair, Tinanthony (`p3/26:41-48`). **The flotilla**: farm boats, Pinker hulls, "Dash's six and Evan's" (`p3/23:45-47`).
- **Not placed:** the woman in white after four; the Board's men after the water gate; the eleven after "Go home"; where the Fon Brun is the night of Dec 20 (not placed after Flat Rock); the grey runabout after the Fairway; Matt's boat after the hospital.

### Mentioned only: Lamar Artare, Whitney Taylor, Mrs. Smith, Mr. Votolato, Bishop, Clay's mother, father and great-grandfather, Dash, Joel

- **Lamar Artare:** addressed ("You went to that meeting, Lamar", `p3/24:54-57`); "a girl I had loved for three years" (`p3/23:140-141`); "a week to the day after a girl fell on my mother's floor" (`p3/26:156-157`); "the thing going up on the docks was hers" (`p3/24:64-65`). Alive canon-side; never on the page. **Whitney Taylor:** "Whitney made coffee for forty people the day after Mrs. Smith" (`p3/24:136-137`); "the way she had put her hand flat on Whitney's stone" (`p3/26:165-167`); "He loved a girl from a corner for four years" (`p3/25:195`). **Mrs. Smith:** the thermoses (`p3/24:137`). **Mr. Votolato:** "Mr. Fisher ... had read on Sunday with Mr. Votolato at his shoulder" (`p3/23:109-110`); no word of his death or body. **Bishop:** "it frightened him more than Bishop had" (`p3/26:211`); "the man in your mother's chair" (Hark, `p3/23:272`). **Clay's mother:** "my mother's front room", "my mother's chair", "my mother's bench" (`p3/24:87`, `p3/24:87-89`). **Clay's father:** "my father's boots" (`p3/26:259`). **Clay's great-grandfather:** the 1908 rail (`p3/24:79`). **Dash:** "Dash's six" (`p3/23:46`). **Joel:** addressed in every scene.
- **Not on the page and not mentioned:** Oasii, Huron, Ben Lee, Neko, Matt Aurthur, Graham Canova, Roytoy, Kango and Kongo (as persons; "the twins' lamps", `p3/26:28`), Dev, Mrs. Votolato, Ron's mother, Illene, Laila, Andrew Copeland, Vance, the Board's other members.

## Ep 21 — Sat Dec 21 and Sun Dec 22 (end of the series; last scene 30-dec-22-the-dock; coda 31-dec-22-the-library)

Ep 14 (Sat Dec 14) is folded above; its fold sits before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/27` to `p3/31`: `27-dec-21-the-porch.md`, `28-dec-21-park-walk.md`, `29-dec-21-the-door.md`, `30-dec-22-the-dock.md`, `31-dec-22-the-library.md`; `p3/27` here is Ep 21's cold open); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #88 reopen (ruling 93), the finale-lane pass (ruling 97 (a)-(c)), the #119 read-through (ruling 96; review #126), the riders (ruling 98), #129 (ruling 100 (7)-(8)) and the freeze (ruling 102). Nine CANON? comments remain in the files (`p3/27:142`, `:230`, `:274`, `:314`; `p3/28:70`, `:166`, `:210`; `p3/29:90`, `:173`), accepted under ruling 98 (7) (Q247); no ECHO marker remains. Each character as of their last scene in the episode, on-page only; nothing is projected past the last page ("Goodnight, Joel. / Thank you for reading it.", `p3/30:329-331`). **Opens on the Ep 20 end state: match** (K-1221-00): Clay in Sophie's low bed above South Cove, her back against his chest, the coat with the earphones on the chair (`p3/26:254-295`; `p3/27:17-67`), with the one correction: the chalk wall was washed on Dec 16, Clay's Ep 20 "chalk" is his wrong page (`p3/27:25-47`). **End of Dec 21 (night):** Clay and Sophie on the Captive Mind's slip at Flat Rock, the second door open behind them, she humming, "Okay." / "Okay." (`p3/29:264-279`); the Fon Brun tied at the slip (`p3/29:15-17`); the library open; Fake, Pete, Rachel, Kennedy, Matt, Page and Billy Pond at the Park's water gate when Clay and Sophie left ("Boats", `p3/28:249-254`); where each sleeps that night: not on the page; the Park's lanterns still lit across the water (`p3/29:267-269`). **End of Dec 22:** on Clay's dock at the fire, nine, after the clubs. On the page in person: Clay, Sophie, Pete, Rachel, Kennedy, Matt Smith, Fake Wittle, Page Pinker, Billy Pond, Eve Laswell (Dec 21, the Board's dock), Mr. Bruce (his dock Dec 21; reads at the burial Dec 22), Mr. Taylor (Dec 21, the Walk), Ron Zanaty (buried Dec 22), and in the coda an unnamed student. Thirteen named characters carry state (the twelve living and Ron, buried); the unnamed are blocked (the student; the nurse and the Walk-ons); one "Mentioned only" block follows (sixteen blocks in all). Recorded as shown, not as the spine plans or the sheet infers. Hark, Eve (Dec 22), Juztin, Tinanthony, Evan Stone, Shin Fisher, Oasii, Huron, Ben Lee, Neko, Matt Aurthur, Dash (as a person), Mrs. Votolato, Ron's mother, Lamar and Andrew are not on the page in person.

### Clay Brun — as of Ep 21 / Scene 4 (on the bench beside Sophie at the fire on his own dock, Pete with the stick, after hitting his ball and hearing the splash; written from "this desk", November 2003)

- **Location:** His great-grandfather's dock at the south end of the Brun property, on the bench beside Sophie, the fire going (`p3/30:30-44`, `p3/30:93`, `p3/30:321-327`); earlier Dec 22: the slope at ten (`p3/30:12-23`), the Fon Brun to the dock with Fake in the cabin door (`p3/30:48-52`); Dec 21: Sophie's room, the porch and loveseat (`p3/27:17-381`), the hospital's side door and corridor (`p3/28:19-28`), the Limerock and the Park Walk (`p3/28:44-257`), the Captive Mind's slip, hall, corridor, first door, chamber, second face and the library "an hour" (`p3/29:15-279`). The night of Dec 21 to the slope: not on the page. Writing vantage: "this desk", November 2003 (`p3/30:18-19`, `p3/30:325-326`).
- **Emotional state:** "plain and finished" (the sheet's register); "I did not ask the things I did not ask" (`p3/27:334`); "the knowing has not made me want the word" (`p3/27:366-367`); anger at Lamar become "a fact about a room I had been in" (`p3/27:263-265`); "I was wrong by a preposition" (`p3/29:244`); "I was not the thing being kept ... We were the *keeping*" (`p3/29:253-254`); glad of the smell back (`p3/29:269-272`); "Okay." (`p3/29:277`); "I loved her ... leaving it on the dock" (`p3/30:169-171`); "for the first time on these pages I did not do anything with them [the numbers]" (`p3/30:100-101`); "Paradise held, brother. I was there." (`p3/30:317`); "I would rather leave myself sitting in it than describe it" (`p3/30:326-327`).
- **Physical state:** Father's boots (the stance, `p3/30:271-272`; the stone "under our boots", `p3/29:265`); a scar on the left hand from a cleat at nine (`p3/27:234-236`); the ring on its chain, warm, moved at the second face (`p3/29:117`, `p3/29:143`); the coat is at her house "on a chair on a mountain" (`p3/30:17-18`; what he wears Dec 22: not said); sniffing throughout (`p3/27:62-65`; `p3/28:20-22`; `p3/29:40-47`, `p3/29:197-202`, `p3/29:269-272`). No injury stated; he carried Ron's corner (`p3/30:15-18`); he hit the ball in his father's stance and heard it (`p3/30:271-282`).
- **Knowledge update:** see ledgers/knowledge.md, K-1221-00 to K-1221-54 and K-1222-00 to K-1222-17. New (Dec 21): who he is (the boy, Andrew's line, Bishop "the one who wasn't chosen"); what Melancholia was; that Lamar was sent for Sophie and found him first; Howl; that the second door opens for the two; the library; Howl's mark; "Clay Brun". New (Dec 22): nothing as fact; the stories of the dead; his splash. Not known: that Lamar lives; where Melancholia was; what ended it; the train; the stone; the first man's name; who asked him to write; the plate's word as text; the coda.
- **Pending decision:** The VOTOLATO box, never opened ("I do not know why", `p3/30:286-290`); the question of "the two people he trusted" (`p3/27:45-349`); none stated after the dock.
- **Plans:** None stated on the page; "I am going to stop now" (`p3/30:321`).
- **Open with:** Sophie: "You read it." / "There's nothing on it." / "Clay Brun." / "Okay." / "Okay."; Fake: "You came." / "I said I would."; Pete: "You're late, Mr. President." / "I walked back the long way." / "Of course you did."; Rachel: "I'm telling you anyway."; Matt, Kennedy: the hospital door, the hand on the knee.
- **Notes:** Nose beats: the room (slate, wool, her hair, the burnt-sweet, `p3/27:62-65`); the hospital corridor "through my nose at the side door and did not stop for it" (`p3/28:20-22`); the corridor stone "an inch off, and it smelled of nothing" (`p3/29:40-47`); the library air "dry, and paper, and stone ... the inside of a church, and no iron" (`p3/29:197-202`); the slip "iron under everything" (`p3/29:269-271`). Counts: the stops not numbered (`p3/27:97-104`); the lanterns counted, number withheld (`p3/28:156-161`); the bell 5-8-13 (`p3/28:185-188`); the Walk's count (`p3/28:111-127`); the last count, nine (`p3/30:72-101`). Looks at his hands (`p3/27:233-237`). Cusses: none in the five files (grep). Scenes open "Joel." (`p3/27:9`; `p3/28:7 [cut in voice pass; device only]`; `p3/29:171`; `p3/30:9`) and close "Goodnight, brother. The Walk is next ..." (`p3/27:383-385`), "... The door is next ... I took them out." (`p3/28:254-256`), "... Sunday is the dock." (`p3/29:281`), "Goodnight, Joel. / Thank you for reading it." (`p3/30:329-331`). Flags drawn: "(Flag: nothing. I have put the last flag on the last space. There is no space.)" (`p3/27:362-363 [cut in voice pass; device only]`); "(Flag: nothing. There is nothing to flag. I heard the splash.)" (`p3/30:282`). Vantage: "eleven months" (`p3/27:12`; `p3/29:241`; `p3/30:282-289`; `p3/30:325-326`).

### Sophie Laswell — as of Ep 21 / Scene 4 (on the bench beside Clay at the fire, buttoned to the chin, after hitting her ball and watching the ring go out)

- **Location:** The Brun dock bench at the fire (`p3/30:93`, `p3/30:321-323`); earlier Dec 22: among "the nine of us at the front" at Ron's burial by the dock's count (`p3/30:13`; she is not named at the grave); Dec 21 night: the Captive Mind's slip, hall, corridor, first door, chamber (hand flat on the machine), the second face, the library, the low shelf (`p3/29:15-279`); Dec 21 day: the porch and loveseat (`p3/27:71-381`), the Walk beside Clay (`p3/28:130-140`), the water gate (`p3/28:166-170`).
- **Emotional state:** "I'm telling you everything of mine this morning. I'm keeping one thing and it isn't mine to keep." (`p3/27:188-191`); "I've never tried. I didn't want to know." (`p3/29:124`); the nothing "on purpose" (`p3/29:124-132`); "Yes." (`p3/29:46`); "Now." (`p3/28:245`); "Okay." (`p3/29:278`); humming (`p3/29:274`; `p3/30:241-243`: "She did not know she was doing it").
- **Physical state:** A buttoned coat (`p3/27:357-359`; `p3/30:250-251`); her own chain at her throat, hand flat on it through the coat when the ring moved (`p3/29:143-145`); the blanket over her knees on the loveseat (`p3/27:81-82`, `p3/27:357`); hair: not stated; wrists: not mentioned on Dec 21-22 (wrapped under the sleeves Dec 20, Ep 20 `p3/23:52-53`); she lights "the thing she lights" (`p3/27:82-84`); no injury stated.
- **Knowledge update:** On the page: she told Clay everything of hers but one thing; she learned the second door opens (she had never tried); the library; the machine ("I came out of this one"); she says the mark is Howl's and means "something like *still here*". Writer-side: the rest of what she is and what Eve is.
- **Pending decision / plans:** None stated; "the rest is hers to tell" (Eve, `p3/27:188-189`); what is on the low shelf is hers (`p3/29:230-231`).
- **Open with:** Clay: "What's my name." / "Clay Brun ... The rest is where you've been." Eve: gave the Fon Brun a nod from the Board's dock (the page shows no reply, `p3/28:77-79`). Hark: not on the page.
- **Notes:** Quirks: checks a button that is done (`p3/27:252-253`; `p3/30:250-251`); the eye smile, "gone before it comes" (`p3/27:377`); the whole beat at the wall, "the half-beat is gone" (`p3/27:90-93`; `p3/28:166-170`); the long look (`p3/27:315`); the short look at the Snyder dock (`p3/28:138-140`); hand flat (`p3/29:80-85`, `p3/29:225-227`); hums Howl's tune (`p3/29:274`; `p3/30:241`); "Okay"; sits at the fire bench "where she had never sat" (`p3/30:93`; Q251 item 1); the Park does not see her (`p3/28:130-140`). FS-26; FS-28; FS-32; FS-88; FS-96; FS-114; FS-128.

### Pete Mart — as of Ep 21 / Scene 4 (at the fire with the stick, "Still here," the club across the bucket, "Load up.")

- **Location:** The Brun dock, on the bench at the fire (`p3/30:75`); earlier Dec 22: one of Ron's four bearers (`p3/30:15`); Dec 21: at the front of the Walk (`p3/28:114-115`), "Boats" at the water gate (`p3/28:249-250`).
- **Emotional state:** "the old Pete was in it for the length of three lines, and I did not wait to see if he stayed" (`p3/30:65-66`); "Still here" at the wall (`p3/28:224-225`) and at the dock (`p3/30:65`); "He'll do." (`p3/30:221`); "She was new at this" in Simone's voice, "a thing you do when you have carried someone" (`p3/30:124-128`).
- **Physical state:** The stick back in his hand (it lay on the bench Dec 1-15; Ep 20 `p3/24:105-107`); Rachel's two fingers on his shoulder (`p3/28:96-97`, `p3/28:114-116`); no injury stated; carried Fake up the dock steps (`p3/28:120-122`) and wheeled him to the end (`p3/30:223-224`).
- **Knowledge update:** On the page: none new; he is not told the telling (Ep 21 does not say). "Pete's number" is Clay's gloss (`p3/27:205`).
- **Pending decision / plans:** None stated.
- **Open with:** Clay: "You're late, Mr. President." Rachel: the fingers. Fake: carried.
- **Notes:** Quirks: the stick; "Still here"; "Boats"; "Of course you did"; "Alright. Who's hit the school?"; "Rule is"; "Load up" (`p3/30:195-201`, `p3/30:195-199`). Pete's father's seven-iron (Ep 6 `22:140-153`). FS-34; FS-91; FS-102.

### Rachel Snyder — as of Ep 21 / Scene 4 (walking the dock's perimeter, not once looking up the Limerock)

- **Location:** The Brun dock, "walking the perimeter with her arms crossed" (`p3/30:75-77`); earlier Dec 22: at Ron's burial among the nine (`p3/30:75`); Dec 21: the Walk, two fingers on Pete's shoulder (`p3/28:96-97`), the water gate.
- **Emotional state:** "I'm telling you anyway." (`p3/28:101`); "One each." (`p3/28:101`); "did not cry at any of it. She had said she would not." (`p3/28:227-228`); started the stories: "I could have killed him" of Arcadia's cat engine (`p3/30:107-116`); hit three, fast, did not watch (`p3/30:114-116`).
- **Physical state:** Two fingers on Pete's shoulder (touched Clay's for one pass, `p3/30:173-176`); walks, cannot sit; no injury stated.
- **Knowledge update:** On the page: she knows the Walk's theme (the four words) and keeps them (`p3/28:96-104`); Ep 21 does not say she is told Sophie's telling.
- **Pending decision / plans:** None stated.
- **Open with:** Clay: the four words withheld; the touch. Pete: the fingers.
- **Notes:** Quirks: walks; says the hard thing plainly; "stopped walking, which she does not do" for a breath (`p3/28:229-230`; Ep 17 `p3/11:53-54`; ruling 93); "Arcadia built that engine out of two dead ones" (`p3/30:110-113`; Q251 item 8: new fact about the cat's engine, not a conflict). FS-64; FS-91; FS-131.

### Kennedy Votolato — as of Ep 21 / Scene 4 (on the dock's boards beside Matt, boots over the water, hair in her mouth, her hand flat on his knee)

- **Location:** The Brun dock's end, beside Matt (`p3/30:78-82`); earlier Dec 22: the fourth corner of Ron's box (`p3/30:15-17`); Dec 21: "a yard off Matt" on the Walk, eyes toward Panorama Cove (`p3/28:116-118`); at the wall: "Okay" (`p3/28:232-235`).
- **Emotional state:** "said nothing then or after" at the burial (`p3/30:16-17`); "Okay," the Snyder word, to the wall (`p3/28:234`); "Absolutely not." (`p3/30:211`); no story, the silence "the loudest thing on my dock" (`p3/30:143-147`).
- **Physical state:** "the front of her hair in her mouth" (`p3/30:80`; `p3/28:116`); her hand "came out of her lap and went flat on [Matt's] knee and stayed" (`p3/30:120-122`); no injury stated; her weapon: not on the page.
- **Knowledge update:** On the page: none new.
- **Pending decision / plans:** None stated; "did not look up the Limerock toward Panorama Cove once all afternoon" (`p3/30:146-147`).
- **Open with:** Matt: "a foot off her and not a yard, the first time since the seventeenth" (`p3/30:80-82`); Clay: nobody asks her.
- **Notes:** Quirks: hair in mouth (the return, ruling 93 N1; Ep 17 `p3/12:225-229`); eyes to Panorama Cove; "Okay"; "Absolutely not"; carries a corner. Kennedy's father is not mentioned on the page Dec 21-22 (Q245 item 8). FS-06; FS-102; FS-110.

### Matt Smith — as of Ep 21 / Scene 4 (at the end of the dock in shorts, Kennedy's hand on his knee)

- **Location:** The end of the Brun dock beside Kennedy (`p3/30:77-82`); earlier Dec 22: one of Ron's bearers (`p3/30:15`) and, by the sentence "behind me in the grey runabout" (`p3/30:49`), arriving behind the Fon Brun; Dec 21: in "his own hull behind me as far as the hospital" (`p3/28:19-21`), then on the Walk, bare-headed with the chair (`p3/28:19-20`).
- **Emotional state:** "My mother put a thermos in my hands every morning of my life and I never once drank it." (`p3/30:118-119`); "nothing on his face for the second time in my sight, ... and his face came back" (`p3/30:120-122`); "clean and bored" at the clubs (`p3/30:120-121`).
- **Physical state:** Shorts in December, "the cold coming off the water onto his bare legs and not touching him" (`p3/30:77-78`); bare-headed (`p3/28:117`); the grey runabout; no injury stated; he put Fake's blanket back (`p3/28:38-42`).
- **Knowledge update:** On the page: none new.
- **Pending decision / plans:** None stated.
- **Open with:** Kennedy; Fake: his wrist taken (`p3/28:34-36`); Clay.
- **Notes:** Quirks: no coat; nothing on his face; "ties off badly" (Ep 20); he put the blanket back "without a word" (`p3/28:39-40`). Matt's mother is Mrs. Smith (dead Dec 10; Ep 10); the thermos is her. FS-130.

### Fake Wittle — as of Ep 21 / Scene 4 (in the hospital's wheeled chair at the dock's iron basket, the club across his knees, the towel in the canal)

- **Location:** The end of the Brun dock at the basket (`p3/30:90`, `p3/30:223-231`); earlier Dec 22: at the burial "in his chair at the edge of the grass with the arm that works over his eyes" (`p3/30:15`); Dec 21: the hospital's side door at noon, dressed in a wheeled chair (`p3/28:24-32`), the Fon Brun's cabin door, the Walk carried up every dock step (`p3/28:120-124`). Where he slept Dec 21 and where he goes after Dec 22: not on the page.
- **Emotional state:** "You came." (`p3/28:30`); "You say a lot of things, Mr. President." (`p3/28:34`); "Well." at the blanket in the canal (`p3/28:34-49`); "I'm not telling it to make you feel anything. It's the one I've got." (`p3/30:137-138`); "his face doing the thing it had done in the hospital, getting out of the way of what was behind it" (`p3/30:230-231`).
- **Physical state:** "A boy with a hole in his right side ... his face the color of the sheet, grinning" (`p3/28:24-28`); reaches for every person and gets most by the wrist, six feet (`p3/28:24-36`, `p3/28:24-26`); held a Pinker's wrist for forty yards (`p3/28:24-25`), Billy Pond's (`p3/28:237`); does not reach once (`p3/30:135-136`); the left-hand arm "that works" (`p3/30:15`); lost the hospital blanket twice (`p3/28:38-49`) and the boathouse towel (`p3/30:90-91`, `p3/30:229`).
- **Knowledge update:** On the page: none new.
- **Pending decision / plans:** None stated; "Take me tomorrow" is paid.
- **Open with:** Clay: "You came." / "I said I would."; "I know." / "Okay." (`p3/30:139-141`); Matt, Pete, Billy.
- **Notes:** Quirks: stands too close (reaches six feet); "Where's my —" (`p3/28:36`); loses things; does not reach, once. FS-55; FS-130.

### Page Pinker — as of Ep 21 / Scene 4 (on the dock bench across the fire from Pete, her sling, Billy Pond beside her)

- **Location:** The Brun dock bench, "across the fire from Pete" (`p3/30:84-89`); earlier Dec 22: at the burial by the nine count (`p3/30:13`); Dec 21: at the back of the Walk, the Pinkers' line moving when she moved (`p3/28:126-128`).
- **Emotional state:** "Willason laid this fire on the fifteenth. Badly." (`p3/30:130-132`); "Nothing else about her brother, and Billy did not touch her, and that was a Pinker's story." (`p3/30:131-132`).
- **Physical state:** Her sling (right hand; Ep 20 `p3/23:122-124`); hand in her coat (`p3/30:130`); hit one-handed in her left, feet set like a Pinker, "low and flat and far" (`p3/30:217-219`); no injury beyond.
- **Knowledge update:** On the page: none new; she hears "Who's hit the school?" and "Rule is" for the first time (`p3/30:195-201`).
- **Pending decision / plans:** None stated.
- **Open with:** Billy Pond: "Water" ("He'll do."); Pete: across the fire.
- **Notes:** Quirks: hand in coat; does not sit (she sits, first time on the dock bench, `p3/30:84-87`); feet set like a Pinker. FS-105; FS-97; FS-102.

### Billy Pond — as of Ep 21 / Scene 4 (beside Page on the bench; "Water," before Pete could)

- **Location:** The Brun dock bench beside Page (`p3/30:87-88`); Dec 21: "one step behind her, not touching her" on the Walk (`p3/28:126-128`); his wrist held by Fake (`p3/28:126`).
- **Emotional state:** "hit one badly and watched it the whole way and said, 'Water,' before Pete could" (`p3/30:219-221`); Pete: "He'll do."
- **Physical state:** Not stated; no injury.
- **Knowledge update / pending decision / plans:** None on the page.
- **Open with:** Page; Fake: wrist held (`p3/28:237`).
- **Notes:** FS-105; "Water" is Lamar's call (Ep 6 `22:209`). Billy "did not touch her" (`p3/30:131-132`).

### Eve Laswell — as of Ep 21 / Scene 2 (on the Board's dock below the mansion, hands in her coat, a small nod at the Fon Brun)

- **Location:** The Board's dock "below the mansion" on the Limerock, Dec 21 (`p3/28:77-79`). Not on the page Dec 22.
- **Emotional state:** Not stated; "a nod coming up the water, small, the way you nod at a hull you know" (`p3/28:78-79`).
- **Physical state:** Hands in her coat (`p3/28:78`); no injury stated.
- **Knowledge update / pending decision / plans:** None on the page. Sophie: "Eve is my aunt ... a great many things ... the rest is hers to tell you" (`p3/27:186-191`).
- **Open with:** Clay, Sophie: the nod (the page gives no reply).
- **Notes:** The one on-page Eve beat of the episode; "the mansion" has no earlier antecedent (Q251 item 9). FS-30; FS-100; FS-106.

### Mr. Bruce — as of Ep 21 / Scene 4 (at the burying ground after reading the one name)

- **Location:** Dec 21: "on his own dock with his hat on" (`p3/28:76-77`); Dec 22: at the burial, reads "the one name" (`p3/30:13-15`).
- **Emotional state / physical state:** Hat on (`p3/28:76-77`; he took it off to read and put it back on, Ep 20 `p3/23:109-112`: not repeated Dec 22). **Knowledge update / pending decision / plans:** None.
- **Notes:** FS-90; Ep 20 `p3/23`.

### Mr. Taylor — as of Ep 21 / Scene 2 (at the Walk, "without his shotgun for the second day")

- **Location:** On the Walk, Dec 21 (`p3/28:76`). Not on the page Dec 22.
- **Notes:** "for the second day" follows Ep 20 `p3/23:115-117`. **Emotional state / physical state / knowledge update / pending decision / plans:** None stated.

### Ron Zanaty — as of Ep 21 / Scene 4 (dead, buried at ten on Sunday in the fourth cut)

- **Location:** The fourth cut at the end of the row, inside the wall that is not *the* wall; the cloth off (`p3/30:12-15`); his earphones are "in the drawer of this desk", not in the box (`p3/30:17-20`).
- **Emotional state / physical state / knowledge update / pending decision / plans:** None (dead). Fake's story: "He asked the nurse was Clay in the building. Every day." (`p3/30:134-137`).
- **Open with:** Mr. Bruce reads "the one name"; Clay, Pete, Matt, Kennedy carry.
- **Notes:** FS-56; FS-82; FS-118; FS-123. Burial per ruling 87.

### Walk-ons — as of Ep 21

- **Location / notes:** **The nurse** at the hospital, "watching from the door with her face" (`p3/28:44-45`), the one who found the chair ("the woman in white", `p3/28:25-26`; the phrase Ep 20 gives the unnamed tray woman, `p3/25:57`). **The thousand**: Flat Rock, the Hill, Tuxedo's men "checking nothing", farm boats three deep, the Pinkers' line on the bank, the docks' people (`p3/28:26-34`); "every eye going past the small girl" (`p3/28:134-137`). **The Pinker on the scaffold** who set a lantern (`p3/28:154-155`). **Every boat on the lake**, "Dash's six and the Smiths' pontoon and a hundred I did not know" (`p3/28:195-197`). **The bell's ringers** (not seen). **The Board's men** on the scaffold Friday (`p3/28:195-197`).
- **Not placed:** who rang the bell; where the nurse's chair came from; the Board's men after the water gate; Mr. Fisher's seat (dead).

### The student — as of Ep 21 / Coda (on the floor of the room, back against the shelves, the last page read, the volume set down)

- **Location:** "A room cut into a mountain, and the light in it grey ... Shelves ... A long table with maps under glass. A low shelf on the right as you come in, with one word on a plate." (`p3/31:11-16`); "on the floor with their back against the shelves and a worn volume open on their lap" (`p3/31:18-19`).
- **Emotional / physical / knowledge / pending / plans:** "The student does not move for a while" (`p3/31:20-21`); breathes out (`p3/31:20`); "A Laurel Park coat, the collar up" (`p3/31:19-20`); reads *The Book of Coherence — Clay Brun*; the shelves hold *The Book of Entropy* (Artare), *The Book of the Eternal* (Hark), *The Book of Silence* (Laswell), *The Book of Return* (Mart) and others (`p3/31:19-46`). Unnamed, unaged, undated; no "I", no Joel; outside the journal (ruling 28).

### Mentioned only: Hark, Lamar Artare, Simone Westgrey, Arcadia Snyder, Whitney Taylor, Willason Pinker, Mrs. Smith, Aretha, Alicia, Howl, Andrew Copeland, Bishop, Clay's mother, father and great-grandfather, Pete's father, Evan, Dev, Joel

- **Hark:** "the old man" (`p3/27:276`, `p3/28:82-84`); "The second man was Hark." (`p3/27:216`); "I did not look for the old man at the gate" (`p3/28:82`); a book in the coda (`p3/31:34`). Not in person. **Lamar Artare:** "the girl who slept against my chest for three years" (`p3/27:260-262`); "She was sent for me" (`p3/27:251`); "a girl who had come up my water to hunt" (`p3/28:104-105`); "She hit a golf ball off this dock in my father's stance" (`p3/30:163-165`); "she is in the ground on a slope inside the wall" (`p3/30:179-180`); *The Book of Entropy* — Artare (`p3/31:32`). **Simone Westgrey:** "Simone would have counted it" (`p3/30:72`); "She was new at this" (`p3/30:124`); "a girl I had carried forty feet twice" (`p3/28:160-161`). **Arcadia Snyder:** "Arcadia built that engine" (`p3/30:110`). **Whitney Taylor:** "Whitney's stone" (`p3/29:80`); "because Whitney was not there to go first" (`p3/30:207`). **Willason Pinker:** "Willason laid this fire" (`p3/30:130`). **Mrs. Smith:** the thermos (`p3/30:118-130`). **Aretha, Alicia:** "my mother, between them" (`p3/27:173-176`). **Howl:** "the woman called Howl" (`p3/27:273-276`, `p3/27:271-281`); "a dead woman" (`p3/29:274`). **Andrew Copeland:** "the line you're from" (`p3/27:290-293`). **Bishop:** "He sat in your mother's chair" (`p3/27:303`). **Clay's mother:** "my mother's table" (`p3/27:241-242`), "your mother's chair" (`p3/27:303`). **Clay's father:** "the way my father set his" (`p3/30:271-272`), "your father's room" (`p3/27:173-174`), "my father's lantern" (`p3/29:238`). **Clay's great-grandfather:** the 1908 dock (`p3/27:220`; `p3/30:31`, `p3/30:270`). **Pete's father:** the seven-iron "dead man's club" (`p3/30:270`). **Evan:** "Evan behind me" (`p3/29:64`). **Dev:** "Two girls had come into that house" (`p3/29:25`, unnamed). **Joel:** addressed in every scene.
- **Not on the page and not mentioned:** Oasii, Huron, Ben Lee, Neko, Matt Aurthur, Graham Canova, Roytoy, Kango and Kongo (as persons; "the twins" are mentioned once, `p3/29:56`), Juztin, Tinanthony, Shin Fisher, Mrs. Votolato, Mr. Votolato, Ron's mother, Illene, Laila, Vance, the Board's other members.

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
