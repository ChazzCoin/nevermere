# Book 4 Draft 2 fixes log (book-editor-4, 2026-12-22)

Item #23: the reader's report notes/reviews/book4-draft2-2026-12-22-book-reader-4.md applied under ruling 174 (a to e). Every finding was re-read in place before applying (the Book 4 line, and the canon or cross-book source it cites). Line numbers are the file's current lines (one paragraph = one line). S/V/G numbers are the report's. Word counts are prose, python.


## Summary

Prose words: 55,706 after the Draft 2 pass → 55,714 after these fixes. Edits: 35 (34 FIX in prose and 1 HEADER, listed per chapter below with old, new and the finding).

### Reopen-level items (the report's four, and ruling 174)
| Item | Status |
|---|---|
| S1 17:27-33, Hark on the water in 1985 (174a) | APPLIED: "In 1985 the boy was brought to her."; Mr. Brun brings him across the water to the door "by an arrangement I had made before 1889 and could not be on the water to see"; the second third "in my words and his voice"; the step from her letter of that week, the four minutes her count; "shut the door" (not on Hark). 17:7 ("Mr. Brun was another of mine, and I sent him to her") carries it. |
| S3 13:34-38, the last train vs The Fairway 11:47-57 (174b) | APPLIED: few on the platform, the landing stage full of boats, the mail-boat's man handing up letters, one carriage, Hark on its last bench before anyone else was aboard, two stone men with tools and a woman in a travelling dress looking at the rails; Fairway on the platform before her with one bag and his man in black; Hannah up from the landing stage, hands at her sides; he goes along the planks to her, puts something into her hand and closes her fingers on it (r168), nothing reaches Hark; he picks up his bag, gets up into the carriage, does not look back. The surveyor, the crates, the crowd, "three behind a man to whom I had never spoken for more than a minute" and "she did not wave" are gone. |
| S2 19:55, the loveseat (174c) | APPLIED: "under the long table, off the edge of Laurel's paper" (B3 13:141, 21:177). |
| S6 19:35 Pete Wittle (174d) | APPLIED: Pete Mart. grep -n 'Pete Wittle' manuscript/book-4-eternal/ → empty. |
| S8 10:65, the ruling-173 clause vs "will not go in this book" (174e) | APPLIED: the clause dropped, the withholding kept: "What was said is his. He is dead, and I have written it nowhere, and it will not go in this book." |
| S4 13:12 and 15:62, the box vs one paper | APPLIED at 13:12: "Sophie was shown a copy from that box in her first weeks on this water, and the words on it stand exactly as they were taken." 15:62 left ("written out in my own hand. The hand went unnamed."): Book 3 11:161 has one paper, "a copy, written out", "I do not say whose", which 15:62 agrees with. Whose hand (CANON? 3) stays a question. |

### The rest
- **HEADER** 19:1 (S6, ruling 174d: the header's proposed clause named Pete Wittle):
  - old: "Pete Wittle has never seen the bird's-foot mark"
  - new: "Pete Mart has never seen the bird's-foot mark"

S5 (01:55, 19:57, 21:63 Clay's hand on the metal of a door under Flat Rock, Dec 21), S7 (01:63 his father's chair), S9 (04:47), S10 (04:35, 05:5, 05:29 two hundred years), S11 (08:55, 15:56 three years), S12 (01:7 same year; 01:25 the winter of 1469), S13 (17:45 she the counter, the girl the sleeper), S14 (21:67 the morning I wrote of this house), S15 (16:53 pointer cut), V1 (10:47 at this table), V2 (01:9, 01:35 the other three / the three who wrote before me), V3 (11:39 I give in his words), V4 (20:25 the doubled Aretha sentence cut), G1 (10:75), G2 (11:45), G3 (12:43), G4 (11:49), G5 (04:29 the fragment given its verb; the lead may restore the fragment if it was deliberate): all APPLIED as the report proposed, each verified in place first (the Book 4 line, and the cited source: hark.md:85-91, hannah.md:40-43, B3 11:161, 13:141, 21:177, B1 p2/15:73, p2/24:16 and 176, p3/28:139, p3/29:86-96, characters/_index.md:8, The Fairway 11:45-59).

Not applied: V5 (header drift) is not prose; the chapter headers of 1 and 11 still point at lines that were cut or re-pointed. Left for the lead or item #10.

### CANON? (stay questions)
1. Hark in 1985: applied as ruling 174a (through Mr. Brun). HELD under 174a: whether Hannah ever saw Hark on the water after 1889. 17:23 "by her once" (Dec 13's "your mother once", p2/24) and 15:50-52 now read as a sighting after 1998, which the dates allow; characters/hannah.md:42 is for item #10.
2. The last train: applied as 174b. The Fairway lists nobody in a low hat; Book 4 now has Hark aboard before Hannah comes up, out of her list. Whether Hark was on that train at all is still the lead's or Chazz's to confirm.
3. Whose hand wrote the copy Sophie read in 1998: Book 4 keeps Hark's (15:62), unnamed to her; Book 3 says "I do not say whose". A copyist's or Ilene's would need 15:62 changed.
4. Who laid the paper in the Bruns' desk in May 2002: the pointer at 16:53 is cut; no line now claims it. Mrs. Brun is implied by 17:7.
5. Held items met again (19:47 a hundred and seven years; 14:26 Bishop did not come to either city): untouched, per the item.

### Checks
`python3 tools/shapes.py manuscript/book-4-eternal/*.md` → 0 OVER. `python3 tools/voice-stats.py ... --narrator hark --targets` → 0 rows marked "!". `python3 tools/grammar-sweep.py` → clean. Closing sentence of every chapter unchanged; the 29 must-not-move quotes grepped, all present. `grep -n 'Pete Wittle' manuscript/book-4-eternal/` → empty. No git (the lead commits by path); done with --uncommitted.

## Per chapter

### 01-rome.md: 3133 → 3139

- **FIX** 01:7 (S12: the sister died in August, the father in the spring; "same summer" was wrong):
  - old: "My father died in 1470, my sister in the same summer, my mother in 1472,"
  - new: "My father died in 1470, my sister in the same year, my mother in 1472,"
- **FIX** 01:9 (V2: the addressee is the two of them; Lamar is written about, not addressed (hark-voice § The addressee)):
  - old: "Each of the three of you was asked to write while it was fresh."
  - new: "Each of the other three was asked to write while it was fresh."
- **FIX** 01:25 (S12: the sickness anchored to 1464 but the father died spring 1470 after eight months of it):
  - old: "There was a sickness in the city that winter and the next. Your histories"
  - new: "In the winter of 1469 a sickness came into the city, and stayed the next winter too. Your histories"
- **FIX** 01:35 (V2: the three of you):
  - old: "None of the three of you has had his face from anyone who knew it before the white suit, so here it is."
  - new: "None of the three who wrote before me has had his face from anyone who knew it before the white suit, so here it is."
- **FIX** 01:63 (S7: in Hark's mouth "my father" is the stonecutter; the chair is Clay's father's (p2/24:16, 176)):
  - old: "and the boy who sat in my father's chair in December took the tilt of my head"
  - new: "and the boy who sat in his father's chair in December took the tilt of my head"

### 04-the-village.md: 2354 → 2365

- **FIX** 04:29 (G5: the fragment closing the paragraph (the lead may restore it if it was deliberate)):
  - old: "so none was offered. Whether that makes the keeping a smaller task or a larger."
  - new: "so none was offered. I have not settled whether that makes the keeping a smaller task or a larger."
- **FIX** 04:35 (S10: the years with Bishop cannot exceed the two hundred with Andrew (01:61, 02:10)):
  - old: "In the years when we travelled together, which were several hundred,"
  - new: "In the years when we travelled together, which were most of two hundred,"
- **FIX** 04:47 (S9: thirty winters of visits, and the village did not die of age (01:39, 04:21); the dead of the fire cannot also have died old):
  - old: "Some of them were people I had held as infants and watched die of old age at six hundred and twenty."
  - new: "Some of them were people I had held as infants. Some were past six hundred, and had been old when I first came up the path."

### 05-the-oust.md: 2224 → 2226

- **FIX** 05:5 (S10: travelled beside Bishop for less than two hundred years):
  - old: "at a man I had travelled beside for several hundred, I find"
  - new: "at a man I had travelled beside for most of two centuries, I find"
- **FIX** 05:29 (S10: the company lasted two hundred years, not five):
  - old: "For five centuries I had taken the company for a family I had helped make,"
  - new: "For two centuries I had taken the company for a family I had helped make,"

### 08-the-house-at-the-head-of-the-cove.md: 3049 → 3049

- **FIX** 08:55 (S11: the child was in the small house three years (08:17, two to five)):
  - old: "I set the stone at the interval at which I had set it every day for four years:"
  - new: "I set the stone at the interval at which I had set it every day for three years:"

### 10-the-girl-from-the-school-on-the-water.md: 2804 → 2784

- **FIX** 10:47 (V1: recall holds only what he took in; he was at the cove, not on the train):
  - old: "I was at the cove, in this house. Every hour of that morning, from the train's leaving to its coming into Tuxedo, is in me whole."
  - new: "I was at the cove, in this house, and every hour of that morning, from the train's leaving to its coming into Tuxedo, I spent at this table."
- **FIX** 10:65 (S8, ruling 174e: the ruling-173 clause contradicted "will not go in this book"; the withholding kept, the clause dropped):
  - old: "What was said is his. It was not what she was. It was what was coming, and he took it as a man takes a date. He is dead,"
  - new: "What was said is his. He is dead,"
- **FIX** 10:75 (G1: the cut left "and that the girl knew" without its verb):
  - old: "She knew a girl, a counter of things, and has no reason to remember her, and that the girl knew a child who slept over her books and had no reason to ask."
  - new: "She knew a girl, a counter of things, and has no reason to remember her; and the girl knew a child who slept over her books, and had no reason to ask."

### 11-russia.md: 2817 → 2817

- **FIX** 11:39 (V3: a recall voice is sure of every sentence; 11:29 gives why the rest is in his words):
  - old: "I give it exactly because it is the one sentence of the night I am sure of."
  - new: "I give it exactly because it is the one sentence of the night I give in his words."
- **FIX** 11:45 (G2: the in-me cut broke the parallel with "So were"):
  - old: "I had the page exactly as I wrote it. So were the corridor,"
  - new: "The page was kept exactly as I wrote it. So were the corridor,"
- **FIX** 11:49 (G4: a "that" clause with no main verb):
  - old: "It was kept because it served, and that a belief kept because it serves is a belief nobody examines."
  - new: "It was kept because it served, and a belief kept because it serves is a belief nobody examines."

### 12-the-flower.md: 2910 → 2910

- **FIX** 12:43 (G3: comma splice where the chapter pointer was cut):
  - old: "That had been the rule of it, and I had made it, a place I visit is a place a hunter looks at,"
  - new: "That had been the rule of it, and I had made it: a place I visit is a place a hunter looks at,"

### 13-the-fall.md: 3399 → 3410

- **FIX** 13:34 (S3, ruling 174b: the last train as The Fairway 11:47-57 has it: one carriage, two stone men and a woman, few on the platform; Hark on the last bench, out of Hannah's list):
  - old: "The platform at Tuxedo was crowded that morning, as platforms are when people have decided not to be afraid. Almost nobody was boarding. A few were getting off, tradespeople with their last orders, who looked up the platform and did not stay. The first car held two crates and a surveyor with a case of instruments. The last car was mine, three behind a man to whom I had never spoken for more than a minute, and I sat in it with my hat low and my collar up."
  - new: "The platform at Tuxedo had few on it that morning. The landing stage below it was full of boats, and the mail-boat's man was handing up letters. The engine drew one carriage, and I had its last bench, with my hat low and my collar up, before anyone else was aboard. Three others were going over: two stone men with tools, and a woman in a travelling dress who stood by herself on the planks and looked at the rails."
- **FIX** 13:36 (S3, ruling 174b: Fairway already on the platform, Hannah up from the landing stage, he comes along the planks to her; the handoff kept (r168), the thing unnamed (15:72)):
  - old: "Mr. Fairway came down the platform at the last moment. He was thirty-two. He had the keys of a house in Flat Rock in one pocket and a cellar's key in another, and neither would be of use where he was going. At the far end stood a girl with her hands at her sides, perfectly still, who looked sixteen and was not. Hannah. Three summers earlier I had put her on that platform, and now she watched him come. He stopped at her. From the last car I saw him take her hand and put something into it and close her fingers on it, and his mouth moved, and nothing of it reached the last car. It was short. Then he boarded, and he did not look back, and she did not wave."
  - new: "Mr. Fairway was on the platform before her, with one bag, and his man in black at the end of the planks. He was thirty-two. He had the keys of a house in Flat Rock in one pocket and a cellar's key in another, and neither would be of use where he was going. She came up from the landing stage and stood on the planks with her hands at her sides, perfectly still, a girl who looked sixteen and was not. Hannah. Three summers earlier I had put her on that platform, and now she had come to see him go. He went along the planks to her. From the carriage I saw him put something into her hand and close her fingers on it, and his mouth moved, and nothing of it reached me. Then he picked up his bag and got up into the carriage, and he did not look back."

### 15-frost.md: 2984 → 2984

- **FIX** 15:56 (S11: three years in the first house (08:17)):
  - old: "For four years in the first house I had put chips of stone"
  - new: "For three years in the first house I had put chips of stone"

### 16-the-girl-who-was-sent.md: 2584 → 2576

- **FIX** 16:53 (S15: a forward pointer with no payoff (ch 17 never says whose hands); cut; CANON? 4 stays open):
  - old: "among the house's papers. Whose hands laid it there I come to. It was for her."
  - new: "among the house's papers. It was for her."

### 17-the-house-on-the-limerock.md: 2669 → 2705

- **FIX** 17:27 (S1, ruling 174a: Hark off the water 1889-1998; the handing-over goes through Mr. Brun):
  - old: "In 1985 I brought her the boy."
  - new: "In 1985 the boy was brought to her."
- **FIX** 17:31 (S1, ruling 174a: Mr. Brun brings the boy; the arrangement made before 1889; the second third in Hark's words by his voice):
  - old: "It was an evening in the autumn, and I brought him to the water door of the house myself. She opened it. She had had the first third of the work in the room under this house, and the second in a letter the year before, which said that a child was coming and not what he was. On the step she had the whole of the second third in about four minutes."
  - new: "It was an evening in the autumn, and Mr. Brun brought him across the water to the door of the house, by an arrangement I had made before 1889 and could not be on the water to see. She opened it. She had had the first third of the work in the room under this house, and the second in a letter the year before, which said that a child was coming and not what he was. On the step she had the whole of the second third in about four minutes, in my words and his voice."
- **FIX** 17:33 (S1, ruling 174a: the step given as hers (her letter), not seen by Hark):
  - old: "She looked at the child and not at me. In 1886 she had looked at a needle in just that fashion, and I had not expected to see it a second time. He had been in a coat in a boat for an hour and had not made a sound. She asked what he was afraid of. I said I did not know. She said they would find out, and took him in, and shut the door on me, rightly."
  - new: "She looked at the child and not at the man, as in 1886 she had looked at a needle and not at me. He had been in a coat in a boat for an hour and had not made a sound. She asked what he was afraid of. Mr. Brun said he did not know. She said they would find out, and took him in, and shut the door. I have the step from her letter of that week, and the four minutes are her count."
- **FIX** 17:45 (S13: the counter is Hannah, the sleeper over her books is Sophie (10:15, 10:75)):
  - old: "She had known the girl small, at the school on the water, as a counter of things who slept over her books."
  - new: "She had known the girl small, at the school on the water: she the counter of things, the girl a child who slept over her books."

### 19-the-hour-that-was-his.md: 2382 → 2383

- **FIX** 19:35 (S6, ruling 174d: Pete Mart (characters/_index.md:8; Wittle is Fake's family)):
  - old: "Pete Wittle stood at the foot of the wall with his stick"
  - new: "Pete Mart stood at the foot of the wall with his stick"
- **FIX** 19:55 (S2, ruling 174c: Sophie learned the bird's foot and the tune from Laurel under the long table (B3 13:141, 21:177)):
  - old: "She learned it, she says, as she learned the humming, from a woman on a loveseat on a mountain."
  - new: "She learned it, she says, as she learned the humming, under the long table, off the edge of Laurel's paper."

### 20-what-andrew-was.md: 2525 → 2501

- **FIX** 20:25 (V4: doubles 08:21 word for word; the new fact kept):
  - old: "Aretha was his before she was anyone's. She spoke to me as to a person with whom a point was settled long ago, and what the point was I never learned. Where she came from"
  - new: "Aretha was his before she was anyone's. Where she came from"

### 21-2829.md: 2382 → 2383

- **FIX** 21:67 (S14: the hand beside the shine was the eighth sitting (08:5), not the first morning (01:11)):
  - old: "I set my hand flat beside it, as I did on the first morning of this book, and it fits nothing there."
  - new: "I set my hand flat beside it, as I did on the morning I wrote of this house, and it fits nothing there."

### 13-the-fall.md: 3410 → 3413

- **FIX** 13:12 (S4: Book 3 11:161 has one paper, a copy written out, hand unnamed; 15:62 one sheet; the box stays Ilene's (CANON? 3 whose hand stays open)):
  - old: "Sophie was shown that box in her first weeks on this water, and the messages in it stand exactly as they were taken."
  - new: "Sophie was shown a copy from that box in her first weeks on this water, and the words on it stand exactly as they were taken."

### 01-rome.md: 3139 → 3125

- **FIX** 01:55 (S5: Clay's flat hand is Dec 21 on the metal of the door under Flat Rock (p3/29:90-92), hands in pockets on Dec 11 (p2/15:73), the ring on a chain; Hark was off the slip that night (19:45), not fifty yards off):
  - old: "I have seen Clay's hand do the same thing on a wall a quarter mile under Flat Rock, with a ring on it, from fifty yards off in the dark, and it was the same gesture."
  - new: "Clay has written his own hand flat on the metal of a door under Flat Rock, and it was the same gesture."

### 19-the-hour-that-was-his.md: 2383 → 2383

- **FIX** 19:57 (S5: a door under Flat Rock, not a wall under a park (p3/29:90-92; 19:45)):
  - old: "Clay made it on a wall under a park."
  - new: "Clay made it on a door under Flat Rock."

### 21-2829.md: 2383 → 2386

- **FIX** 21:63 (S5: the boy's gesture was at a door):
  - old: "Andrew made it at a door in Rome, and a boy on a wall, and a girl at this shelf"
  - new: "Andrew made it at a door in Rome, and a boy at a door under Flat Rock, and a girl at this shelf"
