# Covers: the series logic (Chazz, 2026-12-19)

The three covers are one picture seen from three distances, and the distance is the narrator's.

| book | cover | distance | whose eye |
|---|---|---|---|
| One, *Stone of Melancholia* | `book1-v5a-dock-master.png` (ruling 137) | close: the dock, the fire, the six friends, seen from low on the water a few yards off | Clay's. He is in it, on the dock, at the fire. |
| Two, *Stone of Entropy* (until 2026-12-21 *The Book of Entropy*) | `book2-v3b-the-seventh.png` (ruling 139, confirmed by Chazz) | far: the same dock, fire and six figures small across black water; Lamar in the stern of a settled launch in the foreground, outside the light, looking back | Lamar's. "A zoomed out pov from afar, watching from the distance." She was never at the fire; she watched it. |
| Three, *Stone of Silence* (until 2026-12-21 *The Book of Silence*) | `book3-v3a-the-porch.png` (ruling 142 as overturned by Chazz, 2026-12-20: "cover A for sure"; B the red window and C the two walls kept) | above: Sophie on the low wall of her porch, the red window beside her, the cold fire pit and the empty chair, the whole ring of the lake below and the one fire on the one dock | Sophie's. She watched the Park for four years from above it and was not in it until the end. |

Rules that follow from it:

- Same house, same dock, same fire, same night, same lettering, same palette; only the camera moves and the narrator stands where the camera is.
- The wall and the red window appear on every cover, smaller as the camera pulls back, until on Book 3 the red window is where the camera stands.
- The person on the cover is the narrator, never shown full-face; Clay is one of six, Lamar is alone, Sophie is alone and above.

Alternates kept: `book2-v3a-the-suite-window.png`, `book2-v3c-the-letter.png` (Book 2 round of 2026-12-19); `book1-v4b`, `book1-v4c`, `book1-v5b` (Book 1 rounds). Prompts: `visual/prompts/cover-book-*`.

## The Fairway (spin-off), 2026-12-20
Hannah's distance is a mile of water for the whole of Part One, so the cover is the slope seen from the Harrows' dock. v1 (the slope, near-monochrome) carried Drafts 1.0-3.0; **v4b "the slope with rockets"** (Chazz, ruling 157) carries 3.1 on: the party at Gatsby scale, the house lit on every floor with people on the roof, a lit balloon, rockets, and the series' first colour, in the paper lanterns. Rule drawn from it: Nevermere stays near-monochrome and colour is an event. Other concepts kept in `visual/prompts/cover-the-fairway-v2*-v4*.md`.

Lettering (2026-12-20, Chazz: "put the text for the title and everything on the water"): set after the render with `tools/media/letter-cover.py <in> <out> "THE FAIRWAY" "A NEVERMERE STORY" --y 0.675 --size 108` (re-set 2026-12-21 to the series measure, title kept at the same height on the water: `--y 0.6875 --size 76 --squeeze 0.75 --fit 0.89 --subgap 1.30 --subtrack 0.29`), Didot Bold caps in the series cream with a letter-spaced Didot subline, raised into the grey streak across the middle of the water between the reflections, set straight. A rippled version was tried at Chazz's asking and dropped the same day ("not a fan of the wavy"); the tool keeps --wave for the record. The series' earlier covers carry model-drawn lettering; this tool is the repeatable way from here. File: `visual/renders/covers/cover-the-fairway-v4b-lettered.png`.

## Book 4, Stone of the Eternal (2026-12-20; titled *The Book of the Eternal* until 2026-12-21)

Three concepts from the story, rendered for Draft 1.0 (ruling 158), all unlettered; Chazz chooses, the other two become
plates (as with The Fairway). Series rule applied: camera distance = narrator distance, and Hark's distance is time.
- **v1a the two cities**: from above the mountains at dusk, Nevermere gaslit in its basin and, beyond the ridges, the
  smaller twin of the same plan, entirely dark. The wall and the red window a ring and a pinprick.
  `visual/prompts/cover-book-4-v1a-the-two-cities.md`.
- **v1b the door**: a plain slab door in older stone, an old man's hand flat on it, one oil lamp, the gap black. The one
  cover in the series close enough to touch; the wall and red window absent (departure, flagged).
  `visual/prompts/cover-book-4-v1b-the-door.md`.
- **v1c the table**: Laurel's table under the sash window, the closed journal under his left hand, the pen in his right,
  frost on the panes, and across the water the wall with its one red window. The frame of the book itself.
  `visual/prompts/cover-book-4-v1c-the-table.md`.
Renders: `visual/renders/covers/cover-book-4-v1{a,b,c}-*.png`. Draft 1.0 ships with **v1a, lettered** (`cover-book-4-v1a-lettered.png`, title moved 2026-12-21 from the mist band to the top, at the measure of Books 1-3: `--y 0.016 --size 76 --squeeze 0.75 --fit 0.89 --subgap 1.30 --subtrack 0.29`) as the lead's recommendation; Chazz's choice overrides. Lettering, as done: `tools/media/letter-cover.py`
with "THE BOOK OF THE ETERNAL" / "NEVERMERE · BOOK FOUR", Didot, cream, as the Fairway's.

## Uniform lettering (2026-12-21)

Chazz: the Book 4 lettering must match Books 1-3; The Fairway gets the same text style with its title kept where it was.
Measured on the three model-lettered covers (1024x1536): title caps 54-60 px tall with the cap top at 0.026-0.034 H,
running 0.875-0.888 W; subline caps 14-15 px, 0.52-0.62 W wide, about 30 px below the title. Didot at that cap height
runs 18% wider than the face the model drew, so the tool now takes `--squeeze` (0.75), and the subline is sized from
`--size` rather than the fitted title so it stays one size on every cover. Series setting, from here:
`--size 76 --squeeze 0.75 --fit 0.89 --subgap 1.30 --subtrack 0.29`, with `--y 0.016` for a top title. Corpus copies:
`Official/Covers/Nevermere-cover-book-4-the-book-of-the-eternal.png`, `Official/Covers/Nevermere-cover-the-fairway.png`.

## The Stone titles (2026-12-21)

Chazz: "Everything now is 'Stone of' for the main story around Clay and the 2002 events. The Fairway stays the same
name." Published titles from here: *Stone of Melancholia*, *Stone of Entropy*, *Stone of Silence*, *Stone of the
Eternal*; *The Fairway* unchanged. Books 1-3 carried the old titles in the model's own lettering, so the top band of
each was inpainted (`tools/media/edit-image.py`, mask over the two text boxes, prompt: the same snowy sky, no text)
and only the band composited back over the original, feathered; nothing below the band changed. The unlettered
masters are kept (`F/covers/book{1,2,3}-unlettered.png`, corpus `Covers/others/*-unlettered-master.png`). All five
were then lettered with the series setting above, Book 1 included, so the five titles are one typeface: Book 1's
model-lettered original is in `Covers/others/Nevermere-cover-book-1-stone-of-melancholia-model-lettering.png`. The
Fairway takes `--halo 0.9 --haloblur 0.22` because its lettering sits on lit water. Finals: `visual/renders/covers/
cover-book-{1,2,3,4}-stone-of-*.png`, `cover-the-fairway-v4b-lettered.png`; corpus `Covers/Nevermere-cover-*.png`.
The old-title PNGs moved to `Covers/others/`. The books' interiors still say *The Book of Entropy* etc. on the
library shelf (p3/31) and in the Book 2/3/4 frames: whether the in-world names follow the published titles is open
(`notes/inconsistencies.md`, CANON?). The PDFs are not rebuilt; their title pages will take the new titles at the
next build (`tools/pdf/build-book.py` updated).

