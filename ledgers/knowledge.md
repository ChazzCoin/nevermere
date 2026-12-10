# Knowledge

Who knows what, when. The single highest-leverage ledger for
mystery, conspiracy, ensemble, or serialized work. Most
continuity failures are knowledge-state errors: a character
acting on what they "should" know but haven't been shown
learning, or failing to act on what they DO know.

The `continuity-discipline.md` rule reads this file. The
`/knowledge-update` skill writes to it. The `continuity-checker`
agent audits prose against it.

---

## How to use

- **One section per secret / fact.** Each section is a
  per-character × per-time matrix.
- **Matrix rows = characters.** Matrix columns = time points
  (typically scenes, or units).
- **Cell = knowledge state.** Knows / doesn't know / believes
  false version / suspects.
- **Audience knowledge is a row.** The audience is a character
  in this ledger.
- **Update after every scene** (use `/knowledge-update`).

---

## Per-secret template

```
### Secret: <name / one-line summary>

**What it is:** <a sentence>
**Source / canonical location:** <bible/<file>.md if applicable>

| Character    | Knows? | Learned (when, how)        | Believes (if false version) | Notes |
|--------------|--------|----------------------------|------------------------------|-------|
| <Character>  | yes    | <Unit/Beat, source>        | —                            | <…>   |
| <Character>  | no     | —                          | <cover story they hold>      | <…>   |
| Audience     | yes    | <Unit/Beat>                | —                            | <…>   |
```

---

## Secrets

<!-- Add per-secret sections as the story develops. Common
     categories worth tracking:

     - Identity secrets (who someone really is)
     - Backstory secrets (what happened in the past)
     - Conspiracy secrets (what's actually going on)
     - Capability secrets (what someone can actually do)
     - Object secrets (what an object actually is or means)
     - Relationship secrets (who's actually allied / enemies /
       lovers / related)

     Don't pre-author secrets the story hasn't introduced.
-->

### Knowledge event IDs

Format `K-MMDD-NN`: day of the story, then order. `-00` is a state
the prose shows Clay already holding at the start of the day. Other
ledgers cite these IDs. Paths are `manuscript/part-1-whos-the-girl/`.

**Sun Dec 1 (Ep 1)**

- **K-1201-00** (prior state shown on the page). Clay: his parents are
  dead and buried a year and a half before the writing (`01:95`;
  `04:50-52`). He found them, the morning after the night they were
  killed (`01:19`, "the morning I found them"; added 2026-12-10 per
  review #13). The ring on its chain is the last thing they handed
  him, the night before ("just a Tuesday", `04:94-98`). Four killings
  on the water in the month before Dec 1, none named by the Board
  (`01:194-215`). Lamar pressed her forehead to his neck three or
  four times that week; he logged it and drew no line (`01:244-258`).
  Pete's founding legend: he had heard it nine times before
  (`02:208-210`).
- **K-1201-01** Dock, from Pete. Present: Clay, Lamar, Pete, Rachel,
  Matt, Kennedy. The legend of the five-thousand-year-old man: Nevermere
  is man-made and almost five thousand years old. Founding families
  claimed: Snyder, Stone, Zanaty, Wittle, Taylor. One man built the
  foundation and is said to be still on the water: "Hark". Records go
  back to the year 100. Quiet for about two hundred years, then one
  Gilded Age document credits "an old man named Hark". The steam
  engine was here early, "someone had to be hiding it"
  (`02:142-191`). Kennedy hears it as new (`02:115-121, 169-177`).
  Clay does not laugh this time (`02:212-214`).
- **K-1201-02** Dock, from Arcadia. Present: the six above. McWaters is
  dead. Water-wide curfew, signed by the Board. Arcadia "hears"
  Pinkerton Law is coming; a train load is due in Tuxedo in three to
  five days (`02:270-293`). Rachel asks twice whether he is serious
  (`02:280-286`).
- **K-1201-03** Dock, observed by Clay. Lamar looks at Clay, not at
  Arcadia, when the news lands. Nov-2003 Clay reads it as "not the
  face of a girl who had just heard new news" (`02:312-332`).
  December-2002 Clay draws nothing from it on the page; the reading
  is written in November.
- **K-1201-04** Dock, observed by Clay. Kennedy: "I have to be home
  before my parents notice I am gone." She does not look at Matt, and
  he does not look at her. Flagged as such in Nov 2003, with no
  inference drawn (`02:336-353`).
- **K-1201-05** Bedroom, from Clay to Lamar. Why he never wears the
  ring: putting it on would end "the middle of the sentence". No one
  else has been told (`04:94-119`). Lamar's answer: wait until he is
  ready (`04:127-132`).
- **K-1201-06** Bedroom, observed by Clay. Lamar's hand stops an inch
  above the ring and draws back. "I thought nothing of it that night"
  (`04:149-161`).

**Mon Dec 2 (Ep 2)**

- **K-1202-00** (prior state shown on the page). Clay: Lamar told him on
  Fri Nov 29 at the Rock Cafe about a Monday Junior Board meeting
  (`05:124-126`). He knows the name Van Buuren from "a thing I built";
  it lives "in exactly one place, and the place is mine" (`05:316-326`;
  the how withheld). Sophie Laswell is a senior and a friend; she asked
  him to meet her at Mondamin at five, which she had never done
  (`07:79-88`). Ron's earphones carry no music, since eighth grade;
  Clay has never told him he knows (`06:80-84`). Huron is from the
  Park, a year younger (`06:150`). The Machine has walked the tunnels
  under the Captive Mind for a hundred and seven years and never
  reached an end (`08:171-180`). The school monitors were "the
  furniture" to him until this day (`06:38-43`).
- **K-1202-01** Balcony, from Lamar. Present: Clay, Lamar. She has a
  Junior Board project meeting (Park Walk theme, Mrs. Taylor wants it by
  Thursday); "The Board's sending somebody by"; the Board "tell[s] us
  everything" (`05:113-137`).
- **K-1202-02** Clay's dock, observed. A Board launch drops Vance at
  7:52; "The Board does not send anyone anywhere before nine"
  (`05:162-172`, flagged).
- **K-1202-03** Fon Brun, from Vance. Present: Clay, Vance. Vance is the
  Board's liaison to him (`05:197-202`). The Board's list "for the
  water", with Vance's reasons: Arcadia (first with the news before the
  Board read it; back on the water in the fall; had the curfew before
  it was signed); Kennedy and her father (father off the water three
  nights, untraced at the fuel docks); Mrs. Zanaty (to the Board twice
  since October asking); Van Buuren ("three directions and no face",
  Flat Rock); and, after a hesitation and Clay's pressing, Lamar (her
  hours; three November departures from the Park after midnight; this
  morning's meeting not on the Junior Board calendar; on the water
  since fourteen with no "before") (`05:250-398`). Clay tells Vance
  "Never heard of him" of Van Buuren (`05:331`). He sets Lamar's name
  "on a shelf": neither believes nor disbelieves (`05:417-432`). Vance
  says he does not believe it (`05:405-406`).
- **K-1202-04** LPHS entrance, observed. Fourteen Board monitors, two to
  each of seven doors, the same as any Monday, the morning after the
  curfew (`06:34-61`, flagged).
- **K-1202-05** Hallway and stairs, observed. Nobody says *who*
  (`06:73-78`). A passing junior girl says the Machine rigs games
  (`06:106-112`).
- **K-1202-06** Chemistry, from Huron. Present: Clay, Huron, the class.
  "Mr. McWaters has been found dead in his home this morning"
  (`06:161`). McWaters has a son, Donnie, at the middle school
  (`06:182-188`). Clay's arithmetic: Arcadia and the Board had him dead
  before nine Sunday; his house found him Monday morning: "eleven
  hours", flagged, no answer drawn (`06:165-180`).
- **K-1202-07** PROJECTION booth, observed. Vance arrives without being
  called: followed, or knew where to go; Clay did not ask
  (`06:224-226`).
- **K-1202-08** Stadium wall, from Pete and Neko. Present: Clay, Pete,
  Matt, Fake, Billy, Neko, Page, Vance. Bridgewater's tackle, the Dawson
  kid, has a hidden knee; their coach is his uncle (`06:313-329`).
  Clay's inference, flagged "softly": the Board knows the way the
  Machine knows; "the Board is a Machine" (`06:339-346`).
- **K-1202-09** Brun house, observed. Empty, before a quarter to five (hour not given);
  Lamar's mug on the drainboard; no word of where she is
  (`07:17-25`).
- **K-1202-10** Cafe Mondamin, witnessed. An unnamed old woman, a
  Monday regular, says "Hark" to the slough four times, rising, then
  seizes and goes on breathing the word; a medical launch takes her
  "where they take everybody", a place Clay does not know
  (`07:94-183`). The name is no longer only Pete's legend
  (`07:125-132, 210-220`).
- **K-1202-11** Cafe Mondamin, from Sophie by text. *cant make it
  tonight. im sorry. another day. —S*. No reason (`07:190-199`).
- **K-1202-12** Basement Table, from the table. Present: Clay, Evan,
  Shin, Ben, Matt Aurthur, Graham. "Five weeks": one so far
  (`08:94-110`). Clay says the killer is "not from here"; Graham:
  "Or it's always been here." Clay has no answer (`08:117-142`).
- **K-1202-13** Vault corridor, from the lantern freshman, then
  witnessed. Present: Clay, the five Basement Table members above, five
  of Sunday's seven. The corridor has an end: a metal door, floor to
  ceiling and wall to wall, no handle, hinge or seam seen; the
  temperature of a hand; smells of iron like the Step and the Cup; a
  knock goes in and does not come back; six pushing do not open it
  (`08:155-265`). The air turns warm partway down, at a fixed place
  (`08:196-197, 280-282`). The ring is not mentioned.
- **K-1202-14** Clay's bedroom, observed. Lamar in real sleep. He does
  not ask, or think to ask, where she was since a quarter to eight
  (`08:291-297`).

### Secret: Lamar is ETA

**What it is:** Lamar Artare is an ETA infiltrator. She was among the
ETA agents who killed the Bruns.
**Source / canonical location:** `characters/lamar-artare.md`;
`characters/supporting.md:90-91`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes | before the story | — | Canon holder. On the page Dec 1 the only residue is the look at Clay (K-1201-03) and the hand over the ring (K-1201-06). |
| Clay | no | — | Girlfriend of three years (`04:32`) | Dec 1: he records both residues and reads neither. Must not half-know in Week 1 (audit § Knowledge-curve spoilers). |
| Pete, Rachel, Matt, Kennedy, Arcadia | not shown | — | — | The Dec 1 prose gives no on-page sign. Canon puts Arcadia's suspicion and Rachel's knowing later (`characters/supporting.md:8-12`; `characters/rachel-snyder.md` Drives). |
| Audience | suspects (flagged) | Ep 1, dock (`02:312-332`) and bedroom (`04:149-161`) | — | The Nov-2003 flags point at her without naming anything. |
| Clay (Ep 2) | no | — | — | Dec 2: the Board's list names her (K-1202-03); he shelves it, neither believing nor disbelieving. Not a half-knowing: no line is drawn (`05:417-438`). |
| Vance / the Board (Ep 2) | suspect | before Dec 2, Board sources unstated | — | On the list for her hours, three November departures, an off-calendar meeting, no "before" (`05:390-398`). Vance: "I don't believe it" (`05:405`). |
| Audience (Ep 2) | suspects (flagged) | Ep 2, Fon Brun | — | "I am less sure now" of her watching the boats "the way you watch rain" (`05:103-104`). |

### Secret: Hark is real and still on the water

**What it is:** The founding-legend man, Hark, is real, alive and present
in Nevermere.
**Source / canonical location:** `characters/hark.md`; `bible/mythology.md`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | no | — | Folk legend, heard ten times (K-1201-00, K-1201-01) | The first night he does not laugh at it (`02:212`). |
| Pete | no | — | Legend, "loose facts, some solid" (`02:142-147`) | The teller. |
| Kennedy | no | — | Hears it as new on Dec 1 (`02:115-121`) | — |
| Lamar, Rachel, Matt | not shown | — | — | Present; no reaction on the page. |
| Audience | name only | Ep 1, dock (`02:166`) | — | Name planted; nothing explained. |
| Clay (Ep 2) | no | — | The name exists outside the legend (K-1202-10) | "Not a suspect… not a legend… not a man. A sound" (`07:217-220`). Says it once aloud, alone (`07:227-230`). |
| The old woman at Mondamin | not shown | — | — | Says it at the water until it is all that is left of her (`07:110-169`). What she knows is not on the page. |
| Audience (Ep 2) | name only | Ep 2, Mondamin | — | Episode title *Oh Hark!*; still nothing explained. |

### Secret: the ring is the key

**What it is:** The Bruns' ring opens the Captive Mind vault door (and
the time machine).
**Source / canonical location:** `notes/inconsistencies.md § The ring`
(Closed)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | no | — | A keepsake. On the Step he calls it "the key to it all" as rhetoric (`04:77-81`) | — |
| Lamar | not shown | — | — | Her hand stops over it (K-1201-06). The spine reads this as her choosing not to take it (`plot/part-1-week-spine.md:128-131`); that reading is writer-side, not on the page. |
| Audience | no | — | — | Only the hand beat. |
| Clay (Ep 2) | no | — | — | Sees the door (K-1202-13); the ring is not mentioned on Dec 2 and the door is not connected to it. "Nobody builds a wall and calls it a door" (`08:259-260`). |
| Audience (Ep 2) | no | — | — | Iron at the Step, the Cup and the door, laid side by side, no line drawn (`08:234-237`). |

### Public fact: McWaters dead, curfew, Pinkerton Law

**What it is:** McWaters was killed Sun Dec 1 night. The Board has
signed a water-wide curfew. Pinkerton Law arrives by train in Tuxedo.
**Source / canonical location:** `notes/inconsistencies.md § McWaters`
(Closed); `bible/world.md:187-188`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Arcadia | yes | before he reaches the dock; source unstated | — | Says "I hear" of the Pinkertons (`02:292`). |
| Clay, Lamar, Pete, Rachel, Matt, Kennedy | yes | Dec 1, dock (K-1201-02) | — | Huron's Mon Dec 2 announcement at school comes after this. See open-questions § "McWaters: dock Sunday vs found Monday". |
| Audience | yes | Ep 1, dock | — | — |
| Clay (Ep 2) | yes, plus the official version | Dec 2, chemistry (K-1202-06) | — | "Found dead in his home this morning", eleven hours after the dock; flagged, unresolved (open-questions Q19). |
| Huron, the chemistry class, the school | yes | Dec 2 morning; Huron's source unstated | — | The hallway already had *Pinkerton* from the night before (`06:67-71`). |
| Donnie McWaters | not shown | — | — | Clay sends Huron to sit with him (`06:182-188`). |

### Secret: Van Buuren

**What it is:** Van Buuren is the operational alias inside Clay's Abyss;
Van Buuren is Hark.
**Source / canonical location:** `characters/supporting.md:46-49`;
`bible/factions.md:140-143`; `characters/hark.md:9`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | partly | before the story; "a thing I built" (K-1202-00) | — | Knows the name as his own; does not know Van Buuren is Hark (canon reveal Dec 13). The Abyss is not named on the page. Tells Vance "Never heard of him" (`05:331`). |
| Vance / the Board | name only | before Dec 2, "from three directions" | A suspect, "no face", Flat Rock (`05:333-335`) | How the Board has it is unexplained (sheet s1e02 open question 3). |
| Audience | name only | Ep 2, Fon Brun | — | Told Clay knows the name and that he is withholding how (`05:316-321`). |

### Secret: the Captive Mind door

**What it is:** a giant metal door at the end of the vault corridor under
the Captive Mind; the ring opens it.
**Source / canonical location:** `bible/captive-mind.md`;
`notes/inconsistencies.md § The ring` (Closed);
`plot/part-1-whos-the-girl.md:150-163`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The lantern freshman + four of Sunday's seven | the door exists | Dec 2, found it | — | Under Clay's silence order (`08:270-274`). |
| Clay, Evan, Shin, Ben, Matt Aurthur, Graham | the door exists | Dec 2 (K-1202-13) | "There's a mechanism" (Clay) / "no mechanism" (Evan) (`08:253-260`) | Same silence order. No one connects it to the ring. |
| Audience | the door exists | Ep 2 | — | "You are going to be in them a great deal later" (`08:167-169`). |

---

## Clay's knowledge curve, by date

The gate for parallel drafting (`files/R1-audit.md` § Recommended
order, item 6). It records what Clay knows by the **end** of each day.
**drafted** means the prose established it (cited by event ID).
**spine** means it is planned in `plot/part-1-week-spine.md` and
`plot/part-1-whos-the-girl.md`, not yet prose: a drafter reads it
as the target, and the fold replaces it with event IDs. "Must not know"
lists the traps from `files/R1-audit.md` § Knowledge-curve spoilers.
Weeks 2 and 3 are added when their spines land.

**Standing "must not know" for Week 1:** Lamar is ETA or killed
his parents. Sophie is the girl ETA hunts (until Sat Dec 7, when the
ball puts her name to "the girl"; see that day; bounded 2026-12-10 per
review #13). Mr. Panorama is Hark. Van
Buuren is Hark. He is Andrew Copeland's alternate self. Votolato is
ETA. Pete was taken by Andrew. Melancholia is the ark. The ring is the
key. Any Nov-2003 line implying Lamar lives.

### End of Sun Dec 1 (Ep 1): drafted

- Knows: K-1201-00 to K-1201-06. Parents dead (public story: a car
  accident, `plot/part-1-whos-the-girl.md:50-51`, not yet stated on the
  page). Four killed on the water in November, the Board silent.
  McWaters is the fifth; there is a curfew; Pinkertons are due in
  Tuxedo in 3-5 days. The Hark legend, as legend.
- Has seen and not read: Lamar's look at the dock; her hand over
  the ring; Kennedy's "before my parents notice".
- Does not know: who killed McWaters, or how. Who killed his parents.
  Note: canon has him knowing that people in uniforms lettered **ETA**
  killed them (`plot/part-1-whos-the-girl.md:24-25`). Ep 1 does not put
  that on the page.
  Ep 1 does put on the page that he found them (`01:19`), so he saw
  the scene; what he saw there is not stated.
- Not recorded on any day: when Clay first holds the question "who is
  the girl?" (`plot/overview.md:47`). Ep 1 does not raise it; the plot
  gives the answer on Dec 7 but not the day the question opens
  (open-questions Q24).

### End of Mon Dec 2 (Ep 2): drafted

- Knows: K-1202-00 to K-1202-14. The Board has a list of five for the
  killings and Lamar is last on it; he has shelved it, neither believing
  nor disbelieving (K-1202-03). The Board holds the name Van Buuren,
  which he knows as his own (K-1202-00, -03). McWaters "found dead in
  his home this morning", eleven hours after the dock news, flagged and
  unresolved (K-1202-06). Fourteen monitors unchanged (K-1202-04). The
  name "Hark" outside the legend, from a stranger (K-1202-10). Sophie
  cancelled without reason (K-1202-11). The Machine's tunnels end at a
  metal door that does not open (K-1202-13). "Not from here" against
  "always been here", both on the table (K-1202-12).
- Lamar's day: "project meeting" is all she told him (K-1202-01); he
  does not ask (K-1202-14).
- Held, on the page: the ring is not mentioned on Dec 2 and never tied
  to the door. Van Buuren is linked to no one. Hark is a sound and a
  legend's name. No line drawn between Lamar's name and her absence.
- Must not know (unchanged): that the ring opens the door; that Van
  Buuren is Hark; Lamar is ETA.
- Replaces the spine entry for Dec 2. Differences from the spine: none
  of substance; Clay's "not from here" position, which the plot puts on
  Dec 4, is already stated on Dec 2 (sheet s1e02 open question 4).

### End of Tue Dec 3 (Ep 3): spine

- Nothing new on the mysteries; the plot does not move
  (`part-1-week-spine.md:214`). Place knowledge: the dam where
  they first met, Melancholia Village, the Brun quarry, English Rock
  passage, the Red Hills and Hillside Manor (first home in Laurel
  Park, restored by the Bruns).
- Must not know: that Lamar is saying goodbye.

### End of Wed Dec 4 (Ep 4): spine

- Holds: an Abyss member's papers on Lamar and her family, **unread**,
  in his bag (`part-1-week-spine.md:269-270, 295-297`). At the
  Captive Mind the murders dominate. Clay's line is that no teenager
  has been killed yet, and he believes the killer is from outside the
  waters (`plot/part-1-whos-the-girl.md:205-208`).
- Must not know: anything in the papers.

### End of Thu Dec 5 (Ep 5): spine

- Learns, from the Board at Vestavia: the Pinkers take over martial
  law for Laurel Park, Flat Rock and the major three do the same, and
  a train full of soldiers is coming (`plot/part-1-whos-the-girl.md:224-229`;
  roster open, see open-questions Q6). First visit to Sophie's
  hilltop fortress (maroon window, *Enemies*, fire pit). They talk
  about why she has been out of school and who Mr. Panorama is
  (`:230-245`). He first feels "who Sophie actually is"
  (`part-1-week-spine.md:324`).
- No word from Lamar all day (`part-1-week-spine.md:308-309`).
- Must not know: that Sophie is the girl, or that Mr. Panorama is
  Hark. Sophie holds back (`part-1-week-spine.md:330-332`).

### End of Fri Dec 6 (Ep 6): spine

- Daytime Cafe Mondamin with Sophie; the Bridgewater win; Honey and
  the Pot; one quiet minute with Lamar, under-narrated
  (`part-1-week-spine.md:353-363, 390-393`).
- Must not know: Pete is gone. The gang does not notice until Tue
  Dec 10 (`notes/inconsistencies.md § Pete Mart's kidnapping`, Closed).

### End of Sat Dec 7 (Ep 7): spine

- Learns: a drunk's middle-school story at the Poinsettia Ball puts
  the name **Sophie Laswell** to "the girl", and Clay catches it
  (`part-1-week-spine.md:410-411`). At Dancing in the Dark the gang
  finds Arcadia's body, and Clay holds Rachel
  (`part-1-week-spine.md:413-416`).
- Must not know: who killed Arcadia (earliest Dec 11 or Dec 13,
  open-questions Q1). Pete is still unmissed.

---

## Open / unanchored knowledge events

<!-- Sometimes a character learns something but the writer hasn't
     yet decided which secret it points at. Log here as
     temporary; promote to a secret entry when the picture
     clears. -->

---

## See also

- `bible/mythology.md` — many secrets are mythology
- `bible/factions.md` — secrets often have faction-level holders
- `characters/` — character files note secrets they hold
- `ledgers/foreshadow.md` — how each secret gets planted before
  it's revealed
- `ledgers/negative-space.md` — off-page learning events
- `continuity-discipline.md` rule reads this file
- `/knowledge-update` skill writes to it
