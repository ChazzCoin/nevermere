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
