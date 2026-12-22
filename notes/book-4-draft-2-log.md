# Book 4 Draft 2 log (book-editor-4, 2026-12-22)

Plan: files/R1-plan.md and the audit files/R1-book-auditor-book4.md (crew continue-nevermere, item #8), rulings 161, 167, 168, 173. Voice: voice/hark-voice.md. Every change below is quoted verbatim with the line number of Draft 1.1 (one paragraph = one line in these files) and the audit kind or ruling it serves. Kinds: 1 narrating the narration, 2 explaining or announcing the argument, 3 doubled beats, 4 lists that count, 5 turn-the-page closes (frozen, not cut), 6 exactness claims, 7 X is in me, 8 retelling other books, 9 refusal bookkeeping. CANON = a ruling applied; HEADER = the chapter comment. Word counts are prose (header comments and # lines stripped), by python, as in the audit.

## Numbers

Prose words (header comments and # lines stripped), python, before = Draft 1.1 (git HEAD 7c5b537), after = this pass. The audit's proposed figure in the last column.

| Chapter | 1.1 | 2.0 | Cut | Audit proposed |
|---|---|---|---|---|
| 01-rome | 3,333 | 3,133 | -200 (-6.0%) | 3,000 |
| 02-the-rules | 2,406 | 2,261 | -145 (-6.0%) | 2,150 |
| 03-the-twenty-two | 2,410 | 2,244 | -166 (-6.9%) | 2,200 |
| 04-the-village | 2,520 | 2,354 | -166 (-6.6%) | 2,250 |
| 05-the-oust | 2,461 | 2,224 | -237 (-9.6%) | 2,250 |
| 06-five-thousand-years | 2,457 | 2,211 | -246 (-10.0%) | 2,200 |
| 07-the-shape-of-a-city | 2,776 | 2,556 | -220 (-7.9%) | 2,450 |
| 08-the-house-at-the-head-of-the-cove | 3,230 | 3,049 | -181 (-5.6%) | 2,950 |
| 09-building-the-twin | 3,017 | 2,769 | -248 (-8.2%) | 2,650 |
| 10-the-girl-from-the-school-on-the-water | 3,086 | 2,804 | -282 (-9.1%) | 2,750 |
| 11-russia | 3,067 | 2,817 | -250 (-8.2%) | 2,650 |
| 12-the-flower | 3,216 | 2,910 | -306 (-9.5%) | 2,800 |
| 13-the-fall | 3,501 | 3,399 | -102 (-2.9%) | 3,250 |
| 14-the-war-of-1889 | 3,119 | 3,009 | -110 (-3.5%) | 2,850 |
| 15-frost | 3,180 | 2,984 | -196 (-6.2%) | 2,800 |
| 16-the-girl-who-was-sent | 2,695 | 2,584 | -111 (-4.1%) | 2,450 |
| 17-the-house-on-the-limerock | 2,765 | 2,669 | -96 (-3.5%) | 2,500 |
| 18-december | 2,629 | 2,440 | -189 (-7.2%) | 2,250 |
| 19-the-hour-that-was-his | 2,597 | 2,382 | -215 (-8.3%) | 2,250 |
| 20-what-andrew-was | 2,660 | 2,525 | -135 (-5.1%) | 2,400 |
| 21-2829 | 2,453 | 2,382 | -71 (-2.9%) | 2,250 |
| **Book** | **59,578** | **55,706** | **-3,872 (-6.5%)** | **~53,300** |

The target was not reached. The cuts are the scaffolding the audit named (kinds 1, 2, 6, 9, the signposts, the announced arguments, the exactness claims, the refusal bookkeeping), the doubled beats, the three folds, and a sentence-level second pass on chapters 1, 8, 13 to 17 under the five-part test. What remains above the target is the room: the cellar, the platform, the street of the door, the war, the house on the Limerock. In those chapters every sentence I weighed carried a fact used later, a turn, a working gesture or a line that matters, and the audit itself asked for the room to be kept ("Cut the scaffolding, not the room"). Going further means the lead or Chazz naming scenes to shorten.

Lever counts (prose lines, whole book): " in me" 60 → 36 (no chapter above 2 device uses, excluding the literal "cured in me", "something moved in me", "taken in me"); "chapter" 114 → 13 (the 13 left are the word in its ordinary sense: "this chapter breaks it", "another chapter", "Sophie's second chapter"); "plainly" 15 → 7; "I say so" 10 → 1; "five thousand years" 31 → 27 (each left carries a count or the book's measure); set-down kin: the five named recast, the nine left are literal (stones, pens, people set down in a year); "inside of" a tool 6 → 2 (01:47 and 19:47).

Checks run after the pass: `python3 tools/shapes.py` on all 21 files (no OVER; Draft 1.1 had none, and every OVER my cuts produced was recast with a verb or an apposition, logged as SHAPE), `python3 tools/grammar-sweep.py` on all 21 (clean; one pre-existing "judgement" brought to the house spelling), `python3 tools/voice-stats.py --narrator hark --targets` on all 21 (no row marked "!"). Every chapter's closing sentence compared to 1.1: unchanged. Every § 6 must-not-move quote grepped: present. Every Book 1/2/3 quote whose six-word phrase the grep found elsewhere was reviewed: the edits touched only Hark's framing around them, never the quoted words.

## The audit's § 3 table, restated

### 3a
| Fact | Status after this pass |
|---|---|
| Red Bricks dam to Plantation Walk | ABSENT, no contradiction; the optional clause not taken (17:13 was already changed for Q5 and 08:7 carries the cove). Unchanged. |
| Flat Rock does not leave | PRESENT at 19:45. Unchanged. |
| Captive Mind = Mr. Fairway's house (r167) | JOINED at 19:45: "the slip of the Captive Mind in Flat Rock, which had been Mr. Fairway's house". Key years removed at 14:74 and 21:61 (Q6(c)): "I had a second cut and never told him", "with the key I had cut and told nobody of". |
| The ring, Fairway to Hannah to Clay (r168) | APPLIED at 13:36-38: from the last car Hark sees Fairway stop at her, put something into her hand and close her fingers on it; his mouth moves and nothing reaches the last car; he boards and does not look back, she does not wave. "Neither was spoken to" is gone. The audit's optional clause at 17:21 added: "What he had put into her hand on the platform she kept on a chain, and I never touched it." (15:72 and 19:15 agree). |
| Panorama's house at the cove head | PRESENT. Unchanged. |
| Escorts at the Ball (r164) | The audit's optional clause applied at 12:25: "on the arms of men in black". |
| Hannah as Mrs. Brun | PRESENT at 17:7. Unchanged. |
| The 1889 event, the last train and the cellar weeks (Q1) | HELD. 13:32 and 13:44 unchanged. |
| Fairway knows (r161) | APPLIED as Q3(a): 10:51 "the one man on the water who could not be told what she was"; 10:67 is the night he was told ("It was not what she was. It was what was coming, and he took it as a man takes a date."); 13:38 "He could not be told what she was", "or what I was" dropped; 14:74 "What he was told of it, he was told the winter I went to his grounds, and nothing of her"; 15:14 "a house whose keeper was not yet told what he kept". The line after Fairway (Q2) HELD: 14:24-26 and 14:56 unchanged. |
| Hillside Manor's age (Q5) | APPLIED Q5(a) at 17:13: "raised in the first years at the cove, before the Park had a name"; "nothing on the water is older than the two" stays. |
| The Machine's founding (Q4) | HELD. 12:13 (1888, 1895 the old plan) and 19:47 (a hundred and seven years) unchanged. |

### 3b
Item 14 APPLIED: 09:75 "after that first one they gave me her ages and nothing else"; 12:67 "since the first note no other words of hers in eight years had been anything but an age". Item 7 stands at 17:29 (the ch 5 pointer removed, the sense kept). Item 21 (Calvin 978 BC) stands at 13:14. Item 23 / Ilene Stork (Q7) HELD, unchanged. The other 3b rows name canon files, not Book 4 text (item #10's).

### 3c
| Finding | Status |
|---|---|
| Telegram order vs Book 3 11:185-191 | APPLIED at 13:76-78: S-01 at the lamp; "Do not open return access" on Hark's word, given before anything else; "If this reaches you, we failed" Calvin's own, third; "The girl is through" last, on the count. The four sentences unchanged; the header clause updated. |
| Mother's death 1472 vs 02:18 | APPLIED: 02:18 "Five hundred and thirty-one years"; header 1470/1470/1472; 01:7 stands. |
| 11:59 "three hundred and sixty-eight years" | CUT. |
| 11:21 "five words long" | APPLIED: four. |
| Door under Flat Rock 1888 vs 1889 | APPLIED: 15:14 "the same week of 1888"; 14:72 stands. |
| 09:5 a hundred and twenty-four | RESTATED: "until 1889, when the price was collected". |
| 19:59 gesture count | DROPPED: "a gesture I never taught"; 21:63 re-pointed without the count. |
| 19:71 great-grandfather's dock | APPLIED: "the dock his father built". |
| 17:23 "and that when" | APPLIED. |
| 20:65 "in three sentences" | DROPPED. |
| Five set-down kin | RECAST at 04:51, 07:7, 12:25, 17:7, 17:55 (and 07:57's "I will not set them down" went with its cut). |
| 09:73 vs 10:75 | APPLIED at 10:75: "brought to the school by water, at night, up its steps, and put in a room with a lamp". |

## Declined, with the reason

- 04:57, 07:69, 09:83, 14:84 (kind 5 turn-the-page closes): frozen by the card (chapter closes); not cut. 21:65 "So much for the morning. The rest of tonight is this page." kept: it is the turn from the shelf to the window, a rhythm beat, not a close.
- 13:8 "The plain words come first, and the reasons after, because reasons are what a man reaches for when he wants the words to weigh less.": kept. It is the one statement of the method in the chapter that most needs it; the admission is the point (narration-rules § 4's exception).
- 21:37, 21:39, 21:41 "Here is the principle as I hold it. / The instance is the whole of this book. / The correction is that I said less than I held.": kept. The last chapter names the movement once, and the three paragraphs need the hinge.
- 19:7, 15:68, 18:55, 18:57 ("exactly", "I give it as she has it", "which I give again exactly"): kept. hark-voice.md: when he quotes he quotes exactly and says so.
- "five thousand years", 27 of 31 kept: each carries a count (forty times in five thousand years) or the book's measure. The four cut were fillers (02:42, 05:67, 15:22, 16:75). The lead's call if more should go.
- 18:61 trimmed ("I began by saying that...") and not cut: the chapter's correction needs its opening claim restated.
- 11:39 "the one sentence of the night I am sure of": a pre-existing "the one <noun>" within the cap; left.
- 10:7 "Her true age is mine to know, and the book withholds the number" and 10:35 "The year I withhold. It would give the number.": kept, two refusals with their reason, within the cap.
- The Red Bricks optional clause: not taken (above).
- Q1, Q2, Q4, Q7, Q8 lines: untouched per the item.
- The target (~53,300): not reached, see Numbers.

## CANON? for the lead to look at

1. 10:67, the added clause: "It was not what she was. It was what was coming, and he took it as a man takes a date." Ruling 173 makes 10:67 the night Fairway was told; the wording, and that what he was told reads as a date, are mine (r161: told he will die of what is coming).
2. 14:74: "What he was told of it, he was told the winter I went to his grounds, and nothing of her." It implies the cellar's purpose was part of what he was told that winter. r161 does not say so; it is the smallest change that stops "told only that it was to stay locked" contradicting r161.
3. 17:21, the ring clause (the audit's optional): "What he had put into her hand on the platform she kept on a chain, and I never touched it." Chain from 15:72 and Book 1; never touched from 19:15.
4. 12:25, "on the arms of men in black" at the first Ball of 1888: r164 is about the Ball as the Park keeps it; that the first Ball had escorts is an inference.
5. 13:36, the handoff: "put something into it and close her fingers on it": r168 names the ring; "something" keeps it unnamed because 15:72 says Hark had not seen the ring.
6. Headers: ch 2 and ch 13 header clauses were brought to the applied facts; the other nineteen headers still describe lines that were cut or re-pointed (e.g. ch 11's "the faces belong to the next chapter"). Left for the lead or item #10; a reviewer reading a header against the page will see the drift.

## Per chapter

### 01-rome.md: 3333 → 3162

- **CUT** 01:17 (kind 7 in-me, cap: the device is defined at 01:21):
  - old: "The eleventh year is whole in me, as every year is, and one piece of it will show what whole means."
  - new: "The eleventh year is whole, as every year is, and one piece of it will show what whole means."
- **CUT** 01:17 (kind 7 in-me):
  - old: "The clipping is in me. I could draw its edge."
  - new: "I could draw the clipping's edge."
- **CUT** 01:33 (kind 6 exactness claim):
  - old: "It did not frighten me. Let me be exact about that: nothing about him frightened me, then or at any time after,"
  - new: "It did not frighten me. Nothing about him frightened me, then or at any time after,"
- **CUT** 01:35 (kind 1 chapter signpost):
  - old: "The last time I stood in a room with him I put it at fifty, and that is as much of his age as this chapter is going to carry."
  - new: "The last time I stood in a room with him I put it at fifty."
- **CUT** 01:37 (kind 7 in-me):
  - old: "and it is in me word for word, and it is not going here word for word, because it was shaped for a dying boy."
  - new: "and it is not going here word for word, because it was shaped for a dying boy."
- **CUT** 01:47 (kind 6 plainly):
  - old: "The dose was a needle. The two of you should have that plainly. Lamar has written"
  - new: "The dose was a needle. Lamar has written"
- **CUT** 01:47 (kind 1 narrating the narration):
  - old: "What it was I do not know. Let that stand once and early. I have used"
  - new: "What it was I do not know. I have used"
- **CUT** 01:53 (kind 1, the book's own map (audit 01:53)):
  - old: "The first journey is a room, and so that is how it goes down.⏎⏎"
  - new: "(removed)"
- **CUT** 01:57 (kind 1 signpost):
  - old: "I have been through many since and built two of my own, and those will be described when the book reaches them, and the first was like them in what matters."
  - new: "I have been through many since and built two of my own, and the first was like them in what matters."
- **CUT** 01:57 (kind 1 signpost):
  - old: "and it was the same gesture, and the rest of that waits for its chapter."
  - new: "and it was the same gesture."
- **CUT** 01:57 (kind 7 in-me):
  - old: "I had never stood in a place that smelt of nothing, and I noticed it then, and it is in me now, and of everything about going through, that alone I would call a feeling."
  - new: "I had never stood in a place that smelt of nothing, and of everything about going through, that alone I would call a feeling."
- **CUT** 01:59 (kind 2 explaining the shown thing (audit 01:59); the fire is already at 01:7):
  - old: "The year is in words because he said it in words, and because it is the first number in this book that none of you will believe, and Clay has already had it from me by a fire in another form. The company was called Born Curious."
  - new: "The company was called Born Curious."
- **CUT** 01:63 (kind 1 and 7: the signposts to ch 20 and the in-me pair (audit 01:63 to two lines); the door image kept):
  - old: "One more thing about Andrew, and then he is left to the chapters where he belongs. He has been described. He has not been explained, and I am not able to explain him. Two hundred years I spent with him, by his count and mine, and five thousand hating him after, for a reason that turned out wrong. What he ate, how he slept, which hand he wrote with, how his voice altered when he said a thing he did not believe: all in me. What he was: not. In the whole of this book there will be one sentence about that, in the twentieth chapter, and it confirms nothing. You should know it now so that you do not read toward it as toward a door. It is not a door. It is a man standing where a door would be, saying he does not know what is behind him."
  - new: "Andrew has been described. He has not been explained, and I am not able to explain him. Two hundred years I spent with him, by his count and mine, and five thousand hating him after, for a reason that turned out wrong. What he ate, how he slept, which hand he wrote with, how his voice altered when he said a thing he did not believe: I could give you all of it. What he was, I could not. There will be one sentence about that in this book, and it confirms nothing. Do not read toward it as toward a door. It is a man standing where a door would be, saying he does not know what is behind him."
- **CUT** 01:65 (kind 7 in-me):
  - old: "every day of my life in me, and nobody who had shared one of them."
  - new: "every day of my life, and nobody who had shared one of them."
- **CUT** 01:65 (kind 1 narrating the narration):
  - old: "Let a page have it: it was his, and I took it,"
  - new: "It was his, and I took it,"

### 02-the-rules.md: 2406 → 2264

- **HEADER** 02:1 (ruling 173 arithmetic: mother d. 1472):
  - old: "3: his father and sister, 1459, and Andrew's refusal"
  - new: "3: his father and sister, 1470, and Andrew's refusal"
- **HEADER** 02:1 (ruling 173 arithmetic: header 1470/1470/1472):
  - old: "01-rome.md (father d. 1459, sister 1459, mother 1461;"
  - new: "01-rome.md (father d. 1470, sister 1470, mother 1472;"
- **CUT** 02:8 (kind 1 (audit 02:8)):
  - old: "I paid for most of them. Andrew paid for the rest. This chapter is the account."
  - new: "I paid for most of them. Andrew paid for the rest."
- **CUT** 02:10 (kind 1, how to read the italics):
  - old: "Copies were made for the twenty-two later, each with seven numbers and the same empty seventh. I give each rule as the book gives it, in italics, and then what it cost."
  - new: "Copies were made for the twenty-two later, each with seven numbers and the same empty seventh."
- **CANON** 02:18 (ruling 173 arithmetic: 2003 minus 1472):
  - old: "Five hundred and forty-two years have gone since my mother died"
  - new: "Five hundred and thirty-one years have gone since my mother died"
- **CUT** 02:24 (kind 1 (audit 02:24)):
  - old: "The company lost its first door to a conversation. It went as follows, and it was small."
  - new: "The company lost its first door to a conversation, and it was small."
- **CUT** 02:24 (kind 1, I want that on the page):
  - old: "Nobody was hurt, and I want that on the page, because it is the one cost in this chapter that came to no more than a door."
  - new: "Nobody was hurt. It is the one cost in this chapter that came to no more than a door."
- **CUT** 02:32 (kind 1 (audit 02:32); the three senses stay here, 07:31 and 09:51 made to agree):
  - old: "The word is line, and I should say now that I use it for three things in this book and think Andrew meant all three."
  - new: "The word is line, and I use it for three things in this book, and I think Andrew meant all three."
- **CUT** 02:32 (kind 1 (audit 02:32)):
  - old: " They are one idea at three sizes. Each time, the context will say which, and you will know."
  - new: " They are one idea at three sizes."
- **CUT** 02:36 (kind 2, the correction announced (hark-voice: never announced)):
  - old: "Now the correction, because I have had five centuries to test the refusal and it should be tested in front of you. The rule does not say"
  - new: "The rule does not say"
- **CUT** 02:36 (kind 1 signpost):
  - old: "The rule is broken in this book more than once, by me, and the places come in their order."
  - new: "The rule is broken in this book more than once, by me."
- **CUT** 02:42 (kind 3 doubled beat (01:63, 02:42, 11:71): kept at 01:63 and the close):
  - old: "from the mouth of the man I hated for five thousand years for a reason that turned out to be wrong."
  - new: "from the mouth of the man I hated longest."
- **CUT** 02:44 (kind 1 signpost):
  - old: "I will come to the first of those places in its chapter. Here it is enough to say that a good rule leaves an opening the size of one human need, and that Andrew wrote this one with the opening in it on purpose."
  - new: "A good rule leaves an opening the size of one human need, and Andrew wrote this one with the opening in it on purpose."
- **CUT** 02:60 (kind 3 inside one paragraph (audit 02:60) and kind 1):
  - old: "I have broken it twice, in 1829 and in 1888, and each has its chapter, and neither will be softened there. They are given here as two years, so that you have the weight before you meet the detail. The first was in 1829 and the second in Russia in 1888. The reasons are in their places, and I do not offer them here as excuses."
  - new: "I have broken it twice, in 1829 and in Russia in 1888, and neither will be softened in its place. The reasons are there, and I do not offer them here as excuses."

### 02-the-rules.md: 2264 → 2261

- **SHAPE** 02:32 (my 02:32 wording tripped shapes OVER "I think"; recast with a verb, not a swap):
  - old: "The word is line, and I use it for three things in this book, and I think Andrew meant all three."
  - new: "The word is line. I use it for three things in this book, and Andrew meant all three."

### 03-the-twenty-two.md: 2410 → 2247

- **CUT** 03:8 (kind 2 explaining the list):
  - old: "Here are the years, earliest first, so that the two of you can see the spread."
  - new: "Here are the years, earliest first."
- **CUT** 03:12 (kind 1 narrating the narration):
  - old: "The rest of this book is what the choosing led to, so I go through it here, and I do so as someone who took part in it and was not wise."
  - new: "The rest of this book is what the choosing led to. I took part in it and was not wise."
- **CUT** 03:26 (kind 6 plain words claim):
  - old: "He was brilliant. I put it in plain words and leave it there, because nothing else in this account has any use if it is not believed: he was the best mind"
  - new: "He was brilliant. Nothing else in this account has any use if that is not believed: he was the best mind"
- **CUT** 03:28 (kind 6 that has to be stated):
  - old: "I liked him, and I was right to. That has to be stated, because the lazy account of anyone who turns is that those close to him should have seen it coming, and nobody was closer than I was."
  - new: "I liked him, and I was right to. The lazy account of anyone who turns is that those close to him should have seen it coming, and nobody was closer than I was."
- **CUT** 03:28 (kind 1 signpost to ch 4):
  - old: "It travelled a road that was open from the first day, and I walked beside it for hundreds of years with no sense of its direction. We went together to the village in 3,000 BC, and what each of us saw there belongs to the next chapter. The failure"
  - new: "It travelled a road that was open from the first day, and I walked beside it for hundreds of years with no sense of its direction. The failure"
- **CUT** 03:30 (kind 2 the argument named (audit 03:30)):
  - old: "and I have never been able to say which way each of them leaned in the year when it mattered. In the roster, here and nowhere else in this account, my not knowing is itself the argument."
  - new: "and I have never been able to say which way each of them leaned in the year when it mattered."
- **CUT** 03:42 (kind 2 the argument announced (audit 03:42)):
  - old: "The argument has its hardest instance here. To find a person is"
  - new: "To find a person is"
- **CUT** 03:48 (kind 9 a refusal he then does not keep (three adjectives follow); and kind 1 (audit 03:48)):
  - old: "I will not draw her as she was in her first century. She was one of the best travellers we had."
  - new: "She was one of the best travellers we had."
- **CUT** 03:48 (kind 1 (audit 03:48)):
  - old: "So much for her in this chapter. You have her book, and her last day is hers."
  - new: "You have her book, and her last day is hers."
- **CUT** 03:56 (kind 9 refusal bookkeeping and kind 7 in-me):
  - old: "For seven I give no finder. The choice is mine, and no secret is owed by it. The order is in me, and the order is not what this chapter is for."
  - new: "For seven I give no finder, and no secret is owed by it."
- **CUT** 03:58 (kind 2 announcing):
  - old: "One feature of the pattern is worth pointing at. Five of the twenty-two left lines on the water."
  - new: "Five of the twenty-two left lines on the water."
- **CUT** 03:58 (kind 1 signpost (audit 03:58); the wire kept):
  - old: "Calvin will meet us again at the end of a wire, in a chapter some way off."
  - new: "Calvin will meet us again at the end of a wire."
- **CUT** 03:66 (kind 6 I say so, kind 1 for the record; the unfinished sentence kept (20:29 points at it)):
  - old: "This is the single thing in the chapter that I cannot supply, and I say so. It is here for the record and for no other reason, and whoever comes to it should take it as an unfinished sentence and not as a door."
  - new: "It is the one thing in this chapter I cannot supply, and whoever comes to it should take it as an unfinished sentence."
- **CUT** 03:70 (kind 2 the argument announced (audit 03:70); the closing line stands):
  - old: "The argument comes back here. To choose a person is to decide"
  - new: "To choose a person is to decide"

### 04-the-village.md: 2520 → 2354

- **CUT** 04:7 (kind 9 refusals numbered (audit 04:7); the refusal itself stays):
  - old: "A place is a grave when everyone who knew it is dead, and a grave is left unmarked by people who loved what was in it. Let that be the first of the two things in this chapter I decline to give."
  - new: "A place is a grave when everyone who knew it is dead, and a grave is left unmarked by people who loved what was in it."
- **CUT** 04:15 (kind 3 rule 4 restated after 02:40-46 (audit 04:15), kind 1 I should say why):
  - old: "My visits were made in pieces, and I should say why, because the pieces are the shape of everything else in this chapter. Rule 4 of the Handbook, which Andrew and I wrote after more mistakes than I will give here, says that one never travels to the same exact place and time twice. Anyone who wants"
  - new: "My visits were made in pieces, because rule 4 allows no day twice. Anyone who wants"
- **CUT** 04:17 (kind 2 explaining after the shown thing (the house with three generations)):
  - old: "and here was a house with three generations in it that did not mind a fourth coming in at the door. Grief is not what I offer here. It is a fact about why a man comes back thirty times."
  - new: "and here was a house with three generations in it that did not mind a fourth coming in at the door."
- **CUT** 04:21 (kind 1 chapter signpost):
  - old: "The company knew about the people of the hill before I did, though not the hill. Chapter 1 has the line: Andrew's company had found"
  - new: "The company knew about the people of the hill before I did, though not the hill. Andrew's company had found"
- **CUT** 04:33 (kind 1 needs saying):
  - old: "The other man sat at the same fire, and what he was doing there needs saying."
  - new: "The other man sat at the same fire."
- **CUT** 04:35 (kind 6 I say it because):
  - old: "He was not a cruel man in those centuries, and I say it because the accounts that come after will make him one at every age."
  - new: "He was not a cruel man in those centuries, whatever the accounts that come after make of him."
- **CUT** 04:37 (kind 6 exactness claim):
  - old: "and said it was a waste. The words are exact. Not the people, he added."
  - new: "and said it was a waste. Not the people, he added."
- **CUT** 04:39 (kind 6 plainest way):
  - old: "The difference between us I will state in the plainest way I have. What each of us saw"
  - new: "What each of us saw"
- **CUT** 04:45 (lever 6, one in-me per beat (audit 04:45); kind 1 in its place):
  - old: "Who lit it is not in me. Every roof beam is in me, where it fell and in what order, with the colour of the smoke on the slope and a hundred small facts that in another year would have named a cause. The hand is not in me. For some centuries I held an opinion and acted on it and was not wrong to act, and I will give the opinion in its place. Here it would be a thing I invented."
  - new: "Who lit it I do not have. Every roof beam is in me, where it fell and in what order, with the colour of the smoke on the slope and a hundred small facts that in another year would have named a cause. The hand is not. For some centuries I held an opinion and acted on it and was not wrong to act, and the opinion has its place. Here it would be a thing I invented."
- **CUT** 04:47 (lever 3, never number the refusals (audit 04:47)):
  - old: "The count is in me, and I am not going to put it on this page. The two of you will understand that the refusal is the second of this chapter's two and the last."
  - new: "The count is in me, and it is not going on this page."
- **CUT** 04:51 (set-down kin recast (ruling 173, five set-down kin; audit 04:51)):
  - old: "and I am setting it down in order because order is all I have that a piece is not."
  - new: "and here it is in order, because order is all I have that a piece is not."
- **CUT** 04:55 (kind 2 the correction announced):
  - old: "Here is what I saw, and the correction I owe it. Two children were alive"
  - new: "Two children were alive"
- **CUT** 04:55 (kind 7 in-me, cap two a chapter):
  - old: "The cure came before anything else about the two of them. It is in me exactly: the angle of the light on the boy's burned hand, and in my mind the line of the company's dying years with a gap in it that this child could fill. That quarter minute is in me, and I will not claim a boy came first."
  - new: "The cure came before anything else about the two of them: the angle of the light on the boy's burned hand, and in my mind the line of the company's dying years with a gap in it that this child could fill. I will not claim a boy came first."

### 05-the-oust.md: 2461 → 2227

- **CUT** 05:5 (kind 8 bookkeeping of the quote; B3 03:33 phrase and Wait untouched):
  - old: "and I have given Sophie that sentence before and she has given it back to me in her own book, so it is on two pages already. *Wait.*"
  - new: "and Sophie has it in her book. *Wait.*"
- **CUT** 05:7 (kind 3 doubled with 01:47 (never seen the inside of a tool)):
  - old: "The machine stood at the edge of the burned ground with its door open. Its inside stays undescribed, now and later, because I never saw the inside of any tool I used. It was a doorway"
  - new: "The machine stood at the edge of the burned ground with its door open. It was a doorway"
- **CUT** 05:9 (kind 1 narrating the narration):
  - old: "What a man does at a door in the last moment before it closes is not much to describe. I reached him."
  - new: "I reached him."
- **CUT** 05:11 (kind 1 I will say here why):
  - old: "I will say here why he did not follow, because the account that has gone round the water has it as a failure of nerve. It was not that."
  - new: "The account that has gone round the water has it as a failure of nerve, and it was not that."
- **CUT** 05:17 (kind 2 announcing the principle):
  - old: "A principle first. When two parties"
  - new: "When two parties"
- **CUT** 05:19 (kind 1 signpost (audit 05:19)):
  - old: "That arrangement was the piece of my preparation that held, and it has the next chapter to itself."
  - new: "That arrangement was the piece of my preparation that held."
- **CUT** 05:29 (kind 1 narrating the narration):
  - old: "and none of it changed what they did. This part has had more of my attention than any other. Organisations do not turn."
  - new: "and none of it changed what they did. Organisations do not turn."
- **CUT** 05:31 (kind 6 exactness claim (audit 05:31)):
  - old: "and had been since before I reached the stair. Instantly is the word, and it is exact. What I saw"
  - new: "and had been since before I reached the stair. What I saw"
- **CUT** 05:35 (kind 1 let me record):
  - old: "He did not kill me. Let me record the reason, in the order given, because it is the last honest thing Bishop said to me and I have spent a long time going over it."
  - new: "He did not kill me. The reason is the last honest thing Bishop said to me, and I have spent a long time going over it."
- **CUT** 05:37 (kind 6 I report them as he gave them):
  - old: "He gave his reason in two sentences and I report them as he gave them."
  - new: "He gave his reason in two sentences."
- **CUT** 05:41 (kind 6 I say so):
  - old: "It was a good sentence, and I say so as I would of any good piece of work."
  - new: "It was a good sentence."
- **CUT** 05:45 (kind 1 needs stating):
  - old: "The sum I did in the corridor needs stating, because I carried it for five thousand years and it was wrong."
  - new: "The sum I did in the corridor I carried for five thousand years, and it was wrong."
- **CUT** 05:49 (kind 1 signpost (audit 05:49) and kind 2 what I said at the start):
  - old: "This was the whole of the arithmetic, and it shows what I said at the start of this book about perfect recall. The sum was exact. One of its figures was wrong, and the wrong one stayed hidden until 1888. I will give the figure in its place, and I will give it with the cost, since the answer without the cost would be only a fact. From the corridor"
  - new: "That was the whole of the arithmetic. The sum was exact. One of its figures was wrong, and the wrong one stayed hidden until 1888. From the corridor"
- **CUT** 05:53 (kind 1 (audit 05:53)):
  - old: "One paragraph on a different account, and then I am done with the matter. The water has two senses"
  - new: "The water has two senses"
- **CUT** 05:59 (kind 3 rule 4 restated (audit 05:59)):
  - old: "Rule 4 says that no one goes twice to the same place and time. He had sent me to the same place and a different time by the width of an hour, so I cannot say he broke it."
  - new: "He had sent me to the same place and a different time by the width of an hour, so I cannot say he broke rule 4."
- **CUT** 05:65 (kind 2 here is what I decided):
  - old: "Here is what I decided, and it is the first plan of the five thousand years. Bishop had given me time,"
  - new: "What I decided on the hill was the first plan of the five thousand years. Bishop had given me time,"
- **CUT** 05:67 (kind 3 stand-where maxim (7 hits; kept at 18:37 and 21:41) and kind 2 explaining after 05:65; closing line untouched):
  - old: "The ones who last are the ones who learn to stand where time is going to be. I did not say that to myself on the hill. It came to me later, and plainly. On the first morning"
  - new: "On the first morning"

### 06-five-thousand-years.md: 2457 → 2212

- **CUT** 06:6 (kind 1 the chapter described):
  - old: "One is the length of the road, and the other is how long I have been the one walking it. This chapter covers the long stretch of the first, which you will find is mostly empty, and it can be short because almost none of it held anything."
  - new: "One is the length of the road, and the other is how long I have been the one walking it."
- **CUT** 06:8 (kind 1 signpost):
  - old: "I was put down on the day the village burned, as the last chapter said, and I lived."
  - new: "I was put down on the day the village burned, and I lived."
- **CUT** 06:12 (kind 2 announcing the advice):
  - old: "What changed it was work. It belongs on the page without ornament, being the single piece of advice in this chapter that has been tested. A day has to contain"
  - new: "What changed it was work. A day has to contain"
- **CUT** 06:12 (kind 1 signpost (audit 06:12)):
  - old: "It stands because of what is placed on it. That sentence will be wanted again, in a better chapter."
  - new: "It stands because of what is placed on it."
- **CUT** 06:14 (kind 3 the place left unsaid (nine times; kept at 04:7 and 21:29), audit 06:14):
  - old: "Where I did this stays unsaid. Nobody is there to protect, and nothing is marked, and a place once named becomes a place visited. The first century is"
  - new: "The first century is"
- **CUT** 06:18 (lever 4, the argument announced (audit 06:18)):
  - old: "By the second century I had stopped waiting and begun to move. This is the whole argument of the chapter, so I will state it plainly. Waiting is"
  - new: "By the second century I had stopped waiting and begun to move. Waiting is"
- **CUT** 06:22 (kind 9 a refusal he then does not keep (a paragraph follows)):
  - old: "The walk took 2,600 years and I will not give it a paragraph. No other road ran"
  - new: "The walk took 2,600 years. No other road ran"
- **CUT** 06:26 (kind 2 explaining after the shown thing):
  - old: "Keeping a place means keeping it through whatever the place goes through. This is the entire discipline, and a good deal of the philosophy, and it took me three centuries of failing to cut it down to that."
  - new: "Keeping a place means keeping it through whatever the place goes through. It took me three centuries of failing to cut it down to that."
- **CUT** 06:30 (kind 7 in-me and kind 6 I do not pretend; the 157 line untouched):
  - old: "The cutting of a mark under a well was, in me, 157 full years, every day separate and whole, so the wait was not short and I do not pretend it was."
  - new: "The cutting of a mark under a well was 157 full years, every day separate and whole, and the wait was not short."
- **CUT** 06:32 (kind 1 signpost (audit 06:32)):
  - old: "She had met me already, in her years and not yet in mine. The third chapter told how I found her in Rome, in the company's count. Here only what she believed matters."
  - new: "She had met me already, in her years and not yet in mine. Here only what she believed matters."
- **CUT** 06:32 (kind 1 signpost):
  - old: "She did not live to be told. The room has its chapter."
  - new: "She did not live to be told."
- **CUT** 06:36 (kind 6 exactness claim):
  - old: "A century has weather and a decade has days, and I mean the difference exactly: an empire arrived"
  - new: "A century has weather and a decade has days: an empire arrived"
- **CUT** 06:38 (kind 3 rules 3 and 4 restated after ch 2 (audit 06:38)):
  - old: "Rule 4 asks that one never go to the same place and time twice, and we went to every place once and at one pace. Rule 3 asks that one not disturb the line, and we had no means. Our own selves"
  - new: "We went to every place once and at one pace, and we had no means to disturb the line. Our own selves"
- **CUT** 06:42 (kind 1 signpost (audit 06:42)):
  - old: "She began the drawing in those years. A chapter belongs to it, the next, and I say now only that the work was done on the road,"
  - new: "She began the drawing in those years. The work was done on the road,"
- **CUT** 06:44 (kind 1 announcing the Stiftskeller):
  - old: "One place from the whole length of that road is owed, and here it is. In 803"
  - new: "In 803"
- **CUT** 06:46 (kind 1 it goes in because; kind 1 a hand I will come to):
  - old: "It goes in because it is true, and because on no other occasion in 5,000 years was I given something by a man I had known so thoroughly and still surprised by the gift. Nearly everything else from those centuries she said better, in a hand I will come to."
  - new: "On no other occasion in 5,000 years was I given something by a man I had known so thoroughly and still surprised by the gift. Nearly everything else from those centuries she said better."
- **CUT** 06:46 (kind 3 the stand-where maxim trimmed to its correction (audit 06:46); the sentence about his sentences cut):
  - old: "Standing where it is going to be is the craft. It is the best sentence I own, and it is also incomplete, as every good sentence I own is incomplete, because the weather arrives at the place whether anyone is standing in it or not."
  - new: "Standing where it is going to be is the craft, and it is incomplete, because the weather arrives at the place whether anyone is standing in it or not."
- **CUT** 06:48 (kind 1 (audit 06:48); the closing line stands):
  - old: "The stretch is told. Five thousand years, and 1889 alone will take most of what is left of this book. The proportion needs no excuse. Nearly all of it"
  - new: "Five thousand years, and 1889 alone will take most of what is left of this book. Nearly all of it"

### 07-the-shape-of-a-city.md: 2776 → 2556

- **CUT** 07:5 (kind 1 I say so first):
  - old: "and two cities have been built from it. I say so first because people imagine a design"
  - new: "and two cities have been built from it. People imagine a design"
- **CUT** 07:7 (set-down kin recast (ruling 173; audit 07:7)):
  - old: "I want one fact set down before the rest. The city is not mine."
  - new: "The city is not mine."
- **CUT** 07:19 (kind 1 signpost to ch 20 (audit 07:19)):
  - old: "The prophecy sits under the whole drawing, and chapter 20 has what I was told of it. The drawing itself is arithmetic."
  - new: "The prophecy sits under the whole drawing. The drawing itself is arithmetic."
- **CUT** 07:31 (kind 3 the word line defined a second time with a different count (audit 07:31); now agrees with 02:32, three senses):
  - old: "Between the two she drew a line. I use the word for two things and I will say so once and then use it as it comes, because I have never found a better. The first is the track"
  - new: "Between the two she drew a line, in two of the word's three senses. The first is the track"
- **CUT** 07:33 (kind 9 refusal bookkeeping; kind 3 the inside of a tool (01:47 has it)):
  - old: "A door is set and not found. That is as much of the work as I will give. I know what my hands did in the room under each city and in what order, I could do it blind, yet why it holds is beyond me. A tool is something one uses; I have never seen the inside of one of mine. The stone around a door"
  - new: "A door is set and not found. I know what my hands did in the room under each city and in what order, I could do it blind, yet why it holds is beyond me. The stone around a door"
- **CUT** 07:33 (kind 1 back-reference (audit 07:33); the quarry refusal itself stays):
  - old: "The quarry where the old stone came from stays out of this book, for the reason given in the last chapter about the first century: some places stop being safe when they are written down."
  - new: "The quarry where the old stone came from stays out of this book: some places stop being safe when they are written down."
- **CUT** 07:41 (kind 1 signpost to ch 20 (audit 07:41)):
  - old: "I do not know the answer. A belief of mine belongs in chapter 20, and it will not be confirmed there."
  - new: "I do not know the answer."
- **CUT** 07:43 (kind 1 belongs on the page):
  - old: "The first stones were cut by my own hand, and that belongs on the page. There were men"
  - new: "The first stones were cut by my own hand. There were men"
- **CUT** 07:47 (kind 1 I record it because):
  - old: "What it looked like then is what it looks like now, and I record it because the water has lost the sense of how deliberate it was."
  - new: "What it looked like then is what it looks like now, and the water has lost the sense of how deliberate it was."
- **CUT** 07:53 (kind 6 plainly (Q8 held: the 1810s to 1865 line untouched)):
  - old: "I say this plainly, because the water has the wrong idea of it and so did Sophie, from her own years, and neither could have had better."
  - new: "The water has the wrong idea of it and so did Sophie, from her own years, and neither could have had better."
- **CUT** 07:55 (kind 9 refusal, third in the chapter (cap two)):
  - old: "The old families came from the travellers' lines, set where the page had left their places, and I will not say whose they were."
  - new: "The old families came from the travellers' lines, set where the page had left their places."
- **CUT** 07:57 (kind 3 the grave logic (04:7 has it) and kind 9 counted as a choice (audit 07:57); the refusal and the other half kept):
  - old: "Where it stood I am not going to say. The leaving is a choice, and I want it counted as one. A grave is marked for the sake of the dead, or for the sake of the visitors, and in this case I judge that the dead are best served by a silence. Nobody who went there is to be found by anyone who comes looking, and the place is not a monument. It is the other half of what I loved. I have kept the line to it in my head for 114 years, and I know every step, and I will not set them down."
  - new: "Where it stood I am not going to say. Nobody who went there is to be found by anyone who comes looking, and the place is not a monument. It is the other half of what I loved. I have kept the line to it in my head for 114 years, and I know every step."
- **CUT** 07:65 (kind 1 signpost to ch 5):
  - old: "When I separated you, in the year the fifth chapter told, it was for a reason of my own."
  - new: "When I separated you, it was for a reason of my own."
- **CUT** 07:65 (kind 1 I record the question):
  - old: "I have never settled which of us the other followed. I record the question without an answer, since I have found that questions of that kind keep better unanswered than answered wrongly."
  - new: "I have never settled which of us the other followed. Questions of that kind keep better unanswered than answered wrongly."
- **CUT** 07:67 (kind 2 the correction announced):
  - old: "There is one more thing about the drawing, and it is the correction I owe the first of her maxims. She drew two cities"
  - new: "She drew two cities"
- **CUT** 07:67 (kind 1 signpost to ch 13 (audit 07:67)):
  - old: "and I executed it in 1889, as chapter 13 will give it, and without softening. A design is a promise"
  - new: "and I executed it in 1889. A design is a promise"

### 08-the-house-at-the-head-of-the-cove.md: 3230 → 3092

- **CUT** 08:7 (kind 1 here is what it was):
  - old: "The house is where this chapter stands, so here is what it was. In 1754"
  - new: "In 1754"
- **CUT** 08:11 (kind 1 I come to it below (audit 08:11); paid at 08:27):
  - old: "Something is missing. It is one item, and I come to it below."
  - new: "Something is missing."
- **CUT** 08:17 (kind 1 the first place in the book where (audit 08:17)):
  - old: "and how she came there has to be told plainly, because it is the first place in the book where I say what I did."
  - new: "and how she came there has to be told."
- **CUT** 08:19 (kind 2 the whole of it is in that one sentence (audit 08:19)):
  - old: "I moved people through time to hide them. The whole of it is in that one sentence, so that nobody has to hunt for it. A hiding place in space"
  - new: "I moved people through time to hide them. A hiding place in space"
- **CUT** 08:19 (kind 1 signpost):
  - old: "The boy went to two travellers who come into this book in their own place. The girl went to Laurel."
  - new: "The boy went to two travellers. The girl went to Laurel."
- **CUT** 08:29 (lever 7, answer the other book (audit 08:29); Sophie's phrases kept, the retelling folded):
  - old: "Sophie has written it. The two of them sat on the bench by the stove in the small house, and Laurel hummed without words, going up at the end and not coming home, and the child leaned on her ribs and took it in as warmth. Sophie also writes that Laurel hummed at the sill in the long room while the stone was going, and stopped a little before the sound outside stopped. She has put it together from small things, as one puts a room together. Her arithmetic holds,"
  - new: "Sophie has written it: the bench by the stove in the small house, the humming without words, going up at the end and not coming home, and the sill in the long room, where Laurel hummed while the stone was going and stopped a little before the sound outside stopped. She has put it together from small things. Her arithmetic holds,"
- **CUT** 08:41 (kind 1 I quote it because; the directive itself frozen (mythology § Howl as prophet)):
  - old: "I quote it because she said it in these words and I have them in her voice."
  - new: "She said it in these words, and I have them in her voice."
- **CUT** 08:55 (kind 1 here is what I did, since the book is for):
  - old: "I went out to the stone. Here is what I did, since the book is for the two people best placed to judge it. I set the stone"
  - new: "I went out to the stone. I set the stone"
- **CUT** 08:59 (kind 1 the sentence is short):
  - old: "It has taken a hundred and ninety-six years to say what it cost, and the sentence is short. It cost me the last time."
  - new: "It has taken a hundred and ninety-six years to say what it cost. It cost me the last time."
- **CUT** 08:67 (kind 6 the order of it is exact):
  - old: "My day ended there, and the order of it is exact."
  - new: "My day ended there."
- **CUT** 08:69 (kind 7 in-me, cap two a chapter (08:11, 08:63 kept)):
  - old: "What was in the room is kept in me and the book does not carry it."
  - new: "What was in the room the book does not carry."
- **CUT** 08:71 (kind 1 signpost; the fact (each died) kept):
  - old: "the faces I have of them are from later, and belong to the chapters in which each of them died."
  - new: "the faces I have of them are from later, from the day each of them died."

### 09-building-the-twin.md: 3017 → 2769

- **CANON** 09:5 (ruling 173: 09:5 restated (the twin stood 1865-1889, not 124 years)):
  - old: "The second half of that sentence I did not understand until the first city had stood for a hundred and thirty years and the second for a hundred and twenty-four, and nobody had named the price."
  - new: "The second half of that sentence I did not understand until 1889, when the price was collected."
- **CUT** 09:5 (kind 3 one-copy family (08:47 has the line verbatim)):
  - old: "In 1807 I understood the first half. Laurel had drawn two cities on one sheet, and a design with one copy is a hope."
  - new: "In 1807 I understood the first half. Laurel had drawn two cities on one sheet."
- **CUT** 09:11 (kind 1 signpost (audit 09:11)):
  - old: "The first man had a face, and the last chapter owes it."
  - new: "The first man had a face."
- **CUT** 09:15 (lever 8, the exactness claim (audit 09:15); kind 9 more of it is not given):
  - old: "I killed him. The word is the right one, and I have tried to keep to the right word through all of this book. Rule 6 says that none of us shall kill, and I had kept it since the day the rule was written. I broke it in the front room of this house with my hands, and it took less time than the rule had taken to make. More of it is not given here. He was not a monster."
  - new: "I killed him. Rule 6 says that none of us shall kill, and I had kept it since the day the rule was written. I broke it in the front room of this house with my hands, and it took less time than the rule had taken to make. He was not a monster."
- **CUT** 09:21 (kind 1 (audit 09:21)):
  - old: "Now the second city, the matter of this chapter.⏎⏎It was raised from the journal, a course at a time, between the 1810s and 1865."
  - new: "The second city was raised from the journal, a course at a time, between the 1810s and 1865."
- **CUT** 09:23 (kind 2 announcing):
  - old: "and I built the same drawing twice. The cost is easy to state. The first city"
  - new: "and I built the same drawing twice. The first city"
- **CUT** 09:33 (kind 1 signpost to ch 10):
  - old: "I wanted a place in which a child could be told the plan without ever being told the year. A girl will come out of that school in a later chapter. For the time being"
  - new: "I wanted a place in which a child could be told the plan without ever being told the year. For the time being"
- **CUT** 09:35 (kind 1 signpost (audit 09:35)):
  - old: "Whether I was right is a question the next five chapters answer, and I do not like the answer."
  - new: "Whether I was right, 1889 answered, and I do not like the answer."
- **CUT** 09:43 (kind 3 the place left unsaid, fourth time (audit 09:43); 07:57 carries the twin's grave):
  - old: "Where the twin stood I leave unsaid. I have kept more than one grave unmarked in five thousand years, and this is a choice and not a lapse. A place may be remembered by the people who loved it without a monument telling the next man where to dig. Whoever goes into the mountains looking for it will find mountains. Nothing in this book will help him, and nothing in the three others, and I read them for that.⏎⏎"
  - new: "(removed)"
- **CUT** 09:51 (lever 5, a definition said once (audit 09:51)):
  - old: "The pairing is the line. The water uses the word for the train, and so do I, and I say so once, so that the two senses are not mistaken. The rails ran"
  - new: "The pairing is the line, and so is the track. The rails ran"
- **CUT** 09:51 (kind 3 the unmarked grave again (audit 09:51)):
  - old: "and it is all of the end Nevermere has been allowed. The far end is part of the same grave, and it stays unmarked."
  - new: "and it is all of the end Nevermere has been allowed."
- **CUT** 09:67 (kind 1 I need to name; kind 9 refusal (third in the chapter)):
  - old: "The Royals had a house in the twin that I need to name, and two women in it. Aretha was the carrier, who had brought the girl through her sleep from this house to the year of the second city. Alicia was a Royal of that city, born inside the wall, younger than Aretha by something I will not put a number to, and waiting."
  - new: "The Royals had a house in the twin, and two women in it. Aretha was the carrier, who had brought the girl through her sleep from this house to the year of the second city. Alicia was a Royal of that city, born inside the wall, younger than Aretha, and waiting."
- **CUT** 09:75 (kind 1 here I stop):
  - old: "Here I stop, since the rest is hers. The years inside the wall,"
  - new: "The years inside the wall,"
- **CANON** 09:75 (item 14 (ruling 173): after the first note, ages only):
  - old: "Over the line there came notes, and they gave me her ages and nothing else:"
  - new: "Over the line there came notes, and after that first one they gave me her ages and nothing else:"
- **CUT** 09:81 (kind 1 signpost (audit 09:81)):
  - old: "In 1889 it was collected, and how it was collected is the subject of the chapters that follow."
  - new: "In 1889 it was collected."
- **CUT** 09:83 (kind 1 it belongs on the page before; the closing lines stand):
  - old: "It belongs on the page before the fall and not after, that I saw the cost of the choice when I made it. The date I did not see."
  - new: "I saw the cost of the choice when I made it. The date I did not see."

### 10-the-girl-from-the-school-on-the-water.md: 3086 → 2804

- **CUT** 10:5 (kind 1 this page holds (audit 10:5)):
  - old: "Her name was Hannah. It will come up again in the chapters that need it, and it appears in no other volume of the four. This page holds her name and her work together, and nowhere else do they stand side by side."
  - new: "Her name was Hannah. It appears in no other volume of the four."
- **CUT** 10:7 (kind 1 I will say it once):
  - old: "I have to say what she was, and I will say it once. She was a girl"
  - new: "She was a girl"
- **CUT** 10:11 (kind 1 signpost (audit 10:11)):
  - old: "The last chapter told how I closed that wall in 1865 and stayed away, and her choosing follows from the staying away, so the order of the two should be plain."
  - new: "I had closed that wall in 1865 and stayed away, and her choosing follows from the staying away."
- **CUT** 10:15 (kind 1 I state the order here):
  - old: "The quality makes the story easier to tell, and so I state the order here: the want came first."
  - new: "The want came first."
- **CUT** 10:23 (kind 1 signpost (audit 10:23)):
  - old: "What she was for, in the end, belongs to two later chapters, the twelfth and the seventeenth. Here it is enough that a person cannot be set down at the right moment by a plan like this one."
  - new: "A person cannot be set down at the right moment by a plan like this one."
- **CUT** 10:29 (kind 6 say so as I would say; kind 1 signpost (audit 10:29)):
  - old: "I have given the needle to others and say so as I would say I had carried a letter. This one reached me in a weaker form than my own, through the hand that sends me what I cannot make, and the book keeps him for his own chapter."
  - new: "I have given the needle to others, as one carries a letter. This one reached me in a weaker form than my own, through the hand that sends me what I cannot make."
- **CANON** 10:51 (ruling 173 (r161): could-not-be-told narrowed to what she was):
  - old: "and he was the one man on the water who could not be told."
  - new: "and he was the one man on the water who could not be told what she was."
- **CUT** 10:57 (kind 6 the reasoning is on the page (audit 10:57); rule 3 not re-quoted):
  - old: "The reasoning is on the page, and I offer it as no excuse. Rule 3 says that none of us shall tamper with the line, and anyone who crosses the water to knock a cup from a girl's hand has tampered with all that comes after the cup."
  - new: "I offer the reasoning as no excuse. Rule 3 forbids tampering with the line, and anyone who crosses the water to knock a cup from a girl's hand has tampered with all that comes after the cup."
- **CUT** 10:59 (kind 1 I have kept the name in my own account):
  - old: "This was the accident. I have kept the name in my own account. It was not the drug"
  - new: "This was the accident. It was not the drug"
- **CUT** 10:63 (kind 2 the argument announced (the principle at 10:65 stands alone)):
  - old: "I have thought a good deal about what I owe the accident, and the debt turns out to be the argument for the plan, reversed.⏎⏎"
  - new: "(removed)"
- **CANON** 10:67 (ruling 173 (r161): 10:67 is the night Fairway was told; the words stay his):
  - old: "What was said is his. He is dead, and I have written it nowhere, and it will not go in this book."
  - new: "What was said is his. It was not what she was. It was what was coming, and he took it as a man takes a date. He is dead, and I have written it nowhere, and it will not go in this book."
- **CUT** 10:73 (kind 1 recording is my work):
  - old: "One crossing in all of this I did not arrange, and I record it because recording is my work."
  - new: "One crossing in all of this I did not arrange."
- **CANON** 10:75 (audit 3c, 09:73 vs 10:75 made to agree (the steps climb from the water to the door)):
  - old: "In 1881 a small child was brought to the school at the foot of its steps, by water, at night, and put in a room with a lamp."
  - new: "In 1881 a small child was brought to the school by water, at night, up its steps, and put in a room with a lamp."
- **CUT** 10:77 (kind 1 I say only):
  - old: "Sophie has the school in her book, and the school is hers, so I stay outside it. I say only that she knew a girl,"
  - new: "Sophie has the school in her book, and I stay outside it. She knew a girl,"
- **CUT** 10:83 (lever 9, the recap that ends the chapter (audit 10:83-85); the last sentences kept):
  - old: "Here is what the account comes to.⏎⏎I chose a girl for her silence and her counting and her lack of a line. She was given a dose I did not make, in a room I seldom entered, through a door I had set and do not understand. She had a third of the reason. She was put on a train in a coat of somebody else's age, among kind people, and I watched across the water while something happened to her that I could have prevented by crossing it. When the matter was done I went to a house in daylight, said what I said, and came home. She did what was asked of her for a long time. Nobody thanked her."
  - new: "She did what was asked of her for a long time. Nobody thanked her."
- **CUT** 10:87 (kind 1 the rest belongs to the chapters; kind 6 I say so because):
  - old: "I have written what she was, once, and no more, and her number I have given to nobody. The rest belongs to the chapters where she is next needed, and to the shelf. What I owe her I cannot pay, and I say so because an account has to carry what is owing as well as what was received."
  - new: "I have written what she was, once, and her number I have given to nobody. What I owe her I cannot pay, and an account has to carry what is owing as well as what was received."

### 03-the-twenty-two.md: 2247 → 2244

- **SHAPE** 03:66 (my 03:66 wording tripped shapes OVER "the one <noun>"; recast):
  - old: "It is the one thing in this chapter I cannot supply, and whoever comes to it should take it as an unfinished sentence."
  - new: "Of this chapter, this alone I cannot supply, and whoever comes to it should take it as an unfinished sentence."

### 05-the-oust.md: 2227 → 2224

- **SHAPE** 05:49 (my 05:49 wording made a second That-opener (OVER); recast with a verb):
  - old: "That was the whole of the arithmetic. The sum was exact."
  - new: "The arithmetic ended there. The sum was exact."

### 08-the-house-at-the-head-of-the-cove.md: 3092 → 3092

- **GRAMMAR** 08:13 (grammar-sweep SPELL: the house spelling is judgment (the only judgement in manuscript/)):
  - old: "only in judgement."
  - new: "only in judgment."

### 11-russia.md: 3067 → 2817

- **CUT** 11:5 (kind 1 this chapter is the account):
  - old: "and for five thousand years I kept the four in order. The order comes first because this chapter is the account of a sum that was right in every figure but one. A sum can be exact and wrong."
  - new: "and for five thousand years I kept the four in order. The sum was right in every figure but one. A sum can be exact and wrong."
- **CUT** 11:7 (kind 1 signposts (audit 11:7)):
  - old: "The first is in chapter 9: I killed him in the front room with my hands in 1829, after twenty-two years of looking, and he told me nothing that led to the other. This chapter has the second. The hunt for him took thirty-seven years, and the telling will be shorter than the hunt, since nothing in those years deserves a page except the end of them."
  - new: "The first I killed in the front room with my hands in 1829, after twenty-two years of looking, and he told me nothing that led to the other. The hunt for the second took thirty-seven years, and nothing in those years deserves a page except the end of them."
- **CUT** 11:15 (kind 1 (audit 11:15)):
  - old: "So I went. The thirty-seven years go down as a page, since a page is what they were, and a great deal of weather."
  - new: "So I went."
- **CUT** 11:17 (kind 4 the hunt as a year list (audit 11:17): 1851, 1879, 1888 kept):
  - old: "By 1855 I understood that he lived under names, changing them every few years, and that he never left a province without a reason a magistrate would accept. In 1861 the serfs were freed, and for a year every road in the country was full of people carrying new names, and I lost him among them. A second coin found him again in 1867. In 1871 I lost him by standing too near, and I spent six years in the country between two towns asking nobody anything. Patience came back"
  - new: "He lived under names, changing them every few years, and never left a province without a reason a magistrate would accept. When the serfs were freed every road in the country was full of people carrying new names, and I lost him among them, and a second coin found him again, and I lost him again by standing too near. Patience came back"
- **CUT** 11:19 (kind 1 one cost belongs here):
  - old: "One cost belongs here: whoever hunts for thirty-seven years"
  - new: "Whoever hunts for thirty-seven years"
- **CANON** 11:21 (ruling 173: rule 6 is four words; kind 1 signpost (audit 11:21)):
  - old: "Chapter 2 gave what Rule 6 is and what it cost, and none of that was in my mind on the road. What was in it was the sentence itself, five words long, in the hand it was first written in."
  - new: "What Rule 6 is and what it cost was not in my mind on the road. What was in it was the sentence itself, four words long, in the hand it was first written in."
- **CUT** 11:23 (lever 2, the signpost cut and the sentence it propped kept (audit 11:23)):
  - old: "His face was new to me that morning. Chapter 8 left the faces of the two to a later chapter, and this is the later one. It was a plain, tired face"
  - new: "His face was new to me that morning. It was a plain, tired face"
- **CUT** 11:29 (kind 1 given in its place):
  - old: "What he said goes down in my words, since his are gone, apart from one sentence given in its place."
  - new: "What he said is in my words, since his are gone, apart from one sentence."
- **CUT** 11:35 (kind 6 without ornament):
  - old: "It is a small matter and I state it without ornament. Bishop needed no informer."
  - new: "Bishop needed no informer."
- **CUT** 11:37 (kind 3 the one-copy maxim (07:25) and the cheapest-memory line (09:5) re-run with a chapter signpost (audit 11:37)):
  - old: "The company kept the book in two copies on her own principle, that a record with one copy is a fire that has not happened. It was the second copy that served Bishop. A second copy is the cheapest memory there is, and chapter 9 has what it cost a city. Here it cost one man five thousand years, and the man was the one who had asked for the copy."
  - new: "The company kept the book in two copies on her own principle, and it was the second copy that served Bishop. A copy is the cheapest memory there is. In the mountains it cost a city, and here it cost one man five thousand years, and the man was the one who had asked for the copy."
- **CUT** 11:45 (kind 1 (audit 11:45); kind 2 it needs saying):
  - old: "The cost of that sentence is the substance of this chapter, so I take it slowly.⏎⏎Perfect recall has been said so often in these pages that it has become weather, and it needs saying what it is not. It is not review."
  - new: "Perfect recall has been said so often in these pages that it has become weather. It is not review."
- **CUT** 11:47 (kind 7 in-me, cap two a chapter (11:25 and 11:49 "a mistake stood in me" kept)):
  - old: "The page was in me exactly as I wrote it."
  - new: "I had the page exactly as I wrote it."
- **CUT** 11:49 (kind 7 in-me):
  - old: "The corridor was perfect in me, and the arithmetic in it,"
  - new: "The corridor was perfect, and the arithmetic in it,"
- **CUT** 11:51 (kind 1 that belongs on the page too):
  - old: "And I had a use for it. That belongs on the page too. A hatred keeps company."
  - new: "And I had a use for it. A hatred keeps company."
- **CUT** 11:57 (kind 6 let the word stand):
  - old: "I killed him that night. Let the word stand as the other stood."
  - new: "I killed him that night."
- **CANON** 11:59 (ruling 173: the 368-year count cut (it is the 1461 arithmetic)):
  - old: "Rule 6 is mine in part, since Andrew and I wrote the rules together, and I had kept it for three hundred and sixty-eight years before 1829. Twice I have broken it,"
  - new: "Rule 6 is mine in part, since Andrew and I wrote the rules together. Twice I have broken it,"
- **CUT** 11:73 (kind 1 I report what it did):
  - old: "I ask nothing for that. I report what it did. It did not make me kinder,"
  - new: "I ask nothing for that. It did not make me kinder,"
- **CUT** 11:75 (kind 1 I give the second first; kind 1 signpost to ch 20 (audit 11:75)):
  - old: "Andrew I did not go to. There were two reasons, and I give the second first because it is the one I can defend. He was playing Bishop across time, and the place a hunter learns I go is the place he looks, and a visit from me would have handed Bishop an address. The first reason is that I could not face him."
  - new: "Andrew I did not go to. He was playing Bishop across time, and the place a hunter learns I go is the place he looks, and a visit from me would have handed Bishop an address. That reason I can defend. The other is that I could not face him."
- **CUT** 11:75 (kind 1 signpost to ch 20):
  - old: "and watch his face while he understood how many days. What passed between us when we did meet belongs in chapter 20."
  - new: "and watch his face while he understood how many days."
- **CUT** 11:77 (kind 1 the chapter's own bookkeeping of its dry turn):
  - old: "He gave me change. No other dry thing is in this chapter, and this one is included because I was glad of it."
  - new: "He gave me change."
- **CUT** 11:79 (kind 1 signpost to ch 12 (audit 11:79); the closing line stands):
  - old: "and the city across the mountain had begun to go wrong, and I did not yet know it. Chapter 12 has the word that came over the line. I came home"
  - new: "and the city across the mountain had begun to go wrong, and I did not yet know it. I came home"

### 12-the-flower.md: 3216 → 2910

- **CUT** 12:7 (kind 1 this chapter is where the account is corrected; signpost to ch 10 (audit 12:7)):
  - old: "It is not, and I let it be believed, and this chapter is where the account is corrected. The Poinsettias were founded in 1888 by the girl I had put on the train two summers before. Chapter 10 has what she was. This one has what she did, and what I did with it, and the first of those was larger than the second."
  - new: "It is not, and I let it be believed. The Poinsettias were founded in 1888 by the girl I had put on the train two summers before. What she did, and what I did with it, follows, and the first of those was larger than the second."
- **CUT** 12:11 (kind 1 signpost):
  - old: "with a dead man behind me and the truth about Andrew in my head, as the last chapter gave it. At the house"
  - new: "with a dead man behind me and the truth about Andrew in my head. At the house"
- **CUT** 12:15 (kind 2 the correction announced):
  - old: "This is the first correction. A strategist who places"
  - new: "A strategist who places"
- **CUT** 12:21 (kind 1 I could state then; kind 6 I give that as the page gives it):
  - old: "The reason is one I could state then and can state now. The Poinsettias keep the outer lines of the design, and the design is matriarchal, as the journal has it; I give that as the page gives it and do not argue it. A society of girls"
  - new: "The Poinsettias keep the outer lines of the design, and the design is matriarchal, as the journal has it. A society of girls"
- **CUT** 12:23 (kind 6 both words are exact):
  - old: "The arrangement is a shelter and also a theft, and both words are exact."
  - new: "The arrangement is a shelter and also a theft."
- **CUT** 12:23 (kind 3 a book signed Hark is the place to correct it (07:7 has it)):
  - old: "It is on this one, and I put it here because a book signed Hark is a place where a false credit can be struck out. Whether she would have wanted it struck I cannot say."
  - new: "It is on this one. Whether she would have wanted it here I cannot say."
- **CANON** 12:25 (ruling 164, the Ball's escorts: the audit's optional clause at 12:25):
  - old: "From a boat with no lamp I watched dresses go up a flight of stone steps in the cold."
  - new: "From a boat with no lamp I watched dresses go up a flight of stone steps in the cold, on the arms of men in black."
- **CUT** 12:25 (set-down kin recast (ruling 173; audit 12:25)):
  - old: "Sophie has set down what a woman said on a step"
  - new: "Sophie has what a woman said on a step"
- **CUT** 12:31 (kind 1 I give it as a move):
  - old: "The two societies are one move, taken together, and I give it as a move, since a move is what it was."
  - new: "The two societies are one move, taken together."
- **CUT** 12:33 (kind 1 signpost to ch 14 (audit 12:33); kind 1 told where it was used):
  - old: "The first members were the teens of that year, who are owed to chapter 14 and will be given there by name. A few belong here by their trades. Julie Kaiser had her camera. The twins from Valley Hill had a bench and a gift for how things fit, and what they built from it is told where it was used."
  - new: "The first members were the teens of that year, and a few belong here by their trades. Julie Kaiser had her camera. The twins from Valley Hill had a bench and a gift for how things fit."
- **CUT** 12:35 (kind 1 signpost to ch 14):
  - old: "Some of them died of it. Chapter 14 does not soften that and this one will not either."
  - new: "Some of them died of it."
- **CUT** 12:41 (kind 6 I say who plainly):
  - old: "I say who plainly because Sophie's page leaves the sender unnamed, as it should:"
  - new: "Sophie's page leaves the sender unnamed, as it should:"
- **CUT** 12:43 (kind 1 signpost to ch 9; I will say how I judged it):
  - old: "for the reason I gave in chapter 9: a place I visit is a place a hunter looks at, and a word is a visit. I broke my own rule once, and I will say how I judged it."
  - new: "a place I visit is a place a hunter looks at, and a word is a visit. I broke my own rule once."
- **CUT** 12:47 (lever 7, answer the other book (audit 12:47); kind 3 the inside of a tool):
  - old: "Sophie has given the room as the word reached it. Aretha came home early and stood in the door. The woman with the lamp turned from the stove and did not laugh. I have Sophie's account that one of them said the word *girls*, and that the other said nothing had been done for the other hand, and that Aretha answered it was mine to do and I had not done it. Aretha was right,"
  - new: "Sophie has the room as the word reached it, and the word *girls* in it, and Aretha's answer that the other hand was mine to do and I had not done it. Aretha was right,"
- **CUT** 12:47 (kind 3 the inside of a tool (01:47 has it)):
  - old: "I am not going to say how a word crosses the line. It belongs with the tools, and I have never seen the inside of one."
  - new: "I am not going to say how a word crosses the line. It belongs with the tools."
- **CUT** 12:49 (kind 1 all I can add):
  - old: "All I can add is what the sentence did in this house. The sentence did what a good sentence does to a strategist who has been early by his own reckoning."
  - new: "What the sentence did in this house is what a good sentence does to a strategist who has been early by his own reckoning."
- **CUT** 12:59 (kind 1 owed to chapter 9 as a correction (audit 12:59)):
  - old: "The order came whole in 1889 and not before. What it showed me is owed to chapter 9 as a correction, and I give it plainly."
  - new: "The order came whole in 1889 and not before."
- **CANON** 12:67 (item 14 (ruling 173): after the first note, ages only; the six words untouched (B3 07:73)):
  - old: "They were Aretha's, in her hand, and no other words of hers in eight years were anything but an age."
  - new: "They were Aretha's, in her hand, and since the first note no other words of hers in eight years had been anything but an age."
- **CUT** 12:71 (kind 1 soon told; signpost to ch 13 (audit 12:71)):
  - old: "What I did is soon told. I did not go."
  - new: "I did not go."
- **CUT** 12:71 (kind 1 signpost to ch 13 (audit 12:71)):
  - old: "I have an answer, and chapter 13 gives it where it can be set against what happened. Here it would be an excuse."
  - new: "I have an answer, and it is set beside what happened, in its place. Here it would be an excuse."
- **CUT** 12:77 (fold (audit § 5, 12:77-81): the tableau to two sentences; kind 1 in one paragraph and then stop at the wall):
  - old: "The rest of that winter is Sophie's and I leave it to her. She was twelve. She stood in a kitchen with two women looking at a floor. I will say what this side of the line held in the same days, in one paragraph, and then stop at the wall.⏎⏎In the house at the cove head, a lamp, a table, and a plan that had been made for the other end of a different year. In Flat Rock a girl the water counted at eighteen, who had given the Poinsettias their first season and watched a train that no longer kept its hour, and who did not know whose six words had crossed the line, and was not told. In the school and the streets of the Park the first of the young men of the Machine, learning to be looked at. And a city with its landings swept, waiting for something it had no name for, which came."
  - new: "The rest of that winter is Sophie's. She was twelve. She stood in a kitchen with two women looking at a floor.⏎⏎On this side of the line, in Flat Rock, a girl the water counted at eighteen watched a train that no longer kept its hour, and did not know whose six words had crossed, and was not told. And a city with its landings swept waited for something it had no name for, which came."

### 13-the-fall.md: 3501 → 3448

- **CUT** 13:6 (kind 1 signpost):
  - old: "and in 1807 I had decided against that for a reason the last chapter gave: a hunter learns"
  - new: "and in 1807 I had decided against that: a hunter learns"
- **CUT** 13:20 (kind 6 at the temperature of the rest (audit 13:20)):
  - old: "That was too late, and I say so at the temperature of the rest. It was too late"
  - new: "That was too late. It was too late"
- **CUT** 13:28 (kind 1 signpost (audit 13:28)):
  - old: "In the ninth chapter I wrote that a place which never changes can be read from the mountains. A place which never changes cannot answer either."
  - new: "A place which never changes can be read from the mountains, and it cannot answer either."
- **CANON** 13:36 (ruling 173 (r168): Hark sees the handoff from the last car and does not hear what was said):
  - old: "Three summers earlier I had put her on that platform, and now she watched him board. She did not wave and he did not look back. Had he looked he would have seen her, and I judge he had arranged not to. He was going to a city"
  - new: "Three summers earlier I had put her on that platform, and now she watched him come. He stopped at her. From the last car I saw him take her hand and put something into it and close her fingers on it, and I saw his mouth move, and I did not hear what was said. It was short. Then he boarded, and he did not look back, and she did not wave. He was going to a city"
- **CANON** 13:38 (ruling 173 (r161): could-not-be-told narrowed to what she was; "or what I was" dropped; "Neither was spoken to" gone with the handoff):
  - old: "Neither was spoken to. He could not be told what she was or what I was, and when someone who cannot be told has chosen to go toward his death, the least he is owed is that nobody spends his last hour on something else."
  - new: "He could not be told what she was, and when a man who has chosen to go toward his death stops on a platform to put a thing into a girl's hand, the least he is owed is that nobody spends his last hour on something else."
- **CUT** 13:46 (kind 4 three lists (audit 13:46); Nicole Kearney kept):
  - old: "and he told it in lists. A list of those who had gone to the Board's office and not come out. A list of the houses that kept their doors shut, longer each week. A list of the dead, with a note beside each of how it had been written up."
  - new: "and he told it in lists: who had gone to the Board's office and not come out, which houses kept their doors shut, and the dead, with a note beside each of how it had been written up."
- **CUT** 13:50 (kind 1 few words are right here (audit 13:50); kind 7 in-me (cap two: 13:70 and 13:94 kept)):
  - old: "Few words are right here, since more would add nothing. I assigned two women to stand where they would be killed, and each said yes. The two facts sit in me as one, and I have not found the seam."
  - new: "I assigned two women to stand where they would be killed, and each said yes. The two facts are one, and I have not found the seam."
- **CUT** 13:54 (kind 1 (audit 13:54)):
  - old: "Now the last day, the part Sophie could not see.⏎⏎It began at the hall, through the boards over my head."
  - new: "The last day began at the hall, through the boards over my head."
- **CANON** 13:78 (ruling 173: telegram order to Book 3 11:185-191 (S-01 at the lamp; Do not open on Hark's word; Calvin's own If this reaches you; The girl is through last, on the count); the words unchanged):
  - old: "Calvin was at the key. The child had gone down, I told him, and he said that he had hoped so, and sent. The four stand here as the record has them, since the record is where they belong. The first had gone out already, at the lighting of the lamp, the signal Aretha and I had agreed: *Subject S-01 ready for passage.* Then, on my word that the count was done: *The girl is through.* Then I told him what I wanted said to Ilene, and he sent it as I said it: *Do not open return access.* It meant the door at the Nevermere end."
  - new: "Calvin was at the key. The child had gone down, I told him. The four stand here in the order of the paper, since the record is where they belong. The first had gone out already, at the lighting of the lamp, the signal Aretha and I had agreed: *Subject S-01 ready for passage.* The second I gave him before anything else, and he sent it as I said it: *Do not open return access.* It meant the door at the Nevermere end."
- **CANON** 13:80 (ruling 173: telegram order, the third and the last):
  - old: "The last he sent on his own. It was not asked for. Standing behind him, I read it come off the drum in his hand, and it is the sentence Sophie later read in a room in the first weeks of her first autumn here: *If this reaches you, we failed.*"
  - new: "The third he sent on his own. It was not asked for. Standing behind him, I read it come off the drum in his hand, and it is the sentence Sophie later read in a room in the first weeks of her first autumn here: *If this reaches you, we failed.* Then, on my word that the count was done, the last: *The girl is through.* He said that he had hoped so."
- **CUT** 13:96 (kind 6 I say so because; address; the closing line stands):
  - old: "I would draw it again, and I say so because it is true, not because I judge it right. The two of you can have that from me and do with it what you like. Agreement is not asked."
  - new: "I would draw it again, and I do not judge it right, and agreement is not asked."

### 14-the-war-of-1889.md: 3119 → 3060

- **CUT** 14:8 (kind 1 this chapter):
  - old: "What her page leaves out is this chapter, and it leaves it out fairly."
  - new: "What her page leaves out, it leaves out fairly."
- **CUT** 14:14 (kind 1 signpost to ch 9):
  - old: "It is the door I wrote of in the ninth chapter, the door I went down to each morning"
  - new: "It is the door I went down to each morning"
- **CUT** 14:18 (kind 1 deserves a paragraph (audit 14:18); Q7 held, Ilene Stork stands):
  - old: "Ilene deserves a paragraph. She was born in 2536 BC,"
  - new: "Ilene was born in 2536 BC,"
- **CUT** 14:36 (kind 1 I give this much because):
  - old: "I give this much of the fighting because it shows the shape of all of it: small, close, and fought by people who knew every stair."
  - new: "The shape of all of it was that: small, close, and fought by people who knew every stair."
- **CUT** 14:38 (kind 7 in-me kin):
  - old: "and it came to me in the first week, watching, and I had it then."
  - new: "and it came to me in the first week, watching."
- **CUT** 14:48 (kind 1 I give no description; I read the other three for that):
  - old: "I give no description. Whoever describes a device of that kind has written a manual, and this book has none, and I read the other three for that as well."
  - new: "Whoever describes a device of that kind has written a manual, and this book has none."
- **CUT** 14:50 (kind 6 plainly):
  - old: "I was not in the streets, and I will say so plainly. No war of this city"
  - new: "I was not in the streets. No war of this city"
- **CANON** 14:74 (ruling 173 (r161 narrowed; Q6(c) no year on the key): 14:74):
  - old: "Mr. Fairway kept the cellar, and was told only that it was to stay locked. He took his key to Melancholia in his coat, so I came to the door with my own. I had a second cut in 1866 and never told him."
  - new: "Mr. Fairway kept the cellar. What he was told of it, he was told the winter I went to his grounds, and nothing of her. He took his key to Melancholia in his coat, so I came to the door with my own. I had a second cut and never told him."
- **CUT** 14:78 (kind 9 refusals counted, and miscounted (audit 14:78)):
  - old: "The room is warm. I do not give the reason, and for the second time in this book I leave a thing off the page by choice. The floor is warm"
  - new: "The room is warm, and I do not give the reason. The floor is warm"

### 15-frost.md: 3180 → 3039

- **CUT** 15:8 (kind 1 this chapter is the other side (audit 15:8); address):
  - old: "Sophie has described it from inside, on a bed with her back to its rock. This chapter is the other side of the wall: what was done before she came, what was done on the morning, and what the two of us made of a room in the four years after. Each of you stood in a part of it. Neither saw the whole, and that is the reason it is here."
  - new: "Sophie has described it from inside, on a bed with her back to its rock. The other side of the wall is what was done before she came, what was done on the morning, and what the two of us made of a room in the four years after."
- **CANON** 15:14 (ruling 173: the door under Flat Rock set in 1888 (14:72 stands, 15:14 agrees); r161 narrowed: the keeper not yet told):
  - old: "I made the pair in the same week of 1889. One stands under Flat Rock, in a cellar below a house whose keeper I could not tell what he kept."
  - new: "I made the pair in the same week of 1888. One stands under Flat Rock, in a cellar below a house whose keeper was not yet told what he kept."
- **CUT** 15:18 (fold (audit § 5, 15:18): the B3 crossing sentence quoted a second time; 14:8 carries it):
  - old: "She has put the crossing in one sentence, and I quote it exactly: "A door, a dark, a warm room, a path, and on the far side of them a hundred and nine years." It is complete. What follows is what stood at each stage on my side of it.⏎⏎"
  - new: "(removed)"
- **CUT** 15:26 (kind 7 in-me, cap two a chapter (15:36 and 15:78 kept)):
  - old: "The dark is entire in me and holds nothing of that."
  - new: "I have the whole of the dark, and it holds nothing of that."
- **CUT** 15:28 (kind 3 the working not his, said already in the chapter (15:14)):
  - old: "Mine went to it that morning, once, after she had gone. What it is I have said already that I do not have."
  - new: "Mine went to it that morning, once, after she had gone."
- **CUT** 15:42 (kind 1 signpost to ch 20 (audit 15:42)):
  - old: "What Eve is I say once, in the twentieth chapter, and leave out of this one."
  - new: "What Eve is has its place, and it is not here."
- **CUT** 15:56 (kind 1 signpost to ch 9 (audit 15:56)):
  - old: "so that a girl arriving in the night would find the right room. The ninth chapter says Sophie might suppose the lamp came from me, and that it came from Alicia. The second red lamp did come from me, copied."
  - new: "so that a girl arriving in the night would find the right room. The second red lamp did come from me, copied."
- **CUT** 15:66 (kind 1 signpost (audit 15:66)):
  - old: "by a man at a key whose name I had. He has his place in the chapter on the Fall. She was not given it"
  - new: "by a man at a key whose name I had. She was not given it"
- **CUT** 15:80 (kind 3 the stand-where maxim (audit 15:80); kept at 18:37 and 21:41):
  - old: "For five thousand years I had stood where Time was going to be, and the single lesson in it I could pass to her was where to stand and how long to stay."
  - new: "The single lesson of five thousand years I could pass to her was where to stand and how long to stay."
- **CUT** 15:86 (kind 2 announcing, address):
  - old: "The cost is what I would have the two of you read slowly. Laurel told me in 1807"
  - new: "Laurel told me in 1807"

### 16-the-girl-who-was-sent.md: 2695 → 2614

- **CUT** 16:5 (kind 1 this chapter):
  - old: "since the rest of this chapter is the record of how little a question can be worth."
  - new: "since what follows is the record of how little a question can be worth."
- **CUT** 16:9 (kind 1 the first chapter says, this is the chapter (audit 16:9)):
  - old: "The first chapter says I had been the hand at the other end of a needle and would be again in this book. This is the chapter. The needle was hers,"
  - new: "The needle was hers,"
- **CUT** 16:17 (kind 1 signpost into Book 2):
  - old: "The account of it is hers, from her seventeenth chapter, and I will not stand between her and it."
  - new: "The account of it is hers, and I will not stand between her and it."
- **CUT** 16:33 (kind 8 bookkeeping of the quote (audit 16:33); the B3 sentences stand):
  - old: "She had said it first to the aunt, at a table, in a sentence she has given: There is a girl"
  - new: "She had said it first to the aunt, at a table: There is a girl"
- **CUT** 16:35 (kind 1 I give the arrangement as I held it):
  - old: "I give the arrangement as I held it. Three people stood on one water,"
  - new: "Three people stood on one water,"
- **CUT** 16:43 (kind 1 not worth the telling):
  - old: "and put the square on the folder. The putting is not worth the telling. STOP DIGGING."
  - new: "and put the square on the folder. STOP DIGGING."
- **CUT** 16:53 (kind 1 signpost to ch 17 (audit 16:53)):
  - old: "Whose hands laid it there is the next chapter's. For whom it lay there is this one's: it was for her."
  - new: "Whose hands laid it there I come to. It was for her."
- **CUT** 16:57 (kind 1 signpost to ch 17 (audit 16:57); the reveal lands there):
  - old: "with the door shut and my hands on my knees. Whose she was to me is the next chapter's too. The chair faces the door,"
  - new: "with the door shut and my hands on my knees. The chair faces the door,"
- **CUT** 16:79 (kind 1 I give one paragraph (audit 16:79)):
  - old: "Her last day is hers, and I give one paragraph of it from where I stood."
  - new: "Her last day is hers, and this is where I stood."
- **CUT** 16:87 (kind 6 I say so):
  - old: "The grief that came to the boy in December was, in part, an instrument. I say so, and I say who paid. Neither of you"
  - new: "The grief that came to the boy in December was, in part, an instrument, and the boy paid for it. Neither of you"

### 13-the-fall.md: 3448 → 3445

- **SHAPE** 13:36 (my 13:36 wording added an "and I did not" (OVER); recast):
  - old: "and I saw his mouth move, and I did not hear what was said. It was short."
  - new: "and his mouth moved, and nothing of it reached the last car. It was short."
- **SHAPE** 13:38 (my 13:38 wording added "a man who" (OVER); recast):
  - old: "and when a man who has chosen to go toward his death stops on a platform"
  - new: "and when someone who has chosen to go toward his death stops on a platform"

### 17-the-house-on-the-limerock.md: 2765 → 2681

- **CUT** 17:7 (set-down kin recast (ruling 173; audit 17:7)):
  - old: "Here are the three facts the water never had, set down in a row because they are short."
  - new: "Here are the three facts the water never had, in a row because they are short."
- **CANON** 17:13 (ruling 173, Q5(a): Hillside Manor undated at 17:13; "nothing on the water is older than the two" stays):
  - old: "It stands on a canal off the Limerock, and it was raised in 1865, in the year the wall was closed."
  - new: "It stands on a canal off the Limerock, and it was raised in the first years at the cove, before the Park had a name."
- **CUT** 17:15 (kind 1 needs stating; kind 1 signpost to ch 10 (audit 17:15)):
  - old: "A man was sent for a reason that needs stating. Alone on the water"
  - new: "Alone on the water"
- **CUT** 17:15 (kind 1 signpost to ch 10 (audit 17:15)):
  - old: "Nothing was written on that last head, for the reason chapter 10 gave: a design that rules on feeling is ruled by it."
  - new: "Nothing was written on that last head: a design that rules on feeling is ruled by it."
- **CANON** 17:21 (ruling 168, the audit's optional clause at 17:21: the ring kept, Fairway to Hannah to the chain (15:72, 19:15); kind 1 signpost to ch 10 cut):
  - old: "and the grief was for a man the plan had not known she would love. Chapter 10 says what I did about it and what it cost her. She learned in the autumn of 1889"
  - new: "and the grief was for a man the plan had not known she would love. What he had put into her hand on the platform she kept on a chain, and I never touched it. She learned in the autumn of 1889"
- **GRAMMAR** 17:23 (ruling 173: 17:23 "and that when" (audit 3c)):
  - old: "without an unpainted board, and that when I was seen there,"
  - new: "without an unpainted board, and when I was seen there,"
- **CUT** 17:29 (kind 1 signpost to ch 5 (audit 17:29)):
  - old: "by their count less than a year, and chapter 5 left them as people the water would know later as Royals."
  - new: "by their count less than a year, and the water would know them later as Royals."
- **CUT** 17:31 (kind 1 I will come to (audit 17:31)):
  - old: "The last third she was never given, and I will come to what that meant."
  - new: "The last third she was never given."
- **CUT** 17:43 (kind 2 announcing):
  - old: "The reason for the room is a plain one. A city's record"
  - new: "A city's record"
- **CUT** 17:47 (kind 6 the words are exact; kind 1 need not give twice; the quotes stand (p2/21:98, p2/19:91)):
  - old: "for the reason I gave the boy at my own door and need not give twice: what troubles a person is what that person looks after. *He looked after you.* The words are exact; I said them on the thirteenth, and Clay has them."
  - new: "for the reason I gave the boy at my own door: what troubles a person is what that person looks after. *He looked after you.* Clay has the words from the thirteenth."
- **CUT** 17:51 (kind 1 here is (audit 17:51)):
  - old: "Here is the ninth of May, which I saw coming and chose not to prevent."
  - new: "The ninth of May I saw coming and chose not to prevent."
- **CUT** 17:53 (kind 1 the reasons come in the order):
  - old: "The reasons come in the order I had them, and then the cost. Neither is offered as a defence. They are what I thought, and I would think them again."
  - new: "The reasons are not offered as a defence. They are what I thought, and I would think them again."
- **CUT** 17:55 (set-down kin recast (ruling 173; audit 17:55)):
  - old: "and told me, and I told her to wait, which is a word she has set down and I leave with her."
  - new: "and told me, and I told her to wait, a word she has on her page and I leave with her."
- **CUT** 17:63 (kind 6 the account should be exact):
  - old: "Here the account should be exact. The three of them"
  - new: "The three of them"
- **CUT** 17:69 (kind 2 announcing the cost):
  - old: "This is what it cost, and who paid.⏎⏎"
  - new: "(removed)"
- **CUT** 17:71 (kind 1 signpost to ch 16):
  - old: "and a fourth, the girl in the boat at six, whose paragraph belongs to chapter 16 and to the page she wrote."
  - new: "and a fourth, the girl in the boat at six, who has her own page."
- **CUT** 17:75 (kind 1 as I said at the start (audit 17:75); the closing line stands):
  - old: "The method, as I said at the start, is that someone stays."
  - new: "The method is that someone stays."

### 18-december.md: 2629 → 2440

- **CUT** 18:5 (kind 1 in this chapter; shape "the one <noun>" removed with it):
  - old: "and the difference is the one item in this chapter that I can offer as news."
  - new: "and the difference is what I can offer as news."
- **CUT** 18:7 (kind 9 and 1: the refusal, what follows, a list of (audit 18:7)):
  - old: "I will not tell the month again. Three people told it, and each told what was theirs."
  - new: "Three people told the month, and each told what was theirs."
- **CUT** 18:7 (kind 1 (audit 18:7)):
  - old: "All three came to me, and I read them in the order they were written, at this table, with the lamp lit. What follows is the month from where I stood: a stone slab at the head of a cove and, for one day, a boat. It is also a list of what I had moved before the month began and what I had declined to move."
  - new: "I read them in the order they were written, at this table, with the lamp lit. Mine is the month from where I stood: a stone slab at the head of a cove and, for one day, a boat."
- **CUT** 18:11 (kind 2 and the order mattered):
  - old: "and I had the news from a Pinker within the hour, and the order mattered: the launches had been out"
  - new: "and I had the news from a Pinker within the hour, and the launches had been out"
- **CUT** 18:15 (kind 8 the three counters re-described (audit 18:15)):
  - old: "Everyone counted something. The boy counted by the body, four in a month and then more, and made lists in halls, and on one of them put a girl back with his own hand and told the page that he had left her off. It was the best piece of accounting I read in any of the four books. Lamar counted by duration: how long a thing took, and what the time before it had held. Mine was of another kind. I counted by cause, the oldest method and no kinder."
  - new: "Everyone counted something. The boy counted by the body, and on one of his lists put a girl back with his own hand and told the page that he had left her off, which was the best piece of accounting in any of the four books. Lamar counted by duration. I counted by cause, the oldest method and no kinder."
- **CUT** 18:17 (kind 1 signpost (audit 18:17)):
  - old: "Chapter 17 has the plainest instance. December had more of them"
  - new: "The house on the Limerock is the plainest instance. December had more of them"
- **CUT** 18:31 (kind 1 it gets its own sentence because):
  - old: "It was the one move of the month made on sight and not by arrangement, and it gets its own sentence because the rest of the day was by plan."
  - new: "It was the one move of the month made on sight and not by arrangement."
- **CUT** 18:31 (kind 1 I give it as a tool):
  - old: "is a short one for anyone with my doors, and I give it as a tool."
  - new: "is a short one for anyone with my doors."
- **CUT** 18:33 (kind 1 already told):
  - old: "The second place was the grey boat, already told."
  - new: "The second place was the grey boat."
- **CUT** 18:35 (kind 6 they are exact; the six words stand (p2/22:43)):
  - old: "*Take her. Go home. Don't stop.* They are exact. I passed her"
  - new: "*Take her. Go home. Don't stop.* I passed her"
- **CUT** 18:37 (kind 1 I will quote it in his words so that; the sentence stands (p2/24:110-111)):
  - old: "and I will quote it in his words so that it is on both pages: *The ones who last"
  - new: "and here it is in his words, on both pages: *The ones who last"
- **CUT** 18:41 (kind 8 the line drawn, retold from p2/24 (audit 18:41); his addition kept):
  - old: "The boy drew a line that night. He had the room on his shoulder, stone and cold, where my hand had been, and he drew the line from the grey man to the card on the table in his father's chair, after I had gone. I had meant him to draw it in his own time, in a week. He drew it from a smell, and I had not allowed for his nose. It is the one instrument of his that I never planned for, and everything else about him I had read in advance. Sophie did not draw the line for him. She had it before he did and let him draw it himself, and nobody asked her to."
  - new: "The boy drew a line that night, from the grey man to the card on the table, after I had gone, and he drew it from a smell. I had meant him to draw it in his own time, in a week. I had not allowed for his nose. It is the one instrument of his that I never planned for, and everything else about him I had read in advance. Sophie had the line before he did and let him draw it himself, and nobody asked her to."
- **CUT** 18:43 (kind 1 signpost to ch 16 (audit 18:43)):
  - old: "The needle belongs to chapter 16, and here it is one fact."
  - new: "The needle here is one fact."
- **CUT** 18:43 (kind 1 signpost):
  - old: "the Pinkers brought it to me within the hour. What I decided, and what I did not tell, are on the page that owns them."
  - new: "the Pinkers brought it to me within the hour."
- **CUT** 18:47 (kind 1 I will say what I did):
  - old: "The week after is the boy's, and the hill's. I will say what I did in it, which was little."
  - new: "The week after is the boy's, and the hill's. What I did in it was little."
- **CUT** 18:53 (kind 8 the washed wall retold from p3/10 and B3 20 (audit 18:53); his reading kept):
  - old: "On the night of the sixteenth a girl took a bucket and a cloth to a wall black with marks and washed it, every mark, by lamplight. She did it so that nobody who came would have a wall to read. I did not know of it that night. I had it from her page, and I recognised the move at once, because it is the one I made in a house on the Limerock with a sheet under the clips: leave nothing hidden, and leave nothing that tells. She reached it with a cloth in one night. I reached it with a drawing over a long time. The wall was four years of her work, and some of it was mine, and I would have told her to leave it."
  - new: "On the night of the sixteenth a girl washed a wall black with four years of marks, by lamplight, so that nobody who came would have a wall to read. I had it from her page, and I recognised the move at once: it is the one I made in a house on the Limerock with a sheet under the clips. Leave nothing hidden, and leave nothing that tells. She reached it with a cloth in one night. I reached it with a drawing over a long time. Some of the wall was my work, and I would have told her to leave it."
- **CUT** 18:61 (kind 1 at the start the claim was (audit 18:61); the correction kept):
  - old: "At the start the claim was that to hold the whole of a thing is not to have been in it. One word wants changing."
  - new: "I began by saying that to hold the whole of a thing is not to have been in it. One word wants changing."

### 19-the-hour-that-was-his.md: 2597 → 2385

- **CUT** 19:5 (kind 1 this chapter is an account):
  - old: "and there was very little for me to do on it. This chapter is an account of the little, and of what the design did while I stood off."
  - new: "and there was very little for me to do on it."
- **CUT** 19:13 (kind 1 signpost to ch 15 (audit 19:13)):
  - old: "The reason is in chapter 15 and does not need giving twice. The condition names a count"
  - new: "The condition names a count"
- **CUT** 19:19 (kind 2 here is what design has taught me):
  - old: "Here is what design has taught me, late and at some price. A plan that cannot be crossed"
  - new: "A plan that cannot be crossed"
- **CUT** 19:27 (kind 1 I will add only):
  - old: "He wrote that of the Walk, and I will add only that nobody drew it."
  - new: "He wrote that of the Walk, and nobody drew it."
- **CUT** 19:31 (kind 9 a refusal named as a choice (audit 19:31); kind 7 in-me):
  - old: "They were counted by me. The number is in me and will stay there. Clay left his off the page because he could not say whose was whose, and mine stays off for the same reason and for one more: the Park set that number, and the Park has not given it to me to print. It is a choice, and I name it as one."
  - new: "I counted them. Clay left the number off the page because he could not say whose was whose, and mine stays off for the same reason and for one more: the Park set that number, and the Park has not given it to me to print."
- **CUT** 19:45 (kind 1 signpost to ch 9 (audit 19:45)):
  - old: "My reason is in the ninth chapter. Whatever I visit"
  - new: "Whatever I visit"
- **CANON** 19:45 (ruling 173 (r167): the Captive Mind joined to Mr. Fairway's house at 19:45):
  - old: "and lay off the slip of the Captive Mind in Flat Rock, with the town lit,"
  - new: "and lay off the slip of the Captive Mind in Flat Rock, which had been Mr. Fairway's house, with the town lit,"
- **CUT** 19:47 (kind 1 for the reason I have given; Q4 held (a hundred and seven years untouched)):
  - old: "and its inside stays undescribed, for the reason I have given of every tool in this book."
  - new: "and its inside stays undescribed, like every tool in this book."
- **CUT** 19:51 (kind 1 the chapter takes its title):
  - old: "and Clay's hour sits somewhere inside it without a label. The chapter takes its title from that hour, and the hour was not mine. Every other hour"
  - new: "and Clay's hour sits somewhere inside it without a label. Every other hour"
- **CUT** 19:53 (fold (audit § 5, 19:51-59; lever 10): the library through Clay's page cut to the one fact only he adds):
  - old: "What the pages gave me follows, with what each piece meant from the other side.⏎⏎The room has shelves cut in the rock, going up past the light, with old bound volumes whose backs have gone soft from handling. It has a long table, and maps under glass. The air is dry and smells of paper and stone and the inside of a church, and of no iron. Clay is right about the iron. Nothing in that room was ever spilt, and his page told me so first. Laurel's drawing is silent on smell."
  - new: "Clay has the room, and I take it from him, down to the smell. Laurel's drawing is silent on smell."
- **CUT** 19:59 (kind 1 signpost to ch 21):
  - old: "My own volume will go on that shelf, and where I set it is the business of the last chapter."
  - new: "My own volume will go on that shelf."
- **CANON** 19:59 (ruling 173: the gesture count dropped (19:59 vs 08:79 and 21:63)):
  - old: "A hand flat on stone is a gesture I have seen three times in my life and taught in none of them."
  - new: "A hand flat on stone is a gesture I never taught."
- **CUT** 19:63 (kind 7 in-me, cap two a chapter (19:51 and 19:57 kept)):
  - old: "by name, and her sheet is in me as she wrote it."
  - new: "by name, and I have her sheet as she wrote it."
- **CUT** 19:69 (kind 1 it gets one paragraph (audit 19:69); the account of accounts):
  - old: "The Sunday is Clay's, and it gets one paragraph.⏎⏎At the house that day I stayed away from the water. The dock reaches me from his page and from hers, and hers gives it in a paragraph, and mine gives it in less. Nine of them sat on his great-grandfather's dock"
  - new: "The Sunday is Clay's.⏎⏎At the house that day I stayed away from the water. Nine of them sat on the dock his father built"

### 20-what-andrew-was.md: 2660 → 2525

- **CUT** 20:5 (kind 1 recap of ch 1 (audit 20:5); the sentence stands):
  - old: "The first chapter spent its second half as a last line and promised the rest to this one, so that nobody would read toward the twentieth chapter as toward a door. Nothing follows the sentence that confirms it. What follows is the reason I stop there, and the reason is the matter of the chapter."
  - new: "Nothing follows the sentence that confirms it. What follows is the reason I stop there."
- **CUT** 20:7 (kind 7 in-me, cap two a chapter (20:19 and 20:41 kept)):
  - old: "and every one of them is in me, coast by coast, with the names in their own hands."
  - new: "and I have every one of them, coast by coast, with the names in their own hands."
- **CUT** 20:15 (kind 1 this chapter applies it):
  - old: "where I do not know, I leave the place empty and say that it is empty. This chapter applies it to the man it cost most."
  - new: "where I do not know, I leave the place empty and say that it is empty."
- **CUT** 20:21 (kind 6 given as a negative):
  - old: "This is a negative and is given as one. A man can take a dose"
  - new: "A man can take a dose"
- **CUT** 20:23 (kind 1 recap of ch 1):
  - old: "The stone round the first door I went through was older than the cellar. The first chapter said so and gave no more; here is what a stonecutter's son noticed besides. The marks on it"
  - new: "The stone round the first door I went through was older than the cellar, and a stonecutter's son noticed something besides. The marks on it"
- **CUT** 20:25 (kind 1 recap of ch 8 (audit 20:25)):
  - old: "Aretha was his before she was anyone's. The eighth chapter has it: she spoke to me"
  - new: "Aretha was his before she was anyone's. She spoke to me"
- **CUT** 20:29 (kind 1 recap of ch 3 (audit 20:29)):
  - old: "The third chapter left a sentence unfinished, about the few of the twenty-two who were found for a use Andrew never named. It stays so."
  - new: "The sentence about the few of the twenty-two who were found for a use Andrew never named stays unfinished."
- **CUT** 20:35 (kind 1 recap of ch 11 (audit 20:35)):
  - old: "In 1888 I did not go to him, and the eleventh chapter gave my two reasons, the one I could defend and the one I could not. He came to me instead."
  - new: "In 1888 I did not go to him. He came to me instead."
- **CUT** 20:47 (kind 1 recap of ch 10 (audit 20:47)):
  - old: "The dose I owe a line to here. In the tenth chapter I said that the weaker form came to me through a hand that sends me what I cannot make. The hand was his."
  - new: "The weaker form of the dose came to me through a hand that sends me what I cannot make, and the hand was his."
- **CUT** 20:53 (kind 7 in-me; kind 1 comes after):
  - old: "They are in me as he spoke them. Three I give as I had them, with the shape of a fourth, and the reason the fourth is missing comes after."
  - new: "I have them as he spoke them. Three I give as I had them, with the shape of a fourth."
- **CANON** 20:65 (ruling 173: "in three sentences" dropped (the paragraph has five)):
  - old: "What the two of you are I say once, in three sentences, and then not again."
  - new: "What the two of you are I say once, and then not again."
- **CUT** 20:77 (kind 1 the chapter began on a sentence (audit 20:77); the correction kept):
  - old: "The chapter began on a sentence and it ends on a refusal, and the second is not a failure of the first. What I have of him is given."
  - new: "The refusal to go further is not a failure of the sentence. What I have of him is given."
- **CUT** 20:77 (kind 7 in-me):
  - old: "No other answer is in me, and I would sooner hold none"
  - new: "I have no other answer, and I would sooner hold none"

### 21-2829.md: 2453 → 2382

- **CUT** 21:7 (kind 1 I say so at the top):
  - old: "and what finishing is I do not know. I say so at the top, so that nobody reads the rest of the chapter for an answer it does not have."
  - new: "and what finishing is I do not know."
- **CUT** 21:11 (kind 3 the stand-where maxim (audit: kept at 18:37 and 21:41)):
  - old: "and nothing in the room will be news to me when I reach it. I will have been standing where it is going to be for 826 years."
  - new: "and nothing in the room will be news to me when I reach it."
- **CUT** 21:13 (kind 3 nobody checks a cousin, after 15:44 (audit 21:13)):
  - old: "and the name of a family that never went, as I have kept them, and nobody checks a cousin."
  - new: "and the name of a family that never went, as I have kept them."
- **CUT** 21:17 (kind 1 that stays):
  - old: "Nothing is asked of anyone in this book; that stays."
  - new: "Nothing is asked of anyone in this book."
- **CUT** 21:43 (kind 1 recap of ch 1):
  - old: "I called that a mercy once, and then a curse, and in the first chapter I said it was no gift."
  - new: "I called that a mercy once, and then a curse, and then no gift."
- **CUT** 21:45 (kind 3 and 1: the ninth chapter has what a second copy cost (audit 21:43-45)):
  - old: "The ninth chapter has what a second copy cost a city, and a copy serves whoever reads it."
  - new: "A second copy cost a city, and a copy serves whoever reads it."
- **CUT** 21:49 (kind 1 I said that; the second chapter said (audit 21:51)):
  - old: "The seventh rule is the last debt in the book. I said that it is blank in my copy.⏎⏎The second chapter said I have mine and that it is not written, and that stands."
  - new: "The seventh rule is the last debt in the book, and it is blank in my copy.⏎⏎I have mine, and it is not written, and that stands."
- **CANON** 21:61 (ruling 173, Q6(c): no year on the key (21:61); Mr. Fairway's house stands (r167)):
  - old: "with the key I had cut in 1866 and told nobody of."
  - new: "with the key I had cut and told nobody of."
- **CUT** 21:63 (kind 1 the nineteenth chapter counted (audit 21:63); the count is gone from 19:59):
  - old: "The nineteenth chapter counted that gesture three times in my sight: Andrew at a door in Rome, a boy on a wall, a girl at this shelf with nothing to open."
  - new: "Andrew made it at a door in Rome, and a boy on a wall, and a girl at this shelf with nothing to open."

### 13-the-fall.md: 3445 → 3444

- **SHAPE** 13:94 (my 13:96 wording added an "and I do not" (OVER); recast; the closing sentence untouched):
  - old: "I would draw it again, and I do not judge it right, and agreement is not asked."
  - new: "I would draw it again. I do not judge it right, and agreement is not asked."
- **HEADER** 13:1 (the header's proposed clause brought to the applied telegram order (ruling 173)):
  - old: "the four sendings as Calvin's, the third and fourth on Hark's word, "Do not open return access" being Hark's instruction to Ilene and Calvin's the last (CANON?)"
  - new: "the four sendings in Book 3's paper order: S-01 at the lamp, "Do not open return access" on Hark's word to Ilene, Calvin's own "If this reaches you", "The girl is through" last on the count (ruling 173)"

### 18-december.md: 2440 → 2440

- **SHAPE** 18:15 (my 18:15 wording added a "which was" (OVER); recast):
  - old: "and told the page that he had left her off, which was the best piece of accounting in any of the four books."
  - new: "and told the page that he had left her off. It was the best piece of accounting in any of the four books."

### 19-the-hour-that-was-his.md: 2385 → 2384

- **SHAPE** 19:49 ("the thing" crossed its per-1k cap after the cuts (clean in 1.1); recast with a verb, not a swap):
  - old: "Relief belongs to whoever thinks the thing may still fail."
  - new: "Relief belongs to whoever still thinks it may fail."

### 19-the-hour-that-was-his.md: 2384 → 2382

- **SHAPE** 19:23 ("which is" crossed its per-1k cap after the cuts (clean in 1.1); recast as an apposition):
  - old: "The Park Walk I walked, unseen, which is a craft and no miracle."
  - new: "The Park Walk I walked, unseen, a craft and no miracle."

### 13-the-fall.md: 3444 → 3399

- **CUT** 13:12 (pass 2, restates (the messages "stand exactly" already says it)):
  - old: "Sophie was shown that box in her first weeks on this water, and the messages in it stand exactly as they were taken. Ilene altered nothing. It was the single task I gave her that I did not need to give twice."
  - new: "Sophie was shown that box in her first weeks on this water, and the messages in it stand exactly as they were taken."
- **CUT** 13:26 (pass 2, kind 2 explaining before the shown thing):
  - old: "A second was found, and it did the same. I do not say this to blame it. It did what I had built it to do."
  - new: "A second was found, and it did the same. It did what I had built it to do."
- **CUT** 13:44 (pass 2, kind 2 explaining after the reason is given):
  - old: "and a girl of twelve is owed the answer. She had been given only what she could keep."
  - new: "and a girl of twelve is owed the answer."
- **CUT** 13:66 (pass 2, restates (hers, hers)):
  - old: "It is hers, and what she took from it is hers, and the rest of that moment, mine, goes here and no further."
  - new: "It is hers, and the rest of that moment goes here and no further."

### 14-the-war-of-1889.md: 3060 → 3009

- **CUT** 14:16 (pass 2, kind 1 my side is short):
  - old: "What Sophie did in that room, the first night and after, is hers. My side is short. I did not go in"
  - new: "What Sophie did in that room, the first night and after, is hers. I did not go in"
- **CUT** 14:38 (pass 2, kind 2 announcing the principle):
  - old: "I had reason to expect it. The play of 1889 works through institutions."
  - new: "The play of 1889 works through institutions."
- **CUT** 14:44 (pass 2, restates (the others were told at 14:40)):
  - old: "So the play works on whoever it can neither buy nor frighten. I had told the others of it, and I had it before me in that cellar"
  - new: "So the play works on whoever it can neither buy nor frighten. I had it before me in that cellar"
- **CUT** 14:72 (pass 2, kind 3 the setting his and the working not (09:49, 15:14 carry it)):
  - old: "I do not say how it was done, because I do not know how. I set what Andrew taught me to set, with the stone chosen and the courses laid, and the choice of year was the single part that was mine."
  - new: "I do not say how it was done, because I do not know how."
- **CUT** 14:78 (pass 2, restates (whose making I was not)):
  - old: "an apparatus whose setting I was given and whose making I was not. I have never understood it. A doorway stood open"
  - new: "an apparatus whose setting I was given and whose making I was not. A doorway stood open"

### 01-rome.md: 3162 → 3133

- **CUT** 01:15 (pass 2, kind 1 should begin there):
  - old: "living inside walls built for a million. Anyone wanting to know the place should begin there. From the inhabited streets"
  - new: "living inside walls built for a million. From the inhabited streets"
- **CUT** 01:27 (pass 2, kind 1 as I will tell):
  - old: "He had found me before, as I will tell, but 1472 was the year"
  - new: "He had found me before, but 1472 was the year"
- **CUT** 01:47 (pass 2, kind 7 in-me (01:21, 01:25, 01:59 kept) and kind 1 as far as this book goes):
  - old: "and the answers went past me, and they are in me anyway, and five hundred years have not made them clearer. That is the mechanism, as far as this book goes. A door, a dose,"
  - new: "and the answers went past me, and five hundred years have not made them clearer. A door, a dose,"

### 06-five-thousand-years.md: 2212 → 2211

- **CUT** 06:26 (kind 7 in-me, cap two a chapter (06:12 and 06:22 kept)):
  - old: "The Gauls were coming, and the month was in me."
  - new: "The Gauls were coming, and I had the month."

### 08-the-house-at-the-head-of-the-cove.md: 3092 → 3049

- **CUT** 08:21 (pass 2, kind 3 the tool not held (01:47 has it)):
  - old: "Sophie has written that she was carried asleep, and I leave the word where she put it. I do not describe a tool I have not held. Laurel chose Aretha"
  - new: "Sophie has written that she was carried asleep, and I leave the word where she put it. Laurel chose Aretha"
- **CUT** 08:65 (pass 2, kind 1 I can give the inventory):
  - old: "They came to find the woman who had been his and to end what she was drawing. I can give the inventory without a man's grief in it. They found her at the table."
  - new: "They came to find the woman who had been his and to end what she was drawing. They found her at the table."
- **CUT** 08:75 (pass 2, kind 3 doubled with 01:11 (walked through it in every decade)):
  - old: "roof and glass and the lamp's wick, and the sill with the shine on it. I have walked through it in every decade since, with a reason, and gone out by the door I came in at."
  - new: "roof and glass and the lamp's wick, and the sill with the shine on it."

### 15-frost.md: 3039 → 2984

- **CUT** 15:22 (pass 2, kind 2 explaining after; five thousand years as filler):
  - old: "A dark has room for one person's count. I have never found a way to bring another through it by the hand, and after five thousand years I take that for a fact about the dark and not about my hands."
  - new: "A dark has room for one person's count, and I have never found a way to bring another through it by the hand."
- **CUT** 15:24 (pass 2, kind 3 the tune never heard (08:27-35 has it)):
  - old: "I have the whole of the dark, and it holds nothing of that. I have never heard the tune, and here is one more place where I did not."
  - new: "I have the whole of the dark, and it holds nothing of that."
- **CUT** 15:48 (pass 2, restates):
  - old: "The room lacked a lamp. The lamp I had not thought of."
  - new: "The lamp I had not thought of."
- **CUT** 15:54 (pass 2, kind 3 doubled with 15:100 (rowed out each dusk for a week)):
  - old: "and a builder copies what has worked once without needing the reason. For a week I rowed out each dusk to see it lit. Each dusk it was."
  - new: "and a builder copies what has worked once without needing the reason."

### 16-the-girl-who-was-sent.md: 2614 → 2584

- **CUT** 16:45 (pass 2, kind 3 recap of ch 9 and 11):
  - old: "My reasons were older than she was. I have ended two men, and neither was asked. The first I killed in a front room, and the second I hunted for thirty-seven years and killed, and neither was offered a door. A third was more than I wanted."
  - new: "My reasons were older than she was. I have ended two men, and neither was asked or offered a door. A third was more than I wanted."
- **CUT** 16:75 (pass 2, five thousand years as filler; kind 3 doubled with 16:91 (the wink left hers)):
  - old: "Of all my acts in five thousand years it stands alone in that. She keeps her account of it. Someone with everything in him"
  - new: "Of all my acts it stands alone in that. Someone with everything in him"

### 17-the-house-on-the-limerock.md: 2681 → 2669

- **CUT** 17:45 (pass 2, kind 8 pointer to the boy's page (the vow is quoted here already)):
  - old: "She put her own end on it. The boy's page has it whole, and I have read it there."
  - new: "She put her own end on it."
