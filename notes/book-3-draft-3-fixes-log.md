# Book 3 Draft 3: fixes after the reader's report (book-editor-3, item #22, 2026-12-22)

Report: `notes/reviews/book3-draft3-2026-12-22-book-reader-3.md`. Every finding was re-read in place before anything was
changed; all 23 findings held. Line numbers are the Draft 3 working-tree lines (commit e98d7fc). Exact-match replacements,
each asserting the old string occurs once; the old strings were grepped across `manuscript/` outside Book 3 (generic hits only).
32 replacements in 18 files. Prose: 57,482 -> 57,463 words.

## Reopen-level items (both applied)

- **S1 07:121** [contradiction with 07:129] CHANGE: "I looked at nobody, and went past our door without stopping in it, for
  the first time in my life, because there was no need. I knew from the street" -> "I looked at nobody, and came to our door,
  and did not need to stop in it. I knew from the street". 07:129 now reads as her stopping anyway.
- **V1 14:67** [frame rule 3: his interior] CHANGE: "He did not know anyone could. He thought the dark was his, and I let him."
  -> "He did not look up at the hill, and I let him have the dark."
- **V1 14:115** [frame rule 3] CUT: ", thinking the dark was his" (sentence ends "with the light off.").
- **V1 14:113** [frame rule 3; a third instance the report did not list, found by grep after the done note] CHANGE: "when he
  thought the dark was his." -> "when the light was off."

## Seams

- S2 18:33 [cross-book: p1/15:105-113, the runner at the bench; p1/16:9 Clay bags it himself] CHANGE: "He had put a folder in
  the boy's father's bag the night before," -> "He had sent the boy a folder the night before,".
- S3 08:39 [vs 06:61, the far landing] CHANGE: "who had said my name once on our step, the whole of it." -> "who had said my
  name once, the whole of it, when he put me out of his boat."
- S4 11:53 [vs 09:111, two first things learned] CHANGE: "Then I turned round, because that is the first thing I ever
  learned," -> "Then I turned round, as I turn in every door,".
- S5 21:187 [dangling after the 19:147-153 fold] CHANGE: "where I had sat once before." -> "where I had sat once before, the
  day of the stones." (19:141 is that day.)
- S6 14:25 [no first or second thing counted] CHANGE: "Then I went down to where the wall was, and did the third thing." ->
  "Then I went down to where the wall was." (The reader's "and put my hand on it" would double 14:33.)
- S7 20:71 [the mountain was the day before] CHANGE: "for the first time since the mountain in the morning," -> "for the
  first time since I came down off the mountain,".
- S8 11:129 [her last boat was at two; the lamp boat she only watched] CUT: "The last boat had been the night of the lamp."
- S9 12:21 ["once" vs "Eve is my aunt" at 21:49] CHANGE: "I say it once." -> "I write it here, and after this she is the aunt."

## Voice

- V3 generic you (rule 11), all eight: 01:71 "and if you find that thing you know the whole scene, and if you know the scene
  you know the show." -> "and find that thing and the whole scene is known, and the scene gives the show."; 03:31 "as you say
  it to someone crossing a road" -> "as it is said to someone crossing a road"; 03:47 "in the voice you use for directions to
  the next street" -> "in the voice for directions to the next street"; 04:77 "could not tell you the colour of my eyes" ->
  "could not say the colour of my eyes"; 04:149 "as you give a child the name of a town you are passing" -> "as a child is
  given the name of a town on the way past"; 05:47 "from our door you went up" -> "from our door the street went up"; 05:73
  "the lamp was the first thing you saw" -> "the lamp was the first thing I saw"; 05:123 "going down with you into the water"
  -> "going down with me into the water".
- V4 clock times (rule 7): 19:135 "Three in the morning, the next night." -> "Late, the next night, with the house dark.";
  17:12 "after midnight" -> "in the middle of the night".
- V5 day names (rule 6, ch 18 at three): 18:23 "That Monday was the day after" -> "That day was the day after". 18:13 "on the
  Monday" and 18:83 (quotes Book 1) stand.
- V6 third person dodging I (rule 9): 16:44 "The girl was a chair at the back of the room," -> "I was a chair at the back of
  the room,".
- V7 inversion (rule 9): 06:83 "She asked why not, and seldom did she ask why." -> "She asked why not. She did not often ask why."

## Grammar

- G1 07:23 "It is the one first wrong thing I have seen and not known." -> "It is the first wrong thing I saw and did not know."
- G2 19:23 "She did not fight, because a street in another city had taught me" -> "She did not fight. A street in another
  city had taught me" (my Draft 3 merge undone; the person slipped).
- G3 15:26 "Alone in that room she looked ready to laugh." -> "She alone in that room looked ready to laugh."
- G4 13:43 "and the whoever was plain." -> "and who it was, was plain."
- Tool recasts: 19:137 two sentences joined with ", and" so ch 19's mean sentence stays at 14 after G2 split one; 19:53 "Nothing was mine to say in that room" -> "I had nothing to say in that room" so ch 19's I-openers stay at 18 percent.

## Left for the lead (frozen lines; the report lists, does not press)

- V2 17:6 ", as you know" (keep-verbatim; an auditor's you, and not true of Laurel).
- V8 11:197 closing "and I know why, and now so do you" (closing line).
- V9 07:137 closing announces the stop; three chapters (07, 09, 14) end on the hand coming off.

## CANON?

- 21:187 and 21:183 both carry "He told me afterward that I was humming" (two occasions, the Walk night and the dock). Is
  the licensed exception ("being told she hummed", voice file § The frame) once in the book or once per occasion? Left as is.

## Checks

- `python3 tools/shapes.py` on all 21: 0 OVER.
- `python3 tools/grammar-sweep.py` on all 21: the same two pre-existing deliberate findings (05:139, 08:93).
- `python3 tools/voice-stats.py --narrator sophie --targets` on all 21: the same six artefact rows as Draft 3 (durations counting
  "the second"; ch 1 I-run pre-existing; ch 21 I-run inside frozen speech); ch 19 mean sentence back at 14.0 after the join.
- `python3 /tmp/book-editor-3/count.py`: 57,463 prose words.

Files changed (uncommitted; lead commits by path): 01, 03, 04, 05, 06, 07, 08, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21 in
`manuscript/book-3-silence/`, and this log.
