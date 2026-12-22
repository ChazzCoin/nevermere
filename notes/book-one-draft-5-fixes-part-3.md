# Book 1 Draft 5, Part 3 fixer log

Applied (old -> new, abbreviated). Scripted exact-match replacements, each asserted once.

Seams
- 02:61 "It's an inboard," -> "His boat's an inboard,"
- 02:84 verified contradiction with 02:114 -> "everyone watches for the splash"
- 11:47 dropped duplicate label "*The dining room.* The Royals." and its rule (Royals is introduced in Part 2 ep 24; the 51 label now carries the list)
- 11:45 NOTHING RESTORABLE in either pass log (no refusal scene was ever cut; the callbacks 13:65, 19:33, 19:39 pointed at a scene that never existed in Part 3). Added one new line after Pete's "Good. Means she'd've been here.": "He held out another, butt first. I said no. He laid it on the blanket and went back to loading." Lead: this is new prose, not a restore; revert it and recast 13:65/19:33/19:39 if preferred. Dec 17 is Tuesday, so 19:39 "mother's house on Tuesday" holds.
- 11:78 "The Captive Mind," -> "The Machine," (Captive Mind is the Machine's house; "your younger members" is the Machine)
- 17:99 "She's out back" -> "Kennedy's out back"
- 17:79 dropped hanging "Then" (no later book quotes it)
- 17:77 coordination -> "...the girl was here. She is in the ground, and I wanted to drag her out of it..."
- 19:17 "Oasii was in my boat. He got into a Pinker hull beside me with" -> "Oasii was in the next boat, a Pinker hull beside mine, with"; "across the boat" -> "across the water"
- 19:27 "where I taught her to dive" -> "where Sophie taught me to stay under". Part 1 ep 10:164 says she taught him to stay under longer; nothing says he taught anyone to dive.
- 20:13 "old man's" -> "my great-grandfather's"; 20:15 "my great-grandfather hung" -> "he hung" (avoid repeat)
- 21:111 -> "Oasii said" (Juztin's Godrick line precedes; Oasii is the Godrick)
- 21:148 -> "That night the boy on the floor went over the dam." (grounding; no log line fit)
- 23:15 -> "The Board buried three on a Friday, with the Walk on Saturday,"
- 23:21 "She was in my boat" -> "Sophie was in my boat"
- 26:27 "She gave it the half-beat" -> "Sophie gave it ..."
- 26:21 recast, fact kept (ruling 167): "...the dark house that is the Captive Mind. The slope still keeps the name of the man whose house it was; the Machine kept the house."
- 27:308 -> "She had said *tomorrow* the day before, on the Fairway" (26:87 "Tomorrow.")
- 28:46 "whatever the four words were" -> "whatever the theme was"; "sat at a table" -> "stood at my rail" (24:27 over my rail, with a mug)
- 28:99 label "Sunset Arrival." -> "The sunset." (not a pure cut: the next paragraph "What I had seen seventeen times" would dangle). Not quoted in Books 2-4.
- 29:20 count -> "One girl had come into that house in a month, Rachel, by the boathouse steps." (only Rachel on the 14th is verifiable, Part 2 ep 28; no second girl found in Parts 1-3)
- 29:127 "he gave me" -> "the old man gave me"
- 29:130-133 definition cut to "Once, and then put away. The door opened on Alignment." Not quoted in Books 2-4 (grepped "two people are", "It is not a thing you have", "The wall reads it").
- 30:19 "put her under it" -> "put someone under it" (23:176 "I was wrong by one" never names who he feared)
- 30:29 "the priest back at it" -> "back at it". No priest anywhere in Parts 1-3 or the logs. LEAD: check this reads right; Pete is the fire-keeper from ep 2.

Voice
- 03:122 "for a week" -> "ever since"
- 13:9 cut to "The boats, fast and in pieces."
- 17:13 cut the "eighteenth is the day..." clause
- 20:84 cut "I am giving what I saw and nothing I did not, and" (sentence now opens "What I saw was his hat on the floor")
- 30:78 ends at "In Simone's voice."
- 30:221 -> "The twenty-second, the twenty-two days, and the last page of them."
- 27:351 "I think I wanted" -> "I wanted". Other 27 shape caps (the way, the thing, the only) are in Sophie's dialogue or quoted lines: left. Remaining OVER "I think" (1) is dialogue.
- 29:231 "the one room in the world" -> "the room" (apposition would have pushed "the only" over cap)
- 29:178 "the way I learned the humming" -> "as I learned the humming"
- 08:25 "six sentences stayed" -> "a few sentences stayed" (about four shown)
- 08:161 "a boat taking you off a dock" -> "a hull coming hard into a slip" (08:108 kept)
- 08:190 -> "Nothing else in this notebook have I decided instead of recorded"

Grammar
- Leading spaces removed: 01:60, 10:170, 21:34, 21:179, 30:215
- 04:107 "and put her face to the window"
- 10:169 comma before "and I was *glad*"
- 13:139 "with twelve" -> "with ten behind me" (13:131-135 lists ten besides Clay: Roytoy, Tinanthony, Bruce, Eve, Huron, Matt, Kennedy, Taylor, Juztin, Pete; Rachel/Page/Sophie taken)
- 17:163 comma after "a long time"
- 21:179 "with our hands together, like two people"
- 21:187 "The dead were tomorrow. I would be on the slope." (matches other entry closers)
- 23:101 comma deleted
- 27:203 "A woman with grey hair had asked me *where is the boy* and I had told her the truth: I did not know. The boy she was asking about was the one against the pole..." (the pole is Clay's, 06:45; the modifier had put the woman against it)
- 28:64 "be with"
- 29:35 full stop after "warm now"
- 30:214 full stop after "where it was"

Declined
- 30:15 "Kennedy, stitched arm and all": wound IS set up (Part 2 ep 11:37 eleven stitches; ep 20:7). Kept.
- 30 "Paradise held, brother." untouched. Joel at 01:9, 17:11, 30:9 untouched.

Checks: tools/shapes.py on every edited file: no new OVER outside dialogue (27 only, dialogue/quoted; 29 clean after "the room" recast). tools/grammar-sweep.py: only 3 DOUBLED hits, all legitimate ("told you you", "you'd tell me" dialogue, "buttons buttons").
