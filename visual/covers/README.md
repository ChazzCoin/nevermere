# Covers: the series logic (Chazz, 2026-12-19)

The three covers are one picture seen from three distances, and the distance is the narrator's.

| book | cover | distance | whose eye |
|---|---|---|---|
| One, *Stone of Melancholia* | `book1-v5a-dock-master.png` (ruling 137) | close: the dock, the fire, the six friends, seen from low on the water a few yards off | Clay's. He is in it, on the dock, at the fire. |
| Two, *The Book of Entropy* | `book2-v3b-the-seventh.png` (ruling 139, confirmed by Chazz) | far: the same dock, fire and six figures small across black water; Lamar in the stern of a settled launch in the foreground, outside the light, looking back | Lamar's. "A zoomed out pov from afar, watching from the distance." She was never at the fire; she watched it. |
| Three, *The Book of Silence* | `book3-v3a-the-porch.png` (ruling 142 as overturned by Chazz, 2026-12-20: "cover A for sure"; B the red window and C the two walls kept) | above: Sophie on the low wall of her porch, the red window beside her, the cold fire pit and the empty chair, the whole ring of the lake below and the one fire on the one dock | Sophie's. She watched the Park for four years from above it and was not in it until the end. |

Rules that follow from it:

- Same house, same dock, same fire, same night, same lettering, same palette; only the camera moves and the narrator stands where the camera is.
- The wall and the red window appear on every cover, smaller as the camera pulls back, until on Book 3 the red window is where the camera stands.
- The person on the cover is the narrator, never shown full-face; Clay is one of six, Lamar is alone, Sophie is alone and above.

Alternates kept: `book2-v3a-the-suite-window.png`, `book2-v3c-the-letter.png` (Book 2 round of 2026-12-19); `book1-v4b`, `book1-v4c`, `book1-v5b` (Book 1 rounds). Prompts: `visual/prompts/cover-book-*`.

## The Fairway (spin-off), 2026-12-20
Hannah's distance is a mile of water for the whole of Part One, so the cover is the slope seen from the Harrows' dock. v1 (the slope, near-monochrome) carried Drafts 1.0-3.0; **v4b "the slope with rockets"** (Chazz, ruling 157) carries 3.1 on: the party at Gatsby scale, the house lit on every floor with people on the roof, a lit balloon, rockets, and the series' first colour, in the paper lanterns. Rule drawn from it: Nevermere stays near-monochrome and colour is an event. Other concepts kept in `visual/prompts/cover-the-fairway-v2*-v4*.md`.

Lettering (2026-12-20, Chazz: "put the text for the title and everything on the water"): set after the render with `tools/media/letter-cover.py <in> <out> "THE FAIRWAY" "A NEVERMERE STORY" --y 0.675 --size 108 --wave 4 --period 240 --subwave 0.3`, Didot Bold caps in the series cream with a letter-spaced Didot subline, raised into the grey streak across the middle of the water between the reflections and rippled slightly as if it lay on the surface (Chazz, 2026-12-20: "slightly wavy from the waters waves"). The ripple is rendered at 3x and downsampled; amplitude 4 px reads as water, 6 px reads as distortion. The series' earlier covers carry model-drawn lettering; this tool is the repeatable way from here. File: `visual/renders/covers/cover-the-fairway-v4b-lettered.png`.
