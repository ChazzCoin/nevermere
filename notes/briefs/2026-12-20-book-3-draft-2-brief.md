# Book 3 Draft 2: applier brief (2026-12-20)

Chazz: "lets now work on updating book 3 for sophie." The plan with per-chapter directives is `notes/book-three-draft-2-plan.md`
(read § Rules, § The read-through test, § Chapter directives for your chapters). The review that set it is
`notes/audits/2026-12-20-book-3-review.md` (read § 1a-1c for your chapters' breaks and trims; § 2b-2c for the voice).
Canon written today from Chazz's direction: `bible/melancholia.md` § Mirror cities (and the amended cadence rules under
it), `bible/mythology.md` § Sophie and Hark, 1998 to 2002, `bible/book-of-alignment.md` § The Book of Silence (the
Draft 2 weighting paragraph). Voice: `voice/sophie-voice.md`, whole file, especially § Chazz's brief restated and
§ Checkable rules (16 rules; the "Keep verbatim" list). The current text is tagged `book3-draft-1`.

**Read the benchmark first:** `manuscript/book-3-silence/01-two-walls.md` as re-drafted by the lead, against
`git show book3-draft-1:manuscript/book-3-silence/01-two-walls.md`, to see what a re-draft keeps and changes.

## Method, per chapter

1. Read the chapter in full. Read its header comment: `agrees with:` cites Book 1 scenes by file:line from before the
   restraint pass; open each cited Book 1 file at HEAD (`manuscript/part-1-whos-the-girl/`, `part-2-death-of-the-first-
   crusade/`, `part-3-forever-in-time/`) and grep for the lines, because 1,471 Book 1 lines were cut and 630 added; re-point
   the header to HEAD. Where the chapter touches Book 2 (ch 16, 17, 19), read the Book 2 chapter at HEAD
   (`manuscript/book-2-entropy/`) for the facts it fixes.
2. Re-draft the whole chapter with Write. The rhythm and register change; the facts do not. Every ruled fact, every
   `<!-- CANON? -->` comment, every quoted line, the chapter's title and last line (unless the plan says otherwise) stay.
   Then fold in the chapter's directive from the plan: what it gains (the new direction), what it loses (trims), the sync
   fixes by break number.
3. The voice, in practice (the benchmark shows each): she is the quiet girl at the back of the room; she sets a fact
   down as you set a cup down in a house where someone is sleeping. Short paragraphs. Her "and" chain is hers, one long
   breath a section, ending on a thing. She speaks to Laurel as the child spoke to her ("You used to come down."). She
   says "the boy", never "Clay" in narration. She does not refuse (Clay's "I am not going to"), she does not announce
   ("I will come to", "I am going to"), she does not say "I knew" when she can say what she saw and what it was the second
   time of. No day names, no clock times, no counts, no "report", no rule-as-justification ("A house with one boat is a
   house with one door"). No inversions to avoid "I". No nose. Nothing of Clay's narration or interior in her mouth: she
   has not read his book. Knowing in advance is weariness, never triumph; peace, never control. Hark is seen from inside
   trust: what he did and said, not what he is; the work they did together shown as work. Melancholia reads as Nevermere
   with the names changed, and the reader is let feel it a page before she says it. Time travel is named plainly and never
   explained; the prophecy is touched, not given. The catastrophe is never named; where Melancholia was is never known;
   the train is never ridden; the stone's quarry never said.
4. Run `python3 tools/voice-stats.py manuscript/book-3-silence/<file> --narrator sophie --targets`. Every `!` is recast,
   not swapped. Then `git show book3-draft-1:manuscript/book-3-silence/<file> > /tmp/<file>` and `python3 tools/shapes.py`
   on both: no shape OVER in the new file unless it was OVER by as much in the old.
5. Grep your callbacks to other Book 3 chapters (ch 1's frame promises; ch 21's "three walls"; the names in ch 4, 5, 9
   only; the lamp's two nights; Hark's "when"). Ch 1 is already re-drafted on disk; read the current file, not the tag.
6. Do not commit. Report per chapter: words before and after; stats rows still missing and why; header re-points;
   sync fixes made by break number; any CANON? you added; anything unresolved. The lead commits by exact path.

## Assignments

A = ch 02-05 (the mirror city lands in ch 5; Born Curious and time travel named in ch 3). B = ch 06-09. C = ch 10-13
(the passage named plainly in ch 10; Hark on the page in ch 13). D = ch 14-17 (the choice made in fear in ch 16; March
hulls and the autumn in ch 17). E = ch 18-21, **starting with ch 21**, then 19, 18, 20 (Chazz's order of revision).

## What not to do

No new facts; no new scenes beyond the directives; no Book 1 or Book 2 contradiction; no em dashes; no modern idiom;
no changing a chapter's title; no committing; no touching a chapter outside your assignment; no reading your own
transcript. If a tool call is refused with COMPACTION BUDGET SPENT, write `.claude/scratch/STATE.md` with the chapter you
are in and what is done, and end with `PARTIAL: resume from .claude/scratch/STATE.md`.
