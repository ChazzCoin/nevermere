# Rough draft versioning (Chazz, 2026-12-19)

Every rough draft Chazz reads gets a git tag, and the PDF carries the tag on its title page and in its filename, so a
note he writes against a draft can always be matched to the text it was written against.

## Scheme

`book<N>-draft-<major>.<minor>` as an annotated tag on the commit the PDF was built from.

- **major** = a rough-draft pass. Draft 1 was the first full rough; Draft 2 began 2026-12-19 (new opener, Sophie
  through-line, cover on the Manor master). A new major starts when the plan file for the pass is opened
  (`notes/book-one-draft-2-plan.md` and its successors).
- **minor** = a delivered revision inside the pass: each time a PDF goes to Chazz after changes, bump it. `.0` is the
  first PDF of the pass.
- The tag message lists what changed since the previous tag, in a few lines, so `git tag -n9` is the release history.
- Books 2 and 3 use the same shape (`book2-draft-1.0` ...). The whole-series tag `rough-draft-v1` (2026-12-10) and
  `book1-draft-1` (the Draft 1 freeze, 2026-12-19) are kept as they are; `book1-draft-1` is Draft 1.0 in this scheme.

## The loop (Chazz, 2026-12-19)

"We work on things with tiny files, then official it, lock that tagged version, bump and start over."

1. **Work.** Edits land on the branch. The working version is the locked minor plus one (after `book1-draft-2.1` is
   locked, work is `Draft 2.2 working`). Every delivery during work is **plain text, small**: `tools/wip-text.py 1
   <outbox>` writes `Nevermere-Book-1-draft-2.2-wip.md`, the full text of only the scenes changed since the lock,
   comments stripped, each changed paragraph marked `§ changed`, with the commit list in the header (`--excerpt` for only the changed paragraphs with a paragraph of context either side, the tiny form; `--split` for one
   file per scene). No designed PDF, no plates, no cover during work.
2. **Official.** When Chazz says the words, cut the tag. He may ask for a **lightweight** render instead of the designed one: `tools/pdf/build-text-only.py` over a merged copy of the three Part folders (see 2.2), filename `...-draft-N.N-light.pdf`. Either kind locks the tag (`git tag -a book1-draft-2.2 -m "..."`), build the designed
   PDF with plates and cover, deliver it as `Nevermere-Book-1-Stone-of-Melancholia-draft-2.2.pdf`.
3. **Lock.** A tagged official version is never rebuilt, re-tagged or moved. Notes Chazz writes against it cite it by
   tag. Mark it locked in § History.
4. **Bump and start over.** The next edit is `Draft 2.3 working`; back to step 1. A new major opens with a new plan
   file (a new rough-draft pass).

## How the PDF knows its version

`tools/pdf/build-book.py` reads `NEVERMERE_VERSION` if set, else `git describe --tags --match 'book<N>-draft-*'`.
An exact tag prints as `Draft 2.1`; a build past the tag prints as `Draft 2.2 working (3 commits past 2.1)`, so an
untagged interim PDF is visibly interim (interim deliveries are normally the wip text, not a PDF). The imprint reads `Official rough draft · Draft 2.1 · December 2026`, and
the recommended filename is `Nevermere-Book-1-Stone-of-Melancholia-draft-2.1.pdf`.

## Cutting a version

```
git tag -a book1-draft-2.1 -m "Book 1 Draft 2.1: <what changed>"
git push origin book1-draft-2.1
NEVERMERE_MANIFEST=tools/pdf/assets-book1.py NEVERMERE_COVER=visual/covers/book1-v5a-dock-master.png \
NEVERMERE_PLATE_PX=720 NEVERMERE_PLATE_Q=56 NEVERMERE_COVER_Q=58 \
python3 tools/pdf/build-book.py 1 <outbox>/Nevermere-Book-1-Stone-of-Melancholia-draft-2.1.pdf
```

Tag after the last commit of the revision, before the build, so the imprint is exact.

## History

| tag | date | commit | what |
|---|---|---|---|
| rough-draft-v1 | 2026-12-10 | 8bba032 | whole-series first rough |
| book1-draft-1 | 2026-12-19 | 4b37f6e | Book 1 Draft 1 freeze before Draft 2 began |
| book1-draft-2.0 | 2026-12-19 | f8a8360 | new Ep 1 opener, Sophie Tracks A/B, five establishing shots, Official corpus plates, cover v5a on the Manor master. Superseded the same day by 2.1 |
| book1-draft-2.1 | 2026-12-19 | ba76da8 | **LOCKED.** Clay/Lamar running joke (8 moves); the cigarette as Clay's arithmetic tell (9 beats); versioning scheme. Official PDF delivered. Superseded by 2.2 |
| book1-draft-2.2 | 2026-12-19 | 72b86c2 | **LOCKED.** Character audit applied in full (ruling 138); Chazz's review of 2.1 applied. Delivered as a lightweight text-only PDF at his request (no plates or cover). Work continues as Draft 2.3 working |
| book1-draft-2.3 | 2026-12-19 | 0e2b89a | **LOCKED.** Continuity pass (18 fixes: Ep 1 count, burying days, stick and seven-iron, Kennedy's arm, Fon Brun in the slip, the brown coat, the lighter) and restraint pass (A-rank cuts in all 87 scenes, about 11k words; payoffs restored). Chazz: 'take the book one continuity and restraint pass, update the latest draft, keep the same cover and render a new fully formatted pdf.' Official PDF on cover v5a delivered. B-rank cuts still his call. Work continues as Draft 2.4 working |
| book3-draft-1 | 2026-12-20 | 259d611 | Book 3 Draft 1 freeze: the crew text of 2026-12-10 with later fixes, 88,284 words with headers; the text the Book 3 review was written against |
| book3-draft-2.0 | 2026-12-20 | 7a058e5 | **LOCKED.** Re-draft of all 21 chapters in Sophie's corrected voice under 16 checkable rules; sync with Book 1 Draft 2.3 and Book 2 Draft 2.0 (18 breaks); the new direction (ruling 141: mirror cities, Born Curious and time travel named, Hark on the page); cover "the red window" (ruling 142); plate manifest. Official PDF delivered. Work continues as Draft 2.1 working |
| book2-draft-1 | 2026-12-19 | eafd915 | Book 2 Draft 1 freeze: the crew text of 2026-12-10 with later fixes, 106,993 words with headers; the text the Book 2 review was written against |
| book2-draft-2.0 | 2026-12-19 | ed9563a | **LOCKED.** Voice re-draft of all 21 chapters under the checkable rules (ruling 140); Book 1 cross-reference fixes (Marmar, Hark's coat, the joke and the pack from her side, headers re-pointed); cover "the seventh" (ruling 139); plate manifest. Official PDF delivered. Work continues as Draft 2.1 working |
| book1-draft-2.4 | 2026-12-20 | cfadf2f | **LOCKED.** No text change from 2.3. Back-matter gallery: the people (24) and the places (34) with captions in Clay's voice; Eve's portrait re-rendered (grey hair cut short). Cover v5a unchanged |
| book2-draft-2.1 | 2026-12-20 | cfadf2f | **LOCKED.** No text change from 2.0. Back-matter gallery: the people (16) and the places (15) in Lamar's voice. Cover "the seventh" unchanged |
| book2-draft-3.0 | 2026-12-22 | (tag) | **Draft 3: the Fairway method on Book 2** (crew continue-nevermere, R1). Audit, book-editor-2 pass (deferrals, exits, recaps, folds; Book 1 misquotes matched; header cites re-pointed; ruling 171), reader, fixes (96: R3 residue to the fire, Clay's lines to Book 1 exactly, needle in the Suite, cut-made seams). 86,054 -> 76,019 words (text lines). Lamar's Dec 1 night at the fire (R3). Held CANON?: ring on the neck vs the drawer, Hark asking for the ring, Junior Board year. Logs notes/book-2-draft-3-log.md, -fixes-log.md; review notes/reviews/book2-draft3-2026-12-22-book-reader-2.md |
| book3-draft-2.1 | 2026-12-20 | cfadf2f | **LOCKED.** No text change from 2.0. Cover A "the porch" (ruling 142 overturned by Chazz); back-matter gallery: the people (14) and the places (21) in Sophie's voice; frontispiece caption fixed |
| fairway-draft-1.0 | 2026-12-20 | 7e13368 | **The Fairway, first complete draft.** Nine chapters, about 29,800 words, Hannah's account; parts by summer; cover v1 "the slope"; `build-book.py 4`. Spin-off tags use the prefix `fairway-draft-` so Book 4 (Hark) keeps `book4-draft-`. Placeholders (the Harrows, Marian Pell, the Ashbys, the boys, Nell Ardery, the bell, the dates) CANON? for Chazz |
| fairway-draft-2.0 | 2026-12-20 | f7422e9 | **Rebuilt on Chazz's Draft 2 direction (ruling 155).** Eleven chapters in four parts by her age: the party at sixteen, the workboat at dawn, the friendship begun over the tune at seventeen, the door at the midpoint, the one opening about his brother at eighteen, the departure with what he thinks he can save. Ending unchanged. Cover v1 kept |
| fairway-draft-3.0 | 2026-12-20 | 4f185f9 | **Prose pass on Chazz's Draft 3 direction.** Hannah notices the visible thing, then who steers, who is handed down, whose line is taken first, who is looked through; Marian's turn of the head in the party at sixteen; the recess under the terrace at eighteen; "set down once" announcements cut; explaining sentences after images cut. Canon proposals decided (ruling 156). Cover v1 kept |
| fairway-draft-3.1 | 2026-12-20 | fabcdc7 | **Cover v4b, "the slope with rockets" (Chazz, ruling 157).** Text brought to the cover: the house lit on every floor on party nights with the roof crowded and his window the one dark pane; the show on the slope; coloured lanterns, the series' first colour |
| fairway-draft-3.2 | 2026-12-20 | 0836ea4 | **Cover lettered on the water** (Chazz): THE FAIRWAY · A NEVERMERE STORY in Didot over the dark band of the lake; no text change from 3.1 |
| fairway-draft-3.3 | 2026-12-20 | 0c6a8ae | **Chazz's edit pass on 3.0.** No train late before the last line: ch 7 retitled What the Mail Brought (train on time, mail-boat late, her letter missing); October train on time, the bag thinner; recess sentence ends at "because he was talking"; two explaining sentences cut. Lettered v4b cover |
| fairway-draft-3.4 | 2026-12-20 | 0041717 | **Cover title raised into the grey streak of the water and rippled** (Chazz); text as 3.3 |
| fairway-draft-3.5 | 2026-12-20 | 8403204 | **Cover lettering straight, in the grey streak mid-water** (Chazz: not a fan of the wavy); text as 3.3 |
| fairway-draft-3.6 | 2026-12-20 | a4c00f9 | **Plates and gallery.** Sixteen places rendered from the text plus the three unused covers as plates; People (12) and Places (16) gallery, captions in Hannah's voice; nothing from the 2002 timeline (Chazz). 130 pages, 3.3 MB. Text as 3.3 |
| book4-draft-1.0 | 2026-12-20 | 2d1c1f5 | **Book 4, *The Book of the Eternal*, first full rough.** Hark's 21 chapters in three movements (59,573 words) to the treatment, in the philosophical voice of `voice/hark-voice.md`; ruling 158 decisions (all CANON?); ch 1 the lead's benchmark, ch 2-21 by parallel drafters to `plot/book-4-eternal/drafting-brief.md`, every chapter clean on voice-stats (hark) and shapes; cover v1a the two cities, lettered (v1b the door and v1c the table as plates); plates and gallery `tools/pdf/assets-book4.py`; 188 pages |
| book1-draft-3.0 | 2026-12-21 | a65e614 | **Draft 3: the folder's cost.** Chazz's brief (`notes/briefs/2026-12-21-book-one-draft-3-revision-brief.md`): a protective reason before the thumb stops (p1/15); Rachel's last-brick question unanswered (p2/02); "Have you read it" heard by Rachel (p2/23); the cost shown on the Dec 15 dock (the engine given to Kennedy, not him); the porch and Walk trimmed to the gestures; ~30 explanation cuts from the 2.3 B-rank list. 19 files, net -539 words; shapes at or under 2.4 per file. Cover v5a unchanged. Plan and change log `notes/book-one-draft-3-plan.md` |
| book1-draft-3.1 | 2026-12-21 | ac6a4b0 | **Cover only.** No text change from 3.0. Cover re-lettered to the series setting (ruling 159, `visual/covers/README.md` § The Stone titles); full build with plates and gallery at the under-7-MB recipe (plates 400 px q30, cover q40): 568 pages, 6.84 MB |
| book1-draft-4.0 | 2026-12-21 | (tag) | **Draft 4: the structural tightening.** Chazz: "we really need to tighten up the first book." Whole-scene folds (19) and sub-scene trims by triage ledger, one reader and one applier per Part, then a seam read per Part; 125,127 words and 68 scenes from 175,487 and 87; days uneven, Dec 18 one entry. Plan, ledgers, fold map and seam notes under `notes/book-one-draft-4-*.md`. Render: scene headers as ornaments, no end-scene markers (the journal). Same cover |
| book1-draft-4.1 | 2026-12-21 | (tag) | **Grammar pass** (Chazz: "then i want a grammar check pass"). Objective errors only, one reader per Part plus `tools/grammar-sweep.py`: eight changes in all (US spelling made consistent: stories, color, grey; one verbless sentence in p1/22; double hyphens to the book's em dash). Logs `notes/book-one-draft-4-grammar-part-{1,2,3}.md`. 125,115 words. Delivered as the full PDF (plates and gallery) and the text-only PDF |
| book1-draft-5.0 | 2026-12-21 | (tag) | **Draft 5: the Fairway method on Book 1** (Chazz: "we really gotta shorten this story without losing whats important"). Paragraph pass, sentence pass (five-part test), seam/voice/grammar readers, a verify-then-apply fixer per Part, lead restores. 111,058 words from 125,253 (-11.3%), 65 scenes from 68 (p1/25, p2/06, p3/22 folded). Rulings 163-169 in the text: Joel only as a one-word opener on seven entries; men in evening dress at the Ball; the Red Bricks dam to Plantation Walk; Flat Rock does not leave; the Captive Mind is Fairway's house; the ring lineage; Mr. Panorama's house at the head of the cove, no island. Logs `notes/book-one-draft-5-*.md`; plan `notes/book-one-draft-5-plan.md`. Same cover |
| book1-draft-5.1 | 2026-12-22 | (tag) | **Lamar from 2003, and Dec 1 ends at the fire** (Chazz: 'talk about lamar in the past or in a way that evades time'; 'Clay and Lamar sit by the fire for a beat'). Clay never holds Lamar in the narrator's present: anchor 'the girl I loved in a town built on lies', five framings, every present-tense line to the past (voice/register-arc.md § Naming Lamar). The Limerock ferry run cut: the six leave the dock two by two in their own boats, then The Fire (p1/03 renamed), then bed; the Fon Brun first appears at Lamar's Dec 3 request (p1/10), Vance goes to school by dinghy. About 110,600 words. Logs notes/book-one-draft-5-1-lamar-log.md, -dec-1-log.md. Same cover |
| book1-draft-5.2 | 2026-12-22 | (tag) | **Seam fixes after the Dec 1 rewrite** (reader book-reader-1, fixer book-editor-1): the last channel callbacks (p2/03:95, p1/13:49, p1/24:85), p1/16:124's lost origin, the fire banked, the lantern lit; ledgers s1e01/s1e02/timeline/scene-state/relationships brought to the fire. 109,590 words (text lines). Log notes/book-one-draft-5-2-fixes-log.md |

2026-12-21, covers only (no new tags): the five covers re-lettered to one series setting and the published titles
changed to *Stone of Entropy*, *Stone of Silence*, *Stone of the Eternal* (`visual/covers/README.md` § The Stone
titles). The locked PDFs still carry the old titles and lettering; the next build of each book takes the new ones.

2026-12-21, builder: Chazz, "take out all of the 'scene n' and 'end scene' text. this needs to be a journal." From
the next Book 1 build every scene header ("Scene 3", "Cold Open", "Coda") renders as a section ornament and the
drafters' "*End scene.*" markers are dropped; the day entries (Episode N, the date) are the only headings. The
manuscript files keep their headers for the drafters.

| fairway-draft-4.0 | 2026-12-21 | (tag) | **Draft 4: the house, the Reader's Path, Flat Rock only, Fairway knows.** Chazz's four points (`notes/briefs/2026-12-21-the-fairway-draft-4-brief.md`; rulings 160-162): the Limerock house is Hillside Manor before the dock, dead and old, described once (ch 6) and passed once (ch 11), never named; the Step as Fairway's reading shelf, trips up the Limerock in 1887, 1888 (twice) and 1889; on the last climb "This is the Reader's Path", bare; the whole story in Flat Rock, Laurel Park never written, other places names only; Fairway's knowledge as gesture, never stated. Plan `plot/the-fairway/draft-4-plan.md`, audit, applied notes A/B and seams under `notes/the-fairway-draft-4-*.md`. 38,900 words (from 39,252). Cover: the series-lettered v4b |

| fairway-draft-4.1 | 2026-12-21 | (tag) | **Restraint and the kingdom.** The lead's assessment of Chazz's voice brief: the stars defence cut from seven sentences to three; ch 6 and 9 announcing moves cut; one worked inference from a girl's letter in ch 10; the Tuxedo crossing unnamed. Point 5 (Chazz, verbatim in the brief): Hannah's only Park trips are the Step with Fairway; the errands placeless; three touches of Flat Rock as a place nobody leaves (ch 1, 6, 9), nothing stated. `notes/the-fairway-draft-4-1-applied.md`. 38,824 words |

| fairway-draft-4.2 | 2026-12-21 | (tag) | **The announcing cut.** Chazz: "cut most of her saying she wont tell and let her just not say anything and move on." Twenty-one cuts and recasts across ten chapters: every "I will not give / had better be said / you shall have / must be told / a stranger will / as I have said" move gone but two (ch 6 "He was shy, and you must have that from me"; ch 11 "the hour is enough"). `notes/the-fairway-draft-4-2-applied.md`. Reader-"you" now under its floor in ch 3, 8, 9 by design. 38,580 words |

| fairway-draft-4.3 | 2026-12-21 | (tag) | **One fix, Chazz's.** Ch 11: the last trip to the shelf opens "Fairway and I went up" so that, after the dam engineer's tea, the "we" cannot be misread for a beat. Chazz on 4.2: the Valley Hill letter "the best addition"; the stars cut kept; the train ending unchanged; "Then I'd put 4.2 in front of a reader who's never heard of Nevermere." No other change |

| fairway-draft-4.4 | 2026-12-21 | (tag) | **The tightening pass.** Chazz: "tighten up little sentences that dont add any value, every sentence needs to move the story further." Three editors, one test per sentence (a fact used later, a turn, a gesture that works, a line of his, a beat of rhythm; else cut), set pieces protected, every cut logged verbatim with a reason (`notes/the-fairway-draft-4-4-log-{A,B,C}.md`); the lead restored two cuts (ch 5 "very nearly enough", ch 9 "A word is for the things..."). 38,582 to 36,098 words (-6.4%) |

| fairway-draft-4.5 | 2026-12-21 | (tag) | Chazz's read of 4.4: two cuts restored (ch 1 the dark-lamps excuse, "it would be strange if they were lit"; ch 1 the parasol over the trombone) and one typo fixed (ch 9 "dusk,."). His pick for a fresh reader; no further cuts before that read. |

| fairway-draft-4.6 | 2026-12-21 | (tag) | **Voice-integrity and grammar passes** (Chazz: "make sure the voice of hannah stays consistent throughout... then a grammar pass to make sure nothing is malformed"). Three voice readers against voice/hannah-voice.md, 75 fixes (4.4 seams, leftover announcing, inverted I-opener dodges, four continuity slips; `notes/the-fairway-draft-4-6-voice-log.md`); then three grammar readers, 19 fixes (`notes/the-fairway-draft-4-6-grammar-log.md`). "my friend" rule aligned to ch 6:37. 35,849 words. |

| fairway-draft-4.7 | 2026-12-21 | (tag) | Chazz's read of 4.6: restored ch 9 "He kept his word to himself, and to me." and the contraction in the last line ("it's never been late"). No other change. |

| fairway-draft-4.8 | 2026-12-21 | (tag) | Rulings 164, 168, 169 applied: the belles (Flat Rock's coming-out under the first Poinsettia ball; men's arms; Lettie kept), Fairway's ring planted (ch 2) and given on the platform (ch 11, "keep it protected"), Mr. Panorama off the island to the old house up the Limerock in the Park ("the old man up the channel"). 36,008 words. `notes/the-fairway-draft-4-8-applied.md` |

| book3-draft-2.2 | 2026-12-21 | (tag) | Ruling 169 (no island): ch 18 the aunt goes "up the Limerock to the cove" after the Ball; the man's sentence comes "from the cove". Ruling 164 (ch 18:111, Sophie walks with nobody at her side, the aunt left at the table). `notes/books-2-4-canon-sweep-2026-12-21.md` |
| book3-draft-3.0 | 2026-12-22 | (tag) | **Draft 3: the Fairway method on Book 3** (R1). Audit, book-editor-3 pass (frames, trailers, the glass and four years spent, Wait once, folds; ruling 172: the Walk is not a Machine name, the head of the cove, along the Bricks, exact porch lines), reader, fixes (31: the door at 07:121, frame-rule 3 at 14:67/115, the folder sent, 21:187's origin). 64,647 -> 57,553 words (text lines). Logs notes/book-3-draft-3-log.md, -fixes-log.md; review notes/reviews/book3-draft3-2026-12-22-book-reader-3.md |
| book4-draft-1.1 | 2026-12-21 | (tag) | Rulings 166, 169: ch 08 retitled *The House at the Head of the Cove* (file renamed); Laurel's 1758 house and Panorama's land are the cove head in what became Laurel Park, no island anywhere in the book; ch 17 Hillside Manor the second house, the water calling it first; ch 19 Flat Rock lit, every door shut, nobody abroad but the Machine's men. Same sweep note. |
| book4-draft-2.0 | 2026-12-22 | (tag) | **Draft 2: the Fairway method on Book 4** (R1). Audit, book-editor-4 pass (signposts and page-reports cut; rulings 161/167/168 applied: could-not-be-told narrowed to Hannah, the ring handed on the platform seen from the last car, Captive Mind joined; ruling 173 arithmetic), reader, fixes (35; ruling 174: the 1985 handing-over through Mr. Brun, the last train as The Fairway has it, Laurel under the table, Pete Mart). 59,578 -> 55,714 words (text lines). Held CANON?: last train vs the Fall day, the rails after Fairway, 1895, Ilene Stork, oak room, Hannah seeing Hark after 1889. Logs notes/book-4-draft-2-log.md, -fixes-log.md; review notes/reviews/book4-draft2-2026-12-22-book-reader-4.md |

