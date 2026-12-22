# Review R3: Book 1 Dec 1-3 after the fire rewrite, and Lamar's side (book-reader-1, 2026-12-22)

Item #12 (R3, review). Read at HEAD `e98d7fc` (R3 committed as `dffc684` and `e98d7fc`; p1/03 now
`03-dec-01-the-fire.md`). Files read by range: p1/01:95-121, p1/02:12-37, 125-230, p1/03 whole, p1/04:1-24,
p1/05:38-95, p1/07:1-12, 57-64, p1/08:1-14, p1/10:13-31, p1/16:11-18, 116-126, p1/17:20-26, p2/03:93-96; B2
01:1, 75-101, 03:50-66, 07:169. Voice: `voice/narration-rules.md`, `voice/register-arc.md` (Naming Lamar, Week 1),
`voice/lamar-voice.md` rules 1, 11, 13; `bible/objects.md:204-235` (the Fon Brun, the dinghy rule).

Tools run: `tools/shapes.py` and `tools/grammar-sweep.py` on p1/02, 03, 05, 07, 10, 17 and B2 01, 03, 07. Shapes:
no new OVER (p1/10 "said nothing" ×1 pre-existing; B2 03 "the thing" ×2 inside speech, declined by book-editor-2).
Grammar-sweep: only pre-existing hits ("Alright" in dialogue p1/02:74; the lower-case notes p1/07:57, p1/17:188).

## The lead's checks

| check | result |
|---|---|
| Fon Brun first appears at p1/10 | Holds. `grep 'Fon Brun\|FonFon' manuscript/part-1-whos-the-girl/` → first hit 10:23; nothing in 01-09. The intro paragraph matches `bible/objects.md:204-210` (custom, parents' gift, cabin, he dislikes taking her out). |
| No trace of the Limerock ride on Dec 1 in either book | **Fails in two places**: p2/03:95 (Book 1) and B2 03:59. See S1, S2. Also p1/16:124 leans on the cut long way (S3). |
| Kennedy's hair, Pete's title | Holds. p1/02:220 "with the front of her hair in her mouth"; p1/02:222 "Get some sleep, Mr. President". |
| Dinghy rule broken Dec 2 | Holds. p1/05:79 "the first time I had": no earlier passenger in the dinghy in any book (`grep -rn dinghy manuscript/`). p1/05:45 "Take the dinghy if you want" is Lamar running it alone: no clash. |
| "this time" Dec 5 | Holds. p1/17:25 reads against p1/05:79; bible usage rule (Fon Brun when carrying anyone) restored. |
| B1 fire and B2 ch 1 tell one night | Holds line by line: blanket on the bench, put on without looking (03:15 / 01:85); chin, arms under the coat, *Not tonight* (03:17-21 / 01:89); the coals grey (03:31 / 01:93); "Stop that" ... "That isn't how money works, Clay" (03:33-39 / 01:95-97); she goes up because of the ceremony (03:41 / 01:97); three engines (02:226 / 01:81). One small grain at S4. |

## 1. Seams

**S1 (reopen). p2/03:95** (Book 1, Dec 8):
> She did not say *not tonight*, as she had the first Sunday, in the channel.

Disagrees with p1/03:21 (now said at the fire on the dock) and with B2 07:169, which was already moved: "the thing I
had said at those same coals on the first Sunday of the month". The Dec 8 scene is at the same fire.
Recast: *She did not say* not tonight*, as she had the first Sunday, at this same fire.*

**S2 (reopen). B2 03:59** (Dec 3):
> Under it was the doorway of the light, once more, the one I had stood in on the Sunday with your father's blanket on my shoulders.

"The doorway of the light" was the Fon Brun's cabin lamp on the Dec 1 Limerock ride (old B2 ch 1:83-99, cut by #11;
`grep -rn 'doorway of the light' manuscript/` → this line only). On Sunday she now wore the blanket on the bench at
the fire, and the Fon Brun was not out. B2 10:51 keeps her habit ("I had the cabin doorway and a mug, because that
is where I stand"), so the want survives without the Sunday.
Recast: *Under it was the cabin doorway, where I stand on a boat.* (The next line, "A dinghy would not give me
that.", then reads clean.)

**S3 (reopen-level, dangling). p1/16:124** (Dec 4):
> I brought her up out of the water and ran home through the Limerock with the willows black and nothing on the water, and I skipped the long way. It was the first time that week I had.

Its origin was the Dec 1 long way home down the Limerock with Lamar (old p1/02 "I knew I was going to take it again.
The long way home with Mar was the part of my life I had been most willing to defend", and old p1/03), both cut. No
long way by water is left on Dec 1-3 (p1/01:27 and p1/02:43 are the walk down the Reader's Path, not this).
Recast: *...with the willows black and nothing on the water, and I did not take the long way. There was nobody
aboard to take it for.*

**S4 (low). p1/03:43** vs p1/03:31 and B2 01:93:
> Then I banked what was left, ash over the red, as Pete had taught me,

p1/03:31 "The coals went grey too soon"; B2 01:93 "The red went out of the coals and we stood". Grey coals can hold
heat under them, but with Lamar's line the "red" reads as a slip.
Recast: *Then I banked what was left, ash over the last of the heat, as Pete had taught me,*

**S5 (low). p1/07:7, 9** (Dec 2):
> I tied the dinghy at my dock and went up to the house for my father's lantern. ... I got the lantern and I went.

The lantern is fetched in daylight and never seen again in p1/07 or p1/08 (`grep -n lantern` → only 07:7, 07:9 and
other men's lanterns at 08:65, 89). An object fetched by name and then dropped. Either show it once at 07:63 (*I
untied from the iron ring, lit my father's lantern in the bow, and started the dinghy...*) or fetch something with
no further duty (*went up to the house for my coat*).

**S6 (checked, holds). p1/16:120** "this time she stopped at the top and turned around and looked back at my boat":
its old origin (Dec 1, South Cove, she went up her dock without looking back) is cut, but p1/02:222 now gives it
one ("sat facing the house, not us"). No change.

**S7 (for the lead, not prose).** Ledgers still tell the old Dec 1-2:
- `ledgers/episodes/s1e01-dec-01.md:12` (scene 3 row: "The Limerock Channel", Fon Brun ferry), `:47-49`, `:112`
  ("Rant home: the Channel"), `:130`, `:171`, `:191` (Fon Brun intro at 02:330-337), `:211`, `:239`.
- `ledgers/episodes/s1e02-dec-02.md:150` (Vance "on the Fon..."; now the dinghy).
- `ledgers/relationships.md:86, 389, 426` ("Ep 2 / Fon Brun" labels).
- The Fon Brun's first-appearance row (narration-rules 3 says the ledgers name where each lands): now p1/10:23.

**S8 (low, pre-existing). B2 01:1** doubles cite "Ep 1 sc2 dock (02:60-95, 220-250, 290-335)": p1/02 is 230 lines
(226 before R3). Recast the cite to file only, as book-editor-2 did for other headers: *Ep 1 sc2 dock (02)*.

## 2. Voice

**V1 (note, register arc). p1/03 whole.** Week 1 asks for "the poetic burst held longer than the benchmark would
normally allow" when Lamar is on the page (`register-arc.md:27`). `s1e01-dec-01.md:112, 171` named the old channel
run as Dec 1's held rant; the lead's trim cut "She was the warm thing the whole cold night had been arranged
around..." on the ground that the burst lives at the dock. What is left at the fire is one sentence (03:29 "For as
long as the coals held ... on the most beautiful water God ever put in a mountain."). It reads well; whether Dec 1's
last scene with her still carries the Week 1 rant is a degree call. The arc says note, not reopen. If wanted, the
cut paragraph restores cleanly after 03:29.

**V2 (low, knowledge). B2 01:83:**
> The son of that house should have sent me up to bed and sat with his father's maps until morning.

Near-verbatim of Clay's private thought at p1/03:9 ("send Lamar up to bed and go sit with my father's maps until the
sun came up"). Lamar can guess it; the match makes it read as his interior in her mouth.
Recast: *The son of that house had a dead man and a curfew to sit up with. You sat down beside me instead.*

**V3 (low, voice). p1/03:15:**
> A dead man's blanket became a different object when she put it on.

Six lines after "I had a dead man's news in my chest" (03:9, McWaters). Two dead men, one phrase; the blanket's can
be read as McWaters'. Pre-existing wording, made closer by the cut.
Recast: *My father's blanket became a different object when she put it on.* (and 03:15's opening "My father's
blanket was on the bench" → *The blanket was on the bench*, to avoid the repeat.)

**V4 (note, frozen). B2 01:89** "I said: *Not tonight.*": lamar-voice rule 11 keeps italics for "a line of his she
keeps"; this is her own line. Frozen (Book 1 quotes it; pre-existing). No change; flagged so the rule's wording can
name the exception.

**V5 (note).** B2 03:61 "the thing" ×2 trips shapes inside reported speech; book-editor-2 declined with reason.
No change.

Checked and clean: Naming Lamar (p1/03 "my girl, my Mar, Marmar" is past-framed; no present-tense statement about
her); Joel not named in p1/02-03 new text; no narrating-the-narrating; lamar-voice rule 13 (exits in ch 1: 2, the
fire's named once, flatly); no quotation marks in B2 01:79-97.

## 3. Grammar

**G1. p1/03:15:**
> I have watched it happen to a hundred things, my fleece, the kitchen, the word *we*, and never once got used to it.

With the em dashes gone, the list reads as a run of objects of "watched", and "and never once got used to it" hangs
off "the word *we*".
Recast: *I have watched it happen to a hundred things: my fleece, the kitchen, the word* we*. I never once got used
to it.*

No other objective errors found in the changed lines.

## CANON?

None proposed. One question for the lead only: the bible's usage rule (`objects.md:217-219`) is dinghy alone, Fon
Brun with anyone; p1/16:122 (Dec 4, alone in the Fon Brun, not called a breach) and p2/01:21 (Dec 8, "against the
rule") were already in the text before R3. R3's Dec 2 break is consistent with both; no action unless the lead
wants p1/16 to notice.

## Verdict

R3 does what Chazz asked: Dec 1 ends at the fire with everyone leaving on their own, the Fon Brun first appears
when Lamar asks for it, and the two books tell one night. **Not clean yet:** two callbacks still put the night in the
channel (S1 p2/03:95, S2 B2 03:59) and one leans on the cut long way (S3 p1/16:124). Pass after those three recasts.
The rest are low or notes.

Counts: Seams 8 (3 reopen-level, 3 low, 1 checked-holds, 1 ledger list for the lead); Voice 5 (2 low, 3 notes);
Grammar 1.
