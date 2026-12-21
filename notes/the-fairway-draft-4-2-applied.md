# The Fairway Draft 4.2 applied (2026-12-21): announcing cut

Chazz: "Lets cut most of her saying she wont tell and let her just not say anything and move on in those moments."
Kept untouched: ch 6 "He was shy, and you must have that from me..."; ch 11 "The last summer remains to tell..."; ch 11 "I have given the reason" / "for the reason I have given".

## Edits (before -> after)
1. Ch 1: "...brought down to the water, and I will not give it, since nothing of this happened there. Then" -> "...brought down to the water. Then"
2. Ch 2: "What the FonFon was had better be said here, because a stranger will need to know, and because nobody on that water would say." -> "Nobody on that water would say what the FonFon was."
3. Ch 3: "dropped me in July, as I have said, and they did" -> "in July, and they did"
4. Ch 3: "What Clara was had better be said, since she comes into this once and deserves to come into it fairly. She was nineteen" -> "Clara was nineteen"
5. Ch 3: sentence "I have given you the slope from the Harrows' dock a mile off... what that night was for." cut with its paragraph; next paragraph begins "The lanterns began a hundred yards out."
6. Ch 4: "The summer is told, and the winter must be told now, and it is soon told, because nothing happens..." -> "Nothing happens on this water in the winter, and the nothing is what there is to tell."
7. Ch 5: "...and the how of it must be told, since it was not how the water supposed." -> "...and not in the way the water supposed."
8. Ch 5: "the year before, as I have said, the surprised laugh" -> "the year before, the surprised laugh"
9. Ch 5: "...and I had better say how that came about, since the water never understood it and I am not sure I did." -> "There was the swimming, too, which the water never understood, and I am not sure I did."
10. Ch 7: "...and you shall have it short, as the winters were short, and not a line longer than it was." -> "The second winter was the dead one, and short, as the winters were."
11. Ch 7: "in the winter, as I have said, and besides" -> "in the winter, and besides"
12. Ch 7: "over the mountain, as I have said, and went back" -> "over the mountain, and went back"
13. Ch 8: "I have said that the grounds were busiest ... and that I had decided" -> "The grounds were busiest on the nights with no party, and I had decided ..."
14. Ch 8: "That much you shall have and no more, since I heard it once..." -> "I heard it once and have not heard it since, and do not know whose it was."
15. Ch 9: "The weather I had, as I have said, and he" -> "The weather I had, and he"
16. Ch 9: "Nothing happened, and you must have that from me." -> "Nothing happened."
17. Ch 9: one-line paragraph "But the night of the stars must be told, since it is the night I have." removed with its blank line.
18. Ch 9: "What he felt I will not pretend to know; what I saw is this." -> "What I saw is this."
19. Ch 10: "What I can tell is what came after, and it is soon told. The notes" -> "The notes"
20. Ch 11: one-line paragraph "His name is set down once and that is done..." removed with its blank line.
21. Ch 11: "And I will say here, once, with the ink slow in the cold, that I was afraid" -> "I was afraid" ("with the ink slow" dropped; the last paragraph keeps it).

Header comment clause "Draft 4.2 (2026-12-21): announcing cut" added to ch 1-5, 7-11 (ch 6 untouched).

## Words and checks (voice-stats --narrator hannah --targets; shapes.py)
| ch | words (was) | reader "you" | flags |
|---|---|---|---|
| 1 | 4795 (4807) | 4 | mean sentence 26.2, train x4 (both flagged before) |
| 2 | 4477 (4491) | 5 ! | over cap, as before (cap not satisfied by restoring anything) |
| 3 | 3521 (3581) | 1 ! | under target (was 2), short sentences 2.8 (as before) |
| 4 | 2725 (2742) | 2 | clean |
| 5 | 4474 (4496) | 2 | short sentences 2.2 (as before) |
| 6 | 2287 | 2 | untouched |
| 7 | 2412 (2433) | 3 | clean |
| 8 | 3414 (3428) | 1 ! | under target (was 2), short sentences 3.2 (as before) |
| 9 | 3853 (3889) | 1 ! | under target (was 2), short sentences 2.1 (was 1.5, rises as words fall) |
| 10 | 3139 (3152) | 2 | clean |
| 11 | 3436 (3471) | 3 | mean sentence 26.3, train x7 (as before) |

shapes.py: every file clean. No em dashes, no "as if" added. Reader-you shortfalls in ch 3, 8, 9 left as Chazz's instruction overrides the target.
