# Sentence shapes — a rule for every narrator (Clay, Lamar, Sophie)

Chazz, 2026-12-10: *"We use the same descriptive transitions. Like 'the way …'. We need to be better about not overly
repeating a way of forming sentences and descriptive structure."* Measured the same day, per 1,000 prose words:
"the way" 3.4 (Book 1), 1.9 (Book 2), 3.5 (Book 3); "That is / That was" as a sentence opener 1.3 / 1.4 / 1.9;
"the thing" about 1.0 in all three; "and I did not" about 1.2. These are the drafting model's habits, not the
characters'. They flatten three voices into one.

## The rule

A construction is a tool, not a cadence. No recurring shape may become the way a chapter sounds. Caps per 1,000 prose
words, checked by `tools/shapes.py` (paste its output in the chapter sheet; the reviewer hand-checks and counts):

| shape | cap /1k | what to do instead |
|---|---|---|
| "the way [someone does something]" as a comparison | 0.6 | a verb that carries the likeness; a plain metaphor; or no comparison, the thing itself |
| "That is …" / "That was …" opening a sentence | 0.5 | begin on the noun or the act; let the previous sentence land without a gloss |
| "the thing" (the thing I kept, the thing he said) | 0.4 | name it |
| "and I did not …" / "and I do not …" | 0.5 | end the sentence; the refusal is in what is absent |
| "which is / which was …" trailing clause | 0.4 | a new sentence, or cut |
| "the one thing / the one wrong thing" | 0.2 | Sophie's device only, and once a chapter at most |
| "a man who / a woman with …" | 0.3 | the name, or the act, not the category |
| "the only …" | 0.4 | only when it is literally the only |
| "I know now / I know that" | 0.15 | hindsight is in the tense already |
| "as if" | 0.3 | commit to the image or drop it |
| "I think" | 0.3 | state it or don't |
| "which is to say", "the kind of", "the sort of" | ~0 | cut |
| one-clause aphorism closing a paragraph ("and stopped." "said nothing.") | 0.1 | one per chapter earns its weight; more is a tic |

Also, judged not counted: no two consecutive paragraphs built on the same frame (statement, qualification, short
aphoristic close); vary where the comparison sits (open, middle, end, absent); vary sentence openings across a page
(not three in a row beginning "I"); a chapter's images come from its own furniture, not from a stock of likenesses.

## How it binds

- Drafters: run `python3 tools/shapes.py <chapter>` before done; reword every OVER; paste the run in the sheet.
- Reviewers: count the shapes on the page; any OVER is a reopen (crew ruling 119).
- Each narrator keeps the shapes that are theirs by canon: Clay's forensic "put it beside", Lamar's durations and the
  exit not taken, Sophie's one wrong thing in a room. Those are devices, used on purpose, and still under the caps.
- `voice/narration-rules.md` (LOCKED), `voice/lamar-voice.md`, `voice/sophie-voice.md` point here; this file does not
  change what they say, it governs the sentence level under them.

## Also measured (tools/prose-stats.py; voice/literary-review.md § Pass 3)

- No single sentence opener above a quarter of a chapter's sentences ("I" runs 35-40% in first drafts).
- Paragraphs ending on a sentence of six words or fewer: under a quarter (first drafts run ~30%).
- Filter verbs ("I saw / felt / knew") under 3 per 1,000; hedges under 2; -ly adverbs under 4.

## Revisers: a swap is not a fix (2026-12-10, after the first spot check)

Replacing "the way" with "as" or "like", "That is" with "There is", "the only" with "the one", "I know now" with "Now I
know", or "the one thing" with "the one piece / part / habit" keeps the shape under a new word. The lint now counts those
swaps and matches case-insensitively (a sentence-initial "The way" was escaping it). The fix is a verb that carries the
likeness, the object's name, or no comparison. Every change must keep the sentence's subject, its claim, and any
callback the ledgers point at.
