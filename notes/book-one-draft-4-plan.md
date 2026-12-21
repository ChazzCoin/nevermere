# Book One, Draft 4: the structural tightening (opened 2026-12-21)

Chazz, 2026-12-21: "i think we really need to tighten up the first book" and, on the plan below, "lets do the
structural tightening. then i want a grammar check pass." Draft 3.1 is frozen at tag `book1-draft-3.1`
(175,487 words, 87 scenes). Draft 4 changes the shape, not the sentences: whole scenes are cut or folded, and days
are allowed to go uneven.

## Why a structural pass

| draft | words | what the pass was |
|---|---|---|
| 1 | 185,582 | the full rough |
| 2.4 | 176,026 | continuity and restraint, line level |
| 3.0 | 175,487 | the folder's cost, explanation cuts, line level |

Three line-level drafts took 5 percent off. Book 2 is 86k, Book 3 65k, Book 4 60k. Book 1 gives every story day
four scenes and seven to nine thousand words regardless of what the day turns: it was drafted to a four-scene spine,
and the quota is still in it.

## Target

About **120,000 words** (a third off): Part 1 about 38k (from 56.5k), Part 2 about 38k (from 55.7k), Part 3 about
44k (from 63.3k). The number is a guide; the rule below decides each scene.

## The rule for a scene

A scene stays only if, by its end, Clay **knows, wants, or does** something he did not at its start, and no kept
scene already carries that change. Atmosphere, the Park, the boats, the Machine, the family, the football: the kept
scenes carry all of it, and an establishing beat the reader has had does not need a second scene to have it again.

Verdicts:
- **KEEP**: stays as it is (line edits only if a fold lands in it).
- **TRIM to N**: stays, cut to about N words; the ledger says what goes (a sub-scene, a second conversation, a
  reprise).
- **FOLD into pN/NN**: the scene goes; the two to five things it carries that nothing else does land in the named
  scene (a line, a fact, a gesture), and the ledger says where.
- **CUT**: the scene goes and nothing is carried; or one fact is carried, named.

Days may end up with one scene. The journal frame allows a day of two paragraphs; Clay can say a day was a Tuesday.

## Protected (from the Draft 3 brief and rulings 129/132)

- The Step speech's five lines (p1/01); the ride home from the Jump (p1/03); the good day with Lamar (p1/13 and the
  Monday round the lake); Lamar's letter (p2/17); the Telling (p2/24); the folder scenes (p1/15, p3/04); the Red
  Bricks (p2/02); the Dec 15 dock (p3/02); the porch (p3/27); the Walk and "Now" (p3/28); the door (p3/29); the
  Dec 22 dock (p3/30); the library (p3/31).
- Every line of Book 1 that Book 2, 3 or 4 quotes verbatim (their header comments cite `pN/NN:lines`): a kept line
  may move with a fold, it may not vanish. The scene index (`notes/book-one-draft-4-scene-index.md`) says who cites
  each scene; the triage reader checks the citing chapter's header for what it actually takes.
- Voice quirks stay alive somewhere (Clay sniffs; Ron's earphones; Kennedy's hair; Rachel's sleepwalking; Fake).
- Shape caps (`voice/sentence-shapes.md`); the KEEP-Joel addresses; `voice/narration-rules.md`.

## Process

1. Triage ledger, one reader per Part, no prose touched: `notes/book-one-draft-4-ledger-part-{1,2,3}.md`.
2. The lead consolidates, checks the sum against the target, resolves cross-Part dependencies, and writes the
   verdict list into this file (§ Verdicts).
3. Appliers, one per Part: cuts (`git rm`), folds (the carried lines land, the seam reads as one scene), trims;
   header comments updated; `tools/shapes.py` and `tools/voice-stats.py` run on every changed file; every reference
   in the surviving Book 1 text to an event of a cut scene found by grep and recast.
4. Lead: whole-book read of the seams and the day openings; plates manifest (`tools/pdf/assets-book1.py`) checked;
   tag `book1-draft-4.0`; later-book header cites to cut scenes re-pointed; `ledgers/` noted as pre-Draft-4.
5. Grammar pass (Chazz's second ask): objective errors only, then tag `book1-draft-4.1` and build.

## Ledger row format (for the readers)

```
### pN/NN  <file>  (<words> words)
- what it changes: <Clay knows / wants / does ... by the end; or: nothing new>
- what it repeats: <scenes that already carry it>
- carries (unique): <facts, lines, gestures nothing else has; quote the line if a later book cites it>
- cited by: <from the index; and what the citing chapter takes, from its header>
- depends on it: <later Book 1 scenes that refer to its events, by grep; the phrase>
- verdict: KEEP | TRIM to N (<what goes>) | FOLD into pN/NN (<what lands, where>) | CUT (<what is carried, where>)
- words after: N
```

## Applied (2026-12-21): Draft 4.0

Three triage ledgers, three appliers, three seam readers (`notes/book-one-draft-4-ledger-part-{1,2,3}.md`,
`notes/book-one-draft-4-seams-part-{1,2,3}.md`, `notes/book-one-draft-4-fold-map.md`). Result: **125,127 words, 68
scenes** (from 175,487 and 87). Nineteen folds, no scene cut outright: every scene carried a line a later book quotes
or a callback a later scene needs. Days run from 2,700 words (Dec 22) to 8,100 (Dec 1); Dec 18 is one entry. The
4 percent over the 120k guide is lines Books 2-4 quote, kept on purpose. Shapes: every remaining OVER is in protected
or later-book-quoted text. Later-book header cites to folded scenes point at the receiving scene per the fold map.

Open for Chazz, found by the readers and older than the cuts: Pete promised "at the dark" (p1/27) never appears in the
boathouse (p1/28); Matt Smith has no beat after Dec 11 (p2/13) and a Matt Aurthur in the Machine blurs him (p2/26);
Bishop's body is never accounted for (p3/22 only); p3/28 "She had come up my water to hunt" reads as Rachel where
Lamar is meant; Ron is unmentioned in the Dec 20 Fairway scene; Neko first appears in p2/20 with no Part 1 mention.

