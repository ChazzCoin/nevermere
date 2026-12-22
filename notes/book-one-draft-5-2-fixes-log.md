# Book 1 Draft 5.2: fixes after the Dec 1 seam read (R3 item #20, book-editor-1, 2026-12-22)

Report: `notes/reviews/book1-dec1-2026-12-22-book-reader-1.md` (book-reader-1, item #12). Every finding re-read in
place before applying. Scope: Book 1 Parts 1-3 only; Book 2 findings listed for the lead below. Two Book 1 callbacks
to the cut channel ride that the report did not list (p1/13:49, p1/24:85) found by the item's own check grep and fixed.

## Applied

| file:line | old | new | finding / rule |
|---|---|---|---|
| p2/03:95 | as she had the first Sunday, in the channel. | as she had the first Sunday, at this same fire. | S1 (verified: Dec 8 is at the same dock fire; matches B2 07:169 "at those same coals") |
| p1/16:124 | and I skipped the long way. It was the first time that week I had. | and I took the short way home. There was nobody aboard to take the long one for. | S3 (verified: no long way by water remains on Dec 1-3). The reader's wording "and I did not take the long way" would trip shapes "and I did not"; recast |
| p1/03:41 | ash over the red | ash over the last of the heat | S4 (verified: 03:29 "The coals went grey too soon"; B2 01:93 "The red went out of the coals") |
| p1/07:63 | I untied from the iron ring and started the dinghy and went out of the slough | I untied from the iron ring, lit my father's lantern and set it in the bow, and started the dinghy and went out of the slough | S5 (verified: the lantern fetched at 07:7-9 had no later duty; it is dark by then, 07:11 "a quarter to five and the light was going") |
| p1/03:15 | My father's blanket was on the bench, where somebody had brought it down from his chair and nobody had carried it back up. | The blanket off my father's chair was on the bench, where somebody had brought it down and nobody had carried it back up. | V3 (verified: "A dead man's" six lines after McWaters' "dead man's news"); set up so the father is named once in the paragraph |
| p1/03:15 | A dead man's blanket became a different object when she put it on. I have watched it happen to a hundred things, my fleece, the kitchen, the word *we*, and never once got used to it. | My father's blanket became a different object when she put it on. I have watched it happen to a hundred things: my fleece, the kitchen, the word *we*. I never once got used to it. | V3 + G1 (verified: the list hung "never once got used to it" off "the word we") |
| p1/13:49 | kitchen over the hill, over the channel, over every lit room I have | kitchen over the hill, over the first night's fire, over every lit room I have | not in the report; the item's check grep. Dec 4 list of kept moments named the Dec 1 channel |
| p1/24:85 | I have all of it. I keep it where I keep the channel. | I have all of it. I keep it where I keep the hour at the coals. | not in the report; the item's check grep. Dec 6; "the channel" was the kept hour of old p1/03, now the fire |

## Declined / no change

| finding | reason |
|---|---|
| V1 (p1/03 Week 1 rant, note) | degree call the lead already made in trimming The Fire; the arc says note, not reopen. The cut paragraph is in notes/book-one-draft-5-1-dec-1-log.md § p1/03 trim if Chazz wants it back |
| S6 (p1/16:120 "this time she stopped") | holds, as the reader found: p1/02:222 "sat facing the house, not us" is the new origin |
| CANON? (dinghy rule at p1/16:122, p2/01:21) | pre-existing, consistent with the Dec 2 break; no action, as the reader said |
| Remaining "channel" hits in Parts 1-3 | p1/05:15 (the balcony, geography), p1/08:11 (the boathouse's stone channel), p1/19:83 (television channels), p2/21:29 and p2/22:9 (Panorama Cove off the channel), p3/06:21 and :158 (geography, a corridor). None is the Dec 1 ride |

## Not mine: Book 2 findings for the lead / book-editor-2

- S2 B2 03:59 "the doorway of the light, once more, the one I had stood in on the Sunday with your father's blanket on my
  shoulders" leans on the cut cabin lamp. Reader's recast: "Under it was the cabin doorway, where I stand on a boat."
  book-reader-2 also flags 03:199 for the same cabin doorway on the Sunday.
- S8 B2 01:1 doubles cite "Ep 1 sc2 dock (02:60-95, 220-250, 290-335)" is stale; cite the file only, "Ep 1 sc2 dock (02)".
- V2 B2 01:83 "The son of that house should have sent me up to bed and sat with his father's maps until morning" is near
  Clay's p1/03:9 thought. Reader's recast: "The son of that house had a dead man and a curfew to sit up with. You sat down
  beside me instead." (That line is mine from #11; I agree with the recast.)
- V4 B2 01:89 italics on her own *Not tonight*: frozen, flagged for the rule's wording only.

## Not mine: ledgers still telling the channel (report S7)

- `ledgers/episodes/s1e01-dec-01.md:12` (scene 3 row "The Limerock Channel", Fon Brun ferry), `:47-49`, `:112` ("Rant
  home: the Channel"), `:130`, `:171`, `:191` (Fon Brun intro at 02:330-337), `:211`, `:239`.
- `ledgers/episodes/s1e02-dec-02.md:150` (Vance "on the Fon..."; now the dinghy).
- `ledgers/relationships.md:86, 389, 426` ("Ep 2 / Fon Brun" labels).
- The Fon Brun's first-appearance row: now p1/10:23.

## Checks

- `grep -rn 'channel' manuscript/part-[123]-*/` -> seven hits, none the Dec 1 ride (listed above).
- `python3 tools/shapes.py` on p1/03, 07, 13, 16, 24 and p2/03 before and after: no new OVER.
- `python3 tools/grammar-sweep.py` on the six: no new findings.
- Files left uncommitted for the lead's commit by path: the six manuscript files and this log.
