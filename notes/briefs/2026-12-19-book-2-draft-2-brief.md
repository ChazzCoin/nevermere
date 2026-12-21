# Book 2 Draft 2: applier brief (2026-12-19)

Chazz: "update book 2 into a full versioned draft with cover and designs and all. everything updated first, then rendered out." Standing delegation: go with the lead's recommendations.

The current text is tagged `book2-draft-1`. This pass re-drafts every chapter of `manuscript/book-2-entropy/` in Lamar's corrected voice, folds in the Book 1 cross-reference fixes, and re-points the header comments. The lead re-drafted chapter 01 as the benchmark: **read `manuscript/book-2-entropy/01-the-toast.md` in full before touching anything**, and compare it with `git show book2-draft-1:manuscript/book-2-entropy/01-the-toast.md` to see what a re-draft keeps and what it changes.

## What governs

1. `voice/lamar-voice.md`, whole file, especially § Checkable rules (14 rules with per-chapter targets) and the "What stays, verbatim" paragraph under it.
2. `notes/audits/2026-12-19-book-2-review.md` § 2b (what she shares with Clay: the problem) and § 2c (what is hers and working: keep and sharpen). Read both sections.
3. `voice/sentence-shapes.md` caps, checked by `tools/shapes.py`.
4. Project CLAUDE.md: no new canon, no anachronisms, nothing that contradicts a Book 1 page at HEAD.

## Method, per chapter

1. Read the chapter in full. Read its header comment: the `dates:` and `doubles:` fields cite Book 1 scenes. Open each cited Book 1 file at HEAD (`manuscript/part-1-whos-the-girl/`, `part-2-death-of-the-first-crusade/`, `part-3-*/`) and grep for the lines she quotes or answers, because 1,471 Book 1 lines were cut and 630 added since Draft 1; cite the HEAD line numbers in the re-pointed header.
2. Re-draft the whole chapter with Write. Not a sweep: the rhythm and register change. Every fact, every event, every ruled detail, every `<!-- CANON? -->` comment, every Book 1 line she quotes (italic), every duration, every exit, every "You thought it was X. It was Y." correction, and the last line of the chapter stay. Length may fall by 10 to 20 percent; it must not rise.
3. Rules in practice (the benchmark shows each):
   - Sections open on a time or a place: "The porch, the first Sunday, a little after eight." "The Limerock, at dusk, under the willows." "Your room, late."
   - Sentences short; mean 13 to 15 words. One sentence a chapter may run long because her control fails (the kitchen paragraph in ch 01); at least one such sentence somewhere in the chapter does not finish, in the chapters that had one (08:105, 10:183, 12:55, 13:103 in Draft 1 stay verbatim).
   - "I" opens at most a quarter of sentences, never three in a row. Fix by opening on the time, the place, the object, or on "You". Never by inversion ("Nothing asked." "Not asked, not said." in ch 20-21 are to be undone, not copied).
   - No filing (beside, column, lay it over, put it away), no smelling as knowledge, no "I want that exact / I want you to know", no "I will tell you / I am telling you" beyond two, no "I have told you" beyond two, no "I will not / I am not going to" beyond three, no "dress it", no "That is the chapter", at most one "That is ..." and one "Here is ..." opener.
   - No quotation marks. Her speech: `I said: Stop that.` His lines she keeps: italic, verbatim from Book 1. Reported speech otherwise.
   - "since" for "because" at most 8; "not known to me" at most once; in chapters 14 to 21 undo the switch (Draft 1 ch 19 has 49 "since").
   - One specific object or practice from before 1900 a chapter, unexplained (ch 01: a stair that told you who was on it by the third tread; a kitchen with a bread oven set into the wall). No year.
   - The exit named flatly, at most twice, never pointed at ("I will name it once, since I have named one in every chapter" goes).
4. Run `python3 tools/voice-stats.py manuscript/book-2-entropy/<file> --targets`. Every `!` is recast, not swapped, except: a run of three "I" sentences that is the chapter's last lines; a long sentence that is the chapter's deliberate failure. Then `git show book2-draft-1:manuscript/book-2-entropy/<file> > /tmp/<file>` and `python3 tools/shapes.py` on both: no shape may be OVER in the new file unless it was OVER by as much in the old.
5. Grep your own callbacks: any line in your chapter that refers to another Book 2 chapter (ch 13's "the other way" is already used for Clay's voice; ch 10 adds Bridgewater's "the other way") must match what that chapter says.
6. Do not commit. Leave the file on disk and report: per chapter, the words before and after, the stats rows that still miss and why, the header re-points made, and anything you could not resolve. The lead commits by exact path.

## Chapter assignments and the cross-reference changes to fold in

From `notes/audits/2026-12-19-book-2-review.md` § 1 (read the tables for the line numbers; they refer to Draft 1 = `book2-draft-1`):

- **ch 02**: re-point "Nobody's dead since Sunday" to p1/14:108.
- **ch 03**: add J1, "I said you were doing the thing" before "told you it was just a house" (Hillside Manor, Dec 3; Book 1 p1/09:176-180). The bakery line at 03:83 stays (now the second time, not the first). At the dam (03:91-93) add the pack: she takes the pack out of his hand or his coat when he is about to count ("You were about to count something"), and it goes in her coat and stays there (Book 1 p1/10:211-222, p1/12:121; he buys a second pack in the Village on Dec 4, p1/16:228, so hers is not his only one). 03:27, 03:55, 03:205-209, 03:215 stand on their own (the Clay lines they answered were cut); keep or trim as the voice wants.
- **ch 07**: Dev "wearing his sister's coat" stays; the cigarette at 07:79 if any was from the second pack.
- **ch 09**: Hark at the Suite door "in a dark coat" becomes "in a grey coat" (p2/21:107, p2/22:134). After "where else" at 09:9, one sentence on Dec 7 at five: he had looked at her and she said *I don't owe you anything, Clay. Stop it.* and smiled and then did not, and why the smile stopped (she had killed Arcadia that morning; Book 1 p1/25:140-141). 09:11 already has "I knew what was in its pocket": the pack from the dam may be named there once if it reads.
- **ch 10**: Rock Cafe, after "you had the face" at 10:133: he asked which face, and she said he was allowed, it was a wall (Book 1 p2/06:141-143). Bridgewater at 10:181: his *No. The other way.* and what it meant to her (she owed the house) (Book 1 p2/07:181-184); check against ch 13's use of "the other way" for his voice so the two do not collide.
- **ch 13**: optional, at 13:41, Sophie under a blanket over a brown coat that was Rachel's (p2/23:25); 13:17 header quote becomes "Her right hand, closed, at her side, her hold on a thing she is about to give you" (p2/23:130-135).
- **ch 01**: done by the lead (Marmar fix, the Dec 1 "Stop that" paragraph, the pack on the porch, re-pointed header).
- All chapters 02-13: the `doubles:` header line ranges re-pointed to HEAD.

Assignments: A = ch 02-05; B = ch 06-09; C = ch 10-13; D = ch 14-17; E = ch 18-21.

## What not to do

No new facts. No new scenes. No Book 1 contradiction. No em dashes. No modern idiom. No changing a chapter's title or its first-line address. No committing. No touching a chapter outside your assignment. If a tool call is refused with COMPACTION BUDGET SPENT, write `.claude/scratch/STATE.md` with the chapter you are in and what is done, and end with `PARTIAL: resume from .claude/scratch/STATE.md`.
