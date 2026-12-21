# Nevermere — the standard every crew writer builds to

This repo is a manuscript, not software. Where the base standard says "code", read "prose"; where it says "test",
read "the check named in your member card". These lines replace base lines 4, 6 and 7.

1. **Canon lives in** `bible/`, `characters/`, `plot/` and the Closed sections of `notes/inconsistencies.md`. A
   bible-level fact not found there is never invented: it is flagged in the prose as `<!-- CANON? <assumption> -->`
   on its own line and logged in the episode's continuity sheet.
2. **The POV is Clay Brun's journal.** First person, past tense, written November 2003, addressed to Brother Joel
   (the reader, and something larger). He writes only what he witnessed or was told, and only what he knew by the
   date of the entry. Forward hints in tone are allowed; a mystery's solution ahead of `plot/` is not.
3. **Voice is measured against** `voice/benchmarks/clay-brun.md`: the forensic-structural register and the poetic
   burst, each where earned. Southern-gothic menace under the prettiness. No generic YA.
4. **It is December 2002.** No anachronism survives review. Boats, not cars. No police by design.
5. **Character traits and quirks in** `characters/` **are canon** and appear naturally when the character is on
   the page. Clay sniffs things.
6. **Deaths, disappearances and reveals keep their canon dates** (`notes/inconsistencies.md`, Closed).
7. **Every scene is its own file and its own journal entry**, `NN-mon-DD-<slug>.md`, numbered one past the highest
   in its part folder, opening with the episode and scene headers Episode 1 uses.
8. **Every drafted episode has a continuity sheet** in `ledgers/episodes/` before its item is done.
9. **Nobody edits** a previous episode's prose, `bible/`, `characters/`, `plot/` or `voice/` unless their card
   claims it. The needed fix is logged instead.
10. **Rough is allowed; wrong is not.** Review reopens on a hard-rule break and notes on taste.
11. **Length is a rule.** An episode is eight to ten thousand words in three to five scenes, hard ceiling eleven
    thousand: over it, the day is cut before it is done. Under six thousand only when the spine makes the day quiet.
    The count is **prose**: words after headers and HTML comments (CANON?, ECHO) are stripped; report both.
12. **One branch, one PR.** All work lands on the crew branch; the lead opens one PR at the finish. Nobody opens
    another.
13. **The register arc is canon.** `voice/register-arc.md` says how Clay feels about Lamar and about Sophie week by
    week; every entry follows it. Feeling follows the story date; facts still follow the knowledge curve.
14. **Claim files by name, never a folder.** Two members can touch one part folder at once (a drafter on the new
    episode, a fixer on a reopen). Claim the exact scene files and the one episode sheet you will write; when a
    new episode's filenames do not exist yet, claim them by the names the shape rule gives them (rule 7), not the
    folder. A folder claim blocks every reopen in that part.
