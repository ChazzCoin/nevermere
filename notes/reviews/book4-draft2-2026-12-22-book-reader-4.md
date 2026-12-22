# Book 4 Draft 2 review (book-reader-4, 2026-12-22)

Item #17 (R1, review). Read: all 21 chapters of `manuscript/book-4-eternal/` as committed in e98d7fc (Draft 2 pass),
by range, every prose line; the log `notes/book-4-draft-2-log.md` (Numbers, § 3 restated, Declined, CANON?);
`voice/hark-voice.md`. Cross-checked by grep and read in place: Book 3 11:150-195, 12:73, 13:141, 21:177; The Fairway
11:45-57; `characters/mr-fairway.md` 9, 20-35, 72; `characters/hark.md` 85-91; `characters/hannah.md` 40-42, 71;
`characters/supporting.md` 34, 105-120, 165-168; `bible/22-travelers.md`; Book 1 p1/02:74-110, p2/15:53-105,
p2/21:95-125, p2/22:35-51, p2/24:14-16, 68, 100, 111, 124, 176, p3/23:88-155, p3/27:289, p3/28:33, 136-141,
p3/29:84-91, 168, 195, 226-232; Book 2 09:75-117, 12:1, 13:15-19, 93, 14:47-49. Pre-pass text compared with
`git show e98d7fc^` for every finding; each says whether the pass introduced it.

Checks run: `tools/voice-stats.py --narrator hark --targets` (ch 1 shown; editor reports all 21 clean), `tools/shapes.py`
on all 21 (no OVER), `tools/grammar-sweep.py` on all 21 (no output), a python sweep for doubled words, double spaces,
space-before-punctuation, odd `*` and odd `"` per line (none). Every date sum in the book was recomputed (1453/1472,
531 years, 5,003, 2,600, 157, 464, 189, 164, 49/46/53/82/109/114/115/116/196, 826, 1,376): all agree.
The roster arithmetic of ch 3 (22 names, 16 before / 5 after, 7 Andrew alone + 1 + 3 + 1 + 1 + 1 + 1, 7 unnamed) agrees
with itself and with `bible/22-travelers.md`.

Confirmed clean (asked by the item): the telegram order at 13:76-78 matches Book 3 11:171-177 exactly (S-01, Do not open
return access, If this reaches you we failed, The girl is through; Book 3's two earlier lines are Calvin's earlier
sends, not Hark's four). Dec 13 / Dec 20 quotes at 18:29, 18:35, 18:37, 18:55-57 match Book 1 word for word
(p2/21:121, p2/22:43, p2/24:111, p3/23:95, 119, 149); 15:68 matches Book 3 12:73; 14:8 matches Book 3 10:85; 19:13
matches p3/27:289; 19:25 matches p3/28:33; 19:61 matches p3/29:195; 16:65-73 matches Book 2 09:75-115 (after one on
the eighth, the Mondays, the thing from the coat, the wink).

Counts: Seams 15 (4 reopen-level), Voice 5, Grammar 5. Introduced by this pass: 4 (S8, G1, G2, G3) plus one
forward pointer re-worded without a payoff (S15). The rest were already in Draft 1.1.

## 1. Seams

### Reopen-level

**S1. 17:27-33. Hark hands the boy over in person in 1985, but by canon and by Book 4 itself he was not on the water
between 1889 and 1998.** Pre-existing.
- 17:27 "In 1985 I brought her the boy."
- 17:31 "It was an evening in the autumn, and I brought him to the water door of the house myself. She opened it."
- Disagrees with `characters/hark.md`:88-89 ("at its end goes forward with her from the warm room under Flat Rock.
  Not on the water between 1889 and 1998.") and with Book 4's own 14:82-84 (he walks the Flat Rock dark a count behind
  Sophie), 15:34 (comes out into the 1998 frost), 15:50 ("left it dry for a hundred and nine years"), 15:92 ("For a
  week I had been on that water for the first time in a hundred and nine years"). `characters/hannah.md`:42 ("Hark
  moves the aligned baby to Nevermere and gives him to her (about 1985)") is the canon line the chapter followed, so
  canon disagrees with itself. Not in `notes/inconsistencies.md` § Book 4.
- Proposed: a CANON? (below), then either recast 17:27-33 so the handover was arranged before 1889 and done by other
  hands ("In 1985 the boy was brought to her. The arrangement was made in 1889, before the warm room, and the hands
  that carried him to her door were not mine; I have the step from her sheet.") with 17:33's exchange given as hers,
  or change `characters/hark.md`:89.

**S2. 19:55. Sophie's teacher for the bird's foot and the tune is wrong.** Pre-existing.
- 19:55 "She learned it, she says, as she learned the humming, from a woman on a loveseat on a mountain."
- Disagrees with Book 3 13:141 ("You made it on the edge of your paper at the long table ... I was under the table ...
  and I learned it, and the learning was the tune's") and 21:177 ("I learned it off you as I learned the humming"): she
  learned both from Laurel at the long table. The loveseat phrase is Clay's (p3/29:229-230, Sophie humming on the
  loveseat), misattributed. 19:55's next sentence ("The tune I never heard") and 08:29-35 already put the tune with
  Laurel.
- Recast: "She learned it, she says, as she learned the humming, under the long table, off the edge of Laurel's paper."

**S3. 13:34-38. The last train disagrees with The Fairway 11:47-57.** Pre-existing in its frame; the handoff sentence is
ruling 173's.
- 13:34 "The platform at Tuxedo was crowded that morning ... The first car held two crates and a surveyor with a case
  of instruments. The last car was mine, three behind a man to whom I had never spoken for more than a minute"
- 13:36 "Mr. Fairway came down the platform at the last moment. ... At the far end stood a girl with her hands at her
  sides, perfectly still"
- The Fairway 11:49: "The engine was in, with its smoke going straight up in the still air and its one carriage behind
  it." 11:49: "There were three others going over: two stone men, with tools, and a woman I did not know in a
  travelling dress". 11:47-51: Fairway is already on the platform with one bag and Sir Page when Hannah comes up from
  the landing stage, and he comes along the planks to her; the exchange is long (the woman, Sir Page, the breakfasts,
  then the ring, then her name). Nobody in The Fairway's list is a surveyor, and nobody is a crowd.
- `characters/mr-fairway.md`:72 and the ring itself agree (put in her hand, fingers closed). What disagrees is the
  number of cars, the passengers, the crowd, and who arrived last.
- Recast (keeps r173's "from the last car" only if the train has more than one): "The platform at Tuxedo had few on it
  that morning. ... The engine drew one carriage. I had its last bench, with my hat low and my collar up, and three
  others going over sat ahead of me: two stone men with tools, and a woman in a travelling dress." 13:36: "Mr. Fairway
  was on the platform before her. ... She came up from the landing stage and stood on the planks with her hands at her
  sides". See CANON? 2.

**S4. 15:62 and 13:12. Who wrote out the paper Sophie read, and what she was shown, disagrees with Book 3 and within
Book 4.** Pre-existing.
- 15:62 "There were six lines, with the name of her city at the head of the first, written out in my own hand. The
  hand went unnamed."
- 13:12 "She wrote each message in ink as it came ... and put it in a box. Sophie was shown that box in her first weeks
  on this water, and the messages in it stand exactly as they were taken."
- Book 3 11:157-159: one paper on a table, "a copy, written out"; 11:178: "read the word failed in a stranger's copy of
  a hand that was dead". Sophie knows Hark's hand is not a stranger's; and she was shown one paper, not a box. 13:12
  and 15:62 also disagree with each other (the box of Ilene's originals vs one sheet in Hark's hand).
- Recast 13:12: "Sophie was shown a fair copy from that box in her first weeks on this water, and the words on it stand
  exactly as they were taken." 15:62: "written out fair by a hand she did not know. The hand went unnamed." (Whose copy
  it was is CANON? 3.)

### Contradictions inside Book 4 or with Books 1-3 (not reopen-level)

**S5. 01:55, 19:57, 21:63. Clay's flat hand.** Pre-existing.
- 01:55 "I have seen Clay's hand do the same thing on a wall a quarter mile under Flat Rock, with a ring on it, from
  fifty yards off in the dark, and it was the same gesture."
- Book 1 p2/15:73: "I did not put my hand out. Every boy in the corridor has told it since with my hand out, flat, and
  it is wrong. I walked up with my hands in my coat pockets ... the ring under my s[hirt]". The ring is on a chain (B4
  15:70, 17:21), never on a hand. The flat hand is Dec 21, p3/29:90-91, on the metal, and B4 19:45 puts Hark on the
  water off the slip that night, not fifty yards off in the dark. 19:57 then says "Clay made it on a wall under a
  park", which disagrees with 01:55 ("under Flat Rock") and with 19:45 (the room is under the Captive Mind in Flat Rock).
- Recast 01:55: "Clay has written his own hand flat on the metal of a door under Flat Rock, and it was the same
  gesture." 19:57: "Clay made it on a door under Flat Rock." (21:63 "a boy on a wall" can stand or become "a boy at a
  door".)

**S6. 19:35. Wrong surname.** Pre-existing.
- 19:35 "Pete Wittle stood at the foot of the wall with his stick"
- `characters/_index.md`:8 "Pete Mart"; Book 1 p3/28:139 "Pete stood at the foot of the wall with his stick". Wittle
  is Fake's family (`characters/supporting.md`:117-118).
- Recast: "Pete Mart stood at the foot of the wall".

**S7. 01:63. "my father's chair" makes it Hark's father's.** Pre-existing.
- 01:63 "and the boy who sat in my father's chair in December took the tilt of my head"
- In Hark's mouth "my father" is the stonecutter (01:37 "my father's stool"). Book 1 p2/24:16, 176: the chair is
  Clay's father's, where Hark sat and then Clay.
- Recast: "and the boy who sat in his father's chair in December took the tilt of my head".

**S8. 10:65. The ruling 173 clause contradicts the sentence after it.** Introduced by this pass.
- 10:65 "What was said is his. It was not what she was. It was what was coming, and he took it as a man takes a date.
  He is dead, and I have written it nowhere, and it will not go in this book."
- The paragraph now gives the substance of what was said and then says it will not go in the book.
- Recast: "What was said is his, but for this: it was not what she was. It was what was coming, and he took it as a man
  takes a date. He is dead, and the rest of it I have written nowhere, and it will not go in this book."

**S9. 04:47. The dead of the burned village are people he watched die of old age.** Pre-existing.
- 04:47 "Some of them were people I had held as infants and watched die of old age at six hundred and twenty."
- He was there for "more than thirty winters of their days" (04:15), so nobody he held as an infant reached 620 in his
  sight; and the village "did not die of age" (01:39, 04:21). People dead in the fire cannot also have died of age.
- Recast: "Some of them were people I had held as infants. Some were past six hundred, and had been old when I first
  came up the path."

**S10. How long the company lasted.** Pre-existing.
- 200 years with Andrew: 01:61 "Two hundred years I spent with him, by his count and mine", 02:10, 02:72, 20:21, 20:43.
- More with Bishop, who was found second: 04:35 "In the years when we travelled together, which were several hundred",
  05:5 "a man I had travelled beside for several hundred", 03:28 "I walked beside it for hundreds of years"; and 05:29
  "For five centuries I had taken the company for a family".
- Recast: 04:35 "which were most of two hundred"; 05:5 "a man I had travelled beside for most of two centuries"; 05:29
  "For two centuries I had taken the company for a family". (01:47 "five hundred years" of the dose and 16:7 "For five
  hundred years" count calendar years from 1472; they can stand.)

**S11. 08:17 vs 08:55 and 15:56. Three years or four in the small house.** Pre-existing.
- 08:17 "There was a child in the small house below this one for three of those years"
- 08:55 "I set the stone at the interval at which I had set it every day for four years"; 15:56 "For four years in the
  first house I had put chips of stone into a child's hand".
- 08:21 (two when set down) and 08:33/08:79 (five when she left) make it three.
- Recast: 08:55 "every day for three years"; 15:56 "For three years in the first house".

**S12. 01:25 and 01:7. The sickness is anchored to 1464.** Pre-existing.
- 01:25 "There was a sickness in the city that winter and the next." The paragraph before is 1464 (01:17, 01:21 "In 1464
  it had no name"), but the father "cut stone for eight months with it and died in the spring of 1470", and Hark had it
  1470-1472.
- 01:7 "My father died in 1470, my sister in the same summer" vs 01:25 father "died in the spring of 1470", sister "went
  in August".
- Recast 01:25: "In the winter of 1469 a sickness came into the city, and stayed the next winter too." 01:7: "my sister
  in the same year".

**S13. 17:45. The counter and the sleeper are one girl.** Pre-existing.
- 17:45 "She had known the girl small, at the school on the water, as a counter of things who slept over her books."
- 10:15 ("The line I chose from said that she counted") and 10:73-75 make Hannah the counter and Sophie the child who
  slept over her books. As written, "who slept over her books" hangs on "a counter of things", so both are Sophie.
- Recast: "She had known the girl small, at the school on the water: she the counter of things, the girl a child who
  slept over her books."

**S14. 21:67 vs 08:5. Which morning he set his hand beside the shine.** Pre-existing.
- 21:67 "I set my hand flat beside it, as I did on the first morning of this book, and it fits nothing there."
- 08:5 (the eighth sitting, per its header) "This morning I set mine beside the shine. It fits nothing there." Ch 1's
  first morning (01:11) has the chair and the journal, not the sill.
- Recast: "as I did on the morning I wrote of this house".

**S15. 16:53. A forward pointer with no payoff.** Re-worded by this pass.
- 16:53 "Whose hands laid it there I come to."
- Draft 1.1 had "Whose hands laid it there is the next chapter's." Chapter 17 never says who put the paper in the
  Bruns' desk (Mrs. Brun is implied by 17:7, not stated). The 16:57 twin ("Whose she was to me is the next chapter's
  too") was cut. This one was kept and made vaguer.
- Recast: cut the sentence, or (if Hannah is meant) "Mrs. Brun's hands laid it there." See CANON? 4.

## 2. Voice (`voice/hark-voice.md`)

**V1. 10:47. Recall of something he did not see (knowledge rule).** Pre-existing.
- 10:47 "I was at the cove, in this house. Every hour of that morning, from the train's leaving to its coming into
  Tuxedo, is in me whole."
- His recall holds only what he took in (08:31 "If I had been in the room when it was hummed, I would have it"). He was
  at the cove. The hours are his. The train's are not.
- Recast: "I was at the cove, in this house, and every hour of that morning, from the train's leaving to its coming
  into Tuxedo, I spent at this table."

**V2. 01:9, 01:35. "The three of you."** Pre-existing.
- 01:9 "Each of the three of you was asked to write while it was fresh." 01:35 "None of the three of you has had his
  face".
- hark-voice.md § The addressee: "the 'you' in his book is the two of them in a room", "you two" or "the two of you".
  Lamar is written about (16:89-91), not addressed.
- Recast: 01:9 "Each of the other three was asked to write while it was fresh." 01:35 "None of the three who wrote
  before me has had his face".

**V3. 11:39. A recall voice "sure of" one sentence.** Pre-existing (the log declined it on shape grounds only).
- 11:39 "I give it exactly because it is the one sentence of the night I am sure of."
- He is sure of every sentence of the night (01:9 "I do not remember anything. I have it."). 11:29 already says why the
  rest is in his words: the man is not here to say them.
- Recast: "I give it exactly because it is the one sentence of the night I give in his words."

**V4. 20:25 doubles 08:21 (kind 3, doubled beat).** Pre-existing.
- 20:25 "Aretha was his before she was anyone's. She spoke to me as to a person with whom a point was settled long ago,
  and what the point was I never learned."
- 08:21 "She had been Andrew's before she was anybody's ... she spoke to me as one speaks to someone with whom a point
  was settled long ago and need not be gone over. What the point was I never learned."
- Recast 20:25 to the new fact only: "Aretha was his first, as I have said. Where she came from I never asked her. Once
  I began, and she asked after my mother, and I understood that the question had been answered by being put aside."

**V5. Header drift (the log's CANON? 6, restated so the lead has the lines).** Not prose.
- Ch 1 header: Andrew's sentence "held for ch 20 and not spent here", but 01:65 spends half of it ("who was not from
  anywhere I could find on a map"), as ch 20's header says. Ch 11 header still points "the faces" to the next chapter.
  The editor named the rest. Header-only, so it does not block.

## 3. Grammar

**G1. 10:75. The cut left a sentence with no verb for its second half.** Introduced by this pass.
- 10:75 "She knew a girl, a counter of things, and has no reason to remember her, and that the girl knew a child who
  slept over her books and had no reason to ask."
- Draft 1.1: "I say only that she knew a girl ... and that the girl knew a child". The "that" lost its "I say only".
- Recast: "She knew a girl, a counter of things, and has no reason to remember her; and the girl knew a child who slept
  over her books, and had no reason to ask."

**G2. 11:45. The "in me" cut broke the parallel.** Introduced by this pass.
- 11:45 "I had the page exactly as I wrote it. So were the corridor, the faces, and the sum I did there"
- Draft 1.1: "The page was in me exactly as I wrote it. So were the corridor".
- Recast: "The page was kept exactly as I wrote it. So were the corridor, the faces, and the sum I did there".

**G3. 12:43. A comma splice where the chapter pointer was cut.** Introduced by this pass.
- 12:43 "That had been the rule of it, and I had made it, a place I visit is a place a hunter looks at, and a word is a
  visit."
- Draft 1.1: "for the reason I gave in chapter 9: a place I visit".
- Recast: "That had been the rule of it, and I had made it: a place I visit is a place a hunter looks at, and a word is
  a visit."

**G4. 11:49. A "that" clause with no main verb.** Pre-existing.
- 11:49 "It was kept because it served, and that a belief kept because it serves is a belief nobody examines."
- Recast: "It was kept because it served, and a belief kept because it serves is a belief nobody examines."

**G5. 04:29. A fragment.** Pre-existing. Maybe deliberate, so the lead decides.
- 04:29 "Whether that makes the keeping a smaller task or a larger."
- Recast: "I have not settled whether that makes the keeping a smaller task or a larger."

## CANON?

1. **Hark in 1985 (S1).** `characters/hark.md`:89 says he was not on the water from 1889 to 1998. `characters/hannah.md`
   :42 says he gave Hannah the baby "about 1985", and B4 17:27-33 has him at her door. Which holds? If hark.md holds, who
   brought the boy to the Limerock in 1985, and did Hark arrange it before the warm room?
2. **The last train (S3).** The Fairway 11:49 has one carriage, three passengers going over (two stone men, a woman),
   and Fairway on the platform before Hannah. Ruling 173 has Hark watch the handoff "from the last car". Does Book 4
   give up the cars (Hark on the carriage's last bench, unseen by Hannah), or does The Fairway gain a carriage? Was Hark
   on that train in Hannah's sight at all? Her list has no man in a low hat.
3. **The copy Sophie read (S4).** Whose hand wrote out the six lines Sophie was shown in 1998: Ilene's (her box),
   Hark's (B4 15:62), or a copyist's (Book 3's "a stranger's copy")? Was she shown a box or one paper?
4. **Who laid the paper in the Bruns' desk in May 2002 (S15).** Mrs. Brun is implied. No canon line says so.
5. **Held items the reader met again, already open:** 19:47 "a hundred and seven years" vs the Machine of 1888 (ruling
   173 Q4, held). 14:26 "He did not come to either city" vs `characters/mr-fairway.md`:30-31 (r161: Fairway "stops
   Bishop from reaching the train by destroying the line"), the line after Fairway (Q2, held). Both untouched, as the
   item says.
