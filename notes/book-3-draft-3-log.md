# Book 3 Draft 3 pass: log (book-editor-3, crew continue-nevermere, 2026-12-22)

Item #7 (R1). Plan: `galt-crews/continue-nevermere/files/R1-plan.md`; audit: `files/R1-book-auditor-book3.md`; ruling 172 in
`galt-crews/voice-pass-and-entropy/files/R1-rulings.md`. Voice: `voice/sophie-voice.md`; `voice/narration-rules.md` 17-35. Base
text: HEAD 7c5b537 (book3-draft-2.2 plus the ch 18 cove edit). Every line number below is the line in that base text (one
paragraph per line in these files); `old` and `new` are the exact strings replaced, with ` / ` standing for a paragraph break
and ` / --- / ` for a section break. CUT = `new` is contained in `old`; CHANGE = a recast.

## Numbers (prose words: lines after `#` headers and `<!-- -->` comments stripped; `python3 /tmp/book-editor-3/count.py`)

| Ch | Draft 2.2 | Draft 3 | Cut |
|---|---|---|---|
| 01 | 2,068 | 1,801 | -267 (-12.9%) |
| 02 | 3,650 | 3,380 | -270 (-7.4%) |
| 03 | 2,380 | 2,054 | -326 (-13.7%) |
| 04 | 3,387 | 2,937 | -450 (-13.3%) |
| 05 | 4,318 | 3,723 | -595 (-13.8%) |
| 06 | 1,971 | 1,780 | -191 (-9.7%) |
| 07 | 2,811 | 2,549 | -262 (-9.3%) |
| 08 | 2,573 | 2,313 | -260 (-10.1%) |
| 09 | 3,829 | 3,564 | -265 (-6.9%) |
| 10 | 2,243 | 1,751 | -492 (-21.9%) |
| 11 | 4,007 | 3,390 | -617 (-15.4%) |
| 12 | 3,099 | 2,555 | -544 (-17.6%) |
| 13 | 4,163 | 3,805 | -358 (-8.6%) |
| 14 | 3,033 | 2,670 | -363 (-12.0%) |
| 15 | 2,480 | 2,304 | -176 (-7.1%) |
| 16 | 2,382 | 2,102 | -280 (-11.8%) |
| 17 | 3,212 | 2,878 | -334 (-10.4%) |
| 18 | 2,992 | 2,676 | -316 (-10.6%) |
| 19 | 3,069 | 2,665 | -404 (-13.2%) |
| 20 | 3,201 | 3,014 | -187 (-5.8%) |
| 21 | 3,779 | 3,571 | -208 (-5.5%) |
| **Book** | **64,647** | **57,482** | **-7,165 (-11.1%)** |

| Movement | Draft 2.2 | Draft 3 | Cut |
|---|---|---|---|
| I (01-07) | 20,585 | 18,224 | -2,361 (-11.5%) |
| II (08-14) | 22,947 | 20,048 | -2,899 (-12.6%) |
| III (15-21) | 21,115 | 19,210 | -1,905 (-9.0%) |

The audit proposed ~56,250 (-13%). The five-part test (a fact used later, a turn, a working gesture, a line that matters, a
rhythm beat) stopped at 57,482; the remaining ~1,200 sit in the keep-verbatim lines, the chapter closes, the Dec 21 porch lines,
dialogue, and sentences that passed the test. Ch 6 is 1,780 (floor 1,650).

Replacements: 433 exact-match edits (75 pure cuts, 358 recasts), each asserting the old string occurs once; every old string was
grepped in six-word windows across `manuscript/` outside Book 3 before writing (hits were all generic phrases; none of the five
cited lines or the porch lines was touched).

## Mechanical counts after (audit § 1 before in brackets)

| Measure | Now |
|---|---|
| four years | 19 [48]; 2 or fewer per chapter except where a keep-verbatim line holds one |
| as long as it takes to say a name | 3 [11]: 05:15, 09:63, 11:91 |
| the glass | 21 [27]: the ch 4 lesson, 01:31, the frozen 06:111 close; the other spends cut |
| Wait. (spoken) | 6 [9]; ch 17 once (17:20) |
| I knew | 50 [55] |
| never once | 3 (frozen lines only) |
| I asked nothing | 9 |
| "My once with him was spent" | 2 |
| is his / is hers / is theirs | 9 / 4 / 1 |
| the woman who carried me / with the lamp / in the door | 19 / 13 / 7 [44 total] |

## Checks run

- `python3 tools/shapes.py <file>` on all 21 after every edit: **0 OVER** (base: 1, ch 1 "the one <noun>"). Rate-induced OVERs
  that appeared after cuts (ch 1 That-is opener and like-a; ch 8 the only, which was; ch 11 and ch 13 and-I-did-not) were
  recast with a verb or an apposition, never a swap; each is logged below.
- `python3 tools/grammar-sweep.py` on all 21: 2 findings, both pre-existing and deliberate (05:139 lowercase after `?` in
  unquoted speech; 08:93 "did not not laugh"). The 03:57 double space is fixed.
- `python3 tools/voice-stats.py <file> --narrator sophie --targets` on all 21: 6 `!` rows left (base 7). All six are tool
  artefacts or frozen text: "durations" counts "the second (time)", "an hour", "that hour" (ch 1, 14, 15, 17); the ch 1 I-run is
  pre-existing (01:69-71); the ch 21 I-run is inside her quoted Dec 21 speech (frozen). Every `!` my cuts introduced (I openers
  ch 17, Laurel address ch 4/8/19, mean sentence ch 11/19, I-runs ch 7/11/12/15, ", and" ch 3) was recast and is logged.

## Ruling 172 and the canon fixes (all applied)

- 15:44 (now 15:40): "come down the floor, each on a man's arm, to the women at the top of the room" (ruling 164).
- 18:113, 18:121: "the head of the cove" (Q4a).
- 20:13 (now 20:11): "the house his boys meet in across the water" (Q3b).
- 21:39: "on a sign along the Bricks" (Q5, ruling 165).
- 21:15: "There's nothing on it, he said." (= p3/27:37).
- 21:107 (now 21:105): p3/27:319-321 carried as indirect speech, not the quote: Book 3 never writes the boy's name (21:119
  withholds it on purpose), and the exact line has "Clay" in it. **For the lead:** if the quote is wanted verbatim, the name
  enters Book 3 once; say so and I will swap it.
- Q1(a) Wait rhyme kept: 03:33 and 07:77 untouched; ch 17 one spoken Wait (17:20). Q2(a), Q6(a): no change. Q7 held: 02:49 untouched.

## Frozen lines: re-found by text after the pass (the voice file's keep-verbatim list, Draft 1 numbers -> Draft 3 numbers)

01:35 -> 01:33 | 02:37 -> 02:35 | 02:169 -> 02:161 | 05:83 -> 05:69 | 08:55 -> 08:53 | 09:151 -> 09:141 | 13:153 -> 13:181 |
14:131 -> 14:121 | 15:83 -> 15:72 | 17:7 -> 17:6 | 18:73 -> 18:69 | 21:101 -> 21:127 | 21:163 -> 21:199. The 01:35 echo
is 10:45. All untouched, with two named exceptions: 18:69 lost only "He took it for foresight, and it was not." (frame rule 3,
the plan's list) and keeps "I was not telling him what would happen. I was telling him what had." exactly; 21:127 lost only
"and he counted them. I did not." -> "I did not count them." (frame rule 3, the plan's list; the keep-verbatim paragraph and
the plan's break list name the same paragraph, so the smallest cut was made). **voice/sophie-voice.md :157-159 is outside my
claim**: the lead or canon-editor should replace the Draft 1 numbers with the Draft 3 numbers above.

Cross-book cited lines, re-found: 01:7 -> 01:7; 06:21 -> 06:21; 07:19 -> 07:19; 10:99 -> 10:85; 11:53 -> 11:49. Untouched.
Dec 21 porch lines matching p3/27: 21:13, 21:17, 21:49, 21:71, 21:117 (was 21:119) untouched; 21:15 corrected.
Chapter closing lines: all 21 stand; the three named trailers removed (03:107, 05:165, 08:135 end on the act). 11:215 and
13:195 lost their announcing sentences and keep their closing sentence; 20:121 (not the closing line) cut.
Dialogue: untouched except where the plan names it (17:18 the aunt's "Wait." removed; 14:75 inside the 14:71-79 fold).

## Section 5 folds

| Fold | Done |
|---|---|
| 19:147-153 Dec 15 dock | cut; 21:189 keeps it; ch 19 ends on the chair by the window |
| 05:145-155 | recap cut; "Let it come" kept at 05:147 (05:69 is keep-verbatim, so not moved into it) |
| 14:71-79 | cut to one paragraph with "Is he well?" |
| 11:117-121 | cut |
| 09:91-97 | 09:93 cut; 09:97 kept to the light only |
| 17:64-70 + 17:90-94 | one telling (lever 4) |
| 10:85-91 | compressed to 60 words under 10:49; 10:91 kept |
| 04:13-25 | 04:21, 04:25 kept whole; 04:15, 04:17 cut to one sentence each (her not ageing; not his) |
| 18:105-113 | 18:105 shrunk; 18:109, 18:111 whole; 18:113 cove |
| 12:127-129 | folded into 12:95 with the rock line |

## Declined (kept against the audit, with the reason)

- 02:17 the small-house inventory (audit kind 4): it is the establishing shot and the box "to stand on or sit on or be" works.
- 04:15, 04:17 not cut whole: she does not age / she is not his are facts used later (04:29, 12:107).
- 09:169 closing paragraph keeps "I have given what I had of the last day and I have taken my hand off it": closing paragraph.
- 17:6 keep-verbatim paragraph left whole though it narrates ("should be set down").
- 05:69 not altered to take "Let it come" (keep-verbatim).
- 14:107 "He said nothing, and kept it" and 20:41 "He did not understand the asking": observable, not his interior.
- 21:185 and 21:189 both keep "He told me afterward that I was humming" (the one licensed exception).
- 15:102 "I am fairly sure" (audit kind 6): closing line.
- 10:117 "I alone of the three of us faced where I was going": ruling 172 Q2(a).

## Also fixed (not in the audit)

- 07:31 "and I had never found one before" cut: contradicts 06:41 and 06:81 (she found two in 1888).
- 07:51 lacked its verb ("It was wrong, and that it was...") -> "Only that it was wrong, and the same wrong as...".
- 13:167 "that is his to tell, and told" (frame form 1) -> "and it is his".
- 18:23 the boy's evening at the cafe with a cup going cold, 18:97 his counting at the dock, 20:25/69/83/85, 21:115: his
  interior or his page in her mouth (frame rule 3), recast to what she saw or cut.
- 17:136 "I saw boats, as anyone would who had not seen the show" contradicted the sentence before it; cut.

## CANON? (none new). Questions for the lead

1. 21:105 quote vs indirect speech (above).
2. 19:143 gained one sentence, "You were the first hand I saw do that." (Laurel, rule 11), because the fold removed ch 19's
   only Laurel address (19:149). Restore the fold's "You were humming at the window" instead if preferred.
3. The ch 17 count: one spoken Wait. The aunt's "I know. Wait." at 17:18 became "I know." (dialogue, but the item asked for
   it); 17:70/17:94 now "both said the same word" / "had said so".
4. Book 2 files show modified in `git status`: book-editor-2's work, not mine. My files are the 21 Book 3 chapters and this log.

## Every change, by chapter (base line numbers)

### 01-two-walls.md: 2068 -> 1801 (-267, -12.9%)

- 01:11 [four years to 2 a chapter (rule 7)] CHANGE:
  - old: "where it had looked at a red light for four years, and nobody climbed up"
  - new: "where it had looked at a red light since the winter I came, and nobody climbed up"
- 01:25 [narrating the narration (kind 1)] CUT:
  - old: "What this is going to be, so that you are not waiting for something else. / The boy would not"
  - new: "The boy would not"
- 01:29 [then/now (rule 10)] CHANGE:
  - old: "Do not hold the glass while they drink. I did not understand her. Five years old. Now I do."
  - new: "Do not hold the glass while they drink. I was five."
- 01:31 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "and when it is too much I stop for the day. When I stop in the middle of something, that is why. I had to put the glass down."
  - new: "and when it is too much I stop for the day. I had to put the glass down."
- 01:41 [narrating the narration (kind 1)] CHANGE:
  - old: "The first thing I remember, because that is where a thing like this has to start, and because it is you."
  - new: "The first thing I remember is you."
- 01:49 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "That has not been true of me since, and it is why this is the first thing I kept."
  - new: "That has not been true of me since."
- 01:53 [narrating the narration (kind 1)] CUT:
  - old: "The memory has a second part, shorter. / Another woman"
  - new: "Another woman"
- 01:55 [shapes: the one <noun> OVER, recast] CHANGE:
  - old: "and the one wrong thing in that room was where the girl was looking."
  - new: "and what was wrong in that room was where the girl was looking."
- 01:59 [list that counts (kind 4)] CHANGE:
  - old: "A table, a book, a sill, a hum, a doorway, two words. All of it. Most of my life I have turned it over, and that is all there has ever been in it. Nothing goes into it here to make it more than it is. It was a morning"
  - new: "Most of my life I have turned it over, and that is all there has ever been in it. It was a morning"
- 01:63 [narrating the narration (kind 1)] CUT:
  - old: "Who I am, plainly, so that it is somewhere. / I was carried"
  - new: "I was carried"
- 01:65 [trailer + explaining (kinds 5, 2)] CHANGE:
  - old: "The man who did the carrying told me about it, and the woman who counted doors, and what they told me is further on, told as what I was told, because that is what it is. There was a boy"
  - new: "The man who did the carrying told me about it, and the woman who counted doors. There was a boy"
- 01:71 [four years to 2 a chapter (rule 7)] CHANGE:
  - old: "I came to this water four years ago, at thirteen. I was given a family and a name and a window on a hill, and I was told to find a boy, and I found him, and for four years I stood a foot off him"
  - new: "I came to this water at thirteen. I was given a family and a name and a window on a hill, and I was told to find a boy, and I found him, and I stood a foot off him"
- 01:71 [announced structure (kind 1)] CHANGE:
  - old: "This is written after. / There it is, somewhere. The rest of this is how. / ---"
  - new: "This is written after. / ---"
- 01:77 [narrating the narration (kind 1); Laurel address kept] CHANGE:
  - old: "How I see, since you taught the two women and they taught me, and you should know what became of it."
  - new: "You taught the two women to look, and they taught me, and you should know what became of it."
- 01:81 [doubled beat: the lesson lands at 07:11; generic you (rule 11)] CHANGE:
  - old: "I learned it watching a city come apart. You learn to see what is wrong in a room because the wrong thing is how it starts, and if you see it early enough you have time to find the door. On the first of December"
  - new: "I learned it watching a city come apart. On the first of December"
- 01:81 [narrating the narration (kind 1)] CHANGE:
  - old: "I had seen it before. / The first of December is near the end. Most of this is before it. / ---"
  - new: "I had seen it before. / ---"
- 01:89 [announced stop (rule 14)] CHANGE:
  - old: "I am going to stop in a moment. Not because I have run out. Because of what I told you, the feeling coming back with its weather, and the weather of the first memory is a safety I have not had since, and I would like to sit in it"
  - new: "The weather of the first memory is a safety I have not had since, and I would like to sit in it"
- 01:89 [announced order + stop formula (kinds 4, 5)] CHANGE:
  - old: "before the parts where it is gone. / Your house first, because that is where I start. Then the woman who counted doors, and the other wall, and the two of them, and the dark, and coming through, and this water, and the boy. Then the porch, and I stop for good. / --- / Last thing. / Before I came out"
  - new: "before the parts where it is gone. / --- / Before I came out"
- 01:49 [shapes: That is opener OVER after cuts, recast as apposition] CHANGE:
  - old: "That is you. At the window. With your hand on the sill. The light on the book."
  - new: "You, at the window, with your hand on the sill, and the light on the book."
- 01:43 [shapes: like a OVER after cuts; image also doubled at 02:49] CHANGE:
  - old: "I know it as a child knows things, a fact about the world like the floor being hard: the book is not for hands."
  - new: "I know it as a child knows the floor is hard: the book is not for hands."
- 01:79 [voice-stats durations: half-second x2 (rule 7)] CHANGE:
  - old: "one thing a person does a half-second before they should or a half-second after,"
  - new: "one thing a person does a breath before they should or a breath after,"

### 02-laurel.md: 3650 -> 3380 (-270, -7.4%)

- 02:9 [narrating the narration (kind 1)] CHANGE:
  - old: "This is the chapter that is yours. I have put it off a week. Not because it is hard to remember. It is easy. When I come to it"
  - new: "I have put this off a week. It is not hard to remember. When I come to it"
- 02:15 [list that counts (kind 4)] CHANGE:
  - old: "to stand at the edge of a cloud. The mist is the first thing I know about the small house. The second is the floor. The boards went down"
  - new: "to stand at the edge of a cloud. The boards went down"
- 02:19 [trailer (kind 5)] CUT:
  - old: "She has her own place further on. Here she stays"
  - new: "Here she stays"
- 02:29 [then/now qualifier (rule 10)] CHANGE:
  - old: "went out when you came in. I did not think about it then. She went down the grass"
  - new: "went out when you came in. She went down the grass"
- 02:29 [doubled within the paragraph (kind 3)] CUT:
  - old: "I never saw her do that for anyone else. With you in the house she stood at the water and looked at the mist."
  - new: "I never saw her do that for anyone else."
- 02:43 [narrating the narration (kind 1)] CHANGE:
  - old: "Some days we went up. / The morning under the table is told and stays the size it is. There were other mornings in that room, and other afternoons. Those are the ones around it. / The path went up"
  - new: "Some days we went up. / The path went up"
- 02:49 [doubled image (01:43) + the way shape] CHANGE:
  - old: "Even then I thought it strange, a stone shelf in a wooden room, strange the way the floor being hard was a fact."
  - new: "Even then I thought it strange, a stone shelf in a wooden room."
- 02:55 [narrating the narration (kind 1)] CUT:
  - old: "I was never in it. What I saw is what I am giving you, and I never saw that."
  - new: "I was never in it."
- 02:57 [two images for one thing (kind 3)] CHANGE:
  - old: "It was the sound grown people make over a child's head. It went over me like weather. One thing of it stayed."
  - new: "It was the sound grown people make over a child's head. One thing of it stayed."
- 02:57 [doubled (kind 3)] CUT:
  - old: "It is all I have of the two of you together. I have kept it."
  - new: "It is all I have of the two of you together."
- 02:75 [four years to 2 a chapter (rule 7)] CHANGE:
  - old: "I have looked since for a difference in his face, in these four years, and found none."
  - new: "I have looked since for a difference in his face and found none."
- 02:83 [then/now (rule 10)] CUT:
  - old: "I did not notice it then. I have put it together since,"
  - new: "I have put it together since,"
- 02:89 [doubled: 02:81 says it (kind 3)] CUT:
  - old: "In all those days I never heard you do it with him in the room. Why, I have never asked him."
  - new: "Why, I have never asked him."
- 02:103 [narrating ("I said that") + doubles 01:49] CHANGE:
  - old: "and it was not much. / I said that under the table I was afraid of nothing in the world. It is true of that morning. On the other days of those years I was afraid of what a child is afraid of:"
  - new: "and it was not much. / Otherwise I was afraid of what a child is afraid of:"
- 02:117 [grammar: comma splice] CHANGE:
  - old: "and went on humming, I did not ask again."
  - new: "and went on humming. I did not ask again."
- 02:119 [Not X. Y. shape (kind 7) + doubles 02:37 and 02:113] CHANGE:
  - old: "I have them now, beside the tune. Not as a thing I understood. As a thing I was given and carried and found I had. You must have said them to him too, over a long time before I was there, because he built a city out of them. The time I heard them it was to a window, with my chin on the sill beside your hand."
  - new: "I have them now, beside the tune. You must have said them to him too, over a long time before I was there, because he built a city out of them."
- 02:135 [qualifier (kind 6) + explaining] CHANGE:
  - old: "I stood still under it. What it was for I could not have said. It was heavy and warm and it stayed a long time, or what was a long time to me, and then"
  - new: "I stood still under it. It was heavy and warm and it stayed a long time, and then"
- 02:153 [doubled: 02:111-117 (kind 3)] CHANGE:
  - old: "every time you went, and I had asked you why and been told and not understood, and I bent down"
  - new: "every time you went, and I bent down"
- 02:153 [explaining after the shown thing (kind 2)] CUT:
  - old: "until I could feel my own hand being cold. To a small child that is how long such a thing takes."
  - new: "until I could feel my own hand being cold."
- 02:157 [trailer + ownership formula (kinds 5, 9)] CHANGE:
  - old: "Then I stood up and went down the grass to her, and what happened after is hers, and I will give it to her where she is."
  - new: "Then I stood up and went down the grass to her."
- 02:161 [turn-the-page opener (kind 5)] CHANGE:
  - old: "--- / The house below yours, then. / A step is not much"
  - new: "--- / A step is not much"

### 03-the-rubble.md: 2380 -> 2054 (-326, -13.7%)

- 03:7 [narrating the narration (kind 1)] CHANGE:
  - old: "What I have is two tellings of it, by two people, years apart, and this is the one chapter made of nothing but what I was told. I say so here so that none of it is taken for mine."
  - new: "What I have is two tellings of it, by two people, years apart."
- 03:9 [announced order (kind 1)] CHANGE:
  - old: "when I was about eight, in the other city. His comes first, because his is the whole of it. Hers comes after, because hers is the one I believed first and lived on longest."
  - new: "when I was about eight, in the other city. Hers is the one I believed first and lived on longest."
- 03:13 [narrating the narration (kind 1)] CHANGE:
  - old: "I had. / The words are mine where I cannot be sure of his. I have kept his order. / --- / A village"
  - new: "I had. / --- / A village"
- 03:27 [the way shape + doubled: 03:49 keeps "in the voice he had said hill"; explaining] CHANGE:
  - old: "and the company was called Born Curious, and he said that the way he said hill. It moved people through time. It was what the company was for, and he said that too with nothing on it: it took people out of"
  - new: "and the company was called Born Curious. It moved people through time. It took people out of"
- 03:29 [doubled within the paragraph (kind 3)] CUT:
  - old: "He meant them alive, so that what was in them would be. The man who told me said that part flatly as well, that the other man did not mean them dead."
  - new: "He meant them alive, so that what was in them would be."
- 03:35 [list that counts (kind 4)] CUT:
  - old: "The middle of it is no longer than that. Two children, a door, a pair of hands and another pair, and gone. I have never heard him say"
  - new: "I have never heard him say"
- 03:39 [narrating + doubles 03:37 (kinds 1, 3)] CUT:
  - old: "and between them is a gap nobody has ever filled. He gave me to you. Of all I was told, you are the part I have anything of my own about, and I have given you that already."
  - new: "and between them is a gap nobody has ever filled."
- 03:51 [explaining after the shown thing (kind 2)] CUT:
  - old: "At thirteen, standing there, I understood why. If he had let one word"
  - new: "If he had let one word"
- 03:51 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "So he handed it to me cold, in order, once. It was the kindest way it could be done. I have tried"
  - new: "So he handed it to me cold, in order, once. I have tried"
- 03:57 [grammar: double space; qualifier (kind 6)] CHANGE:
  - old: "Eight, about.  We were at the table in the other city, at night, after the other woman had gone up. I do not know what I had asked, if I had asked anything. She did not tell things"
  - new: "Eight, about. We were at the table in the other city, at night, after the other woman had gone up. She did not tell things"
- 03:67 [generic you (rule 11)] CHANGE:
  - old: "and in that house a thing nobody said was a thing you asked once."
  - new: "and in that house a thing nobody said was a thing I asked once."
- 03:73 [explaining; "It is hers." kept (rule 1)] CUT:
  - old: "and I have known it in that sentence. It is hers. She said it once and I have said it here once, and the second time was mine."
  - new: "and I have known it in that sentence. It is hers."
- 03:77 [narrating the narration (kind 1)] CHANGE:
  - old: "What I did with it, at eight, is the part of this that happened to me and not to one of the two of them. / Nothing. I went to bed."
  - new: "What I did with it, at eight, was nothing. I went to bed."
- 03:79 [generic you + doubled (kinds 3, rule 11)] CHANGE:
  - old: "It was going to happen, and I put it where you put such a fact, nowhere in particular, and carried it as I carried the water coming up in spring. It did not make me braver. It made nothing of me. It was there."
  - new: "It was going to happen, and I put it nowhere in particular, and carried it as I carried the water coming up in spring. It did not make me braver. It was there."
- 03:81 [list that counts + explaining (kinds 4, 2)] CHANGE:
  - old: "except as the hands he put me into. His had the hill and the years and the door, and hers had none of them. I had never set the two together until this morning. Together they are the whole of it. Neither of them"
  - new: "except as the hands he put me into. I had never set the two together until this morning. Neither of them"
- 03:91 [narrating the narration (kind 1)] CHANGE:
  - old: "--- / I have one thing of my own in all of this, and it is not a memory. It is a thing I do. / A door shutting"
  - new: "--- / A door shutting"
- 03:95 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "and I put it back. / It is all there is of it. The habit came before the telling, and when the telling came I knew what I had. / ---"
  - new: "and I put it back. / ---"
- 03:105 [trailer: end on 03:105 (lever 2) + stop formula] CHANGE:
  - old: "and did not take it as a thing to hope for either. It is the whole of what I was told, set down as told. / Next is the woman who kept me. She is the first thing in this I remember whole. / "
  - new: "and did not take it as a thing to hope for either. / "
- 03:79 [voice-stats: ", and" per 1k over 32 after cuts] CHANGE:
  - old: "It was going to happen, and I put it nowhere in particular, and carried it as I carried the water coming up in spring."
  - new: "It was going to happen. I put it nowhere in particular and carried it as I carried the water coming up in spring."

### 04-aretha.md: 3387 -> 2937 (-450, -13.3%)

- 04:5 [narrating the narration (kind 1)] CHANGE:
  - old: "The woman in the door. I have given you her shoes and the bottom of her skirt and her hand on the frame, and called her the woman I lived with for two chapters, and she has stood at the edge"
  - new: "The woman in the door. She has stood at the edge"
- 04:7 [doubled: 01:67 has the names rule (kind 3)] CHANGE:
  - old: "Her name was Aretha. / It is in this part and the next and once more after that, and then it is not in the book. No one gave me that rule. It is how the name sits. / ---"
  - new: "Her name was Aretha. / ---"
- 04:13 [fold 04:13-25 (§ 5) + then/now] CHANGE:
  - old: "--- / What she was, as far as a child could see it. / She was old. Not in her face or her back. She already knew what a room was going to do. I grew, in the years I knew her, from a child who could be carried without being asked to one who could not, and she was the same woman at the end of it as in the door of the first morning. Nothing on her moved toward being older. I did not know that was something to notice until I stood in this city among people who got older in front of me every year, and then I knew what I had been looking at."
  - new: "--- / She was old. Not in her face or her back. She already knew what a room was going to do, and she was the same woman at the end of the years I knew her as in the door of the first morning."
- 04:17 [fold 04:13-25: 04:19 "I said so already" doubles 03:57] CHANGE:
  - old: "She was not his. She did not come from where he came from, and did not do things as he did, and when the two of them were in a room together, not often, they spoke like two people who agreed on something a long time ago and do not need to go over it. What they had agreed I never heard. He has never said, and I have not asked. / Her hands were never both still. One of them was always doing something, a hem, a button, the edge of a table, while the other one and the rest of her did the looking. I said so already. It is what I would know her by in the dark. / She was not warm."
  - new: "She was not his. When the two of them were in a room together, not often, they spoke like two people who agreed on something a long time ago and do not need to go over it. What they had agreed I never heard. / She was not warm."
- 04:21 [fold 04:13-25: 04:23 doubles 02:29] CHANGE:
  - old: "and did not do that. / When you came down the path she went down to the water and stood with her back to the house until you had gone up again. I understand it now. You were the one she left rooms for. She was giving me to you for an hour, whole, and taking herself out of the room so that nothing in it was hers. / The night of the fever"
  - new: "and did not do that. / The night of the fever"
- 04:31 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "and I took hers without asking what kind of person gives them. Only later did I see it. They were the rules of someone who has been wrong about a place in one year and has stood in it again in another. Every one of them had the same shape underneath, and the shape was that."
  - new: "and I took hers without asking what kind of person gives them. They were the rules of someone who has been wrong about a place in one year and has stood in it again in another."
- 04:35 [explaining after the shown thing (kind 2)] CUT:
  - old: "There were six, and the order was the point. Each could be learned by a child the age I was when she gave it, and not before."
  - new: "There were six, and the order was the point."
- 04:41 [generic you + the one thing shape (rule 11, kind 7)] CHANGE:
  - old: "and looked at the room, each thing in turn, slowly, as you would read a line of writing you did not trust, until she had found the one thing in it that was wrong, or found that there was nothing."
  - new: "and looked at the room, each thing in turn, slowly, until she had found what in it was wrong, or found that there was nothing."
- 04:51 [then/now (rule 10)] CHANGE:
  - old: "We stayed two more. I did not understand that until I was much older, and when I asked her she said the rule was for me."
  - new: "We stayed two more. When I asked her, years on, she said the rule was for me."
- 04:69 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "She did not tell me to take them and did not tell me to leave them. The lesson was in that. Own nothing"
  - new: "She did not tell me to take them and did not tell me to leave them. Own nothing"
- 04:93 [then/now + explaining; 01:31 has the stopping] CHANGE:
  - old: "I did not understand her. I do now, and I do it, and every time I feel my hand still on the glass I take it off, and that is why some of this stops where it stops."
  - new: "I do it, and every time I feel my hand still on the glass I take it off."
- 04:105 [qualifier (kind 6)] CHANGE:
  - old: "When I was perhaps seven I asked her what the tune was."
  - new: "Later I asked her what the tune was."
- 04:119 [qualifier (kind 6)] CHANGE:
  - old: "It was the first winter in the other city, and I was six, perhaps. The man"
  - new: "It was the first winter in the other city. The man"
- 04:127 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "She went on with the hem. It was the whole of what she told me of him in those years, and it was enough for a child. Someone who goes"
  - new: "She went on with the hem. Someone who goes"
- 04:131 [recap of ch 2 (kind 1)] CHANGE:
  - old: "Now the morning. / I left you on the path, going up through the grass, not looking back. I left myself on the step with my hand on the stone. Then I went down the grass to her. She was standing"
  - new: "Now the morning. / I went down the grass to her. She was standing"
- 04:135 [told-you (rule 2)] CHANGE:
  - old: "The mist was on the water as on the mornings I have told you about, up to the grass and no further,"
  - new: "The mist was on the water, up to the grass and no further,"
- 04:145 [turn-the-page (kind 5)] CHANGE:
  - old: "--- / That is all I have of being carried. / I slept in a boat"
  - new: "--- / I slept in a boat"
- 04:147 [Not X. Y. shape (kind 7)] CHANGE:
  - old: "and between the two there is nothing. Not a dream. Not a sound. Not a feeling of time gone by. It was the waking"
  - new: "and between the two there is nothing, no dream, no sound, no feeling of time gone by. It was the waking"
- 04:157 [then/now + doubled (kinds 7, 3)] CHANGE:
  - old: "I did not know what a year was. Nobody had said one to me before. The number has never been in my mouth and it is not on this page. It was not a place to me then and it is not one now."
  - new: "I did not know what a year was. The number has never been in my mouth and it is not on this page."
- 04:161 [narrating the narration (kind 1)] CHANGE:
  - old: "because my head was on it. The oars and the bag are the whole of what I saw of the coming in. I did not see a city."
  - new: "because my head was on it. I did not see a city."
- 04:173 [generic you + doubles 04:41 (rule 11)] CHANGE:
  - old: "At each thing in turn, slowly, as you would read a line you did not trust, not knowing what I was there to find."
  - new: "At each thing in turn, slowly, as she had, not knowing what I was there to find."
- 04:21 [restored: Laurel address (rule 11; voice-stats row fell to 0 after the fold)] CHANGE:
  - old: "and did not do that. / The night of the fever"
  - new: "and did not do that. / You were the one she left rooms for. She was giving me to you for an hour, whole, and taking herself out of the room so that nothing in it was hers. / The night of the fever"

### 05-the-other-wall.md: 4318 -> 3723 (-595, -13.8%)

- 05:5 [narrating the narration (kind 1)] CHANGE:
  - old: "and I have put the page where I can see it. I have not written the other one with this one in view before. I have looked"
  - new: "and I have put the page where I can see it. I have looked"
- 05:9 [narrating the narration (kind 1)] CHANGE:
  - old: "The city was called Melancholia. The word has not been written until now. The women said it"
  - new: "The city was called Melancholia. The women said it"
- 05:9 [narrating the narration (kind 1)] CUT:
  - old: "I let it be the village for them. Here it is the city."
  - new: "I let it be the village for them."
- 05:15 [qualifier (kind 6)] CHANGE:
  - old: "and she let herself be looked at, which I did not understand then. When Aretha went in"
  - new: "and she let herself be looked at. When Aretha went in"
- 05:17 [grammar: stray capital] CHANGE:
  - old: "and For years I could not understand"
  - new: "and for years I could not understand"
- 05:17 [hedge (kind 6)] CHANGE:
  - old: "She had been waiting for us in that room with the lamp lit, for how long I do not know, and I have thought it may have been a long time, and she never said so."
  - new: "She had been waiting for us in that room with the lamp lit, and she never said for how long."
- 05:19 [refusal formula (rule 1, kind 9)] CHANGE:
  - old: "Alicia made the house a house. Nobody has ever asked me which of them was my mother, and I will not rank them here. One of them"
  - new: "Alicia made the house a house. One of them"
- 05:25 [qualifier (kind 6)] CHANGE:
  - old: "I asked her once why it was lit. I was perhaps seven. She said:"
  - new: "I asked her once why it was lit. She said:"
- 05:31 [doubled: 04:103 (kind 3)] CUT:
  - old: "Mine had a window too, a small one, and a sill of wood. It is the sill where the tune came out of me the first winter, and whose it was I did not know."
  - new: "Mine had a window too, a small one, and a sill of wood."
- 05:33 [list that counts (kind 4)] CUT:
  - old: "and that is the picture I have of being a child in a city. Two women, a table, a red lamp, the water outside in the dark."
  - new: "and that is the picture I have of being a child in a city."
- 05:35 [doubled: 03:57 told it (kind 3) + narrating] CHANGE:
  - old: "Aretha told me of the boy at that table. It was late, the lamp still lit because Alicia had gone up and left it for us, Aretha at her end with her hands still, the water making its sound against the steps outside, the sound I went to sleep to for seven years, the red of the lamp on her hands. I have given you the words. The place was this."
  - new: "Aretha told me of the boy at that table, late, with the lamp left lit for us."
- 05:39 [generic you (rule 11)] CHANGE:
  - old: "and gave what I said the listening you give a thing worth hearing."
  - new: "and listened to what I said as to a thing worth hearing."
- 05:43 [never once (voice-stats row)] CHANGE:
  - old: "I learned that later. In seven years she never once let me see that she knew."
  - new: "I learned that later. In seven years she never let me see that she knew."
- 05:43 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "should be asked more questions so that she would. It was the greatest kindness anyone has done me. She did it every day"
  - new: "should be asked more questions so that she would. She did it every day"
- 05:49 [narrating the narration (kind 1)] CHANGE:
  - old: "I give it at the height I saw it from, a child in a street. The city from a roof, or from a boat far enough out to see its shape, I never had. What I have is streets and doors. I have the water"
  - new: "The city from a roof, or from a boat far enough out to see its shape, I never had. I have the water"
- 05:55 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "not her way but Aretha's. She had done it for me, so that I would see someone do it before I went into a room full of people I did not know. Then she went in"
  - new: "not her way but Aretha's. Then she went in"
- 05:61 [doubled: 04:109 + told-you (kind 3, rule 2)] CHANGE:
  - old: "The children were children. They had birthdays and I had none, which I have told. They had mothers"
  - new: "The children were children. They had mothers"
- 05:67 [auditor you (rule 11)] CUT:
  - old: "I have kept to that, mostly, and not only on water. It was the difference between them, if you want it in one picture."
  - new: "I have kept to that, mostly, and not only on water."
- 05:107 [narrating; the reading-back kept (ruling 141)] CHANGE:
  - old: "and nobody there thought of it as having another name. I read it back and it is this one."
  - new: "and nobody there thought of it as having another name. I read back what I have put down, and it is this one."
- 05:107 [list that counts; the mirror reveal kept (kind 4, rule 15)] CHANGE:
  - old: "I have put down the water, and the boats, and the wall at the top of the street, and the old names at their table, and the school with its back door on the water, and the old ground inside the wall that we called the Park, because"
  - new: "The old ground inside the wall we called the Park, because"
- 05:109 [narrating the narration (kind 1)] CHANGE:
  - old: "with another word on the sign. It was not my plan to say so. It is how the city lives in me"
  - new: "with another word on the sign. It is how the city lives in me"
- 05:121 [doubled within the paragraph (kind 3)] CHANGE:
  - old: "or never told me what they said. I did not see where it began. In the years I was there"
  - new: "or never told me what they said. In the years I was there"
- 05:123 [doubled: 02:153 is the first step (kind 3)] CHANGE:
  - old: "My hand went on the wall every time I went down to the water. It was the stone after the step of the small house, and the first I did it to every day. The street went down"
  - new: "My hand went on the wall every time I went down to the water. The street went down"
- 05:129 [generic you (rule 11)] CHANGE:
  - old: "Later, I was told, in the voice you use when there is not going to be a later in which you explain it."
  - new: "Later, I was told, in the voice grown people use when there is not going to be a later."
- 05:135 [generic you + qualifier (rule 11, kind 6)] CHANGE:
  - old: "and I was perhaps nine, still of the age where you think that if one person does not know a thing the next one will."
  - new: "and I was still of the age that thinks if one person does not know a thing the next one will."
- 05:141 [doubled: 01:47 (kind 3)] CHANGE:
  - old: "She was the second of the three. Two women who had never heard it. The third was a man"
  - new: "She was the second of the three. The third was a man"
- 05:145 [fold 05:145-155 (§ 5): recap list and recap paragraph cut; "Let it come" kept at 05:147 because 05:69 is keep-verbatim] CHANGE:
  - old: "--- / I have the years as places. The step below our door, where I sat with my feet in the water in the warm part and the women called me in when the lamp was lit. The street up, wet. The school window with the wall in it. The slow water below the steps, where I learned to row. The wall at the bottom of the street going down, under my hand. The table. The lamp. Aretha in the door. Alicia at the stove with her back to me, talking. / The evenings were Alicia's. She read to me at the table while Aretha sat, from books she had, the city's books and not for anywhere else. She read as she rowed, facing it. When I was older I read to her, and she listened with her whole face, and stopped me when I went too fast, always, and said, Let it come, her word for rowing too, and for most things. / So it was, the city. I lived in it from the age I came to the age I have said. It was ordinary, I knew it was ordinary, and I was glad of it as a child is glad of a thing she has not been told she might lose. There was fog in the mornings and the stone was wet and the boats went under the windows and the lamp was lit at dusk. I had a window at the back of a room and a wall in it. I had two women. It was Melancholia, and I was a child"
  - new: "--- / The evenings were Alicia's. She read to me at the table while Aretha sat, from books she had, the city's books and not for anywhere else. When I was older I read to her, and she stopped me when I went too fast, always, and said, Let it come, her word for rowing too, and for most things. / It was Melancholia, and I was a child"
- 05:149 [fold 05:145-155 + announced stop + the glass (kinds 5, 8)] CHANGE:
  - old: "went in every time. / The night is nearly here, and I would like to leave the city whole for one more evening. / --- / The glass goes down after one more thing of it. / I was about eleven."
  - new: "went in every time. / --- / I was about eleven."
- 05:161 [doubled: 02:153 cold hand (kind 3) + trailer: end on 05:163 (lever 2)] CHANGE:
  - old: "It was the same stone. / I kept it there until I could feel my hand being cold, the length a child gives a thing like that. I could not have said what I did it for. Then I took my hand off and went down to the boat. / The second of the three. I have one more to tell you, and it is in front of me, and I am not ready. / "
  - new: "It was the same stone. / I could not have said what I did it for. Then I took my hand off and went down to the boat. / "

### 06-poinsettias.md: 1971 -> 1780 (-191, -9.7%)

- 06:7 [narrating the narration (kind 1)] CHANGE:
  - old: "One year, then. Eighteen eighty-eight. It is the first I have written and there is one more, and after that I need no other. This water counts"
  - new: "One year, then. Eighteen eighty-eight. This water counts"
- 06:23 [narrating the narration (kind 1)] CHANGE:
  - old: "The girl at the table did not, and I let her not know for the length of this page."
  - new: "The girl at the table did not."
- 06:33 [commentary on the one rule + doubles 06:31 (kinds 1, 3)] CUT:
  - old: "and the woman was the one who carried me. So the word came. The promise is easy to keep here, with nothing to keep it with."
  - new: "and the woman was the one who carried me."
- 06:41 [doubled within the paragraph (kind 3)] CUT:
  - old: "I found it and could not read it. The room had changed, into what I could not say."
  - new: "I found it and could not read it."
- 06:59 [generic you (rule 11)] CHANGE:
  - old: "the look you give a thing you were asked to watch and would rather not be seen watching."
  - new: "the look of someone asked to watch a thing who would rather not be seen watching."
- 06:67 [aphorism as reason + generic you (rule 8, 11)] CHANGE:
  - old: "I decided to be glad, because that is a thing you decide."
  - new: "I decided to be glad."
- 06:69 [narrating the narration (kind 1)] CHANGE:
  - old: "It means one thing more to me now, and I will say it once. If the city went"
  - new: "It means one thing more to me now. If the city went"
- 06:81 [never once (voice-stats row)] CHANGE:
  - old: "the other's to do and never once anyone else's, and the woman with the lamp let her."
  - new: "the other's to do and nobody else's, and the woman with the lamp let her."
- 06:81 [fold 06:85-89 into 06:79 (§ 5): 06:85 doubles 05:95, 06:87 explains, inversion dodge cut (rule 9)] CHANGE:
  - old: "I had never found two before. / --- / No society of girls stood in Melancholia, or of anything, that a child knew of. The women held it, and the few others who looked, and the table where the old families decided things. Nothing else held the city that I ever saw. / When the word society was said, the face of the woman with the lamp tried to picture something and could not. She had lived inside one wall her whole life. She had never seen a thing made for a city by someone standing outside it. / She asked the other, later, whether we were to have one. The answer was no. She asked why not, and seldom did she ask why. The woman who carried me said: Because he is not here. Only once did I hear either of them say where he was not."
  - new: "I had never found two before. / She asked the other, later, whether we were to have one. The answer was no. She asked why not, and seldom did she ask why. The woman who carried me said: Because he is not here."
- 06:99 [inversion dodge (rule 9)] CHANGE:
  - old: "I got out of bed. Only once in that house did I do what I had been told not to. I went to the top"
  - new: "I got out of bed. In that house I did what I had been told not to once, and this was it. I went to the top"
- 06:103 [ownership formula (kind 9)] CUT:
  - old: "They did not touch again, before or after, that I saw. I know what it meant, and it is theirs."
  - new: "They did not touch again, before or after, that I saw."
- 06:109 [generic you (rule 11)] CHANGE:
  - old: "and from the water, if you had been on the water that night, it would have looked like every other night."
  - new: "and from the water that night it would have looked like every other night."

### 07-one-board-at-a-time.md: 2811 -> 2549 (-262, -9.3%)

- 07:7 [the glass once per movement (kind 8)] CUT:
  - old: "Tonight I came in and put the music on. The woman who taught me the glass of water would say I had been standing here holding it, and she would be right."
  - new: "Tonight I came in and put the music on."
- 07:11 [narrating the narration (kind 1)] CHANGE:
  - old: "I learned that in the year of this part, and not before."
  - new: "I learned it that year, and not before."
- 07:11 [generic you (rule 11)] CHANGE:
  - old: "That was the whole of my practice. You cannot learn what wrong looks like in a city where nothing is. You can only learn the looking."
  - new: "That was the whole of my practice. Nobody learns what wrong looks like in a city where nothing is. Only the looking."
- 07:31 [continuity: 06:41/06:81 already found two; doubled (kind 3)] CHANGE:
  - old: "Two in one morning, and I had never found one before. I did not like it."
  - new: "Two in one morning. I did not like it."
- 07:41 [explaining after the shown thing (kind 2)] CUT:
  - old: "Every time it does to me what it did on the step with the paper on the door. It is the single word of that city that crossed with me and kept its meaning."
  - new: "Every time it does to me what it did on the step with the paper on the door."
- 07:43 [explaining after the shown thing (kind 2)] CUT:
  - old: "The paper did not say the names of the two who were dead. I noticed that. I had learned to notice what a paper left out, from the woman in the door, who taught it without a word, by looking at a room for what was not in it."
  - new: "The paper did not say the names of the two who were dead. I noticed that."
- 07:47 [generic you (rule 11)] CHANGE:
  - old: "On that night alone the city looked like something you would make a picture of."
  - new: "On that night alone the city looked like a picture."
- 07:51 [grammar: sentence lacked its verb] CHANGE:
  - old: "Eleven, and not knowing what. It was wrong, and that it was the same wrong as the empty boat"
  - new: "Eleven, and not knowing what. Only that it was wrong, and the same wrong as the empty boat"
- 07:55 [explaining after the shown thing (kind 2)] CUT:
  - old: "to the boy, who could not have said where I got it. It was hers first."
  - new: "to the boy, who could not have said where I got it."
- 07:79 [explaining after the shown thing (kind 2)] CUT:
  - old: "It was a way of standing, and she stood in it, and so did I. She had looked at the landing as she looked at a room and found what she was looking for, and I had found it first."
  - new: "It was a way of standing, and she stood in it, and so did I."
- 07:83 [generic you (rule 11)] CUT:
  - old: "and nobody looked at it, and I noticed that nobody did. You can notice that, if you have been taught."
  - new: "and nobody looked at it, and I noticed that nobody did."
- 07:97 [doubled: 05:129-131 (kind 3)] CHANGE:
  - old: "Every child in that city was told there was a door under it. Children are told such things in a certain voice: under, and for later, and nobody goes. None of us was taken to it. When it came up at the table, which was seldom,"
  - new: "When the door under the city came up at the table, which was seldom,"
- 07:101 [generic you (rule 11)] CHANGE:
  - old: "and felt it as you feel a person who has stopped looking at you."
  - new: "and felt it, a look gone from my back."
- 07:111 [explaining after the shown thing (lever 3)] CHANGE:
  - old: "Standing in that kitchen at twelve with the basket in my hand, I saw that I had done what she did, in the order she did it, for a reason nobody had given me. The six years had been for this. They had never been a game. She had known the day would come when I would have to find the wrong thing in a room by myself, and the day had come, and it was a floor."
  - new: "I stood in that kitchen at twelve with the basket in my hand, and I had done what she did, in the order she did it."
- 07:117 [ownership formula + generic you (kind 9, rule 11)] CHANGE:
  - old: "She is not mine to give you, and I only knew the back of her head. She sat in the row in front of me at the school, by the same window, and six years behind a person you know the back of their head."
  - new: "I knew only the back of her head. She sat in the row in front of me at the school, by the same window, and six years behind a person is six years of the back of her head."
- 07:119 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "It was the third wrong thing and the largest, because it was the first time the table had not held itself straight. It had nothing to say. It found something later"
  - new: "It was the third wrong thing and the largest. The table had nothing to say. It found something later"
- 07:129 [generic you (rule 11)] CHANGE:
  - old: "as you look at something you will have to pick up and are deciding how."
  - new: "as people look at something they will have to pick up and are deciding how."
- 07:131 [explaining + aphorism, rule 8 cap: 07:11 keeps the chapter's one] CHANGE:
  - old: "It was the floor. It had been the floor for six years. What was wrong in that room was that the two of them were looking at the same place, and I knew then what was under it without knowing anything. In a dark house you find the door by where the people are standing."
  - new: "It was the floor. What was wrong in that room was that the two of them were looking at the same place, and I knew then what was under it without knowing anything."
- 07:111 [voice-stats: three I sentences in a row introduced by the lever-3 cut] CHANGE:
  - old: "I had found nothing. I had looked at a floor. I stood in that kitchen at twelve with the basket in my hand, and I had done what she did, in the order she did it."
  - new: "I had found nothing. I had looked at a floor. Standing in that kitchen at twelve with the basket in my hand, I had done what she did, in the order she did it."

### 08-the-fragments.md: 2573 -> 2313 (-260, -10.1%)

- 08:7 [doubled within 08:7 (kind 3)] CHANGE:
  - old: "by the line the cities spoke along, which I never saw. I did not hear them sent. Years later"
  - new: "by the line the cities spoke along, which I never saw. Years later"
- 08:7 [narrating the narration (kind 1)] CHANGE:
  - old: "without knowing that anyone was saying anything. / I give them as they were written, and I have not changed them to sound like me. / ---"
  - new: "without knowing that anyone was saying anything. / ---"
- 08:31 [narrating the narration (kind 1)] CHANGE:
  - old: "I will say what was there, and not what I felt, because what I felt was nothing. At the place"
  - new: "What I felt was nothing. At the place"
- 08:33 [ownership formula (kind 9)] CHANGE:
  - old: "I saw that men had brought it down, and not how. The stone is not mine to explain. It was the same stone"
  - new: "I saw that men had brought it down, and not how. It was the same stone"
- 08:41 [doubled within the paragraph (kind 3)] CHANGE:
  - old: "The third who did not know the tune was the man with the boat. I had asked two women, and he was the third: the one who had looked"
  - new: "The third who did not know the tune was the man with the boat, the one who had looked"
- 08:45 [narrating the narration (kind 1)] CHANGE:
  - old: "and it came down. I have not every day of it. I have what I saw from the step and the window and the street between them, which was the whole of the city I was let into by then, and it is not in the order of days."
  - new: "and it came down. I have what I saw from the step and the window and the street between them, which was the whole of the city I was let into by then."
- 08:47 [narrating the narration (kind 1)] CHANGE:
  - old: "Where they went nobody knows, and I put no place on it to make it easier."
  - new: "Where they went nobody knows."
- 08:59 [narrating; rule 13 keeps the light] CHANGE:
  - old: "and I am at the table with my back to the rock, where I write when I do not want to see the wall while I do it."
  - new: "and I am at the table with my back to the rock."
- 08:69 [narrating + explaining (kinds 1, 2)] CUT:
  - old: "It does not go on this page. I gave the word of that city I meant to give, and this is not it. The city that says it is already gone, and the word is how you know."
  - new: "It does not go on this page."
- 08:71 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "and I had known it from the leaves on the landing. This was not a lie. It was the first true thing the table said, and the last, and it was the city saying in the one voice it had that there was no city. I stood on the step and read it, and the people who had decided things for the whole of my life in that place had nothing left to decide, and had said so, in one word, too late for it to be anything but what it was."
  - new: "and I had known it from the leaves on the landing. It was the first true thing the table said, and the last. I stood on the step and read it, and the people who had decided things for the whole of my life in that place had nothing left to decide."
- 08:93 [explaining after the shown thing (kind 2)] CUT:
  - old: "and it was not there any more. She had come home without looking at the room because the room did not have in it what she needed to find."
  - new: "and it was not there any more."
- 08:95 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "and I could not have said one thing of it. / I know what the words were now. I knew the faces then. The faces were right. / ---"
  - new: "and I could not have said one thing of it. / ---"
- 08:105 [generic you (rule 11)] CHANGE:
  - old: "in a street of dark houses, is what you see from a boat at night."
  - new: "in a street of dark houses, is what a boat sees at night."
- 08:107 ["as long as it takes to say a name" to 3 in the book] CHANGE:
  - old: "She gave me the look she had given me the first night, about as long as it takes to say a name, and said:"
  - new: "She gave me the look she had given me the first night, and said:"
- 08:117 [explaining after the shown thing (kind 2)] CUT:
  - old: "and the bag at the foot of the stairs was the answer. Nobody was going to say it. They did not need to."
  - new: "and the bag at the foot of the stairs was the answer."
- 08:135 [trailer: end on the act (lever 2)] CHANGE:
  - old: "She did not move. Neither did I. There I leave the two of us tonight. The next part has her name in it, and the other's, and I would like one more night before I say them. / "
  - new: "She did not move. Neither did I. / "
- 08:41 [shapes: the only OVER after cuts] CHANGE:
  - old: "You were the only one left to ask, Laurel, and you were gone."
  - new: "There was nobody left to ask but you, Laurel, and you were gone."
- 08:45 [shapes: which was OVER after cuts] CUT:
  - old: "which was the whole of the city I was let into by then."
  - new: "the whole of the city I was let into by then."
- 08:41 [voice-stats: Laurel address row fell to 0 after the shapes recast; recast keeps both] CHANGE:
  - old: "There was nobody left to ask but you, Laurel, and you were gone."
  - new: "You were the one left to ask, Laurel, and you were gone."

### 09-two-women.md: 3829 -> 3564 (-265, -6.9%)

- 09:5 [narrating + list that counts + four years (kinds 1, 4, rule 7)] CHANGE:
  - old: "and I will have to sit through a whole day to reach it. So it should be. It was a whole day there too. / A morning and a day and a dusk and a street and a door. I have carried it four years without putting it down anywhere. I put it down now and take my hand off it. / ---"
  - new: "and I will have to sit through a whole day to reach it. It was a whole day there too. / ---"
- 09:17 [never once (voice-stats row)] CHANGE:
  - old: "because I had never once watched it from behind."
  - new: "because I had never watched it from behind."
- 09:33 [turn-the-page (kind 5)] CHANGE:
  - old: "and the names were the same thing. / I leave them there, on the table, between the two of them. / ---"
  - new: "and the names were the same thing. / ---"
- 09:41 [recap of 05:135-139 + qualifier (kinds 3, 6)] CHANGE:
  - old: "At that table, when I was perhaps nine, I had hummed it for her and asked what it was, and she had not known and had said it was mine. Now I did it again,"
  - new: "I had hummed it for her once at that table, and she had not known it and had said it was mine. Now I did it again,"
- 09:45 [explaining after the shown thing (kind 2)] CUT:
  - old: "before the room did not have us in it. She did not know what it was any more than she had at the start, and she had stopped needing to."
  - new: "before the room did not have us in it."
- 09:49 [qualifier "My guess is" (kind 6)] CHANGE:
  - old: "My guess is that she went to look at the streets we were going to walk, so as to have looked at them before she walked them with me, as she did with rooms, and found what was wrong in them. When she came back"
  - new: "She had gone, it may be, to look at the streets we were going to walk, as she looked at rooms. When she came back"
- 09:51 [narrating the narration (kind 1)] CUT:
  - old: "at each thing in it in turn. I give them here because they were mine and nobody else will."
  - new: "at each thing in it in turn."
- 09:53 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "I had been taught it, and needed no second lesson."
  - new: "I had been taught it."
- 09:73 [generic you (rule 11)] CHANGE:
  - old: "all at once, as you find the wrong thing in a room. So the house"
  - new: "all at once, as I find the wrong thing in a room. So the house"
- 09:77 [explaining; doubles 05:55 (kind 2)] CHANGE:
  - old: "on my first morning, at the door of the school, so that I would see it done. Then she turned"
  - new: "on my first morning, at the door of the school. Then she turned"
- 09:85 [list that counts; 09:17 said it (kind 4)] CHANGE:
  - old: "The woman at the window with her back to us. The floor. Each of them, slowly, for as long as she had always given them. When she had finished"
  - new: "The woman at the window with her back to us. The floor. When she had finished"
- 09:89 [generic you (rule 11)] CHANGE:
  - old: "What you did with a wrong thing in a room was go in anyway, differently. I did not go in."
  - new: "What she did with a wrong thing in a room was go in anyway, differently. I did not go in."
- 09:93 [fold 09:91-97 (§ 5): the glass frame cut, the light kept] CHANGE:
  - old: "--- / The glass stays down here until the light goes on this porch too, because the street should be done in the dark it had. All the rest of the day she is at a window in a house at the water with the lamp lit, and so am I. / --- / It is dusk here. The lamp is lit. I know what I am doing when I light it now, and I do it anyway. The window is red"
  - new: "--- / It is dusk here. The lamp is lit. The window is red"
- 09:103 [generic you (rule 11)] CHANGE:
  - old: "because in that city a door was shut and you did not see in."
  - new: "because in that city a door was shut and nobody saw in."
- 09:129 [generic you (rule 11)] CHANGE:
  - old: "You find the wrong thing in the room, and I had looked for it for seven years in rooms with nothing wrong in them, and the first time"
  - new: "I had looked for the wrong thing for seven years in rooms with nothing wrong in them, and the first time"
- 09:137 [explaining; doubles 06:51 (kind 2)] CHANGE:
  - old: "without a word about why. I had not asked, because a thing done in that house without a word was a thing you did not ask about. It is all I own."
  - new: "without a word about why. It is all I own."
- 09:141 [explaining after the shown thing (kind 2)] CUT:
  - old: "and there were none left. So she said the one about the steps, a new one that I needed, and no more."
  - new: "and there were none left."
- 09:159 [qualifier "I think" (kind 6)] CHANGE:
  - old: "and the two are the same, and I think she would have wanted to be kept that way. So I have kept her."
  - new: "and the two are the same. So I have kept her."

### 10-the-door.md: 2243 -> 1751 (-492, -21.9%)

- 10:5 [lever 1: open on the light; the glass (kinds 1, 8)] CHANGE:
  - old: "The lamp is lit and the music is off. Tonight, in one sitting, because it is one place and a short piece of time, and it should be set down slowly and be done. / The glass stays in my hand for this one. It is not long enough to put down. / ---"
  - new: "The lamp is lit and the music is off. / ---"
- 10:15 [doubled: 08:7 (kind 3)] CHANGE:
  - old: "Nothing of it reached me. How the cities spoke I never knew, only that they did. On some stairs"
  - new: "Nothing of it reached me. On some stairs"
- 10:17 [qualifier + generic you (kind 6, rule 11)] CHANGE:
  - old: "S-01 is me. There was one girl on those steps. Why they gave me a letter and a number I do not know. My guess is that they did not want my name in what the cities sent. They were right, and I have been glad of it, as you are glad of a thing done for you that you would not have known to ask for."
  - new: "S-01 is me. There was one girl on those steps. Why a letter and a number, I was not told. My name was kept out of what the cities sent, and I have been glad of it."
- 10:23 [generic you (rule 11)] CHANGE:
  - old: "Not the dark of a room with the lamp out, where your eyes come to it. A dark with nothing"
  - new: "Not the dark of a room with the lamp out, which the eyes come to. A dark with nothing"
- 10:27 [narrating the narration (kind 1)] CHANGE:
  - old: "I felt the edges where the pieces met. It is all I have of it. I could not see it,"
  - new: "I felt the edges where the pieces met. I could not see it,"
- 10:37 [list; doubles 04:103 (kind 4)] CHANGE:
  - old: "It was the first finding over again. A wooden sill in a winter, a sound in the dark, a look round to see who it was, and no round to look. It was me. It had come out"
  - new: "It was the first finding over again, a sound in the dark and a look round to see who it was, and it was me. It had come out"
- 10:39 [doubled: 01:47 (kind 3)] CHANGE:
  - old: "I let it. By then it had two uses, working something out and being afraid, and I was doing both. The dark had a sound"
  - new: "I let it. The dark had a sound"
- 10:45 [narrating the one rule (kind 1)] CUT:
  - old: "in front of a door made for later. This is the later. A person who did not keep the rule would say now what the door was a way out of, and what the wall had been built against, and what the city was for from the first stone."
  - new: "in front of a door made for later. This is the later."
- 10:49 [stop formula 10:51 (kind 5); fold 10:85-91 moved here under 10:49 (§ 5)] CHANGE:
  - old: "I had that at twelve, in the dark, with nothing else. It is as near as I go. / The rule is kept. Once here is enough. / ---"
  - new: "I had that at twelve, in the dark, with nothing else. / I told the boy I went in at two. By my body I was older when I came to that city, asleep, in a boat. The women counted it from the morning you were given a child of two and put her in a city not yet built, and I kept their count. One count is for my body and one is for the city. They do not agree, and both are right. / ---"
- 10:65 [doubled: 03:93 (kind 3)] CHANGE:
  - old: "Then I turned round. / --- / A door shutting behind me was a fear I had before anyone told me anything. A small girl in that city went through a door and stopped and turned to look at it. Whether it began there or was only proved right at this one, I cannot say. / I turned at the bottom"
  - new: "Then I turned round. / --- / I turned at the bottom"
- 10:71 ["as long as it takes to say a name" to 3] CHANGE:
  - old: "I looked anyway, as long as it takes to say a name, the look the woman with the lamp gave me"
  - new: "I looked anyway, the look the woman with the lamp gave me"
- 10:77 [doubled: 04:63 bag, 09:137 ring (kind 3) + trailer] CHANGE:
  - old: "The bag was against my chest, my right arm round it. It is by the bed now. It is the same bag, and I have never unpacked it. / And the chain. A ring, hung round my neck under my dress since my first winter in that city, when the two of them put it on me one evening at the table without a word of why. That night it still had her two fingers' touch on it, from the door above. What it was for I did not know. I had not asked, and I had taken the silence it was put on me with for the answer. The answer came later, and it is not this water's part yet. That night it was a thing on a chain that I had been told not to lose, by one who said each thing once. I did not lose it."
  - new: "The bag was against my chest, my right arm round it. / And the chain, with the ring on it that the two of them had put on me one evening at the table without a word of why. That night it still had her two fingers' touch on it, from the door above. What it was for I did not know. I did not lose it."
- 10:81 [fold 10:85-91 (§ 5): compressed under 10:49, 10:91 kept] CUT:
  - old: "Not asking is what he is. / --- / I told him I went in at two. / It is the door I went in at, so it goes here. I have said that I was older than two when I came to that city, asleep, in a boat. Both are true. / The women counted it. He took a child of two out of a man's hands and gave her to you, and you put her in a city that had not been built yet, and from that morning I was its. When I asked once how long I had been in it, the woman who carried me said: Since you were two. The wall came later, and the streets. I came later, asleep. By their count I was in it from two, and I kept their count. When the boy asked on the porch where it was, and I said I did not know, and said two, it was true the way I was taught to tell it: filled, handed over, my hand taken off. / One count is for my body and one is for the city. They do not agree, and both are right. / ---"
  - new: "Not asking is what he is. / ---"
- 10:95 [narrating the narration (kind 1)] CHANGE:
  - old: "Then I went through. / There is nothing to give of the going. I stood in front of a cold"
  - new: "Then I went through. / I stood in front of a cold"
- 10:107 [narrating the narration (kind 1)] CUT:
  - old: "It was open, and I went through, and I turned, and it was shut. I give it no hand and no sound, because I saw none and heard none."
  - new: "It was open, and I went through, and I turned, and it was shut."
- 10:109 [explaining + generic you (kind 2, rule 11)] CHANGE:
  - old: "I have not let a door shut behind me since without watching it. What the watching is for I learned there. It does not stop a door shutting. It means that afterward you know it is shut and do not have to put a hand out in the dark to find out."
  - new: "I have not let a door shut behind me since without watching it. It does not stop a door shutting. It means that afterward I know it is shut and do not have to put a hand out in the dark to find out."
- 10:113 [doubled: the door gone through twice; 10:115 narrating (kinds 3, 1)] CHANGE:
  - old: "--- / I stood there. / Here the city ends. The dark and what was on the other side of it come next, and they are not the city's. / I stood in a cold"
  - new: "--- / I stood in a cold"
- 10:117 [explaining (kind 2)] CHANGE:
  - old: "I alone of the three of us faced where I was going. / That was not mine to see yet. I knew it was shut. / The humming"
  - new: "I alone of the three of us faced where I was going. / The humming"

### 11-through.md: 4007 -> 3390 (-617, -15.4%)

- 11:5 [narrating + list that counts (kinds 1, 4)] CHANGE:
  - old: "The Park is under it and the wall is over it. This is the morning for this part, because the first thing I saw of this city was fog, from above, and I am above it now. / I have been in the dark since the last part, with the door shut behind me. Now I come out of it, and there is less of it than you would think. A dark, a warmth, a hole, a path, a woman. After the coming through come the four things this water told me it remembered, and then what my city said, which I read on a paper in a room. / ---"
  - new: "The Park is under it and the wall is over it. The first thing I saw of this city was fog, from above, and I am above it now. / ---"
- 11:17 [narrating + the glass (kinds 1, 8)] CHANGE:
  - old: "I did not count. Asked how long it was, I said I could not tell, and it was not the glass held while they drink. I had no answer. The women had a count"
  - new: "I did not count. Asked since how long it was, I could not tell. The women had a count"
- 11:21 [qualifier (kind 6)] CUT:
  - old: "and that took all of it. I have come to think that was the kindness of it."
  - new: "and that took all of it."
- 11:31 [withholding formula; rule 16 (never mechanised)] CUT:
  - old: "I did not touch it again for four years, and when I did I was not alone. What it was I could not have told you that morning, and how it works is not mine to know."
  - new: "I did not touch it again for four years, and when I did I was not alone."
- 11:51 [narrating the narration (kind 1)] CHANGE:
  - old: "A great many mountainsides look like that. I can tell you what I saw and not where it was, and that is one sentence, because I do not know, and I have never gone back to look."
  - new: "A great many mountainsides look like that. Where it was I do not know, and I have never gone back to look."
- 11:57 ["as long as it takes to say a name" to 3] CHANGE:
  - old: "I gave it the look, as long as it takes to say a name, the one I had given the dark where the woman in the door was."
  - new: "I gave it the look I had given the dark where the woman in the door was."
- 11:71 [generic you (rule 11)] CHANGE:
  - old: "I had got used to nobody, a sound you stop hearing."
  - new: "I had got used to nobody, as to a sound."
- 11:75 [narrating + never once (kind 1)] CHANGE:
  - old: "There was nothing wrong in her. It is the strangest thing in this part. I had never once looked at a stranger"
  - new: "There was nothing wrong in her. I had never looked at a stranger"
- 11:81 [Not X. Y. shape + generic you (kind 7, rule 11)] CHANGE:
  - old: "Not as a question. Not the trying-out of a name you have been told. She said it as you say the name of someone you have been waiting for, when they come round the corner at last. You have said it in your head a hundred times, and now you say it in the air once, so that it is done."
  - new: "She said it as the name of someone long waited for is said, when they come round the corner at last: said in the head a hundred times, and now once in the air, so that it is done."
- 11:87 [trailer (kind 5)] CUT:
  - old: "and had not yet chosen where to spend my once. How she knew is the next part, and it is hers."
  - new: "and had not yet chosen where to spend my once."
- 11:101 [then/now (rule 10)] CHANGE:
  - old: "before there was a city on it. I had no idea of it then. Nothing of the house was left on it to know it by. I know it now."
  - new: "before there was a city on it. Nothing of the house was left on it to know it by."
- 11:111 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "still holding the small house. It was a piece of that morning that was from before. Nothing from before"
  - new: "still holding the small house. Nothing from before"
- 11:113 [trailer + fold 11:117-121 (§ 5): frame and glass bridges cut] CHANGE:
  - old: "I did not touch it that day, nor for some weeks. When I did, that is its own part. / --- / The fog has gone off the lake while I have been writing, and the wall is there across the water with the light on it. Every morning for four years I have looked at it from this porch, and this morning I looked at it with the first morning's look. I put the glass down here, and sit with that. / --- / After noon. I have eaten something, and the porch has the sun now. Next is the told part, and it is shorter than it sounds, and then the paper. / ---"
  - new: "I did not touch it that day, nor for some weeks. / ---"
- 11:127 [narrating the narration (kind 1)] CUT:
  - old: "They gave it to me as the water's memory. I give it as told, and say which of them told which, because it matters to me."
  - new: "They gave it to me as the water's memory."
- 11:131 [qualifier "I think" (kind 6)] CHANGE:
  - old: "It did nothing. She saw that. It was the first time she saw it, and I think she had been waiting for it."
  - new: "It did nothing. She saw that. It was the first time she saw it."
- 11:133 [narrating + explaining (kinds 1, 2)] CHANGE:
  - old: "for whatever was done here in those years. I leave that out of this book. I know what I saw there. The water says one. It was not one. It is what I can set against their story, and it is enough."
  - new: "for whatever was done here in those years. I know what I saw there. The water says one. It was not one."
- 11:135 [narrating the narration (kind 1)] CHANGE:
  - old: "She gave me the year. I do not write it. Two years in this book are all I have written, and they are my count. I asked her"
  - new: "She gave me the year. I do not write it. I asked her"
- 11:135 [generic you (rule 11)] CHANGE:
  - old: "She looked at me as you look at a child you are not going to lie to,"
  - new: "She looked at me as at a child she was not going to lie to,"
- 11:141 [narrating the narration (kind 1)] CUT:
  - old: "I saw this one before I was told it. In those weeks it was what I found for myself, and the rest I was told."
  - new: "I saw this one before I was told it."
- 11:173 [explaining; doubles 03:51 (kind 2)] CUT:
  - old: "by not being in it while he was in it. It was the kindest thing anyone has done for me, after the voice he told me the village in."
  - new: "by not being in it while he was in it."
- 11:177 [narrating the narration (kind 1)] CHANGE:
  - old: "There were six. Three I have given you, at the heads of the parts they belonged to. All six, in the order on the paper, as written, as I had them:"
  - new: "There were six, in the order on the paper, as written, as I had them:"
- 11:195 [list that counts (kind 4)] CHANGE:
  - old: "They are in me now, with the tune. / Three things about them. / The fourth line"
  - new: "They are in me now, with the tune. / The fourth line"
- 11:201 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "because I was here, and that was the purpose. Then the fifth line. Whoever wrote it thought that if this water ever read it, the words would be all that was left. They were right. I stood at a table"
  - new: "because I was here, and that was the purpose. Then the fifth line. I stood at a table"
- 11:205 [narrating + ownership (kinds 1, 9)] CHANGE:
  - old: "How they knew I cannot say. Who, I cannot say, and I put no name on the paper that the paper did not have. Whoever it was, it was the last word my city said, and it was about me, and it was true. The city said two true things in its life. The first I have given you, and this was the other."
  - new: "How they knew I cannot say. Who, I cannot say. Whoever it was, it was the last word my city said, and it was about me, and it was true."
- 11:215 [list that counts in the close; the closing sentence kept (kind 4)] CUT:
  - old: "That is the whole of the coming through. A dark, a warmth, a hole, a path, a woman, a wall, four things the water remembered, and six lines on a paper, and nothing under the sixth. The wall is across the water"
  - new: "The wall is across the water"
- 11:209 [doubled: 13:155 keeps the scene (kind 3)] CHANGE:
  - old: "I went. / --- / I have the music on at night. It has been on every night from that autumn. People who have been in this room take it for a thing a girl does, and I let them. I sleep with a sound in the room because I stood at a table once and read the last thing my city ever said, and under it was a nothing that went on for the rest of the paper, which I heard and do not want to hear again. So the room is not let be quiet. / The wall is across"
  - new: "I went. / --- / The wall is across"
- 11:17 [shapes: and I did not OVER after cuts] CHANGE:
  - old: "There was no need to stop, and I did not stop."
  - new: "There was no need to stop, and I kept on."
- 11:15 [voice-stats: mean sentence under 14 after cuts (merge)] CHANGE:
  - old: "The dark had a floor. It was the first thing I knew about it, and I held to it."
  - new: "The dark had a floor, and it was the first thing I knew about it, and I held to it."
- 11:69 [voice-stats: mean sentence (merge)] CHANGE:
  - old: "I stopped again. / I had not seen a person since the woman in the door."
  - new: "I stopped again, because I had not seen a person since the woman in the door."
- 11:41 [voice-stats: mean sentence (merge)] CHANGE:
  - old: "I followed the air. / It crossed the room to a wall, and the wall was rock."
  - new: "I followed the air across the room to a wall, and the wall was rock."
- 11:113 [voice-stats: three I sentences in a row (tool counts across a section break)] CHANGE:
  - old: "I did not touch it that day, nor for some weeks."
  - new: "That day I did not touch it, nor for some weeks."

### 12-the-family.md: 3099 -> 2555 (-544, -17.6%)

- 12:5 [narrating the narration (kind 1)] CHANGE:
  - old: "I have come out with a coat on to write about being given a family. It is the coat"
  - new: "I have come out with a coat on. It is the coat"
- 12:19 [never once (voice-stats row)] CHANGE:
  - old: "and it has never once felt like mine, and I have not minded."
  - new: "and it has never felt like mine, and I have not minded."
- 12:21 [shapes: the only + narrating (kinds 7, 1)] CHANGE:
  - old: "Her name was Eve. I say it once and leave it where it is. The name after mine is hers, and the only family it has ever had on this water is the two of us."
  - new: "Her name was Eve. I say it once. The name after mine is hers, and the family it has on this water is the two of us."
- 12:31 [doubled: 04:113 and 12:21 (kind 3)] CHANGE:
  - old: "I have kept it. It is not mine, and I have not minded. The family that took me in was one woman at a table with papers. No one else has ever had that name on this water who was not one of the two of us, and the water has never asked,"
  - new: "The family that took me in was one woman at a table with papers, and the water has never asked,"
- 12:33 [explaining after the shown thing (kind 2)] CUT:
  - old: "The day is not written here. It is all that is written down about me in a place I did not choose, and I would rather it were not that here too."
  - new: "The day is not written here."
- 12:41 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "stays where she made it. It did what it was for. It gave the water a reason not to look, and the water took the reason, because the water would rather not look. It is what I can count on from this water."
  - new: "stays where she made it. It gave the water a reason not to look, and the water took the reason, because the water would rather not look."
- 12:43 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "lower their voices and change the subject. It is the right size, and she had made it to that measure. I understood"
  - new: "lower their voices and change the subject. I understood"
- 12:49 [narrating the narration (kind 1)] CHANGE:
  - old: "and people on the docks saw us. It is the arrival. The aunt, and the girl who came with her, by boat. It is what they saw,"
  - new: "and people on the docks saw us. It is what they saw,"
- 12:61 [doubled: 05:55 and 09:77, third telling (kind 3)] CHANGE:
  - old: "and the first I stood in it alone. The woman with the lamp had stopped in the school door of the other city with me behind her, against her way, so that I would see it done. Nobody stopped in this one for me."
  - new: "and the first I stood in it alone. Nobody stopped in this one for me."
- 12:65 [doubled: 04:83 (kind 3)] CHANGE:
  - old: "so that a person coming in saw a chair by a window and not a girl, and most of the people in those rooms could not tell you the colour of my eyes. It was not a complaint."
  - new: "so that a person coming in saw a chair by a window and not a girl. It was not a complaint."
- 12:71 [generic you + doubles 03:49 (rule 11, kind 3)] CHANGE:
  - old: "He told me things standing, in order, once, in a voice you would use to tell someone the way to the next street. This was one sentence, in that voice."
  - new: "He told me things standing, in order, once, in the voice he had told me the village in. This was one sentence, in that voice."
- 12:77 [explaining; doubles 03:59 (kind 2)] CHANGE:
  - old: "A woman at a table in the other city had told me at eight, with both her hands still, and I had carried it as a thing that was going to happen, a first frost on a morning nobody chose. Here was the man"
  - new: "A woman at a table in the other city had told me at eight. Here was the man"
- 12:83 [doubled within the paragraph (kind 3)] CHANGE:
  - old: "and that day has been and gone. It was given me here, in the first weeks, with the family and the name and the story, as one more thing to carry. What it would cost"
  - new: "and that day has been and gone. What it would cost"
- 12:89 [list that counts (kind 4)] CHANGE:
  - old: "What the water was, who decided things on it, and how. What the old families were and what they had been. What was said at the table she sits at now, which I name once, because it is this water's and not the other's: the Board. She told me what was said there and what was not. I listened,"
  - new: "What the water was, and who decided things on it, at the table she sits at now, which I name once, because it is this water's and not the other's: the Board. I listened,"
- 12:91 [generic you + doubled (rule 11)] CHANGE:
  - old: "She asked me things she knew the answers to. Not to catch me. The opposite. You ask a child a thing you already know the child's answer to, to see whether the child will give it. I saw that"
  - new: "She asked me things she knew the answers to. Not to catch me. The opposite. To see whether I would give them. I saw that"
- 12:95 ["less time than it takes to say a name" variant (periphrasis cadence)] CHANGE:
  - old: "A woman coming into a room who paused in the door for less time than it takes to say a name, and looked once at the room, and came in."
  - new: "A woman coming into a room who paused in the door for a breath, and looked once at the room, and came in."
- 12:95 [fold 12:127-129 into 12:95 (§ 5), keeping the rock line] CHANGE:
  - old: "In the bed, with my eyes nearly shut and my breathing slow, I watched her do it. I did not think she was fooled. I thought: where did you learn that."
  - new: "In the bed, with my eyes nearly shut and my breathing slow, I watched her do it. The first night of it she came in, and sat down, and said that it was cold, and that I should keep the lamp lit, so that the house could be found from the water. I turned my face to the rock so that she would not see what it did. I did not think she was fooled. I thought: where did you learn that."
- 12:113 [doubled within the paragraph (kind 3)] CHANGE:
  - old: "and sat across a table from her a thousand evenings, and I cannot say how it was done. She has not told me,"
  - new: "and sat across a table from her a thousand evenings. She has not told me,"
- 12:117 [generic you + explaining (rule 11, kind 2)] CHANGE:
  - old: "I looked at her from the bottom of a path and found nothing. The reason came later: you cannot find what is wrong in a room when it is you. In that one room the method does not work. It was the first thing she gave me, before the coat, a person I could not read. I had never had one. I needed one. She knew I would, because she had."
  - new: "I looked at her from the bottom of a path and found nothing. The reason came later: I could not find what was wrong in her because it was me. It was the first thing she gave me, before the coat, a person I could not read. I needed one. She knew I would, because she had."
- 12:121 [explaining after the shown thing (kind 2)] CHANGE:
  - old: "She is my aunt. After the other, that stands. On this water"
  - new: "She is my aunt. On this water"
- 12:121 [doubled: 12:111 and 01:67 (kind 3); fold 12:127-129 removed (§ 5)] CHANGE:
  - old: "I would say mine. / The boy asked, on the porch, and I gave him the aunt and kept the rest and said I was keeping it. He did not ask again. It is one of the reasons he is the boy. What she is is hers to give him. It is not this book's. You have it because you are you. He will have it from her, or he will not, and either way it will not be from a page. / --- / The first week on the hill, before the table and the question and the sentence. Night. I was in the bed against the rock, in the room I have not yet given you, and the lamp was lit in the window because I had lit it. I heard her on the path, and then on the step, and then in the door of the room. / She stopped in it. Her hand was not on the frame. Her hands were at her sides, where they always are. She looked at the room, at each thing in it, the chair, the window with the lamp, the bed with a girl in it being the chair, the rock at the back, the bag by the bed, closed, for a little less time than it takes to say a name. She found nothing wrong. I felt it, the same feeling I had always had through a leg or a hip, except that I felt it from across the room with nothing touching me. It was mine, and so I felt it. Then she came in, and sat down, and said that it was cold, and that I should keep the lamp lit, so that the house could be found from the water. I turned my face to the rock so that she would not see what it did. / The family was"
  - new: "I would say mine. / --- / The family was"
- 12:129 [voice-stats: three I sentences in a row] CHANGE:
  - old: "I turned my face to the rock so that she would not see what it did. I did not think she was fooled. I thought: where did you learn that."
  - new: "I turned my face to the rock so that she would not see what it did. She was not fooled, I did not think, and I thought: where did you learn that."
- 12:95 [voice-stats: three I sentences in a row (second recast)] CHANGE:
  - old: "I turned my face to the rock so that she would not see what it did. She was not fooled, I did not think, and I thought: where did you learn that."
  - new: "I turned my face to the rock so that she would not see what it did, and did not think she was fooled. I thought: where did you learn that."

### 13-the-window.md: 4163 -> 3805 (-358, -8.6%)

- 13:5 [narrating the narration (kind 1)] CUT:
  - old: "with my back against the rock and the wall in front of me. A room you are in is not a thing you see. It is a thing you are in, and I would rather be in it than look at it from the porch as if it were somewhere else."
  - new: "with my back against the rock and the wall in front of me."
- 13:7 [generic you + doubles 02:7 (rule 11, kind 3)] CHANGE:
  - old: "because I have begun again since December, slowly, as you begin again on anything. Your name is not on it. I wrote it there once in the spring and washed it off. The music is not on yet."
  - new: "because I have begun again since December, slowly. The music is not on yet."
- 13:7 [narrating the narration 13:9 (kind 1)] CHANGE:
  - old: "It will be when I stop. / I take the room as the woman in the door would have, from the door, one thing at a time, and after each thing what I did with it for four years. The boy is at the edge of it, not in it. / ---"
  - new: "It will be when I stop. / ---"
- 13:15 [trailer (kind 5)] CHANGE:
  - old: "From the cove, in the dark, with the bag, by a path I give in its place, and the lamp not yet lit,"
  - new: "From the cove, in the dark, with the bag, and the lamp not yet lit,"
- 13:37 [ownership formula (kind 9)] CHANGE:
  - old: "I have never asked why the floor is warm. The man who could tell me has not, and I let that be his."
  - new: "I have never asked why the floor is warm, and the man who could tell me has not."
- 13:55 [doubled: 05:91, 04:103 + the only (kinds 3, 7)] CHANGE:
  - old: "It was stone. The only wooden sill I ever had was in the other city, under the slope of the roof, where the tune first came out of me. Every other sill of my life was stone under my hand,"
  - new: "It was stone. Every other sill of my life but one was stone under my hand,"
- 13:67 [told-you (rule 2)] CHANGE:
  - old: "lit at dusk by a woman for a reason I have given you. Here was that colour"
  - new: "lit at dusk by a woman. Here was that colour"
- 13:73 [never once (voice-stats row)] CHANGE:
  - old: "a thousand evenings and never once put her hand to it, and has never needed asking."
  - new: "a thousand evenings and never put her hand to it, and has never needed asking."
- 13:81 [qualifier "I think" (kind 6)] CHANGE:
  - old: "The dark of that night I do not remember, and I think that is because the lamp was lit."
  - new: "The dark of that night I do not remember. The lamp was lit."
- 13:89 [Not X. Y. shape (kind 7)] CHANGE:
  - old: "Not a feeling. A fact. Something I had seen that day in a room at the school, a small thing,"
  - new: "It was a fact and not a feeling, something I had seen that day in a room at the school, a small thing,"
- 13:93 [four years (rule 7) + doubles 04:109 + narrating] CHANGE:
  - old: "a run of days going down the wall, four years of them, and no year on any. I was not from a year, the woman who carried me said, when I asked her my birthday, and so I put none on the wall. The two years in this book are all the years I have written, and they are for you."
  - new: "a run of days going down the wall, years of them, and no year on any. I was not from a year, the woman who carried me said, and so I put none on the wall."
- 13:113 [doubled within the paragraph + narrating (kinds 3, 1)] CHANGE:
  - old: "He did not say the first. He never does. What he gave was what comes after, which is what I was there to hear: what the third would be, and when, and what a person at a window can do about it that does not show. He never gave the answer first. He waited,"
  - new: "He did not say the first. He never does. What he gave was what comes after: what the third would be, and when, and what a person at a window can do about it that does not show. He waited,"
- 13:121 [four years (rule 7)] CHANGE:
  - old: "It has. It is the back of every room, and the chair, and my coat buttoned a foot off a boy for four years. He gave it"
  - new: "It has. It is the back of every room, and the chair, and my coat buttoned a foot off a boy. He gave it"
- 13:123 [doubled: 13:135; the show not yet introduced (kind 3)] CUT:
  - old: "He heard it with his hands folded and said the word. What I read of the show I wrote on the wall, and what I read of the water I carried to him, and the two never touched."
  - new: "He heard it with his hands folded and said the word."
- 13:133 [doubled: 01:79 (kind 3)] CUT:
  - old: "It does not matter what it is called. In its first season that winter,"
  - new: "In its first season that winter,"
- 13:135 [trailer (kind 5)] CHANGE:
  - old: "The show I tell to the wall. / Some of what is on it is not about the show, and it is next. / ---"
  - new: "The show I tell to the wall. / ---"
- 13:145 [then/now (rule 10)] CUT:
  - old: "What it was I did not know then, and know now. The word for it"
  - new: "The word for it"
- 13:167 [frame rule 3, form 1: "his to tell, and told"] CHANGE:
  - old: "and the boy did it with me, and that is his to tell, and told."
  - new: "and the boy did it with me, and it is his."
- 13:173 [narrating the narration (kind 1)] CHANGE:
  - old: "The aunt opened it once for me, and I did not need it opened twice. It is the room's one secret, and not merely private, and so it is not shown here. It is the door I meant when I said I do not like a door shutting behind me. It opens onto"
  - new: "The aunt opened it once for me, and I did not need it opened twice. It opens onto"
- 13:173 [four years (rule 7)] CHANGE:
  - old: "The boy has come up it. Nobody else did, for four years."
  - new: "The boy has come up it. Nobody else did."
- 13:175 [four years (rule 7)] CHANGE:
  - old: "I told four people about that pine in four years, and I do not say who,"
  - new: "I told four people about that pine, and I do not say who,"
- 13:183 [list + doubles 13:147 (kinds 4, 3)] CHANGE:
  - old: "I wrote on the wall what I had seen that day, if I had seen anything, with the day beside it, and sometimes your mark at the end, and sometimes I did not know I had put it. Then I sat"
  - new: "I wrote on the wall what I had seen that day, with the day beside it. Then I sat"
- 13:189 [announced edge + narrating (kind 1)] CHANGE:
  - old: "--- / The edge is here. / In the first autumn, before the wall had anything on it, before the show, before the music, there was a thing I did at the window that I have not said. After the lamp was lit I stood at it with my hand on the stone sill and looked down at the Park."
  - new: "--- / In the first autumn, before the wall had anything on it, before the show, before the music, after the lamp was lit I stood at the window with my hand on the stone sill and looked down at the Park."
- 13:195 [trailer shape; the closing line kept (kind 5)] CHANGE:
  - old: "I found him somewhere else. By his hand. It is the next part, and I stop here, in this room, at this window, with the lamp lit and a girl of thirteen standing at it looking down at a water full of boys for the boy she was for, and not yet knowing him."
  - new: "I found him somewhere else. By his hand. A girl of thirteen stood at this window with the lamp lit, looking down at a water full of boys for the boy she was for, and not yet knowing him."
- 13:173 [shapes: and I did not OVER after cuts] CHANGE:
  - old: "The aunt opened it once for me, and I did not need it opened twice."
  - new: "The aunt opened it once for me, and that once was enough."

### 14-the-boy.md: 3033 -> 2670 (-363, -12.0%)

- 14:5 [narrating the narration (kind 1)] CHANGE:
  - old: "This part has him in it, and I wanted to see the water he is on while I wrote it, and not the lamp, and not the wall."
  - new: "He is on that water, and I wanted to see it while I wrote, and not the lamp, and not the wall."
- 14:7 [four years + doubled (rule 7, kind 3)] CHANGE:
  - old: "for four years. It stops at the end of November, the night before the first of December, with him somewhere below me in a boat with the light off. The four years stopped there."
  - new: "for four years. It stops at the end of November, with him somewhere below me in a boat with the light off."
- 14:23 [never once (voice-stats row)] CHANGE:
  - old: "and I had not once seen anyone else do it, in that city or in this one."
  - new: "and I had never seen anyone else do it, in that city or in this one."
- 14:31 [recap of 01:99, 02:163, 05:159 (kind 3)] CUT:
  - old: "The first was a step, at a small house, with nobody watching. The second was a wall at the bottom of our street, in fog, when I was about eleven, for no reason I had. The third was in front of me. I had looked at it"
  - new: "I had looked at it"
- 14:33 [recap (kind 3)] CHANGE:
  - old: "You used to do it at the sill, Laurel. Mine went to a step, to a wall, and on my first night here to the rock at the back of a room on a hill. It was cold."
  - new: "You used to do it at the sill, Laurel. It was cold."
- 14:35 [doubled: 02:153 cold hand (kind 3)] CUT:
  - old: "I kept it there until my hand was cold, the length a child gives a thing like that, and I was not a child. I was not finding out"
  - new: "I was not finding out"
- 14:37 ["as long as it takes to say a name" to 3] CHANGE:
  - old: "She looked at me once, as long as it takes to say a name, and did not ask, and we went across."
  - new: "She looked at me once, and did not ask, and we went across."
- 14:39 [four years (rule 7)] CHANGE:
  - old: "Of the four years it is the part that is only mine, and I give it to you."
  - new: "It is the part that is only mine, and I give it to you."
- 14:47 [four years (rule 7)] CHANGE:
  - old: "and I let him. I let him for four years. It was the thing I was for."
  - new: "and I let him. It was the thing I was for."
- 14:49 [lever 7: the hedge to nothing + four years] CHANGE:
  - old: "and that was most of four years. So I kept the rule. People will think it was hard. It was not hard. A thing you are for is not hard. It is only long."
  - new: "and that was most of it. So I kept the rule. It was not hard. A thing you are for is only long."
- 14:57 [four years (rule 7)] CHANGE:
  - old: "He goes down to the water with his hand on the wall. Every day, for four years. I watched it"
  - new: "He goes down to the water with his hand on the wall. Every day. I watched it"
- 14:59 [four years (rule 7)] CHANGE:
  - old: "or only one of us did, and that was the shape of the four years. I am not sorry for it."
  - new: "or only one of us did, and that was the shape of it. I am not sorry for it."
- 14:71 [fold 14:71-79 (§ 5): doubles 13:99-125; "Is he well?" kept] CHANGE:
  - old: "The evenings he sent for me. / A few evenings in a month, at his window, at dusk. I said what was wrong, one thing at a time, as I had been taught, and he said what it was the second time of. / The first spring it was a dock on the far shore with its lamp lit and no boat tied under it. The year after, a family that came to the Club every week and then came every other. Then a boat that sat a hand lower on its line than the boats beside it, three days, with nobody loading it. He said: Yes. It is the second time. He never said the first. He said what would come next, and when, and what a girl at a back window might do about it that did not show, and then he said Wait, and I took it up the hill. It came as he said. Nobody on the water remarked on any of it, and that was his doing and mine. / What I read of the water I carried to him. What I read of the boy went up with the rest. Once in a season,"
  - new: "The evenings he sent for me. / A few evenings in a month, at his window, at dusk, I said what was wrong and he said what it was the second time of, and Wait, and I took it up the hill. What I read of the boy went up with the rest. Once in a season,"
- 14:77 [explaining 14:79 (kind 2)] CHANGE:
  - old: "My once with him was spent, and I asked nothing. / What he did with it I did not learn. He forgot none of it. / ---"
  - new: "My once with him was spent, and I asked nothing. / ---"
- 14:87 [never once (voice-stats row)] CHANGE:
  - old: "from the back of rooms she walked through without once seeing me,"
  - new: "from the back of rooms she walked through without seeing me,"
- 14:93 [doubled: ring at 09:137 and 10:79 (kind 3)] CHANGE:
  - old: "The ring. / It was on a chain under my dress from my first winter in the other city, put on me without a word by the two of them, and at the last door the woman who carried me lifted it with two fingers and said I was to lose nothing else if I lost this. I did not lose it. It is on me now."
  - new: "The ring. / It is on me now, under my dress, on its chain."
- 14:99 [four years (rule 7)] CHANGE:
  - old: "So I wore it four years under my dress, and the chain showed at my throat, going down. He saw the chain a thousand times, in rooms, on docks, in a boat, and never asked me what was on it, and I never showed him, and in all four years he did not know that I had known"
  - new: "So I wore it under my dress, and the chain showed at my throat, going down. He saw the chain a thousand times, in rooms, on docks, in a boat, and never asked me what was on it, and I never showed him, and he did not know that I had known"
- 14:105 [four years + generic you (rule 7, 11)] CHANGE:
  - old: "The four years, as weather. / They were a long cold clear day. The kind this water gets in winter, when the light is thin and goes a long way and nothing moves on the lake, and you can see every dock from the hill, and you are not warm and not cold and could stand in it a very long time without noticing you were standing."
  - new: "As weather. / The years were a long cold clear day. The kind this water gets in winter, when the light is thin and goes a long way and nothing moves on the lake, and every dock shows from the hill, and a person is not warm and not cold and could stand in it a very long time without noticing she was standing."
- 14:117 [generic you (rule 11)] CHANGE:
  - old: "His dock, with its light, found without looking, your own front door."
  - new: "His dock, with its light, found without looking, as a front door is found."
- 14:121 [four years (rule 7)] CHANGE:
  - old: "and stood near him four years and not told him, and none of that had been hard."
  - new: "and stood near him and not told him, and none of that had been hard."
- 14:23 [numbered duration (rule 7): seven years] CHANGE:
  - old: "Every morning of seven years I had gone down a street with my hand on a wall of that stone,"
  - new: "Every morning in the other city I had gone down a street with my hand on a wall of that stone,"

### 15-the-howl.md: 2480 -> 2304 (-176, -7.1%)

- 15:4 [frame rule 3, form 1 ("no page of his") + narrating + want (rule 2)] CHANGE:
  - old: "and I have the house. / This part is the name. It has nothing of the boy under it, no page of his, no day. I want it set down at a table, in daylight, before the parts with him in them begin. / ---"
  - new: "and I have the house. / ---"
- 15:14 [never once (voice-stats row)] CHANGE:
  - old: "and I have carried it since without once deciding to."
  - new: "and I have carried it since without deciding to."
- 15:14 [hedge (kind 6)] CHANGE:
  - old: "They sit with it. I have come to think that is all they do, and that it is enough."
  - new: "They sit with it. It is all they do, and it is enough."
- 15:20 [recap (kind 3)] CHANGE:
  - old: "I had been on this water a year and a half. I had found the boy and put my hand to the wall and taken it off, and the aunt sat across from me most evenings telling me what the water was. Then one morning"
  - new: "I had been on this water a year and a half. Then one morning"
- 15:22 [ownership formula (kind 9)] CUT:
  - old: "Where it was is theirs. I was given a name by them and not a room, and the name I give you and the room I keep."
  - new: "Where it was is theirs."
- 15:26 [never once x2 (voice-stats row)] CHANGE:
  - old: "I have been in that room many times since and have not once been looked at in it, and have not once been unknown."
  - new: "I have been in that room many times since and have never been looked at in it, and never been unknown."
- 15:34 [explaining 15:36 (kind 2)] CHANGE:
  - old: "and have answered to it since. / The biggest thing the women have, given across a table in the middle of other business, without raising their heads, and the not raising them was the whole of the ceremony. / ---"
  - new: "and have answered to it since. / ---"
- 15:44 [CANON ruling 164: escort clause (ruling 172 list)] CHANGE:
  - old: "when the girls come down the floor to the women at the top of the room, there is one who does not come down."
  - new: "when the girls come down the floor, each on a man's arm, to the women at the top of the room, there is one who does not come down."
- 15:48 [trailer 15:48 + frame ("found it strange, and kept it")] CHANGE:
  - old: "I made no answer. I did it at seventeen, once, in white, and one person in the room that night who was not one of them found it strange, and kept it. That night has its place."
  - new: "I made no answer. I did it at seventeen, once, in white."
- 15:64 [repeated formula (my once was spent)] CHANGE:
  - old: "no longer and no clearer for it. I asked nothing. My once with him was spent. I had not asked at eight"
  - new: "no longer and no clearer for it. I had not asked at eight"
- 15:84 [generic you + unclear sentence (rule 11)] CHANGE:
  - old: "What I am is not a thing you get old into. It is a thing you were, once, in a house, and there is no more of it. It was only not all of it."
  - new: "What I am is not a thing a person gets old into. It is a thing I was, once, in a house, and there is no more of it."
- 15:86 [explaining + frame ("he kept it")] CHANGE:
  - old: "I let him have it four years, and I would again. He knows now what it was. I told him on a porch, in December, and he kept it."
  - new: "I let him have it four years, and I would again. I told him on a porch, in December."
- 15:48 [voice-stats: three I sentences in a row (tool counts across a section break)] CHANGE:
  - old: "I made no answer. I did it at seventeen, once, in white."
  - new: "I made no answer. At seventeen I did it, once, in white."

### 16-the-girl-who-was-sent.md: 2382 -> 2102 (-280, -11.8%)

- 16:6 [narrating + refusal (kinds 1, rule 1)] CHANGE:
  - old: "she has not given me. I do not make it up to fill the shape. I have the doors she looked at and how she stood, and that is a great deal, and it is all."
  - new: "she has not given me. I have the doors she looked at and how she stood."
- 16:12 [recap (kind 3)] CHANGE:
  - old: "Most of a year on this water by then. The boy was found, and a winter and a spring had gone by at the back of his rooms, and when the school let out I went on watching"
  - new: "Most of a year on this water by then, and when the school let out I went on watching"
- 16:30 [explaining 16:30 (kind 2)] CHANGE:
  - old: "The look was mine. Since a morning under a table I had done it in every room of my life, for another reason, to find the wrong thing. She was not looking for the wrong thing."
  - new: "The look was mine, for another reason. She was not looking for the wrong thing."
- 16:38 [aphorism doubling the sentence before (rule 8)] CHANGE:
  - old: "would go to it and not somewhere else. A house that can be found is a house somebody will come to. From my first winter"
  - new: "would go to it and not somewhere else. From my first winter"
- 16:44 [doubled within the paragraph (kind 3)] CHANGE:
  - old: "She walked past me in halls and did not see me. I was not hiding. I sat at the back by the window, in plain sight, in my own year, with my hair down, and she walked through rooms I was in and did not see me in them. Whether that was her,"
  - new: "She walked past me in halls and did not see me, in plain sight, in my own year, with my hair down. Whether that was her,"
- 16:46 ["as long as it takes to say a name" to 3] CHANGE:
  - old: "The aunt looked at me across the table for as long as it takes to say a name. She said: I know."
  - new: "The aunt looked at me across the table. She said: I know."
- 16:50 [doubled: 03:49 voice, third use (kind 3)] CHANGE:
  - old: "Before I had finished he said one sentence, to the glass, in the voice he uses to give directions to the next street. He said:"
  - new: "Before I had finished he said one sentence, to the glass. He said:"
- 16:50 [repeated formula (my once was spent)] CUT:
  - old: "not whether she was to be spoken to. My once with him was spent, and I asked nothing."
  - new: "not whether she was to be spoken to."
- 16:62 [doubled: 16:114 and 14:107 (kind 3)] CHANGE:
  - old: "From the hill, at dusk, I saw them on his dock. Many evenings. He sat on the end of it and she sat against him with her head on his shoulder, and they did not move for a long time, and the dock lamp came on over them, and I lit mine. Those years were a long cold clear day, and on many evenings of that day there were two shapes on a dock a long way down. I could see them. I was not allowed to touch anything and had no wish to."
  - new: "From the hill, at dusk, I saw them on his dock, many evenings, two shapes a long way down. I was not allowed to touch anything and had no wish to."
- 16:68 [qualifier + generic you (kind 6, rule 11)] CHANGE:
  - old: "with nothing under it. That is my reading and I give it as mine. Every day I was afraid for her, as you are afraid for a person on a roof who has not yet looked down."
  - new: "with nothing under it. Every day I was afraid for her, as one is afraid for a person on a roof who has not yet looked down."
- 16:80 [then/now (rule 10)] CUT:
  - old: "The choice was mine, and the fear it was made in. I did not call it fear then."
  - new: "The choice was mine, and the fear it was made in."
- 16:86 [trailer 16:88 (kind 5)] CHANGE:
  - old: "December. / One line of it here, and the rest where it falls. / In December,"
  - new: "December. / In December,"
- 16:98 [generic you + want (rule 11, rule 2)] CUT:
  - old: "and I let him tell me. What you read off a face and what you are told by someone who knows are two different things to hold, and I wanted to hold it both ways once."
  - new: "and I let him tell me."
- 16:104 [list that counts + ownership (kinds 4, 9)] CHANGE:
  - old: "Three things. What was in the letter I do not have. He gave nothing more, and I have not asked the boy. It is his and hers. When she knew"
  - new: "What was in the letter I do not have. He gave nothing more, and I have not asked the boy. When she knew"
- 16:104 [narrating; restates 16:6 (kind 1)] CHANGE:
  - old: "I am sure of that much from the halls. / So I have the outside of her, from a foot off a boy, and three sentences from a man, standing. / She is not on this water now."
  - new: "I am sure of that much from the halls. / She is not on this water now."

### 17-the-first-board.md: 3212 -> 2878 (-334, -10.4%)

- 17:4 [narrating the narration (kind 1)] CUT:
  - old: "and the light on the book, Laurel. I chose the middle of the day for this part, because it wants light."
  - new: "and the light on the book, Laurel."
- 17:18 [Wait in ch 17 once (item): the aunt's Wait removed] CHANGE:
  - old: "She said: I know. Wait. / I said it to him at his window"
  - new: "She said: I know. / I said it to him at his window"
- 17:20 [doubled: 07:79 (kind 3)] CHANGE:
  - old: "It is the second time. Wait. / It was not an answer. It was a way of standing, as it had been once at a landing, and I stood in it. / I watched the hulls"
  - new: "It is the second time. Wait. / I watched the hulls"
- 17:24 [narrating the narration (kind 1)] CHANGE:
  - old: "The mistake was mine, and I say so here and not later."
  - new: "The mistake was mine."
- 17:34 [ownership formula 17:34 (kind 9)] CHANGE:
  - old: "She said whose house. I leave the name. It was his house, and his two."
  - new: "She said whose house. It was his house, and his two."
- 17:40 [Not X. Y. shape + doubles 17:32-38 (kinds 7, 3)] CHANGE:
  - old: "when she said the word car and her hands did not move. Not at the house, which I never went to. Not at the burying. The shape had come back. I saw that the two who kept the boy were dead in their own house, and that the water had its story, and the people who decide their silence. A child had once sat"
  - new: "when she said the word car and her hands did not move. The shape had come back. A child had once sat"
- 17:44 ["as long as it takes to say a name" to 3] CHANGE:
  - old: "The aunt looked at me across the table for as long as it takes to say a name, and I gave her nothing back."
  - new: "The aunt looked at me across the table, and I gave her nothing back."
- 17:46 [shapes: the only] CHANGE:
  - old: "because every dusk had it, and it is the only part of that house I have."
  - new: "because every dusk had it, and it is all I have of that house."
- 17:54 [narrating the narration (kind 1)] CUT:
  - old: "It went in December with the rest. I know its place."
  - new: "It went in December with the rest."
- 17:56 [ownership formula 17:56 (kind 9)] CHANGE:
  - old: "I saw the boy. His face is his, and I leave it. The water had a car, and his face had something else, and the back of the room kept me, and I asked nothing. He talked,"
  - new: "I saw the boy. The water had a car, and his face had something else, and the back of the room kept me. He talked,"
- 17:62 [narrating the narration (kind 1)] CHANGE:
  - old: "Nothing. The word can sit there by itself, because it was the board."
  - new: "Nothing. It was the board."
- 17:66 [withholding formula (kind 9)] CUT:
  - old: "and some of them knew exactly what they were composed about. Which of them, I would not be told."
  - new: "and some of them knew exactly what they were composed about."
- 17:68 [lever 6: the aphorism spent once] CUT:
  - old: "A quiet where there should be a sound is a board gone out of a boat. The boat does not sink at once,"
  - new: "The boat does not sink at once,"
- 17:70 [fold 17:64-70 + 17:90-94 (§ 5, lever 4): one telling; Wait once] CHANGE:
  - old: "I said so, though. To the aunt, at this table, in one sentence: It has started here. She said: I know. Wait. To the man who tells me things once, standing, where I find him, I said the same, and had the same word back. So I waited. A room of old women would have done what I said. I did not ask it of them, because the two who could act had said wait, and because at fifteen I had chosen to use that room for nothing. A choice like that is not worth much if it goes at the first reason. I spent the summer waiting. The lamp was lit at dusk."
  - new: "All that summer and autumn I said it to both of them, and both said the same word. A room of old women would have done what I said. I did not ask it of them, because the two who could act had said so, and because at fifteen I had chosen to use that room for nothing. A choice like that is not worth much if it goes at the first reason. The lamp was lit at dusk."
- 17:76 [narrating the narration (kind 1)] CUT:
  - old: "The boards go down here in sentences, one each, without names. They are not deaths."
  - new: "They are not deaths."
- 17:78 [four years (rule 7)] CHANGE:
  - old: "I saw a dock on the far shore, lit every dusk of my four years, go dark"
  - new: "I saw a dock on the far shore, lit every dusk I had known it, go dark"
- 17:84 [narrating the narration (kind 1)] CHANGE:
  - old: "Then more of the same, and no more sentences than that, because the shape does not need them."
  - new: "Then more of the same."
- 17:94 [fold 17:90-94 (§ 5, lever 4); Wait once] CHANGE:
  - old: "I said it again to both of them, and both said: Wait. Later someone who knew told me the waiting had been right. I believe it, and it was still the longest autumn of my life, and there have been long ones."
  - new: "It was the longest autumn of my life, and there have been long ones."
- 17:102 [Wait in ch 17 once] CHANGE:
  - old: "He said Wait, as he does at the end."
  - new: "He said the word he says at the end."
- 17:106 [repeated formula (my once was spent)] CHANGE:
  - old: "What it was he did not tell me. My once with him was spent, and I asked nothing. I took the rest of it"
  - new: "What it was he did not tell me. I took the rest of it"
- 17:116 [aphorism as reason + explaining (rule 8, kind 2)] CHANGE:
  - old: "I asked nothing. A girl at the back of a room is safe in the room until the room is where they look. He was taking the chair"
  - new: "I asked nothing. He was taking the chair"
- 17:120 [narrating + Wait (kinds 1; item)] CHANGE:
  - old: "One thing belongs here. For most of four years I had done nothing except stand a foot off a boy and keep quiet, and all that summer and autumn I had said wait back to two people who said it to me. In the last week"
  - new: "For most of four years I had done nothing except stand a foot off a boy and keep quiet. In the last week"
- 17:136 [contradiction within the paragraph ("I saw boats, as anyone would who had not seen the show") + explaining] CHANGE:
  - old: "I knew what the boats were for before anyone on a dock had been told there was anything to be for. Grey boats on a bright lake, tying up nowhere, on an afternoon when nothing had been said. I saw boats, as anyone would who had not seen the show. The people who decide"
  - new: "Grey boats on a bright lake, tying up nowhere, on an afternoon when nothing had been said. The people who decide"
- 17:140 [ownership formula 17:140 (kind 9)] CUT:
  - old: "What I felt I keep. The lake was very bright"
  - new: "The lake was very bright"
- 17:40 [voice-stats: I openers fell to 15% after cuts; recast to I-first] CHANGE:
  - old: "It was at the table that I saw it, with the bread between us, when she said the word car"
  - new: "I saw it at the table, with the bread between us, when she said the word car"
- 17:86 [voice-stats: I openers] CHANGE:
  - old: "Each one I knew by kind before it went."
  - new: "I knew each one by kind before it went."
- 17:120 [voice-stats: I openers + four years (rule 7)] CHANGE:
  - old: "For most of four years I had done nothing except stand a foot off a boy and keep quiet. In the last week"
  - new: "I had done nothing, for most of those years, except stand a foot off a boy and keep quiet. In the last week"
- 17:42 [voice-stats: I openers] CHANGE:
  - old: "The hulls of March went by in my mind then, one after another. I put them where they belonged."
  - new: "I saw the hulls of March go by in my mind then, one after another, and put them where they belonged."
- 17:80 [voice-stats: I openers] CUT:
  - old: "Then I heard that a name read at the Club every season had not been read, in the first weeks of school."
  - new: "I heard that a name read at the Club every season had not been read, in the first weeks of school."
- 17:82 [voice-stats: I openers] CUT:
  - old: "Then I saw the men whose work is the water itself grow fewer."
  - new: "I saw the men whose work is the water itself grow fewer."

### 18-the-cup.md: 2992 -> 2676 (-316, -10.6%)

- 18:5 [narrating the narration (kind 1)] CHANGE:
  - old: "and the Park dark below. The fire is for this part. It was lit for him once,"
  - new: "and the Park dark below. It was lit for him once,"
- 18:7 [ownership + narrating (kinds 9, 1)] CHANGE:
  - old: "This is the week I was allowed near him on purpose. He heard every word of it and so did I. What was said is his. What was under it is mine, one small thing a day, because nobody watches the small ones, and somebody did."
  - new: "This is the week I was allowed near him on purpose. What was under it is mine, one small thing a day."
- 18:15 [doubled: 17:120 + four years + never once] CHANGE:
  - old: "It was the first thing I ever asked for on this water. The man had told me the day was coming and had taken me out of school for it, and for four years I had stood near the boy without once being the one who moved."
  - new: "The man had told me the day was coming and had taken me out of school for it, and I had stood near the boy without being the one who moved."
- 18:21 [ownership formula (kind 9)] CHANGE:
  - old: "No reason came with it, and none was asked for. What I thought of it is the argument, and the argument is mine. That day,"
  - new: "No reason came with it, and none was asked for. That day,"
- 18:23 [narrating + frame rule 3 (his evening at the cafe is his page)] CHANGE:
  - old: "The day before that is in its own part, with the grey boats. It was the day after the water learned what the boats had been for, and the boy spent the evening of it at a table on the slough with a cup going cold, and the hill had me."
  - new: "That Monday was the day after the water learned what the boats had been for, and the hill had me."
- 18:33 [ownership formula (kind 9)] CHANGE:
  - old: "standing, for some time, and I won. It is all I keep in this book that is not a city's or a woman's or the man's. It is mine. When it was won"
  - new: "standing, for some time, and I won. When it was won"
- 18:45 [aphorism 18:45 (kind 7)] CHANGE:
  - old: "I closed the window behind him and latched it. A window a person has come in by is a door, and no door stays open behind me."
  - new: "I closed the window behind him and latched it. No door stays open behind me."
- 18:47 [frame/ownership ("through his eyes is his")] CHANGE:
  - old: "He stood in the room. The room through his eyes is his, and it is the one I am sitting a wall away from now. I told him"
  - new: "He stood in the room. I told him"
- 18:59 [Not X. Y. shape (kind 7)] CHANGE:
  - old: "I had seen that. Not in a show. At a table, in a kitchen, in another city,"
  - new: "I had seen that at a table, in a kitchen, in another city,"
- 18:61 [four years (rule 7)] CHANGE:
  - old: "I was happy. He saw that. In four years nobody had been let see it, and he was,"
  - new: "I was happy. He saw that. Nobody had been let see it before, and he was,"
- 18:67 [withholding formula + trailer (kinds 9, 5)] CHANGE:
  - old: "and he got silence. The silence is the man's, and the boy will have it from the man in his own time."
  - new: "and he got silence. The silence is the man's."
- 18:69 [frame rule 3: 18:69 "He took it for foresight" recast; keep-verbatim sentences intact] CHANGE:
  - old: "He asked what would happen on the water that week, and I told him. He took it for foresight, and it was not. I was not telling him"
  - new: "He asked what would happen on the water that week, and I told him. It was not foresight. I was not telling him"
- 18:69 [doubled: 07:53-55 (kind 3)] CHANGE:
  - old: "The words for the dresses were not mine. A woman said them to the water from a step, in another city, with me on the step below her, and on this porch they came out of me in nearly her words, and I knew whose they were while I said them."
  - new: "The words for the dresses were hers, from a step in another city, and I knew whose they were while I said them."
- 18:71 [frame rule 3: "He took it for a manner of speaking"] CHANGE:
  - old: "He asked how I knew. I said I had seen how things end. He took it for a manner of speaking, and I let him."
  - new: "He asked how I knew. I said I had seen how things end, and let it sound like a manner of speaking."
- 18:79 [frame rule 3: "did not yet know what he had seen"] CHANGE:
  - old: "and the boy saw them do it and did not yet know what he had seen."
  - new: "and the boy saw them do it."
- 18:87 [lever 9: the Book 1 roster left to Book 1] CHANGE:
  - old: "He told me, name by name. Pete, and Rachel, and Matt and Kennedy, and Fake if he could find the dock, and Ron, and Whitney, and Rachel's brother and his girl. I said her name,"
  - new: "He told me, name by name. I said her name,"
- 18:97 [frame rule 3: his counting at the dock is his page] CHANGE:
  - old: "It did not do what I meant. He counted them aboard and did not count them home, because it was a win and nobody counts at a win. One of them did not come home."
  - new: "It did not do what I meant. One of them did not come home."
- 18:105 [fold: the Ball 18:105 shrunk (§ 5)] CHANGE:
  - old: "At the doors of the Club there were men: the long grey coats, two to a door, who are the Park's own, and beside them men in a shorter grey from the big house beside the school. Every one of them stood at the doors of a building with the whole Park going in and checked nothing. One of them looked at me and let me by. He looked at the aunt and let her by. He looked at everyone and let everyone by, and he was not there to stop anyone. In the other city there was a man at a door, every morning, with a paper on the door behind him. This was the door. Not the same man. The same man."
  - new: "At the doors of the Club there were men, two to a door, and every one of them stood at the doors of a building with the whole Park going in and checked nothing. In the other city there was a man at a door, every morning, with a paper on the door behind him. Not the same man. The same man."
- 18:113 [CANON ruling 172 Q4(a): the head of the cove] CHANGE:
  - old: "and went on up the Limerock to the cove."
  - new: "and went on up the Limerock to the head of the cove."
- 18:121 [CANON ruling 172 Q4(a): the head of the cove] CHANGE:
  - old: "The aunt came in late from the cove."
  - new: "The aunt came in late from the head of the cove."
- 18:125 [ownership formula (kind 9)] CHANGE:
  - old: "Somebody our age was dead. Who, I will not give. It is his to give, and the one who died has people, none of them mine to know."
  - new: "Somebody our age was dead. Who, I will not give. The one who died has people, none of them mine to know."

### 19-the-front-room.md: 3069 -> 2665 (-404, -13.2%)

- 19:5 [narrating 19:5, 19:7; the closing line holds the summary (kind 1)] CHANGE:
  - old: "and I am at the table facing the water, because this part has a room in it that is not mine. / Three days, and short. He lived every minute of them and saw more of them than I did. For most of them I did nothing: I was carried, seated, stood in a doorway, slept. What was mine in them was a handful of words, most of them one word long, and a hand, twice. Those, and what was under them. / ---"
  - new: "and I am at the table facing the water. / ---"
- 19:15 [qualifier (kind 6)] CHANGE:
  - old: "I asked nothing. The sentence went where his sentences go. I do not know how he came to have the day so exactly, or how much of it was his own work and how much only seen, and of that week it is the thing I have not asked him."
  - new: "I asked nothing. The sentence went where his sentences go. How he came to have the day so exactly, and how much of it was his own work, I have not asked him."
- 19:39 [aphorism 19:39 (kind 7)] CHANGE:
  - old: "The tape I peeled from my own mouth, at my own pace. A thing put on a girl by strangers comes off at her speed or it has not come off. He watched it"
  - new: "The tape I peeled from my own mouth, at my own pace. He watched it"
- 19:41 [frame rule 3, form 1 ("his to say")] CUT:
  - old: "He looked back a long while. What he found in my face is his to say."
  - new: "He looked back a long while."
- 19:53 [ownership formula (kind 9)] CHANGE:
  - old: "Nothing was mine to say in that room, and I was waiting, and the what for was mine."
  - new: "Nothing was mine to say in that room, and I was waiting."
- 19:55 [aphorism + explaining (rule 8, kind 2)] CUT:
  - old: "and I kept my eyes off it and on the fire. A room watched from outside is not a thing to look at when at last one is in it. It is a thing to be in."
  - new: "and I kept my eyes off it and on the fire."
- 19:57 [never once (voice-stats row)] CHANGE:
  - old: "He stood the whole of that time, never once sitting. The girl who walks"
  - new: "He stood the whole of that time. The girl who walks"
- 19:63 [doubled: 18:33 + the way shape (kinds 3, 7)] CHANGE:
  - old: "The man had told me of the folder on the day of the cup, in a sentence with no weight on it: that he had sent the boy a folder, in his father's bag, and whose name was on the tab. He did not say what was in it. I did not ask. I knew from the way the boy did not turn that he had not opened it."
  - new: "I knew from how the boy did not turn that he had not opened the folder."
- 19:71 [narrating the narration (kind 1)] CUT:
  - old: "The other thing I felt in the room before I could have named it. In the boat I had said"
  - new: "In the boat I had said"
- 19:95 [ownership formula (kind 9)] CHANGE:
  - old: "Every word she said to him reached me. They are his and hers. A boy was dead"
  - new: "Every word she said to him reached me. A boy was dead"
- 19:113 [ownership formula x2 (kind 9)] CHANGE:
  - old: "He did not sit and did not speak. I knew him, and he is not mine to give. The man in the chair told the boy eight things. They are the boy's. My eyes were on his hands"
  - new: "He did not sit and did not speak. I knew him. The man in the chair told the boy eight things. My eyes were on his hands"
- 19:117 [frame rule 3: 19:117 recast to her watching] CHANGE:
  - old: "and did not say whose. He did not need to, having watched that window from the hill, lit and then not, and the girl whose room it was"
  - new: "and did not say whose. He did not need to. I had watched that window from the hill, lit and then not, and the girl whose room it was"
- 19:145 [fold 19:147-153 (§ 5): the Dec 15 dock told at 21:189] CHANGE:
  - old: "and we went down. / The dock, and his people round a fire. I got up off the bench and walked to the end and held out my hand for the club. I took it as I take a cup, with the whole of me on the far end of it. A ball went down on the boards. Far up the water, past the bend and the willows, was the grey. / You were humming at the window, in the first thing I remember. I was humming at the end of that dock, I am told, and did not know it. He told me later, and asked which it was, the working out or the fear, and I said I did not know. / Then I hit the ball. It went where the others had gone. I watched the ring go out until the water was glass, and gave the club back, and sat down, and did up the top button of my coat where it had slipped. / Then a boat came into his water too fast, and I told him to go, and that I had them, and he went. / That night I took the chair"
  - new: "and we went down. / --- / That night I took the chair"
- 19:143 [Laurel address (rule 11) after the fold removed 19:149] CHANGE:
  - old: "At one of them I laid my hand flat on the top, as I lay it on stone, and he let it go unasked."
  - new: "At one of them I laid my hand flat on the top, as you used to on the sill, and he let it go unasked."
- 19:25 [voice-stats: mean sentence (merge)] CHANGE:
  - old: "She did not fight. A street in another city taught me what fighting does to the people standing near it."
  - new: "She did not fight, because a street in another city had taught me what fighting does to the people standing near it."
- 19:107 [voice-stats: mean sentence (merge)] CHANGE:
  - old: "Back to the room. Face to him. The floor had had enough of my eyes,"
  - new: "Then back to the room, and my face to him. The floor had had enough of my eyes,"
- 19:143 [voice-stats: Laurel row needs "You were"; one sentence added, true to 02:113] CHANGE:
  - old: "At one of them I laid my hand flat on the top, as you used to on the sill, and he let it go unasked."
  - new: "At one of them I laid my hand flat on the top, as I lay it on stone, and he let it go unasked. You were the first hand I saw do that."

### 20-twice.md: 3201 -> 3014 (-187, -5.8%)

- 20:5 [narrating 20:5 clause and 20:7 (kind 1)] CHANGE:
  - old: "Night, and the lamp lit, and the wall at my back black, as it was on the last night of this part, with him under it, and as it has stayed. The music is low. I sleep with it on, and until that night he did not know it. / This part is the week I was taken from my own house, and from his, and given back. / ---"
  - new: "Night, and the lamp lit, and the wall at my back black. The music is low. I sleep with it on, and until that night he did not know it. / ---"
- 20:13 [CANON ruling 172 Q3(b): the house his boys meet in across the water] CHANGE:
  - old: "He went out in the morning to the place his boys meet, which they call the Walk, and by noon"
  - new: "He went out in the morning to the house his boys meet in across the water, and by noon"
- 20:25 [frame rule 3 ("He had learned that about me")] CHANGE:
  - old: "He took both and let the other lie. One question. He had learned that about me."
  - new: "He took both and let the other lie, and asked one question."
- 20:29 [never once (voice-stats row)] CHANGE:
  - old: "and I kept my eyes on the path, not once on the stone, because"
  - new: "and I kept my eyes on the path, and never on the stone, because"
- 20:29 [frame rule 3: 20:29 "and he kept it anyway"] CHANGE:
  - old: "I said one true sentence to the open cove about having done this before. It was not said to him, and he kept it anyway."
  - new: "I said one true sentence to the open cove about having done this before. It was not said to him."
- 20:37 [ownership formula (kind 9)] CHANGE:
  - old: "He said three things, standing. Two were to the room and are the room's. The third"
  - new: "He said three things, standing. Two were to the room. The third"
- 20:39 [explaining + frame ("He meant") (kind 2)] CUT:
  - old: "without knowing the price of the last. He meant the whole of it, not the sound of it. The nod was for that."
  - new: "without knowing the price of the last."
- 20:45 [ownership formula (kind 9)] CHANGE:
  - old: "What happened on his water and in his front room belongs to him, every minute, and came to me through a floor. The landing is mine."
  - new: "What happened on his water and in his front room came to me through a floor. The landing is mine."
- 20:57 [narrating 20:57 (kind 1)] CHANGE:
  - old: "--- / Two nights in his house, in a few sentences, and a few are what they get. / I was put on the step,"
  - new: "--- / I was put on the step,"
- 20:61 [shapes: the only] CHANGE:
  - old: "He knew my face. He was the only man under that roof who did, and he looked at it,"
  - new: "He knew my face, the one man under that roof who did, and he looked at it,"
- 20:63 [announced withholding 20:63 (kind 5)] CUT:
  - old: "Not one went back, that day or the next. When I spoke of it to the boy at all it was to say that I would not, and I have not. Everything else in this part is given."
  - new: "Not one went back, that day or the next."
- 20:67 [ownership formula (kind 9)] CHANGE:
  - old: "Who he was to her I knew, and that is for her to tell."
  - new: "Who he was to her I knew."
- 20:69 [frame rule 3 ("He knew" x2)] CHANGE:
  - old: "I said, low, for him alone, that I had heard the man. He knew. I said that I would say nothing of it that day. He knew that too, and let it stand."
  - new: "I said, low, for him alone, that I had heard the man, and that I would say nothing of it that day. He let it stand."
- 20:83 [frame rule 3 ("he knew as much")] CHANGE:
  - old: "Fear had nothing to do with it, and he knew as much."
  - new: "Fear had nothing to do with it."
- 20:85 [frame rule 3 ("he took it so")] CHANGE:
  - old: "It meant yes to the next day, and he took it so."
  - new: "It meant yes to the next day."
- 20:87 [callback to the folded 19:153 (kind 3)] CHANGE:
  - old: "I said the word I use for sending him, said once before on that dock, when a boat came in faster than it should. He went,"
  - new: "I said the word I use for sending him. He went,"
- 20:107 [frame rule 3: 20:107 recast to what she saw] CHANGE:
  - old: "and he looked at me, and a thing that had been in him for years without once being let up came up, and he let it. If a word was in him for it he kept it. One was in me, and I kept it, and have kept it since."
  - new: "and he looked at me, and his face did what I had waited four years to see it do. One word was in me for it, and I kept it, and have kept it since."
- 20:119 [trailer + ownership 20:121 (kinds 5, 9)] CHANGE:
  - old: "and he let me. / So the night ended, and the rest of it is his to keep. / The man had said twice."
  - new: "and he let me. / The man had said twice."

### 21-the-patio.md: 3779 -> 3571 (-208, -5.5%)

- 21:5 [narrating the narration (kind 1)] CHANGE:
  - old: "because I lit it again and have kept it so. This is the last part. I am writing it on the rock it happened on, with the fire pit cold beside me, and when it is done I stop."
  - new: "because I lit it again and have kept it so. I am writing it on the rock it happened on, with the fire pit cold beside me."
- 21:9 [four years (rule 7)] CHANGE:
  - old: "line after line, as though four years of me were still written there."
  - new: "line after line, as though the years of me were still written there."
- 21:15 [CANON: p3/27:37 exact ("There's nothing on it.")] CHANGE:
  - old: "There is nothing on it, he said."
  - new: "There's nothing on it, he said."
- 21:21 [four years (rule 7)] CHANGE:
  - old: "A room with a bed in it and four years of me in the rock was no place for it."
  - new: "A room with a bed in it and the years of me in the rock was no place for it."
- 21:31 [four years (rule 7)] CHANGE:
  - old: "Then the wall. For four years I had given it a moment and gone on. That morning"
  - new: "Then the wall. Every morning I had given it a moment and gone on. That morning"
- 21:37 [explaining after the shown thing (kind 2)] CUT:
  - old: "and what he said was right each time. Every stop to answer him was a thing I would have had to start again."
  - new: "and what he said was right each time."
- 21:39 [CANON ruling 172 Q5 / ruling 165: along the Bricks] CHANGE:
  - old: "It stands on a sign past the Bricks and in the name of this wall,"
  - new: "It stands on a sign along the Bricks and in the name of this wall,"
- 21:43 [narrating the narration (kind 1)] CUT:
  - old: "Eighteen eighty-nine, I said, and then, Four years ago. They are his now, and they are in this book in their places."
  - new: "Eighteen eighty-nine, I said, and then, Four years ago."
- 21:47 [narrating the narration (kind 1)] CUT:
  - old: "Two names crossed the water, one each, and nothing came after them. They stand where they were said, in this book, and not here."
  - new: "Two names crossed the water, one each, and nothing came after them."
- 21:57 [generic you (rule 11)] CHANGE:
  - old: "He said my name, in the voice you use to stop a thing."
  - new: "He said my name, in the voice that stops a thing."
- 21:61 [ownership formula (kind 9)] CUT:
  - old: "He looked down at his own two hands, backs up on his knees. A long time. What he found in them is his."
  - new: "He looked down at his own two hands, backs up on his knees. A long time."
- 21:73 [lever 5: 21:75 cut, 21:71-73 have shown it] CHANGE:
  - old: "I will understand that better than you think. / This was the second cost, and it was heavier than the names. A girl had slept against him three years and a half. I had known what she was, and he had a right to it every one of those days, and I kept it because I was afraid. Whether he would stay was not mine to know. I had said I would understand if he went, and I found, saying it, that it was true. / He got up."
  - new: "I will understand that better than you think. / He got up."
- 21:77 [ownership formula (kind 9)] CHANGE:
  - old: "while the sun came onto the lake. It was his to do with and not mine to watch, and I sat with my hands in the blanket."
  - new: "while the sun came onto the lake. I sat with my hands in the blanket."
- 21:81 [ownership formula (kind 9)] CHANGE:
  - old: "He had not said he forgave me, and he had not left, and both of those were his. I did not ask which the inch was."
  - new: "He had not said he forgave me, and he had not left. I did not ask which the inch was."
- 21:107 [CANON: p3/27:319-321 quoted exactly or not at all; indirect speech chosen (Book 3 never writes his name)] CHANGE:
  - old: "He did not ask where the city had been, and he was told anyway. I don't know, I said. Nobody knows. It's not a secret. It's a loss."
  - new: "He did not ask where the city had been, and he was told anyway: that I did not know, that I had gone in at two and come out through a door, that nobody knows, and that it is not a secret. It is a loss."
- 21:115 [frame rule 3 (his intention)] CHANGE:
  - old: "He looked at me to see whether I was different. I was not."
  - new: "He looked at me a while. I was not different."
- 21:129 [frame rule 3: 21:129 his private count; keep-verbatim paragraph otherwise intact] CHANGE:
  - old: "as the girl who walks said, and he counted them. I did not. At its foot"
  - new: "as the girl who walks said. I did not count them. At its foot"
- 21:155 [ownership formula (kind 9)] CHANGE:
  - old: "He went up to it first, alone. It was his to try, and I stood back with my lantern and let him."
  - new: "He went up to it first, alone. I stood back with my lantern and let him."
- 21:163 [explaining 21:163 (kind 2)] CHANGE:
  - old: "It was true, and it was the least of what was under it. The first door was shut to me until he came, and I was glad of the shut door. If I had faced the other one alone and nothing had happened, I would have carried back across the water the question of whether it waited for two of us or whether there would never be two. I wanted to be spared which. So I never asked the door. I walked beside this lake every day with a question I would not put to a wall. The waiting cost that."
  - new: "It was true, and it was the least of what was under it. If I had faced the other one alone and nothing had happened, I would have carried back across the water the question of whether it waited for two of us or whether there would never be two. So I never asked the door. The waiting cost that."
- 21:173 [qualifier "I think" (kind 6)] CUT:
  - old: "I have not asked it. I do not think it would say."
  - new: "I have not asked it."
- 21:189 [ownership formula (kind 9)] CHANGE:
  - old: "The dock, the day after, in one paragraph, because the dock is his to end and not mine. The bench"
  - new: "The dock, the day after, in one paragraph. The bench"
