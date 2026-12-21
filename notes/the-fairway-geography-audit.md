# The Fairway: geography audit against Chazz's Flat Rock rule (2026-12-21)

Read-only audit of `manuscript/the-fairway/` (11 chapters, fairway-draft-3.6 text, 41,133 words) against the rule and
`plot/the-fairway/draft-4-plan.md`. No manuscript file was edited. Line numbers are file lines as `cat -n` shows them
(line 1 of every chapter is the header comment, so prose starts at line 3). Every line number below was taken from
`grep -n` or `cat -n` on the files, not from the plan.

**The rule (Chazz, 2026-12-21, verbatim):** "I want the entire story to stay In Flat Rock and they only seldomly go
into Laurel Park through the limerock channel and its only during this time she sees the hillside manner home. But
the entire story happens within Flat Rock and we really want the entire story to feel like this is some exclusive
wealthy lake town and we only mention other places but never go there, never describe them. Laurel Park is the only
place hannah goes for a specific thing they need to do or pick up to incorporate hillside manner. She should never
say the name and only discuss it once or twice the entire story."

**One ambiguity to settle first.** "She should never say the name and only discuss it once or twice" has two readings.
(A) "it" is Hillside Manor: never named (the plan already holds this), the house discussed once or twice. (B) "it" is
Laurel Park: the name never said, the place discussed once or twice. Section 4 counts both. Under B the full name
"Laurel Park" must go (5 hits, all of which the rewrites below remove anyway) and the bare "the Park" (64 hits) needs
a decision. I have written the rewrites so they satisfy A fully and B for the full name; B's bare "the Park" is a
mechanical pass listed in section 4.

**Plan line-number slips found while checking** (the applier should use these): the plan's ch 11:23-25 (dam engineer's
two calls) is 11:19-21 in the file, and its "The word came over the mountain in August" at 11:27 is 11:25. The dam book
"the dam in section, a dock" is at 11:21 (and Brun's last drawing of the Limerock house is 11:63). The plan's 5:51
doubled "under my coat" is at 5:53. Plan refs for ch 1:33, 5:79, 6:29, 6:31, 7:37-39, 8:11, 9:15-27, 11:11 are correct.

---

## 1. Table of places

Bible placement is from `bible/world.md` (seven suburbs § 205-240; Other named places § 255-286; Canals and coves
§ 288-296; villages § 140-182) and Book 1. Kind: SCENE = action happens there; DESCRIBED = she describes it with no scene
there; MENTIONED = a name or a direction only. "Rule" = whether it needs a rewrite (R# = row in section 2).

### 1a. Places outside Flat Rock (or the bible places them outside) that are SCENE or DESCRIBED

| place | bible places it | occurrences (ch:line) | kind | rule |
|---|---|---|---|---|
| Tuxedo station, platform, landing stage, cypress shallows | Tuxedo (smallest, swamp; the only suburb the train reaches; Pinkerton arrival) | 1:19, 1:21, 1:27 (leaving the landing), 11:7, 11:49-59, 11:65 | SCENE (arrival; last train) + DESCRIBED (platform, house-frames, cypress, landing stage ~300 words in ch 1; "roofs now, and a street" 11:49) | R2: a ruling needed, see below |
| The lake as seen from the train shelf | the lake, shared water (not a suburb) | 1:13 | DESCRIBED (a view of the whole lake) | keep; no one suburb is described |
| Her home city (Melancholia, never named: school with back door on the water, wall, fog) | elsewhere (over the mountain; bible/melancholia.md) | 1:15, 1:31, 1:45, 1:59, 4:21, 4:29, 7:13, 7:27, 7:29, 10:17, 10:29 | DESCRIBED in 1:15 (a full paragraph), 1:59 (the small girl, the school); MENTIONED elsewhere | R13: a decision for Chazz |
| Plantation Walk shore (lawns, stone porticos, tea tables, girl in yellow, woman in grey) | Plantation Walk (second suburb) | 1:33 (a paragraph, about 120 words) | DESCRIBED, passed by launch | R1 |
| Laurel Park shore seen from Fairway's balcony ("stone fronts of Laurel Park... docks before them") | Laurel Park | 2:57 | DESCRIBED (one clause) | R4 |
| English Rock (village against a cliff; coffee house cut into the rock; gallery; docks "stand out further") | Laurel Park (bible: English Rock / English Lane; The Rock Cafe "built into the rock side") | 2:65, 2:67 (a paragraph), 2:79; 5:45; 6:29; 7:15, 7:17 | 2:67 DESCRIBED; 7:15-17 SCENE (the December gallery afternoon, "a dozen afternoons after it"); the rest MENTIONED | R4, R8 |
| The wood off English Lane (the cider clearing, the boys, the rescue) | Laurel Park (English Lane inside the Park) | 1:65, 1:67 ("Laurel Park shore... below English Lane... walked in by lantern through the woods to a clearing"), 1:71-75 | SCENE (the night of the drug; Fairway's run) | R3 |
| "the Lane" / "the Lane shore" / "the Lane path" (Fairway's run; the heron; where bodies are found) | Laurel Park by the bible's English Lane; the text treats it as the shore path beside Fairway's grounds and the Harrows' dock | 2:7, 2:43, 2:115, 4:43, 5:75, 6:21, 8:39 | SCENE (8:39 the drowned man in the shallows; 4:43 Fairway walks off toward it) | R3: keep "the Lane" as a bare Flat Rock name, CANON? |
| The school on the water, its landing and rings, "below the Park's wall", wall visible from upper windows | text: "a long stone school on the Laurel Park shore" (4:17). Book 1: the high school is on the Limerock's "school water", Board mansion beside it | 4:13-17, 4:19, 4:29, 4:47; 5:21, 5:49; 7:11, 7:27, 7:33; 9:61; 10:11, 10:15, 10:19, 10:23, 10:33; 11:15, 11:27 | SCENE every school day (daily boat across, ~10 months a year, three years); DESCRIBED 4:17 | R5: the largest single fix |
| The Board's house by the school ("lights in the high windows... until morning"; two men go there) | Board mansion "next to the high school" (bible, Vestavia); Book 1 puts it on the Limerock school water | 7:39 ("somebody on the Board side"), 11:15, 11:27 | MENTIONED (never visited) | R5: follows the school |
| The errand in the Park (31 Oct 1886; "once a month that winter"; last afternoon of Aug 1888) | Laurel Park | 4:19, 7:23, 9:61 | MENTIONED (a line each; the errand is never described, the trip never shown) | R10: keep; these are the rare Limerock trips |
| "the Park" shore on the school-boat route and the Limerock mouth | Laurel Park | 7:37 ("the long way round by the lake and up the Park shore") | SCENE (a boat trip) | R8 |
| The Limerock channel, its arch, the house above it (Hillside Manor, never named) | Laurel Park (main canal through the heart of the Park; Manor "first home built in Laurel Park") | 1:33 (x2), 7:37, 7:39 (x2), 11:63 | 1:33 SCENE-ish (seen from the launch, passing the mouth); 7:37-39 SCENE-ish (seen twice from the school boat); 11:63 MENTIONED (Brun draws it with a dock) | Section 3 |
| The Red Bricks (path through the woods "between Laurel Park and Flat Rock, from the back of English Rock to the top of the Fairway grounds, a mile and a half") | between Laurel Park and Flat Rock (bible: "running between Laurel Park and Flat Rock"; wall passage at a granite landing on the Flat Rock side, p2/02 CANON?) | 6:27, 6:29 (a paragraph) | DESCRIBED (nobody in the book walks it on the page; the uncle walks it offstage) | R7 |
| Park shore in heat ("The Park took its chairs down to the water... along the whole of the Plantation Walk shore") | Laurel Park / Plantation Walk | 8:11 | DESCRIBED (two sentences) | R9 |
| "stone fronts of the Park stand with their doors shut and smoke going up out of them"; "the Park stood upside down in it with every window"; "looking at the Park, where the smoke went up"; "looking at the Park with the smoke going up out of it" | Laurel Park | 4:11, 5:7, 7:27, 10:49 | DESCRIBED (a view from the Harrows' dock, a clause each; 4:11 and 7:27 and 10:49 are near-repeats) | R4: trim to direction |
| Tuxedo-to-Flat-Rock route "past the Park and the stone town and the Plantation Walk shore" | route | 11:49 | MENTIONED (names three shores in a row, describes none) | keep, optional trim |

### 1b. Places the bible puts outside Flat Rock that are only MENTIONED (leave alone)

| place | bible | occurrences | kind |
|---|---|---|---|
| Plantation Walk (second suburb) | second oldest | 4:11 ("the chairs go in off the lawns at Plantation Walk"), 5:7, 5:75, 8:11, 9:61 ("the launch to Plantation Walk", a pretext, no trip shown), 10:11, 11:11, 11:49 | MENTIONED |
| Five Points / the new stone town in the middle of the lake | Five Points (downtown, Venice-like, center of the lake) | 1:49 ("the place in the middle of the lake that was to be a town"), 2:79, 4:13, 6:7, 6:31, 7:13 ("to be called Five Points"), 8:11, 9:29, 10:27, 11:11, 11:49 | MENTIONED |
| Valley Hill (farmlands; a wall for a man who bought a farm; the quarries; the Valley Hill people) | Valley Hill | 1:49, 8:11, 9:15, 10:15, 10:27, 10:35 | MENTIONED |
| Zirconia (the cook's sister) | Zirconia | 6:7, 8:11 | MENTIONED |
| Mr. Panorama's island (never named beyond "the island"; the grey launch comes "from the direction of the island", "from the north") | unplaced (bible: "the unnamed private island" is Honey and the Pot's, a different island; no placement) | 5:59-67, 7:45, 8:49-65, 10:19-41, 11:35 | MENTIONED (he is only ever seen on Flat Rock water: off the Fairway landing, 5:61, 8:51-65, 10:41). Never visited. Good as it stands. |
| The dam, "at the far end of the lake, where the water goes over" | bible: "The Dam" under Other named places, unplaced; Clay and Lamar met there | 11:19-21, 11:63 | MENTIONED (the engineer's book; nobody goes) |
| The quarries / "the new shores" | unplaced | 2:79, 10:27 (quarries); 6:7, 6:31, 8:11, 11:11 (new shores) | MENTIONED |
| The Limerock house on Brun's page | see section 3 | 11:63 | MENTIONED |
| The Board, "a man from the Park", "an agent in the Park", "the doctor from the Park" | Laurel Park | 6:13, 6:21, 6:27, 10:27 | MENTIONED (people) |
| Cherries "that grow on the Park side" | Laurel Park | 2:31, 9:11 | MENTIONED |

### 1c. Flat Rock places (no rewrite needed)

Flat Rock proper and its Village: Harrows' reach, water-room, dock, willow (1:37-41; 2:99-107; 11:35-43); Flat Rock
under the trees (1:35); the Village front and the Village boat (3:11-13, 3:57; 5:7, 5:21; 8:9, 8:41; 9:47, 9:61;
10:23); the chandler's landing, the canal-meeting, the four lamps (4:11, 4:37-45; 5:21-33); the Fairway house, slope,
landing, boathouse ballroom, patio, small room, the recess under the terrace, the oak, the post (1:41; 2:5-107;
3:21-57; 5:39-71; 7:41; 9:21-31, 9:39-53; 8:15-35, 8:51-65; 10:35-45); the Fairway landing as the place Panorama's
launch comes to (8:51, 10:41). All of this stays.

---

## 2. Minimal rewrites for every SCENE or DESCRIBED place outside Flat Rock

Each keeps the beat and moves it into Flat Rock or reduces it to a mention. "Name the lines" = the exact lines to touch.
CANON? marks anything that invents or alters a fact Chazz has not ruled.

**R1. Ch 1:33, the arrival route past Plantation Walk and the Limerock.**
Current route (1:27-35): Tuxedo landing, brown water, cypress, then the open lake; "We passed along the front of one of
the old suburbs, that Tom named for me" (Plantation Walk, a full paragraph of lawns, tea tables, the girl in yellow,
the woman in grey holding the shoes); then "a gap in the shore, a wide canal going in under an arch of trees" with the
house above it (the Limerock and Hillside Manor); then 1:35 "Amos turned us in under the trees of Flat Rock." So today
she passes two other suburbs' shores and describes both.
Rewrite, in three moves.
(a) Cut 1:33's first four sentences (from "We passed along the front..." through "...holding the girl's shoes") to one
mention: "Tom named the stone shore we passed, and I will give it its name in its place." Move the girl in the yellow
dress with her book and the woman holding her shoes to 1:35, onto a Flat Rock dock, as one sentence (it is the best
image in the paragraph and costs nothing to relocate).
(b) The Limerock sighting stays, but it must be a trip into the channel for "a specific thing" (the rule). Smallest
form: Amos is told at the landing (or my aunt tells him) to put in under the arch for a roll of drawings of my uncle's
that the Board's man there is holding for him, a three-minute call at a landing inside the arch. Amos runs the launch
a short way in under the willows; she sees the house from the water above the arch; they come out and go on. Edit
"Then there was a gap in the shore" to "Then Amos put in at a gap in the shore, because my uncle had a roll of
drawings waiting at the landing inside it", and keep "Above the arch, on the near side, stood a house of grey stone..."
through "...the best water in the Park, and I said that I could see that it was, and we went on." (Uses the uncle's
trade from 1:49 and the dock contract he wants in 7:39. CANON?: the drawings errand is invented.)
(c) 1:33's "the best water in the Park" stays; it is the aunt's line and the only place the word Park is attached to the
house on the first afternoon. (If reading B holds, "the best water on the lake" costs nothing.)
Alternative if Chazz prefers no errand on the arrival day: pass the mouth without entering and leave the house for the
first real Limerock trip (the ch 6 Step trip). Cost: ch 1's dramatic irony ("My eyes stayed on it... longer than they
stay on a house one has no connection with") and the overview's hint-ledger line move to ch 6 and weaken. I recommend
(b).

**R2. Tuxedo, ch 1:19-21 and ch 11:7, 49-59, 65 (SCENE and DESCRIBED outside Flat Rock).**
This is the one place the rule cannot be applied without a ruling, because the bible makes Tuxedo the only way in (the
train "runs into Tuxedo"; Pinkerton "arrives by train into Tuxedo (the only suburb the train track reaches)") and the
whole book is framed by the platform: the arrival (ch 1), the last train (ch 11), the title, the last line "The train
is late", and the entry written on the Tuxedo bench (11:7). Two options.
Option 1 (recommended): keep both platform scenes as the two named exceptions and say so in the draft-4 plan, but
trim ch 1:19 from about 300 words to about 120: keep the new planks sweating resin, the cypress with their knees up,
the boatmen who do not get out, the conductor's "end of the line, miss"; cut the house-frames on stilts, the landing
stage long enough for a dozen boats, the dust-coat man, and the sentences about Tuxedo being "nothing else until
lately". In ch 11:49 trim "Tuxedo, which has roofs now, and a street, and a landing stage with twenty boats at it" to
"Tuxedo, no longer new". The rest of ch 11 (the platform, Sir Page, the train, the frost) is the book's close and is
what the plan's ch 11 frame rests on.
Option 2 (strict): the whole book stays in Flat Rock; the train is seen from the Harrows' dock (the smoke over the
Tuxedo woods, which the text already does at 4:17, 7:33, 10:7). Ch 1 would open on the dock with her already arrived
(the arrival told as a single remembered paragraph from the shelf of rock, 1:13, plus the boat trip), and ch 11's last
scene would move from the platform bench to the dock: she watches the smoke, Tom has the launch ready, Fairway goes to
the train by Sir Page's boat and she sees him pass. This loses 11:51-59 (the platform goodbye, "my name, once", "the
woman in the travelling dress") and the written-on-the-bench frame; it is not minimal. I do not recommend it, and I
cannot decide it.

**R3. Ch 1:65-75 and the Lane: the wood off English Lane.**
Chazz's rule says the story stays in Flat Rock; the bible puts English Lane inside the Park. The fix is to move the
wood, not rewrite the rescue.
- 1:65 "a night off English Lane" -> "a night off the Lane".
- 1:67 "We went over in three boats to the Laurel Park shore and tied up under the trees below English Lane." ->
"We went along in three boats to the far end of the Lane shore and tied up under the trees below the Lane." Keep
"From there we walked in by lantern through the woods to a clearing".
- 1:67 "The boys from the Park were there, who did not swim with us and whom the Flat Rock girls affected to despise and
had come across the water to meet." Keep as is (people from elsewhere at a Flat Rock party; a mention).
- 2:7, 2:43, 2:115, 4:43, 5:75, 6:21, 8:39 already say "the Lane" bare; no change. The geography then holds: the Lane is a
Flat Rock shore path and wood a mile from the Fairway landing (2:115 "the whole mile to the landing"), Fairway's run
(2:43) stays on his own side, and the 8:39 drowned man is in Flat Rock shallows.
- CANON?: the bible's "English Lane" is in Laurel Park (world.md:262); the Fairway would carry a Flat Rock "Lane" as its
own bare name. Alternative with no collision: rename the Fairway's path to a plain descriptive ("the shore path", "the
wood path") in the nine places. I recommend keeping "the Lane" bare and logging it as a CANON? that the Fairway's
Lane is a Flat Rock path, not Book 1's English Lane.
- The header comments of ch 1 and ch 2 mention "off English Lane" and "English Rock"; they should follow.

**R4. Ch 2:57, 2:65-67, 2:79; 4:11; 5:7; 7:27; 10:49: English Rock and the Park shore as views.**
- 2:57 "to the far shore, where the stone fronts of Laurel Park stood up out of the water with their docks before them"
-> "to the far shore". (Cuts the name and the one description.)
- 2:65-67: the patio sentence stays ("The patio was at the side of the house, on the Park side... and it looked across the
water to English Rock."). Replace 2:67 (the English Rock paragraph: "It lay on the Laurel Park shore... a village built
against a cliff... a coffee house with a gallery before it") with one or two sentences: "English Rock had been described
to me, as everything is described in Flat Rock, and I had not seen it, and from the patio it was a grey cliff across a
reach of lake with a village at its foot. Boats went in and out of it all afternoon, and one could hear them when the
wind was right, and once a bell, and under the voices the lake itself... a thing lapping milk." Keep the sound
sentence (it is Flat Rock's patio hearing). Cut the coffee house and gallery (they are DESCRIBED only here; the gallery
returns in ch 7, see R8).
- 2:79 "why the docks at English Rock stood out further from the fronts than the docks in Flat Rock, a matter of the
depth" stays (a mention, Fairway's talk).
- 5:45 "the patio over English Rock" stays (a mention of where the breakfast sits).
- 4:11 "the chairs go in off the lawns at Plantation Walk... The stone fronts of the Park stand with their doors shut and
smoke going up out of them" -> "the chairs go in off the lawns... The stone fronts across the water stand with their doors
shut" (drop "at Plantation Walk"; keep the smoke line only once in the book, at 10:49).
- 5:7 "the Park stood upside down in it with every window" is one image; keep it or trim to "the far shore stood upside
down in it".
- 7:27 and 10:49 ("looking at the Park, where the smoke went up out of the stone fronts in straight lines into a sky the
colour of the smoke"; "looking at the Park with the smoke going up out of it into a sky the colour of the smoke") are
near-duplicates and both describe the Park. Keep 10:49 (it closes the chapter); change 7:27 to "looking at the water".

**R5. The school: ch 4:17 (and the Board's house at 11:15, 11:27).**
The school is the biggest single violation: "a long stone school on the Laurel Park shore" is where Hannah, Tom and
Lettie cross to every school day for three years. It cannot stay a daily Park trip. Move it to Flat Rock.
- 4:17 "The suburbs sent their children by water to a long stone school on the Laurel Park shore, with a landing before it
and a row of iron rings" -> "The suburbs sent their children by water to a long stone school at the edge of Flat Rock
Village, with a landing before it and a row of iron rings". Keep the rings, the ranking by boat, "the Harrows' boat tied
up at the far end... the master's boat tied up to ours".
- 4:17 "The rings nearest the door were the Park's, and nobody had said so." Keep (the Park's boats come to Flat Rock's
school; a mention). Change "It stood below the Park's wall, and one could see the wall from the upper windows, going up
grey behind the trees. The Flat Rock children did not look at it, because it had always been there, and I did not look
at it either, for a different reason." to "It stood below a grey bluff, and one could see the bluff from the upper windows,
going up behind the trees." Hannah's wall-at-home motif: she does not look at it; a hill above Flat Rock can carry
that, or cut the three sentences (they do not set anything up elsewhere; grep "wall" in ch 4:17 only).
- 4:19 and every "school boat" line (4:15, 4:19, 7:11, 7:33, 9:61) need no change: they are a boat trip across
Flat Rock water.
- 5:21 "I had seen them do it a dozen times from the school boat and from the village front" stays.
- 11:15 and 11:27 "the Board's house by the school" stay as written but now stand in Flat Rock: CANON?, because the bible
puts the Board's mansion "next to the high school" and Book 1 puts that school on the Limerock. In 1886 the school is
not necessarily the 2002 high school. Decision for Chazz: a Flat Rock Board house by the Flat Rock school (no edit, one
CANON? line), or change to "the Board's house" with no "by the school" (two clauses).
- 7:39 "It belonged to somebody on the Board side" is a Limerock-house line; see section 3.
- Fallout: 4:19 "came back by the school boat" after the 31 Oct errand -> "came back by the village boat" (9:61 already
says village boat). The overview's "the school on the water" stays true.

**R6. Ch 7:23 and the errands (4:19, 7:23, 9:61).**
Keep all three as written: "an errand in the Park" is a mention, never a scene, never described. They are in effect the
rare Limerock trips (the specific thing to do or pick up). The monthly one is the vehicle for the winter Manor sighting
(section 3, R8). No rewrite beyond R5's boat fix.

**R7. Ch 6:29, the Red Bricks.**
Bible: a path "running between Laurel Park and Flat Rock". The paragraph describes the whole path from "the back of English
Rock to the top of the Fairway grounds, a mile and a half". Tilt it onto the Flat Rock end.
- "There is a path of old red brick that runs through the woods between Laurel Park and Flat Rock, from the back of English
Rock to the top of the Fairway grounds, a mile and a half." -> "There is a path of old red brick that runs through the
woods from the top of the Fairway grounds toward the far shore, a mile and a half."
- "from the Park end to the Flat Rock end or the other way" -> "from one end to the other".
- "My uncle walked it with the Park man on a hot afternoon" stays (a mention).
- "had walked them with Fairway the summer before... from the Flat Rock end, and had come off at English Rock with his hat
in his hand" -> "...from the Flat Rock end, and had come off at the other with his hat in his hand".
- The ch 6:27 "red bricked that August by a man from the Park" stays (a person).
- CANON?: world.md names the Bricks as running between the Park and Flat Rock; the Fairway never names the Park end.

**R8. Ch 7:15-17, the gallery at English Rock (a winter SCENE in the Park) and 7:37, the school-boat route.**
- 7:15 "there was the gallery at English Rock, since the coffee there was the best on the water, as the sign said" ->
"there was the gallery over the Village landing, since the coffee there was the best on the water, as the sign said".
- 7:17 "the stone fronts of Flat Rock across it with their smoke going up" -> "the stone fronts across it with their smoke
going up"; "that told me what English Rock had decided about the second cup, and English Rock had decided it before I sat
down" -> "that told me what the Village had decided about the second cup, and the Village had decided it before I sat
down". (A Flat Rock Village coffee house. CANON?: bible has "The Rock Cafe... the best coffee on the water" in English
Rock; the Fairway's gallery becomes a different house with the same boast; Book 1's phrase is not borrowed as a name.)
- 7:37 "Twice that winter the school boat passed the house on the Limerock, when the ice had Amos taking the long way
round by the lake and up the Park shore." The school is now in Flat Rock, so this sentence cannot stand. Recast it as
the monthly errand: "Twice that winter, on the errand, Amos took the launch up the Limerock when the ice let him, and
we passed the house." Keep 7:39 whole (the snow, no smoke, no footprints, "a house for a family", Lettie and the snow
on the porch) with two fixes: Lettie is aboard (she came with the errand twice: "Lettie, who would not be left, asked what
I was looking at"), and "the school boat" -> "the launch". The errand stays undescribed.
(The plan's 7:39 edit about "nobody on the water could say whose it was" and "the Board held the paper" is
independent and still works.)

**R9. Ch 8:11, the Park and Plantation Walk shore in the heat.**
"The Park took its chairs down to the water and then took them into the water, so that one saw women sitting to their
ankles in the lake under parasols along the whole of the Plantation Walk shore." -> "Flat Rock took its chairs down to
the water and then into the water, so that one saw women sitting to their ankles in the lake under parasols along our
whole reach." (The plan already keeps this image and cuts the rest of 8:11; this puts it on the right shore.) The list
"boats from Zirconia and Valley Hill and the new stone town" stays as a mention.

**R10. Ch 11:49 (route) and 11:15, 11:27 (Park side).**
11:49 "past the Park and the stone town and the Plantation Walk shore" is three names in a row and describes none: keep, or
trim to "the whole of the lake". 11:15 and 11:27 ("calling at houses on the Park side", "on the Park side, the girls
wrote") are mentions of rumour: keep. 11:49 "Tuxedo, which has roofs now" is covered in R2.

**R11. Park mothers and Park girls (ch 8:43, 9:15, 10:11, 10:21, 10:33-35).**
All are people appearing in Flat Rock or being talked about: the mothers keep daughters home after the drowning (8:43,
9:15), the girls of the Park sit in the school cloakroom (10:11, once the school is in Flat Rock), the Poinsettia ball
at the Fairway house has "the Park mothers" at the fire and "a band from the Park" (10:35). Per Chazz ("a mention is
allowed") none needs a rewrite; the three Fairway-house scenes stay in Flat Rock. Only one fix: 10:19 "the red one that
stands in every window of the Park in December" is a mention; keep.

**R12. Ch 10:15, "from all five of the old shores and two of the new" (not a geography violation; logged).**
The bible has three old suburbs (Laurel Park, Plantation Walk, Flat Rock) and four "added late 1800s" (Tuxedo, Zirconia,
Valley Hill, Five Points). The text says five old and two new. Log in notes/inconsistencies.md; no edit proposed here.

**R13. Her home city, ch 1:15 (and 1:59).**
1:15 is a full paragraph describing the city she comes from (quiet water, fog, a wall, a long stone school with its back
door on the water, the boats counted from the window) set against the larger Nevermere. The rule says never describe
other places. Two options: keep (the unnamed home is the series' mirror and 1:15 ends "More of it does not belong in
this account"), or cut 1:15 to its last four sentences (the comparison: "A city, as I had been raised to think of one, was
a thing that kept still... drawn larger by someone with more paper"). Chazz's rule is about Nevermere's own other
places; I take it that her unnamed home is outside the rule and recommend keeping, but this is a judgment call, flagged
for Chazz.

---

## 3. The Limerock question

**Does the Limerock lead toward the Step by the bible's geography?** Yes, with two unconfirmed points. What the files say:

- `bible/world.md:289-291`: "Limerock Channel — the main canal through the heart of Laurel Park. Beautiful, wealthy, lined with
weeping willows that drape the water. Clay's regular route home."
- `bible/world.md:166-168` (the Village's mouth): "a wide main canal enters the cove from the Limerock side through a tall stone
gap in the ring". So the Village cove opens off the Limerock.
- The Step and the Cup, `manuscript/part-1-whos-the-girl/01-dec-01-cold-open.md` line 19: "At the north end of Laurel Park the
mountain comes down to the water, and where the mountain meets the great wall there is a kettle of hot spring water the
locals call the Cup, and over the Cup, sixty feet up, a granite shelf that has been called the Step since before the
Civil War." The CANON? comment on that line reads: "the Step and the Cup are placed at the north end of Laurel Park where
the wall meets the mountain (ledger: "wall near the Cup"; the route home runs south down the Limerock); Chazz to confirm".
- The way home, same file lines 100-126: the Path comes down to "four granite steps and an iron ring" (CANON?, a landing
"inside the wall"); "Inside the wall the water runs along the foot of the stone for a quarter mile before the first
houses"; the first gas lamp on a stone quay; the Village cove "opens on the left", "then I put the tiller over and ran on
down the Limerock" (CANON?: the cove sits "off the Limerock between the north end and the school water"); the school
water and the Board's mansion; "Then a mile of houses and willows"; "Then the willows thinned on the right and the water
turned into my family's water, and the house came up the bank."
So Book 1 runs, north to south: Step landing at the north end under the wall -> quarter mile along the wall -> first
houses and the Limerock -> Village cove mouth -> school water and Board mansion -> a mile of houses -> the Brun water and
Hillside Manor. The Limerock is the channel that connects the north end to the Manor, and the Step is its far end.
- Hillside Manor itself: `visual/places/hillside-manor.md` (from the balcony, "the whole mouth of 'our water', then the
Limerock, then the first grey shoulder of the wall", p1/05:17) puts the Manor on its own water opening off the Limerock.
Fairway ch 1:33 puts the same house "above the arch... on the near side" where "the Limerock canal goes in under its trees"
(`visual/prompts/fairway-place-limerock-house-in-snow.md` reads it as the Limerock's mouth). So by the Fairway the Manor is the
first thing seen on entering the channel from the lake, and by Book 1 it is the last thing before the mouth when running
home south. The two are consistent if the Limerock's lake mouth lies just south of the Brun inlet, which no file contradicts
and no file states.

**Answer.** Yes. A trip from Flat Rock to the Step goes in at the Limerock mouth, passes the Manor at the arch first,
runs north up the channel past the Village cove, the school water and the miles of houses, then along the foot of the
wall to the landing and the Reader's Path. So the Step trips can be the rare Limerock trips and the house is seen on
the way in (and on the way back). Two caveats the plan must carry: (1) the Step's position at the north end, and the landing
with steps and ring, are both CANON? in Book 1 and still await Chazz's confirmation; (2) the channel passes the Village
cove, the school water and the Board mansion, which under the rule can be named only in a clause ("past the Village
mouth"), never described. The plan's "rowed her north, past the last docks of the Park" fits the line "inside the wall...
a quarter mile before the first houses": the landing is beyond the last docks, at the foot of the wall.
I do not see a way to reach the Step from Flat Rock by the Red Bricks (the Bricks pass the wall by "a single passage at a
granite landing on the Flat Rock side", p2/02 CANON?, a different landing from the Reader's), so the Step trips are by
water, which is what the rule asks for.

**Where the house is currently seen** (all three need to move onto Limerock trips):
1. 1:33, the first afternoon, from the Harrows' launch passing the mouth: "Above the arch, on the near side, stood a house of
grey stone with a deep porch and no dock to it at all, only a cut in the bank where a dock might one day go. It was a house
for a family, and nobody sat on its porch." Plus the aunt's line "on the Limerock and the Limerock was the best water in the
Park". Under the rule this is a trip into the channel only if the launch puts in; R1(b) gives it the errand.
2. 7:37-39, from the school boat, twice, in the snow "when the ice had Amos taking the long way round by the lake and up
the Park shore". The school is moving to Flat Rock (R5), so this must become a launch trip. R8 puts it on the monthly
errand ("on the errand"), which is the specific thing the rule asks for and needs no new fact: the errand is already
unexplained and already in "the Park" (7:23).
3. 11:63, Brun draws "the house on the Limerock, with a dock to it, measured" at the Harrows' table. A mention, not a
sighting, in a Flat Rock room. Keep as the payoff; it is the third time the house is named at all.
Also 11:19-21 (the dam in section, a dock) is an indirect echo. The overview line 75 says she looks at the house "from the
train"; the text has it from the launch, so the overview should be corrected.

**Count under the rule.** The house is discussed in exactly two places (1:33, 7:37-39), plus one mention (11:63). That
fits "once or twice" if the Step trips (plan: ch 6, ch 9, ch 11) do not mention it. Recommendation: on every Step trip the
channel is "up the Limerock" in at most a clause, the house is not described, and the first trip (ch 6) is the only time
the Limerock itself is named in a Step passage. If Chazz wants the Manor seen on the Step trips, the count goes to five
or six sightings and the rule's "once or twice" is broken.
**Note on names.** The plan's ch 11 Step trip has the path named once ("the Reader's Path"); the rule is met: "Laurel Park" is said zero times after R3-R7, the Step is "the Step", and the Manor is never named.

---

## 4. Counts: "Laurel Park" and "the Park" per chapter (Hannah's narration, header comments excluded)

"LP" = the full name "Laurel Park". "Park" = the bare word "Park" in any use (the Park, the Park side, Park mothers, the Park's).
Tags: D = direction only ("over the Park", "toward the Park", "across the water"); P = people from the Park (mothers, man,
band, boys, women, families, doctor, agent); V = a view of it, DESCRIBED; E = the errand; M = a mention of the cherries/flower/
wall-side; S = a school or scene place; H = the Manor line.

| ch | LP | bare Park | total | lines and tags |
|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 33 H (aunt's line); 67 LP S (the wood) and 67 P (boys from the Park) |
| 2 | 2 | 6 | 8 | 7 D, 7 D; 31 M (cherries); 57 LP V; 65 D (patio "on the Park side"); 67 LP V (English Rock); 115 P, 115 P (rumour "on the Park side") |
| 3 | 0 | 3 | 3 | 21 D; 33 P ("the Park women"); 39 D |
| 4 | 1 | 6 | 7 | 11 V; 17 LP S (school shore); 17 M/S ("the Park's" rings); 17 S/V ("the Park's wall"); 19 E; 25 P; 37 D |
| 5 | 0 | 10 | 10 | 7 V; 15 P; 21 P; 43 P, P, P (invitations from "the Park side", "Flat Rock's Park side"); 55 D; 61 D, 61 M (docks of the Park, the launch lost among them); 75 D |
| 6 | 1 | 6 | 7 | 13 P; 21 P; 27 P; 29 LP V (the Bricks), 29 V ("the Park end"), 29 P ("the Park man"); 37 D |
| 7 | 0 | 8 | 8 | 7 D; 11 P; 23 E; 27 V; 33 D; 37 S (route); 39 H (Manor, "best water in the Park"); 41 D |
| 8 | 0 | 6 | 6 | 7 D; 11 V; 43 P ("Park mothers"); 45 P/figure; 51 D; 65 D |
| 9 | 0 | 3 | 3 | 11 M (cherries); 15 P ("Park mothers"); 61 E |
| 10 | 0 | 9 | 9 | 7 D; 11 P; 19 M (the flower); 21 P; 27 P; 33 P; 35 P, P (Park mothers; a band from the Park); 49 V |
| 11 | 0 | 5 | 5 | 15 M; 27 M; 47 D; 49 route; 65 D |
| **total** | **5** | **64** | **69** | |

Reading the table.
- "Laurel Park" is said five times (1:67, 2:57, 2:67, 4:17, 6:29). R3, R4, R5 and R7 remove all five. After the rewrites it is
said zero times, which satisfies reading B for the full name.
- Where the Park is only a direction ("the sun is over the Park", "toward the Park", "away to the Park", "across the lake"): about
22 hits (2:7 x2, 2:65, 3:21, 3:39, 4:37, 5:55, 5:61, 5:75, 6:37, 7:7, 7:33, 7:41, 8:7, 8:51, 8:65, 10:7, 11:47, 11:65). These
are fine to keep as mentions under A; under B they are the bare name and need a decision.
- People ("Park mothers", "a man from the Park", "boys from the Park", "the Park's FonFons"): about 27. Per Chazz a mention is allowed.
- Views, DESCRIBED: 2:57, 2:67, 4:11, 5:7, 7:27, 8:11, 10:49, and 6:29 (the Bricks): R4, R7, R9 turn these into mentions.
- Under reading B, if "Park" must also go: a mechanical pass would turn D and M into "the far shore"/"across the water", and P into
"the girls from across the water" or the family's name where one is given (Pell, Ashby, Dunning are already named). That is 64
swaps and the voice risk is the repetition of "across the water"; I would not do it unless Chazz says B.

## 5. Summary list for the plan

SCENE/DESCRIBED outside Flat Rock and the fix, one line each:

| ch:line | place | kind | minimal fix |
|---|---|---|---|
| 1:33 | Plantation Walk shore | DESCRIBED | cut to one mention; move the yellow-dress girl to a Flat Rock dock at 1:35 (R1a) |
| 1:33 | Limerock arch, the house | SCENE-ish | keep; make it a trip in for the uncle's drawings (R1b) |
| 1:19-21, 11:7, 11:49-65 | Tuxedo platform | SCENE, DESCRIBED | keep as the two named exceptions; trim 1:19 to about 120 words (R2) |
| 1:65-67, 1:71-75 | wood off English Lane, Laurel Park shore | SCENE | "the Lane", "far end of the Lane shore": Flat Rock (R3) |
| 2:57 | "stone fronts of Laurel Park" | DESCRIBED | "the far shore" (R4) |
| 2:67 | English Rock village and coffee house | DESCRIBED | cut to the cliff and the sound (R4) |
| 4:17 | school on the Laurel Park shore; the Park's wall | SCENE (daily), DESCRIBED | school at the edge of Flat Rock Village; the wall becomes a bluff or is cut (R5) |
| 4:11, 7:27, 5:7, 10:49 | the Park's stone fronts, smoke | DESCRIBED | trim to the far shore; keep 10:49 only (R4) |
| 6:29 | the Red Bricks, Park end, English Rock | DESCRIBED | recast from the Flat Rock end (R7) |
| 7:15-17 | gallery at English Rock | SCENE | gallery over the Village landing (R8) |
| 7:37-39 | Limerock house from the school boat | SCENE-ish | launch on the monthly errand; Lettie aboard (R8) |
| 8:11 | Park chairs on the Plantation Walk shore | DESCRIBED | "Flat Rock took its chairs... along our whole reach" (R9) |
| 11:15, 11:27 | the Board's house by the school | MENTIONED | stays in Flat Rock with the school; CANON? (R5) |
| 1:15 | her home city | DESCRIBED | decision for Chazz (R13) |

**Open decisions for Chazz** (nothing is applied):
1. Reading A or B of "never say the name" (section header).
2. Tuxedo: the two platform scenes as named exceptions (recommended), or the whole book in Flat Rock (R2).
3. Arrival-day Limerock: the uncle's-drawings errand (recommended) or pass the mouth and move the first sight to ch 6 (R1).
4. The school's new place and the Board's house (R5); the Flat Rock "Lane" as a bare name (R3); the Flat Rock gallery (R8).
5. Her home city's paragraph at 1:15 (R13).
6. Whether the Manor may be passed, in a clause, on the Step trips, or stays strictly at two discussions (section 3).
