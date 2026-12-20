# Book 2 Draft 2.0: the voice pass and cross-reference update (2026-12-19)

What was done, with numbers, so the next pass does not re-argue it. Before = tag `book2-draft-1`. After = tag `book2-draft-2.0`. Counts are narration only (header comments stripped; quoted speech stripped for the sentence rows), whole book.

## Numbers

| measure | Draft 1 | Draft 2.0 | Clay, Book 1 (for the distance) |
|---|---|---|---|
| words | 97,699 | 86,054 | 167,803 |
| mean sentence (words) | 21.2 | 11.8 | 16.0 |
| median sentence | 11 | 9 | 8 |
| sentences of 35+ words | 22% | 2% | 14% |
| sentences of 60+ words | 359 | 4 | about 400 |
| mean paragraph (words) | 66 | 55 | 40 |
| sentences opening on "I" | 37% | 20% | 18% |
| ", and" per 1,000 | 35.4 | 11.9 | 21.6 to 25.4 |
| "I will not / I am not going to" | 158 | 28 | 0.2 per 1,000 |
| "I have told you" | 70 | 5 | 0 |
| "I want that exact / you to know" | 88 | 4 | 9 |
| "I will tell you / I am telling you" | 120 | 7 | 19 |
| "That is / was" opener | 40 | 10 | 0.23 per 1,000 |
| "Here is" opener | 24 | 9 | 0.15 per 1,000 |
| "That is the chapter." | 9 | 0 | |
| "column" | 6 | 0 | |
| smell / nose | 5 | 0 | 0.83 per 1,000 |
| "dress it" metaphor | 8 | 0 | 1 |
| "I have thought / decided since" | 12 | 3 | 3 |
| "never once" | 63 | 15 | |
| "since" | 456 | 107 | |
| "not known to me" | 27 | 5 | |
| quotation marks | 14 | 0 | |
| "the exit" named | 62 | 38 | |
| "You thought it was X. It was Y." | 4 | 4 | 0 |
| durations with a number | 313 | 324 | |
| would / could have per 1,000 | 2.03 | 2.16 | 0.45 |

Her sentences are now shorter than Clay's by a third, where in Draft 1 they were longer by a third. Her markers (durations, the correction of his reading, the contingency) are unchanged or up; his connective machinery is gone or rationed to the targets. Every chapter passes `tools/voice-stats.py --targets` except two rows kept on purpose: ch 01's last three lines open on "I" (the ending), and ch 13's four-sentence run `I said: I am what they are. I have been theirs since before the dam. I was sent here. I was not sent for you.`, which is her verbatim Book 1 speech.

## What changed beyond the voice

- **Marmar** (ch 01): she heard every one; he said it where he thought nobody could hear. Matches p1/03:117.
- **Hark's coat** (ch 09): grey.
- **The running joke from her side:** Dec 1 *Stop that* at the house (ch 01, with what she meant by it: the house had already paid); Dec 3 "you were doing the thing" at the Manor (ch 03); the bakery line now "again" (ch 03); Dec 7 at five *I don't owe you anything, Clay. Stop it.* and why the smile stopped: his look was Arcadia's look at her dock that morning (ch 09); Rock Cafe *You're allowed. It's a wall.* said first, as leave to read her (ch 10); Bridgewater, his turning the line on her and her *No. The other way.*, the debt running from her to the house (ch 10). Ch 13's "the other way" for his voice became "not the plain way" so the three do not collide; ch 12's Hark "go the other way" became "choose otherwise".
- **The pack:** the porch, his hand to the pocket twice and out empty (ch 01); the dam, taken from his hand, "You were about to count something. Not here.", kept in her coat; his second pack lit off the basket on the Friday (ch 03); named once in the coat on the chair on Dec 8 (ch 09).
- **Book 1 corrections found by the appliers:** Rachel rising off the arm of the couch as Lamar enters, not already standing (ch 13, p2/23:102-103); Page in the hall door and the dock held by the Pinkers, not a girl on the dock (ch 12, p2/23:93-94); Sophie's blanket over Rachel's brown coat (ch 13); the blinds closed "the morning before", not two mornings (ch 03); ch 05's three "February" on the page became "that winter" per its own canon comment (ruling 39 keeps February in the comment only); Arcadia "in his boat", not "in a cat" (ch 09).
- **Callbacks aligned across chapters:** the word given in a kitchen with a bread oven set into the wall (ch 01, 15); Andrew's name appears in ch 15, 16 and on the last page, and ch 15 and 21 now say so; the day kept on the quarry steps, not the dam (ch 16); ch 19's pointer to "the chapter of the ring, and the Suite's"; ch 20's close now echoes its first line ("The room had me in it.").
- **Headers:** every `doubles:` range and every cite inside a CANON? comment in ch 01-21 re-pointed to Book 1 at HEAD (4cf4509 and after).
- **Pre-1900 objects, one a chapter, unexplained:** a stair that tells you who is on it by the third tread; a bread oven set into the wall; a keelboatman's wrist; a mill stair with the sixth tread cut away; a house read by its boot-scraper; a trunk corded at the foot of the bed; a hold used on a mare that might bolt; hair put up without a mirror in a house where the glass belonged to the mistress; a letter written once with no draft where every sheet was counted; brass lamp-scissors with a tray of their own; an ash bread peel; a dip pen with a pot of sand; a cook's boy's ham-hanging knot; the old fold that wants no wax. Ch 04 has none.

## Left as is, with reasons

- Chapters that had no unfinished sentence in Draft 1 (02, 04-07, 09, 11, 14-21) did not get one added. The four real breaks (08, 10, 12, 13) are verbatim. The rule asks for one a chapter; adding fourteen manufactured breaks in one pass would make the break a tic. Chazz's read decides.
- Ch 06 "I had done my turning the Tuesday before" and ch 09 "for the first time in a month I went right" (Dec 7 night, to the Suite to write the letter) are both consistent with p2/08:33-36 (two lefts seen, one head-turn right, Monday right) and with her side of the bed cold on Dec 8 morning (p2/01:48-50).
- "beside" survives 30 times as a physical word (sat beside, the bed beside); the filing use is gone.
- The mean sentence (11.8) sits under the rule's 13 to 15 band. The benchmark chapter came out at 11.8 and the appliers matched it. Spot reads (ch 11 the Smith house, ch 15 the valley, ch 20 the office) do not read as staccato; the paragraph still carries. If Chazz's read wants more air, the lever is joining pairs of short sentences with a comma, not restoring the "and" chains.

## Open for Chazz

1. The unfinished-sentence rule: keep at four real breaks, or seed one per chapter.
2. Ch 20's new close ("It was not. The room had me in it.") replaced "That is the chapter."; ch 07's close dropped "That is Rachel's chapter." for its previous sentence.
3. The cover: "the seventh" is canon by recommendation (ruling 139); A and C stand as alternates.
