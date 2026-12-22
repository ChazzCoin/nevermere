# Book 1 Draft 5, Part 2: applier log (2026-12-21)

Part 2, `manuscript/part-2-death-of-the-first-crusade/`, 23 scene files. Words are clean prose (header comments excluded). Originals backed up at /tmp/p2orig during the run (git HEAD holds them too).

## Totals

- Part words before: 39,874; after: 36,786; saved 3,088 (7.7%). Audit proposed ~31,500 (22%). Shortfall explained under Notes.
- Joel count after: 2 (p2/01 opening paragraph, line 9; p2/17 opening paragraph, line 9). Verified by grep.
- Shapes: no new OVER lines in files where the count of the construction rose. See Shapes below.
- grammar-sweep.py: clean on all 23 files after one fix (doubled word in p2/05).

## Per scene (words before -> after)

| scene | before | after |
|---|---|---|
| 01-dec-08-south-cove.md | 1712 | 1486 |
| 02-dec-08-the-red-bricks.md | 2733 | 2553 |
| 03-dec-08-the-dock.md | 2204 | 1874 |
| 05-dec-09-rabbit-island.md | 1213 | 1608 |
| 06-dec-09-the-rock-cafe.md | 888 | 11 |
| 07-dec-09-bridgewater-beach.md | 1094 | 977 |
| 08-dec-09-the-artare-suite.md | 1226 | 1186 |
| 09-dec-10-the-smith-house.md | 1502 | 1396 |
| 10-dec-10-the-dock-at-dusk.md | 1405 | 1378 |
| 11-dec-10-the-hospital.md | 2124 | 1838 |
| 13-dec-11-english-lane.md | 2129 | 1974 |
| 15-dec-11-the-door.md | 2528 | 2392 |
| 16-dec-11-the-room-over-the-canal.md | 1250 | 1161 |
| 17-dec-12-the-letter.md | 2012 | 1991 |
| 19-dec-12-the-room-behind-the-wall.md | 2529 | 2387 |
| 20-dec-12-kennedy.md | 1442 | 1360 |
| 21-dec-13-panorama-cove.md | 1762 | 1720 |
| 22-dec-13-flat-rock.md | 1368 | 1364 |
| 23-dec-13-the-front-room.md | 1631 | 1584 |
| 24-dec-13-the-telling.md | 2055 | 1972 |
| 26-dec-14-the-table-in-the-front-room.md | 2179 | 1971 |
| 27-dec-14-the-midnight-ball.md | 1498 | 1342 |
| 28-dec-14-the-door-again.md | 1390 | 1261 |
| **Part** | **39874** | **36786** |

## A. Cuts and trims (old verbatim; new where short)

### 01-dec-08-south-cove.md

- OLD: "I am not going to write Saturday night again. I wrote it, in the entry before this one, and it cost me what it cost me. You have it. I cannot carry it twice. What I will put down is the arithmetic of the hours after it, because the arithmetic is the chain and the grief is not."
  NEW: "Saturday night is in the entry before this one, and I cannot carry it twice. The hours after it I can count."
  WHY: announcing opener / narrating the narrating (kind 1)

- OLD: "You come out of the Limerock and turn south along the inside of the wall, with the thaw running down its face in a thousand small lines. I reached for the sentence I used to have for her face, going down it, and it did not come."
  NEW: "I reached for the sentence I used to have for her face, watching the thaw run down the wall in a thousand small lines, and it did not come."
  WHY: arrival route collapsed; the failed-sentence beat kept (Week 2 register)

- OLD: "I thought about Pete, standing there. I thought he had probably been here at dawn and gone again, to a boat, to an engine, to something he could take apart and put back right, and would be back by noon with grease to the elbow and a reason. I left it at that."
  NEW: "I thought about Pete. He had probably been here at dawn and gone again, to an engine, to something he could take apart and put back right. I left it at that."
  WHY: 'grease to the elbow' (1 of 3) and the Pete reasoning stacked

- OLD: "I am the President of the Machine. People come to my table, under a house in Flat Rock, and sit at the far end of the oak, and say what they came to say, and I hear them from the chair. Nobody in three years had once stood in a doorway and told me to walk. My best friend's girl did it, in her dead brother's kitchen, in front of my whole water."
  NEW: "Nobody in three years had told me to walk. My best friend's girl did it, in her dead brother's kitchen, in front of my whole water."
  WHY: Machine/President re-explained (kind 4); the line that turns kept

- OLD: "Behind me I heard Mrs. Zanaty start the spoon."
  NEW: (cut)
  WHY: closing echo that rings only the arrival; the scene ends on Ron's line

- OLD: "A thaw. You get them here in the first half of December, two or three a winter: a grey morning that comes in warm off the lake and takes the snow off everything at once,"
  NEW: "A thaw: a grey morning that comes in warm off the lake and takes the snow off everything at once,"
  WHY: explaining the weather's frequency; the picture kept

- OLD: "The Board at the Snyder house before nine. They had come to my house too, in May. They had brought a folder then too. I do not know what is in the folder. I have never known anyone who signed one to tell me."
  NEW: "They had come to my house too, in May, with a folder. I have never known anyone who signed one to tell me what was in it."
  WHY: stacked restatement of the folder

- OLD: "I tied the Fon Brun to the outside of a runabout I did not know and climbed across three boats to the dock, and when I came past her she said, not turning her head,"
  NEW: "I climbed across three boats to the dock, and when I came past her she said, not turning her head,"
  WHY: arrival mechanics

- OLD: "Women from the Park I knew by their boats and not their names, finding where everything was kept and putting it somewhere better. Mrs. Zanaty at the stove with three loaves out on the board, and the smell of yeast and the cold-mud thaw through a cracked window, the smell of the morning after that I knew from my own house."
  NEW: "Women from the Park I knew by their boats and not their names, finding where everything was kept and putting it somewhere better. Mrs. Zanaty at the stove with three loaves out on the board, yeast and the cold-mud thaw through a cracked window, the smell of the morning after that I knew from my own house."
  WHY: tightened

- OLD: "She came in dressed to go out. Boots. Her father's old brown wool coat that she has worn to every cold thing since she was fifteen. Her hair pulled back wet. Her face was the color a face goes after six hours of crying, and her eyes were dry, and they went around the kitchen once and found me."
  NEW: "She came in dressed to go out. Boots. Her father's old brown wool coat. Her hair pulled back wet. Her face was the color a face goes after six hours of crying, and her eyes were dry, and they went around the kitchen once and found me."
  WHY: costume history not needed

### 02-dec-08-the-red-bricks.md

- OLD: "I have started this entry three times tonight and turned back twice. You are not supposed"
  NEW: "You are not supposed"
  WHY: 'I have started this entry' (announcing opener)

- OLD: "The dock: granite. The balcony: granite. The school, the stadium, the Trust's first house, the steps down into the quarry, the dam my girl tied up at when we were fourteen. Grey with the black fleck in it, cut and laid and left, so that if you were dropped into the Park blind and put your hand on the first made thing you touched, you would know where you were by the stone."
  NEW: "The dock, the school, the stadium, the steps down into the quarry, the dam my girl tied up at when we were fourteen. Grey with the black fleck in it, cut and laid and left, so that if you were dropped into the Park blind you would know where you were by the stone."
  WHY: list of places trimmed to four plus the dam (the dam is needed for the Bricks' start)

- OLD: "I took her there in the Fon Brun from South Cove, because the rule about the dinghy is the rule, and we did not speak in the boat. She stood in the cabin doorway where everyone stands and looked at the wall going by on the port hand with the thaw running down it, and I looked at the water, and the fog had come up another foot and the Park was a grey room with no ceiling."
  NEW: "I took her there in the Fon Brun, and we did not speak in the boat. The fog had come up another foot and the Park was a grey room with no ceiling."
  WHY: boat ride recap (audit: 'I took her there in')

- OLD: "I put my nose to it once. I stood in the middle of the hole in the wall with my palm flat on the stone and my face an inch from it and I breathed in."
  NEW: "In the middle of the hole I put my palm flat on the stone and my face an inch from it and I breathed in."
  WHY: tightened (smelling check kept)

- OLD: "Park Walk is the Park's festival, a major day on the water's calendar, and it was two weeks off. The Junior Board plans the theme for it. I knew the Junior Board. I had known it since I was fourteen, as she said."
  NEW: (cut)
  WHY: explaining what the Park Walk committee is after Rachel's line already says it (audit: 'Park Walk is the Park's')

- OLD: "I nodded. That is not allowed, and I did it, and she did not stop me. Pete does know her. I thought, *he'll be at the dock tonight with grease to the elbow*, and I kept walking."
  NEW: "I nodded. That is not allowed, and I did it, and she did not stop me. Pete does know her. I kept walking."
  WHY: 'grease to the elbow' (2 of 3)

- OLD: "We walked back. The Bricks only run one way. Going back up them you are two people on a path, and that is the mercy of them. She went ahead of me on the stair with her arms crossed, and I came behind, not counting. We went through the hole without speaking and came out at the landing, and the fog had begun, at last, to lift off the water in long pieces like a sheet being taken off furniture. I ran her home to South Cove. Eleven boats had become fourteen. She"
  NEW: "Going back up the stair we were two people on a path, and that is the mercy of the Bricks. She went ahead of me with her arms crossed, and I came behind, not counting. At the landing the fog had begun, at last, to lift off the water in long pieces like a sheet being taken off furniture. I ran her home to South Cove. Eleven boats had become fourteen. She"
  WHY: 'We walked back' announcing; the through-the-hole return recapped (audit)

- OLD: "A hundred feet of dark with her brother dead and the whole of what she had come to say in her, and she walked it in silence, because the Bricks inside the hole are something else, and she knew the difference, the knowing that keeps you quiet in a church. We came out"
  NEW: "A hundred feet of dark with her brother dead and the whole of what she had come to say in her, and she walked it in silence, the knowing that keeps you quiet in a church. We came out"
  WHY: explained why she was silent in the hole

- OLD: "The bricks under the pines were almost dry. Herringbone, laid tight, every one of them the same red, and I was counting them, by tens from the first one."
  NEW: "The bricks under the pines were almost dry, every one of them the same red, and I was counting them, by tens from the first one."
  WHY: tightened (counting kept)

### 03-dec-08-the-dock.md

- OLD: "The thaw went out of the day at about four. The wind turned and came down off the mountains and the whole Park went hard in an hour. The drip stopped. The fog went off the water all at once, and the canal, which had come up an inch and gone brown, went black and still and lay there like it had been poured. By dusk"
  NEW: "The thaw went out of the day at about four. The wind came down off the mountains and the whole Park went hard in an hour, and the canal went black and still and lay there like it had been poured. By dusk"
  WHY: weather beat stacked three ways (audit: 'The thaw went out of')

- OLD: "We did not tell the legend. The first Sunday had been the legend, and Pete planting himself to lay it down like tile. There was none of that now. The fire went up and the four of us were around it and the talk, when there was talk, was the kind you make in a room where something very large has just left."
  NEW: "The talk, when there was talk, was the kind you make in a room where something very large has just left."
  WHY: 'We did not tell the legend' (recap of the first Sunday)

- OLD: "I did not know. Seventeen years on this water without knowing where it put its dead, and I found out at my own fire on the eighth that Matt Smith did not know either, and that he had assumed the President of the Machine would."
  NEW: "I did not know. Seventeen years on this water without knowing where it put its dead, and Matt Smith had assumed the President of the Machine would."
  WHY: tightened

- OLD: "Rachel walked, round the bench and round again, inside the ring of the light, arms crossed, and every time she came round to the canal side she looked out at the mouth of our water. She was doing what Ron had been doing on her dock that morning: listening to the water for a boat. I sat with my hands out to the fire and looked at the coals."
  NEW: "Rachel walked the ring of the light, arms crossed, and every time she came round to the canal side she looked out at the mouth of our water, listening for a boat as Ron had on her dock that morning."
  WHY: 'Rachel walked, round the bench' trimmed to one sentence; coals line cut

- OLD: "I heard it. You cannot not hear a boat on glass water on a still night. I heard her come down"
  NEW: "I heard her come down"
  WHY: explaining the shown thing

- OLD: "She was calm. She sat against my side with her hood up and looked at the fire and at the people around it, each of them for a moment, her look, a beat too long, and she drank from the thermos lid and was warm and present and said almost nothing, and the dock was better for her being on it, and everybody on it knew that, and nobody said so. I did not read her. I had been handed that morning, by a girl I have known since the seventh grade, two miles of reasons to look at the woman beside me, and I sat at my own fire and looked at the fire."
  NEW: "She sat against my side with her hood up and looked at the people around the fire, each of them a beat too long, and drank from the thermos lid and said almost nothing, and the dock was better for her being on it, and nobody said so. I did not read her. I had been handed that morning two miles of reasons to look at the woman beside me, and I sat at my own fire and looked at the fire."
  WHY: 'She was calm.' announces what the next sentence shows

- OLD: "Rachel asked Matt to take her home at seven. She did not ask me. Kennedy stood up, and the three of them went down to Matt's boat, and Rachel went last, and at the edge of the dock she turned"
  NEW: "Rachel asked Matt to take her home at seven, not me. At the edge of the dock she turned"
  WHY: roster of departure

- OLD: "She did not say *not tonight*. The first Sunday she had said it, in the channel. She did not say it on the eighth. She sat against me"
  NEW: "She did not say *not tonight*, as she had the first Sunday, in the channel. She sat against me"
  WHY: 'She did not say not tonight' said twice

- OLD: "the bag up by the strap with the papers in it that I had not opened and set it"
  NEW: "the bag up by the strap and set it"
  WHY: papers already placed at line 9

- OLD: "I had been gone from the house from nine until past noon and she had not asked, on the dock or on the stairs or in the room, where I had been, and now she asked"
  NEW: "I had been gone from nine until past noon and she had not asked where, and now she asked"
  WHY: tightened

- OLD: "I had watched nine people go still at the word that morning and I lay in my own bed beside the person on the water the word had been about and kept it from her. If I had said"
  NEW: "If I had said"
  WHY: recap of the kitchen scene

- OLD: "The dock rearranged itself. Not the people. The *dock*. I know how that sounds. The fire drew better; it had been sulking in the wet wood and it stood up when she came up the granite. Matt's shoulders came down off his ears. Kennedy put the lid back on the tin, as though company had come and the room should be straight. And the whole cold day, the cove with its eleven boats and its dead boy, seemed for the length of a breath to have been waiting for exactly this, for her to come up the granite with a thermos, so that it could be a Sunday night again and not the morning after, and I was going to tell you that is what she does to a place, I had the sentence —"
  WHY: tightened the interrupted run (kept: it is the Week 2 register)

- OLD: "She went past me, past the fire, past Matt and Kennedy, to where Rachel was standing still on the canal side with her arms crossed, and she put the thermos down on the bench, and she put both hands on Rachel's arms above the elbows, the hold for a person who might fall or might swing, and she said"
  NEW: "She went past me and the fire to where Rachel stood on the canal side with her arms crossed, and put the thermos on the bench, and put both hands on Rachel's arms above the elbows, the hold for a person who might fall or might swing, and said"
  WHY: roster and mechanics of crossing the dock

- OLD: "Rachel stood it. She did not uncross her arms and she did not step back and she did not hit her, and she looked Lamar in the face from six inches for the length of a breath with the fire on the side of both of them, and then she said, in a voice I have never heard Rachel Snyder use before or since:"
  NEW: "Rachel stood it. She did not uncross her arms or step back or hit her. She looked Lamar in the face from six inches for the length of a breath, and then she said, in a voice I have never heard Rachel Snyder use before or since:"
  WHY: tightened

- OLD: "She came round the fire to me and sat down against my side, and opened it, and the smell came up, chicory, from behind my mother's flour, in my mother's thermos, so she had been in my house that day after all, at some hour I had not been. She poured"
  NEW: "She came round the fire and sat down against my side and opened it, and the smell came up, chicory, from behind my mother's flour, in my mother's thermos, so she had been in my house that day after all, at some hour I had not been. She poured"
  WHY: tightened

- OLD: "We came up the stairs in the dark as we always came up them, her one at a time and me two, so that I caught her at the landing, and at the fork at the top we went left. I did not look right. She did not look right. If her head turned toward the other hall by a quarter inch in the dark I did not see it, because I was not looking."
  NEW: "We came up the stairs in the dark, her one at a time and me two, so that I caught her at the landing, and at the fork we went left. I did not look right. If her head turned toward the other hall by a quarter inch I did not see it, because I was not looking."
  WHY: left/right hall beat said twice; one kept

- OLD: "Matt's boat came first, a little after five, out of the dark of the Limerock with no running light because Matt does not believe in them."
  NEW: "Matt's boat came first, a little after five, out of the dark of the Limerock with no running light because Matt does not believe in them."
  WHY: noop

### 05-dec-09-rabbit-island.md

- OLD: "I did not argue. A boy was dead a day and a half and his sister had walked me two miles on red brick the morning before and laid her whole case down and I had given her nothing, and the next morning, in the dark, the girl the case was about said *we're not going* and I got up and went. I went, and I was glad to go."
  NEW: "I did not argue. A boy was dead a day and a half and his sister had walked me two miles on red brick and laid her whole case down and I had given her nothing, and now the girl the case was about said *we're not going* and I got up and went. I was glad to go."
  WHY: tightened

- OLD: "I took the Fon Brun down in her hull, a foot off the water with the running light only, under the Board's curfew, with the lake black. We went out the mouth of our water low and dark and turned down the Limerock under the bare willows, and she stood in the cabin doorway with a mug, where she stands, and we ran the whole lake in the dark and did not pass a single boat, with the stars going out one at a time ahead of us where the sky was starting."
  NEW: "We went out the mouth of our water low and dark, the Fon Brun a foot off the water with the running light only, under the Board's curfew, and down the Limerock under the bare willows. She stood in the cabin doorway with a mug, where she stands, and we did not pass a single boat, with the stars going out one at a time ahead of us where the sky was starting."
  WHY: 'I took the Fon Brun down' arrival; two facts about the boat said twice

- OLD: "a hump of rock and pine about the size of our stadium with one dock and one building on it, and the building is the breakfast place, and the breakfast place has no name."
  NEW: "a hump of rock and pine with one dock and one building on it, and the building is the breakfast place, and the breakfast place has no name."
  WHY: size comparison not used

- OLD: "The light was on. It is on at five. It has been on at five every morning I have ever come to it, in any season, and it was on at five on the ninth of December with a curfew on the water and nobody on the lake, one yellow window on a black island, for whoever came."
  NEW: "The light was on. It has been on at five every morning I have ever come to it, in any season, and it was on on the ninth of December with a curfew on the water, one yellow window on a black island, for whoever came."
  WHY: tightened

- OLD: "I did not notice it on the dock. On Tuesday I had counted four places where she stopped short of the end of one. *Before. Eighteen. Some experience. I am.* On Monday, from half past four in the morning until she slept, she did not stop short once, not until the last door of the day."
  NEW: "I did not notice it on the dock. On Tuesday I had counted four places where she stopped short of the end of one. *Before. Eighteen. Some experience. I am.* On Monday, from half past four until she slept, she did not stop short once, not until the last door of the day."
  WHY: tightened

### 07-dec-09-bridgewater-beach.md

- OLD: "and I had it in my chest the whole way over on Monday afternoon. Bridgewater has a beach, which none of the seven has, because the seven are stone to the waterline and Bridgewater, alone on this lake, is sand: a long low curve of it on the west shore, pale sand and dune grass gone the color of rope and a wooden walk down over the dunes to the water, and nothing else. If you build a lake, you build its edges. You decide where the water stops and you put stone there to make it stop. The shore on this water that a lake made on its own is not ours. Bridgewater is the edge nobody built."
  NEW: "and I had it in my chest the whole way over. Bridgewater has a beach, which none of the seven has, because the seven are stone to the waterline and Bridgewater, alone on this lake, is sand: pale sand and dune grass gone the color of rope and a wooden walk down over the dunes to the water, and nothing else. Bridgewater is the edge nobody built."
  WHY: 'If you build a lake' run: the argument said once by the last sentence (kind 6)

- OLD: "We tied at the Bridgewater dock a little after four, where a boy I did not know looked at the Fon Brun and then at me and went back inside, and we walked down over the dunes with the wind"
  NEW: "We tied at the Bridgewater dock a little after four and walked down over the dunes with the wind"
  WHY: arrival detail

- OLD: "The lake took the light. Not reflected it. *Took* it. I know the difference between a surface giving a thing back and a surface keeping it, and the lake on Monday at sundown kept it. The sun went down behind us"
  NEW: "The lake took the light. Not reflected it: *took* it. The sun went down behind us"
  WHY: explaining the shown thing

- OLD: ""You're doing it," I said. "You're looking at it like it owes you money." She did not laugh, and she did not stop looking."
  NEW: ""You're looking at it like it owes you money," I said. She did not laugh, and she did not stop looking."
  WHY: 'You're doing it' lead-in (kind 5)

### 08-dec-09-the-artare-suite.md

- OLD: "We call it the drive-in. Nobody has ever driven to it. There has never been a car on this water, and the drive-in is a screen on tall posts at the back of a shallow lagoon, and you bring your boat in and tie to one of forty mooring buoys, and cut your engine, and sit in the dark with the sound coming out of a horn on the post in front of you."
  NEW: "Nobody has ever driven to it. It is a screen on tall posts at the back of a shallow lagoon, and you tie to one of forty mooring buoys and cut your engine and sit in the dark with the sound coming out of a horn on the post in front of you."
  WHY: 'We call it the drive-in' explaining a name the reader has

- OLD: "A chair."
  NEW: (cut)
  WHY: room inventory item (the rest of the inventory restored, see next entry)

### 09-dec-10-the-smith-house.md

- OLD: "I was in the east room. I had never woken in the east room. The light comes straight in off the open lake on that side and there is nothing to close against it, and I came up out of the first real sleep I had had since Saturday into a room full of light with a weight on my chest that was not her head."
  NEW: "I was in the east room. I had never woken in the east room. The light comes straight in off the open lake on that side, and I came up out of the first real sleep I had had since Saturday into a room full of light with a weight on my chest that was not her head."
  WHY: tightened

- OLD: "For about the length of a breath I had forgotten I had put it on, and then I had my hand flat on it through my shirt and I remembered the whole of Monday at once, and the boat was at my dock, and she was already up."
  NEW: "For the length of a breath I had forgotten I had put it on, and then I had my hand flat on it through my shirt and I remembered the whole of Monday at once, and the boat was at my dock, and she was already up."
  WHY: tightened

- OLD: "Ten past seven on the tenth of December. He was in the fleece and the shorts he had worn to my fire on Sunday, and this was the morning the joke had been for. His boat was tied to my dock by one line with the engine still running, which Matt does not do, and he was standing at the top of my bank with his bald head bare and the breath going up off it in the cold, and he was not shivering. Frost thick on the grass and a boy in shorts on it, with his arms at his sides and his hands open, looking at my door."
  WHY: tightened

- OLD: "We went to the Smith house in the Fon Brun, and Lamar drove, with Matt beside her in the cabin doorway, and I sat in the stern, because there was nothing to do and she knew that before I did. The Smith house is a big square stone house on the Limerock, north, past the school water, with a dock that holds six, and that morning it held the Board's grey launch, two Pinker boats and a medical launch with its light off, and Page Pinker on the end piling with her back to the house. The second dead house I had come to in three days, and the Pinkers were at both."
  WHY: 'The Smith house is a big' description trimmed

- OLD: "They came through the morning as the Park comes to anything, one boat at a time. Kennedy first, at eight, with her hair dry for once and not in her mouth, who went straight to Matt and put both arms around his middle. Fake, in a borrowed boat, having lost his own keys again or still, who hugged Matt the whole length of him and then stood four inches from Matt's face for the rest of the morning, which Matt let him do. Whitney and Ron with a loaf of Mrs. Zanaty's bread in a cloth, and Ron out on the dock beside Page, earphones in, nothing in them. Rachel last, at ten, with her arms crossed and her father's brown wool coat on, who did not look at me and did not look at Lamar, and went to Matt, and held him. Her own dead was three days old and still wherever they take everybody, and she came to the Smith house and held Matt Smith. Eight of us, then, by ten in the morning, in a dead woman's front room with the lake in the windows and her husband looking at it. I have just written *eight of us*. I wrote it with the hand of the boy in the room, who counted the people in front of him because he counts things. Eight. Clay, Lamar, Matt, Kennedy, Fake, Whitney, Ron, Rachel. It is correct. I am going to leave the number where it is."
  WHY: 'I have just written eight of us' (kind 6: explaining the shown count) and 'I am going to leave the number'; the roster sentence kept, the lever-5 line 'Eight of us, then' already lands

### 10-dec-10-the-dock-at-dusk.md

- OLD: "The grey had never lifted all day. The lake was the color of the sky and the sky was the color of nothing, so that the water did not reflect anything because there was nothing to reflect, and the Limerock lay flat and pale between the banks like a thing waiting."
  NEW: "The grey had never lifted. The lake was the color of the sky and the sky was the color of nothing, and the Limerock lay flat and pale between the banks like a thing waiting."
  WHY: tightened (audit: 'The grey had never lifted')

- OLD: "Nothing more than that was happening. Eight people who had sat in a front room for seven hours were going down a dock to their boats in the last of the light, as people do, in a loose line, with the Pinkers at the top of the bank and Page on her piling and the Board launch gone and the medical launch gone and the sheet gone with it."
  NEW: "Eight people who had sat in a front room for seven hours were going down a dock to their boats in the last of the light, in a loose line, with the Pinkers at the top of the bank and Page on her piling and the Board launch gone and the medical launch gone and the sheet gone with it."
  WHY: 'Nothing more than that was happening' (announces the calm)

- OLD: "I was ten feet back. Lamar was beside me. Rachel was behind us. Whitney and Ron were at the Zanaty boat."
  NEW: "I was ten feet back, Lamar beside me, Rachel behind us. Whitney and Ron were at the Zanaty boat."
  WHY: tightened

### 11-dec-10-the-hospital.md

- OLD: "In seventeen years on this water I had never once been inside the hospital. My parents did not go there. I had passed it a hundred times in a boat and it had been, to me, what the Board is to most people: a grey thing on the shore that handles what you would rather not. A long low building with its feet in the lake, a corridor the length of our dock three times over lit the color of skimmed milk,"
  NEW: "I had never once been inside the hospital. My parents did not go there. I had passed it a hundred times in a boat, a grey thing on the shore that handles what you would rather not: a long low building with its feet in the lake, a corridor the length of our dock three times over lit the color of skimmed milk,"
  WHY: 'In seventeen years on this' opener; establishing senses kept

- OLD: "Mar washed Fake off me herself, finger by finger, as my mother washed clay off me when I was small, and did not say anything, and I watched her do it. I counted. I sat with my hands in warm water and counted the things she had done since ten past seven that morning that none of the rest of us would have known how to do, and I got to eleven before she turned the water off, and I put the number in the column under *where did she learn it*."
  NEW: "Mar washed Fake off me herself, finger by finger, as my mother washed clay off me when I was small, and did not say anything. I counted. I sat with my hands in warm water and counted the things she had done since ten past seven that morning that none of the rest of us would have known how to do, and I got to eleven before she turned the water off."
  WHY: tightened; the Lamar-column pointer ('the column under where did she learn it') is the column recap (kind 3)

- OLD: "Her parents were coming through the doors. Kennedy Votolato had said on my dock, every Sunday I had known her, that she had to be home before her parents noticed she was gone, and her parents came through the hospital doors with their coats open and their faces undone. Her father stopped a yard short and looked at the sling, and then at me, and gave me the nod he had given me across the Board's table on Thursday. He did not ask what had happened. He did not ask who. He put his hand"
  WHY: tightened

- OLD: "*Unprecedented.* I had heard that word before he said it. On Saturday night, from Mr. Fisher over Arcadia on the boathouse floor. And before that, from a girl on a rock porch with a blanket around her, who had told me the Board would bring the train in and hold the Ball as a point and then, when somebody our age died, say *unprecedented*, and that it would not be that either. What I felt was not vindication and not fear. I wanted her there, Sophie, on the spot, with the blanket, for about the length of a breath, so that she could hear him say it."
  WHY: explaining what he felt (kind 6)

- OLD: "she stopped in front of me and Lamar and Matt and Whitney and Ron and she said:"
  NEW: "she stopped in front of the bench and said:"
  WHY: roster

- OLD: "It was fast, and it is the part of the night where I was any use. I sent Whitney and Ron"
  NEW: "I sent Whitney and Ron"
  WHY: 'It was fast, and it is' (self-assessment)

### 13-dec-11-english-lane.md

- OLD: "Cherokee Bend is a bend of the Park water on the Limerock side, south of the school, where the bank comes down easy to a stone landing somebody built before the Board was the Board, and the Park's young have gathered since before any of us, for no reason anyone wrote down."
  NEW: "Cherokee Bend is a stone landing on the Limerock side, south of the school, built before the Board was the Board, where the Park's young have gathered since before any of us, for no reason anyone wrote down."
  WHY: 'Cherokee Bend is a bend' trimmed; the place is first-introduced here so the sense lines stay

- OLD: "The five of us, because the five of us are the day. Matt on the wall"
  NEW: "Matt on the wall"
  WHY: announcing roster

- OLD: "moving along the wall with the last of it, a hand on the back of a neck here and a shoulder there. That is what she did."
  NEW: "moving along the wall with the last of it, a hand on the back of a neck here and a shoulder there."
  WHY: gloss on the gesture

- OLD: "Lamar was not there, and nobody asked. On the eighth Rachel had asked. On the eleventh, forty people who had all seen her drive the Fon Brun to a dead woman's house the day before did not ask me where she was, and nobody asked, and I noticed that I was glad."
  NEW: "Lamar was not there, and nobody asked. Forty people who had all seen her drive the Fon Brun to a dead woman's house the day before did not ask me where she was, and I noticed that I was glad."
  WHY: stacked 'nobody asked'

- OLD: "Whitney's idea. I have heard it told three ways since and in two of them it was mine. Coming up on four"
  NEW: "Coming up on four"
  WHY: 'Whitney's idea. I have heard' (aside)

- OLD: "English Lane at dusk, in the cold, the stone worn to a shine in the middle, the mountain on one side with its doors and the lights behind the doors, every light a kitchen, onions and woodsmoke and the cold mineral smell the stone gives off in December. It was the same as the Tuesday. The street did not know."
  NEW: "English Lane at dusk, the mountain on one side with its doors and the lights behind the doors, every light a kitchen, onions and woodsmoke and the cold mineral smell the stone gives off in December. The street did not know."
  WHY: 'English Lane at dusk, in': second establishing of the Lane in three days; one sentence cut

- OLD: "She had put a coat on Matt because he had not thought to. She had made coffee for forty people out of borrowed thermoses. She had been moving along a wall with a hand on the back of people's necks. This is the last day of her"
  NEW: "This is the last day of her"
  WHY: recap of what the reader just saw (kind 3)

### 15-dec-11-the-door.md

- OLD: "It was Wednesday. The table is Wednesday, and it was the room in Nevermere where I knew what I was for. I did not know what I was for on English Lane. I went to the table to be the chair."
  NEW: "It was Wednesday, and the table was the room in Nevermere where I knew what I was for. I did not know what I was for on English Lane. I went to be the chair."
  WHY: tightened

- OLD: "The walk down was the same walk as the second, cut block, then the mountain itself, cold, and then, at the place I had marked on the second, warm. Eleven of us with lanterns: Evan, Shin, Graham, the four freshmen who found it, two more who had come down since, me, and at the back, because I had turned at the top of the stairs and said *you can come or you can sit in the kitchen*, Dev Lavoie in her dead boy's sister's coat. I took her down against my own word on the second, *not to a girl*, because I did not want her alone in a kitchen on the night she had said *only Clay* to me. I thought: *she comes.* The voice that arrives early."
  WHY: 'The walk down was the same' (repeats the second); 'the voice that arrives early' (1 of 4; the glossed use at 'Five hours before' stays)

- OLD: "if I had been down here nine nights with a stethoscope instead of on Rabbit Island and in the Rock Cafe and at a drive-in with no drive, I would have chalked it too."
  NEW: "if I had been down here nine nights with a stethoscope instead of out on the lake with her, I would have chalked it too."
  WHY: the nine places listed again (kind 4)

- OLD: "Five hours before, with my hand inside him, Ron Zanaty had told me he had been with *them* since the summer. A boy I had known since the first grade and a girl I had known since the dam, and in one night two people had told me what they were, and I did the same thing with both."
  NEW: "In one night two people had told me what they were, a boy I had known since the first grade and a girl I had known since the dam, and I did the same thing with both."
  WHY: 'Five hours before, with my hand inside him' (recap of Ron, kind 3)

### 16-dec-11-the-room-over-the-canal.md

- OLD: "We came up the Limerock at eleven with no light, the Pinkers' launch behind us, and the Park had men on every dock I passed and not one of them stopped us. The empty place at my dock where her boat had been was the same as it had been in my socks. There was a light in the kitchen."
  NEW: "The place at my dock where her boat had been was empty, as it had been in my socks, and there was a light in the kitchen."
  WHY: 'We came up the Limerock' arrival (audit)

- OLD: "I went through the places I knew to look for Lamar Artare, in a row, as I have everything: the dam; the hill; the Step; Rabbit Island; the back booth at the Rock Cafe; the ninth place with no drive. And I understood, with my coat on, that every one of them was a place she had taken *me*."
  NEW: "I went through the places I knew to look for Lamar Artare, in a row, as I have everything, and understood, with my coat on, that every one of them was a place she had taken *me*."
  WHY: the places listed again (kind 4)

- OLD: ""She left here." Rachel said it quietly. It was the cruelest thing anyone said to me in December and she said it quietly, with her hands around a cold cup. "At a quarter"
  NEW: ""She left here." Quietly. It was the cruelest thing anyone said to me in December. "At a quarter"
  WHY: lever 6: let the dialogue carry

- OLD: "Not the column of her small sentences, which I had kept as you keep a girl's letters. What I do to rooms and tables and dead men."
  NEW: "What I do to rooms and tables and dead men."
  WHY: 'Not the column of her small sentences' lead-in (audit)

### 19-dec-12-the-room-behind-the-wall.md

- OLD: "Three hundred boats, Rachel said, tied off each other three and four deep across the whole width of the school water, every running light on the lake lit at noon, and I understood"
  NEW: "Three hundred boats, tied off each other three and four deep across the whole width of the school water, and I understood"
  WHY: 'Three hundred boats, Rachel said' run halved

- OLD: "A man had lived on this water my whole life and died on it the day before and I could not have told you what he looked like. A name read aloud over my head that I had not known belonged to anyone until it belonged to a dead man. I am leaving"
  NEW: "A man had lived on this water my whole life and died on it the day before and I could not have told you what he looked like. I am leaving"
  WHY: two sentences saying the same (a name nobody knew)

- OLD: "AURTHUR. CANOVA. FISHER. LASWELL. LEE. MART. SMITH. SNYDER. STONE. TAYLOR. VOTOLATO. WITTLE. ZANATY. Every family"
  NEW: "AURTHUR. CANOVA. FISHER. On down the alphabet to ZANATY. Every family"
  WHY: box list cut to three names plus the end (audit)

- OLD: "Every other box I opened that afternoon was years deep, the paper going yellow at the back. Whitney Taylor's family had its box like the others, and then Whitney's own folder inside it, and Whitney's folder had one sheet in it,"
  NEW: "Every other box was years deep, the paper going yellow at the back. The Taylors had their box like the others, and Whitney's own folder inside it, and Whitney's folder had one sheet in it,"
  WHY: tightened

- OLD: "A boy of fifteen had put it in my hand at the Captive Mind, with the name on the tab in a hand I know and have never seen attached to a wrist. The one name this house"
  NEW: "The one name this house"
  WHY: recap of how the folder came to him (kind 3)

- OLD: "and the name came up in me as the voice comes, early, and I left it unwritten."
  NEW: "and the name came up in me and I left it unwritten."
  WHY: 'the voice that arrives early' variant (kind 5)

- OLD: "Pete's legend at my fire on the first, of the man who built this water and could not leave it; a stranger on a deck saying the name to the water four times; and my father's sheet about someone who did not exist on paper and let himself be seen. I believed on the twelfth"
  NEW: "I believed on the twelfth"
  WHY: 'Pete's legend at my fire' recap of three earlier beats (kind 3)

- OLD: "My parents had the lake in a room, a little further each year, because somebody before them had, and nobody had written down why. It went under *why this house*."
  NEW: "It went under *why this house*."
  WHY: 'My parents had the lake' (explains the shown ledgers)

### 20-dec-12-kennedy.md

- OLD: "The Fon Brun, low, with the running light on because the Board had said *with lights*, Kennedy in the stern under my coat with her hood up, Page in the Pinkers' launch a hundred yards back, not asked, not refused. We tied up on the far side of the canal from the Votolato dock under a willow and sat. At a quarter to seven his kitchen light went off and his dock light came on and Mr. Votolato came down his own dock in a coat and got into his boat, and the Pinkerton at the foot of the dock did not check anything, and he turned up the Limerock, north, toward the school water. We followed. He went to Vestavia. He tied up at the Board's landing beside the school, and went in by the side door, and the lamps were lit in the room with the wall inlaid in the table, and he was in there two hours with Fisher and the others, and at a quarter to nine he came out, and got into his boat, and went home, and his kitchen light came on, and that was all."
  WHY: stakeout cut to three-four sentences (audit; lever 3)

- OLD: "What I kept turning over, because I was tired, was two men on this water nobody sees. *Mr. Panorama*, a card at the Board's table with a place and no chair, since before the Board was the Board. And a sheet in my father's hand about someone who did not exist on paper and had let himself be seen. I am not saying they are the same. I had spent a week putting things with the same shape side by side and not drawing the line, and at eleven o'clock on the twelfth I was done with that. I was going"
  WHY: 'What I kept turning over' tightened

### 21-dec-13-panorama-cove.md

- OLD: "Rachel came at seven, as she said she would, in her father's coat, and put the kettle on in my kitchen without asking, and said, "Well?""
  NEW: "Rachel came at seven, in her father's coat, and put the kettle on in my kitchen without asking, and said, "Well?""
  WHY: 'Rachel came at seven' tightened

- OLD: "I went down in my coat, which had come back up the Limerock at first light in Neko's boat, folded, with nothing said, and I said to the one Pinker girl"
  NEW: "I went down and said to the one Pinker girl"
  WHY: coat-return detail

- OLD: "The room, in one line. Books to the ceiling. A fire. Paper. The smell of a place where paper has been kept warm for a very long time: woodsmoke and old paper."
  NEW: "Books to the ceiling. A fire. The smell of a place where paper has been kept warm for a very long time: woodsmoke and old paper."
  WHY: 'The room, in one line' announces the line it then gives

### 22-dec-13-flat-rock.md

- OLD: "What the Fon Brun can do, my father never once told anyone, and on Friday I found out. It can run flat out with its lower hull flooded so that it sits down in the water and does not pound. It was built so that a boy could get home quiet. I used it to run a grey boat down, and my father's quiet boat caught a boat built to run."
  NEW: "What the Fon Brun can do, my father never told anyone: it can run flat out with its lower hull flooded so that it sits down in the water and does not pound. It was built so that a boy could get home quiet. I used it to run a grey boat down, and my father's quiet boat caught a boat built to run."
  WHY: 'What the Fon Brun can do' tightened

- OLD: "Her weight. Across the water, between two boats, in a grey man's hands and then in mine. I had never carried Sophie Laswell anywhere, in four years, had never once had my hands on her except to take a thing she passed me without looking, and I had her whole weight for the length of a breath, and all I have is that it was *right*,"
  NEW: "I had never carried Sophie Laswell anywhere, in four years, had never once had my hands on her except to take a thing she passed me without looking, and I had her whole weight for the length of a breath, and all I have is that it was *right*,"
  WHY: 'Her weight. Across the water' repeats line 49 (audit)

### 23-dec-13-the-front-room.md

- OLD: "Kennedy was in my kitchen, with Neko on the dock behind her looking at the water, a boy happening to pass, as Neko is for. She had seen the Fon Brun go up Panorama Cove behind a Pinker launch at nine and had put her coat on and come, and the question of how long she had been sitting in my kitchen went unasked."
  NEW: "Kennedy was in my kitchen, with Neko on the dock behind her looking at the water, a boy happening to pass, as Neko is for. She had seen the Fon Brun go up Panorama Cove behind a Pinker launch at nine and had put her coat on and come."
  WHY: tightened

- OLD: "So: the front room, the fire I had not lit in a week, lit. Sophie on my mother's couch with Rachel's brown coat still on her and a blanket over that, with her hands in her lap and the cord-marks going from red to dark, looking at the fire. Rachel on the arm of the couch with her arms crossed. Kennedy in my father's chair, which Page had carried through from the kitchen, with her hair in her mouth. Page in the door to the hall where she could see the kitchen and the stairs and the front door at once. Me standing."
  WHY: 'So: the front room, the fire' roster tightened (audit)

- OLD: "They did not let me back into the room. The hall. Juztin's hands. Rachel beside me, not crossing her arms, holding my wrist again, the same wrist. Kennedy in the kitchen door with both hands over her mouth, which I had never seen her do. Sophie, in the door of the front room, standing, with the blanket gone and Rachel's coat on her, with her back to the room and her face to me. The front door, opening and closing. Steps on the path, through the pine, which nobody uses."
  NEW: "The hall. Juztin's hands. Rachel beside me, not crossing her arms, holding my wrist again. Kennedy in the kitchen door with both hands over her mouth, which I had never seen her do. Sophie in the door of the front room, the blanket gone and Rachel's coat on her, her back to the room and her face to me. The front door, opening and closing. Steps on the path, through the pine."
  WHY: 'They did not let me back' roster of the aftermath tightened

### 24-dec-13-the-telling.md

- OLD: "The telling, not as a transcript; I could not take one. I was a boy on a stair who had just been carried out of a room. The lines I pulled out of it then and have turned over since, in the order I have them and not the order he said them, eight of them, because the voice would like to give you forty and the voice is not in charge of this page."
  NEW: "I could not take a transcript; I was a boy on a stair who had just been carried out of a room. These are the eight lines I pulled out of it then and have turned over since, in the order I have them and not the order he said them."
  WHY: 'The telling, not as a transcript' announcing opener (audit; take line trim only)

- OLD: "Sophie back on the couch, in Rachel's coat. Rachel and Kennedy in the two chairs. Page in the door. The Pinkers on the dock. Me standing where I had stood."
  NEW: "Sophie back on the couch, in Rachel's coat. Rachel and Kennedy in the two chairs. Page in the door. Me standing where I had stood."
  WHY: roster: Pinkers on the dock already established

- OLD: "and that this was going to be how it was with her. It had not always been going to be; I understand that now. She had tried the other way once, that afternoon, three words to the fire, and watched what they did to my face, and she had put that way down, as she puts things down. How long for, I did not know. I drew the line"
  NEW: "and that this was going to be how it was with her. I drew the line"
  WHY: 'She had tried the other way once' (explains the shown thing, kind 6)

### 26-dec-14-the-table-in-the-front-room.md

- OLD: "made by a girl I had carried across water the day before in a kitchen where Mar had made it for three years, and it smelled"
  NEW: "made by a girl I had carried across water the day before, and it smelled"
  WHY: tightened

- OLD: "Then I went home and called the Machine to me at ten. Why I called them to me instead of going to them is the one decision on the fourteenth that I made like the President and not like a boy. The Captive Mind"
  NEW: "Then I called the Machine to me instead of going to them, the one decision on the fourteenth that I made like the President and not like a boy. The Captive Mind"
  WHY: 'Then I went home and called' (arrival)

- OLD: "Evan Stone. Graham Canova. Ben Lee. Shin Fisher with a ring of keys on his belt I had never seen him wear. Matt Aurthur. Five chairs, and the sixth was mine. The table had not got smaller. It had moved. Huron, standing, by the window where the old man's partner had stood the night before. And two boys I had met once, in the Tech Room at the Captive Mind, across a bench covered in wire: Kango and Kongo, Valley Hill, twins, in the same coat in two sizes, standing in the door to the hall because the Abyss has never once stood at a table. On the couch, under the folded blanket, Sophie Laswell, who had not been asked to leave the room and had not offered to. Rachel and Kennedy in the kitchen door. Page in the hall."
  WHY: the Machine roll call (kind 4, audit p2/26:59)

- OLD: "*Shin.* The bunk rooms open tonight and stay open. Any boy who should not go home does not go home. The Captive Mind is a house people live in now, not a house people meet in. *Ben. Matt Aurthur.* Every dock in Valley Hill and Five Points, not watching for men from outside anymore but for *ours*: who goes out at night, who comes back. *Graham.* Bridgewater, and the Board. *Evan.* The door."
  NEW: "*Shin.* The bunk rooms open tonight and stay open. Any boy who should not go home does not go home. *Ben. Matt Aurthur.* Every dock in Valley Hill and Five Points, not watching for men from outside anymore but for *ours*. *Graham.* Bridgewater, and the Board. *Evan.* The door."
  WHY: Shin/Ben/Graham task list tightened (audit)

- OLD: "because her father thought she was at Rachel's and Rachel's was a house with a Pinkerton at the dock and nobody in it."
  NEW: "because her father thought she was at Rachel's and Rachel's was a house with nobody in it."
  WHY: tightened

- OLD: "We were standing at it, Shin and me and two of the freshmen, with the lantern, and it made the sound again, the one that comes back, and the pieces came out of the mountain and went together along the grey lines and the lines went dark and it was a door again. The chalk's still on it. It's hand-warm and it's shut and it does not care." He looked at me. "It opened for you. It shut when you'd gone. I'm not saying anything about that. I'm telling you what it did.""
  NEW: "We were standing at it with the lantern, and it made the sound again, the one that comes back, and the pieces went together along the grey lines and it was a door again. The chalk's still on it. It's hand-warm and it's shut and it does not care." He looked at me. "It opened for you. It shut when you'd gone. I'm telling you what it did.""
  WHY: door re-shutting tightened

- OLD: "I had not known. I had been in a two-foot room and a canal in Flat Rock and a front room with a dead girl in it and I had not known that the Board had called a ball."
  NEW: "I had not known. I had been in a two-foot room and a canal in Flat Rock and a front room with a dead girl in it."
  WHY: said twice

### 27-dec-14-the-midnight-ball.md

- OLD: "No dresses in the bows. The boats came in to the Club dock at half past eleven with their lights on because the Board had said *with lights* on Thursday and had not unsaid it, and the people in them were in black, all of them, and the girls who had walked a week before in white were in black too, in their mothers' black, and nobody talked going in. Pinkertons at the doors, two to a door, in the long coats. The Pinkers were on the water; I counted five launches off the point with no lights. The Poinsettia Ball begins in the evening, when the girls can still be girls in it. The old families had called theirs for midnight, two days after their own Board had told the whole town *home before dark*, and I understood"
  WHY: 'The Club, a week later' paragraph halved (audit); the Poinsettia sentence cut (explains the contrast)

- OLD: "The runner came at half past one. A boy I knew by face from the wall at the Captive Mind, fourteen, in a coat too big for him, who had run the Club dock between the lanterns with a Pinkerton at either end of it and had not been stopped, and who stood in the ballroom door in the Board's black with the whole of the old families turning to look at him, and did not care, because he had a thing to say to the chair and he was Machine. He came across the floor between the dancers. They moved for him. He said it in my ear."
  NEW: "The runner came at half past one, a boy of fourteen from the wall at the Captive Mind in a coat too big for him, who had run the Club dock between two Pinkertons without being stopped and came across the floor between the dancers, who moved for him. He said it in my ear."
  WHY: runner paragraph to two lines (audit)

- OLD: "Two hundred people in black, who had looked at me once each and gone on dancing, and Fisher at the far end, and Eve Laswell with her hand at her collar, and the music on the boat outside, and the Snyder girl"
  NEW: "Two hundred people in black who had looked at me once each and gone on dancing, and Fisher at the far end, and Eve Laswell with her hand at her collar, and the Snyder girl"
  WHY: tightened

### 28-dec-14-the-door-again.md

- OLD: "and Evan behind us, and the voice that arrives early did not arrive. Something else did, the opposite of a voice: a *not yet*,"
  NEW: "and Evan behind us, and what came was the opposite of a voice: a *not yet*,"
  WHY: 'the voice that arrives early' (4 of 4)

- OLD: "The walk, the third time, with Rachel's heels on the stone behind me the sound there was, six of us with lanterns, one in a dress. And the smell, which had changed a third time. Iron, as always. Oil under it, as on Wednesday. And over both of them, new, sharp, the smell a wire gives off when it has been made to carry more than it should, which I knew from the Tech Room and from a boat battery I had once shorted on my own dock and had not told my father about."
  WHY: tightened

- OLD: "a boat battery, the big kind, with two leads off it going to two of the seams in the door's frame where the freshmen's chalk had stopped, and a coil, and Kango and Kongo sitting on the floor either side of it in their two sizes of the same coat, with their faces black to the eyebrows, looking at me."
  NEW: "a boat battery, the big kind, with two leads off it going to two of the seams in the door's frame, and Kango and Kongo sitting on the floor either side of it in their two sizes of the same coat, their faces black to the eyebrows, looking at me."
  WHY: battery description (audit)

- OLD: "Rachel would not stay in the boat. I tied the Fon Brun at the Captive Mind's slip under the house at two in the morning with a Pinker launch behind us and said, "Wait here," and Rachel Snyder got out of my boat in her mother's black dress and her father's brown wool coat and said, "No," and went up the steps from the slip ahead of me,"
  NEW: "Rachel would not stay in the boat. I tied the Fon Brun at the Captive Mind's slip at two in the morning and said, "Wait here," and Rachel Snyder said, "No," in her mother's black dress and her father's brown wool coat, and went up the steps ahead of me,"
  WHY: 'Rachel would not stay in' tightened (audit)

- OLD: "We came up. The twins stayed with their battery. Evan stayed with the twins. Rachel put her shoes on in the boathouse, sitting on the step, one hand on my shoulder, and stood up in them, and said, "Home," and I took her home. Not to South Cove. To mine. She did not argue."
  NEW: "We came up. Evan stayed with the twins. Rachel put her shoes on in the boathouse, sitting on the step, one hand on my shoulder, and said, "Home," and I took her home. Not to South Cove. To mine. She did not argue."
  WHY: roster of who stayed

### 27-dec-14-the-midnight-ball.md

- OLD: "Nobody danced with me. I had known they would not and Rachel had said they would not and they did not. We stood at the lake-side windows with the black water behind us and the old families of Nevermere went round the floor in their black in twos, slowly, the dance of people dancing to be seen, and not one of them came to the window, and not one of them looked away either. They *looked*, the look you give a chair that has been pulled out from a table and left, every one of them, coming round the floor, looking once at the boy at the window in his father's jacket with the Snyder girl on his arm, and then looking at their partner again, and saying something, and going on."
  WHY: tightened (said twice that they would not dance / 'looking' x3)

### 15-dec-11-the-door.md

- OLD: "The room was full again, forty boys along the wall, and they had heard. The wall went quiet from one end to the other as the news that I was in the room went along it. The Seat Member's chair"
  NEW: "The room was full again, forty boys along the wall, and they had heard. The Seat Member's chair"
  WHY: tightened

- OLD: "I walked up with my hands in my coat pockets, the left one closed on Ron's earphones, the ring under my shirt, warm, and I was thinking *not without her*, again, and it stopped me. I stopped a yard from it with my hands in my pockets."
  NEW: "I walked up with my hands in my coat pockets, the left one closed on Ron's earphones, the ring under my shirt, warm, and I was thinking *not without her*, again, and it stopped me, a yard from it."
  WHY: same stop said twice

- OLD: "I did not go in. I stood on the threshold with my hands in my pockets and nobody behind me went in either,"
  NEW: "I did not go in, and nobody behind me went in either,"
  WHY: tightened

- OLD: "Nobody said *the ring*. I had a ring my parents handed me the night before they died, that I had worn two days, and a door that had not opened for six boys with their shoulders in it and opened for one boy with his hands in his pockets."
  NEW: "Nobody said *the ring*. A door that had not opened for six boys with their shoulders in it had opened for one boy with his hands in his pockets."
  WHY: explaining the ring's history again (kind 6)

### 26-dec-14-the-table-in-the-front-room.md

- OLD: "Then I gave them what I had. The name: *the ETA*. That it had been something else once, a long way from here, and had been taken over by a man called Bishop, and that the taking was called the Oust. That Mr. Panorama was a man, and that I had met him. That my parents had kept a room."
  NEW: "Then I gave them what I had: the name, *the ETA*; that it had been something else once and had been taken over by a man called Bishop, in what was called the Oust; that Mr. Panorama was a man, and that I had met him; that my parents had kept a room."
  WHY: recap of the Telling (kind 3) tightened

- OLD: "and she did not look up when I came in. She pushed a mug across the table to the place where I sit, without looking, as she had passed me a thing on a porch without looking, and I sat down in front of it."
  NEW: "and she did not look up when I came in. She pushed a mug across the table to the place where I sit, without looking, and I sat down in front of it."
  WHY: porch callback said once already in the scene's own register

- OLD: "the chicory from the tin behind the flour, in my mother's pot, made by a girl I had carried across water the day before, and it smelled like coffee, that is the whole of it, the last ordinary thing in the house, and I breathed"
  NEW: "the chicory from the tin behind the flour, in my mother's pot, made by a girl I had carried across water the day before, and it smelled like coffee, the last ordinary thing in the house, and I breathed"
  WHY: tightened

## A2. The fold, p2/06 into p2/05

### 05-dec-09-rabbit-island.md

- OLD: "*End cold open.*"
  NEW: the ~430-word Rock Cafe section appended to p2/05 (see that file); p2/06 body emptied to `<!-- folded into 05 (Draft 5) -->`.
  WHY: FOLD: 06 the rock cafe carried into 05 (three warm waters, 'sit on this side', 'He's been here a long time' kept); 06's two-line recap of Two/Three/Four and the payment paragraph cut

## B. Joel removals (ruling 163)

### 02-dec-08-the-red-bricks.md

- OLD: "What she said I have as near to her words as I can get it, with the Bricks between, because I cannot give you one without the other. She talked the path's course: downhill, in sections, with level places where she got her breath, and I walked on the right in silence. You are going to have to be the one who answers her, Joel. I could not and did not."
  NEW: "What she said I have as near to her words as I can get it, with the Bricks between, because I cannot give you one without the other. She talked downhill, in sections, with level places where she got her breath, and I walked on the right in silence. You are going to have to be the one who answers her. I could not and did not."
  WHY: Joel vocative removed (reader-you kept)

### 03-dec-08-the-dock.md

- OLD: "Goodnight, Joel."
  NEW: "Goodnight."
  WHY: Joel removed (ruling 163)

### 05-dec-09-rabbit-island.md

- OLD: "Joel. I have put Monday off. I know what it was the last of, and the knowing sits on the pen, and I have had to learn, this week, how to write a day as the boy who lived it and not as the man who knows what it cost. Here is a slip. I will allow myself one, at the top of the page, so that it is said and done with. It was the last good day."
  NEW: "Here is a slip, the one I allow myself, at the top of the page. It was the last good day."
  WHY: Joel removed (ruling 163); 'I have put Monday off ... how to write a day' is narrating the narrating

### 07-dec-09-bridgewater-beach.md

- OLD: "I looked at Lamar Artare for twelve hours on Monday the ninth of December: on a dock before light, in a boat, at a counter, in a glasshouse door, in the bow of a stick boat, on a beach. I looked at her as hard as I have ever looked at a wall or a dam or a door, and I am good at looking, Joel, everybody agrees it is what I am good at."
  NEW: "I looked at Lamar Artare for twelve hours on Monday the ninth of December, from a dock before light to a beach after dark. I looked at her as hard as I have ever looked at a wall or a dam or a door, and I am good at looking, everybody agrees it is what I am good at."
  WHY: list of places again; Joel vocative removed

### 08-dec-09-the-artare-suite.md

- OLD: "I am going to stop here. I know what the next entry has in it. You do not. I am going to let you have one more night of not knowing, just as I had one. It is all that I have left to give you from Monday that is still whole. Goodnight, brother. Sleep in the east room with us. It is warm."
  NEW: "I know what the next entry has in it. You do not. You can have one more night of not knowing, as I had one. It is all I have left from Monday that is still whole. Sleep in the east room with us. It is warm."
  WHY: 'I am going to stop here' announced; direct 'brother' address removed (same rule as Joel: closing addresses go; Dec 22 owns the goodnight)

### 09-dec-10-the-smith-house.md

- OLD: "Joel. An engine."
  NEW: "An engine."
  WHY: Joel removed (ruling 163)

### 11-dec-10-the-hospital.md

- OLD: "The count, as we made it on the bench, because the count is the chain. *Friday.* The game, and the island after. Everybody had Pete there; I had him at the beginning of the night, laughing, the Captain, before I went looking for one quiet minute of my own. After that nobody had him. Nobody, on a drunk island, had thought *where did Pete go*, because Pete goes where he goes and comes back with a reason. *Saturday.* The Ball. He did not come, and Rachel had thought, *with somebody else*, and then her brother was on a floor. *Sunday.* I had stood in her kitchen and thought *he's fixing a boat, he'll be back by noon with grease to the elbow and a reason*. On the Bricks she had said *Pete's giving me room*, and I had nodded, and he was not at the dock. *Monday.* I was on the water from half past four in the morning until eleven at night and I thought of Pete Mart not once. Not once, Joel. Nine places and he is not in one of them. *Tuesday.* A dead woman's front room, and I wrote *eight of us*, and read it back, and it was correct. Pete has nobody at his house. His parents are dead. He lives in the Mart house alone, at seventeen, with nobody at a kitchen table to look up when he does not come through the door. We each decided he was with somebody else, and the somebody else decided he was with us, and a boy went four days without a single person on this water saying his name as a question. I am the President of the Machine. I count things. I had counted boats on a dock and bricks on a path and I had not counted my best friend."
  NEW: "Four days, and nobody on this water said his name as a question. I had him at the start of Friday, laughing, the Captain, before I went looking for one quiet minute of my own, and then I did not. On Monday I was on the water from half past four in the morning until eleven at night and thought of Pete Mart not once. Nine places and he is not in one of them. Pete has nobody at his house. His parents are dead. He lives in the Mart house alone, at seventeen, with nobody at a kitchen table to look up when he does not come through the door. We each decided he was with somebody else, and the somebody else decided he was with us. I count things. I had counted boats on a dock and bricks on a path and I had not counted my best friend."
  WHY: 'The count, as we made it' (Friday-to-Tuesday Pete recap, kind 3, lever 4); 'grease to the elbow' (3 of 3); Joel removed ('Not once, Joel')

- OLD: "I have drawn a line across the page under that sentence, and you are going to turn the page and find the other side of it. Everything above the line, I could still have told myself a story about. Adults with chairs, and a dead boy kept out of the count so the chairs would hold. Something from outside the water that the Pinkers would find. Someone good in a crisis. A friend giving his girl room. I had the story and it held, right up until a corridor at ten o'clock on the tenth of December. Everything below the line, I could not. Goodnight, brother. Turn the page slowly. I did not get to."
  NEW: "Everything above that sentence I could still have told myself a story about. Adults with chairs, and a dead boy kept out of the count so the chairs would hold. Something from outside the water that the Pinkers would find. Someone good in a crisis. A friend giving his girl room. The story held, right up until a corridor at ten o'clock on the tenth of December. Everything after it, I could not. Turn the page slowly. I did not get to."
  WHY: 'I have drawn a line across the page' (narrating the narrating); 'Goodnight, brother' address removed (ruling 163)

### 13-dec-11-english-lane.md

- OLD: "Joel. I drew a line at the bottom of the last page and told you to turn it slowly. You have turned it. Here is what is on this side. --- She was gone"
  NEW: "She was gone"
  WHY: Joel removed (ruling 163); the 'I drew a line ... You have turned it' recap-opener (kind 1)

- OLD: "I did not want to go without her. Then I thought, here it is, Joel, here is the eleventh,"
  NEW: "I did not want to go without her. Then I thought, here is the eleventh,"
  WHY: Joel removed (ruling 163)

### 15-dec-11-the-door.md

- OLD: "I did not want to go in without her. And this is the one, Joel: she never asked. Lamar Artare,"
  NEW: "She never asked. Lamar Artare,"
  WHY: 'And this is the one, Joel' (kind 7) and the 'without her' beat that repeats line 73; Joel removed

### 16-dec-11-the-room-over-the-canal.md

- OLD: "Thursday has the dead in it. All of them, in a row, in the Park's fashion. Goodnight, Joel."
  NEW: "Thursday has the dead in it. All of them, in a row, in the Park's fashion."
  WHY: Joel removed (ruling 163)

### 17-dec-12-the-letter.md

- OLD: "I did not set this down. I could not. This was a page. In her hand. With a day on it. It did not go in the back pocket of a bag. I sat at the writing table in the room they made her with the page in both hands and I did what I knew how to do with it, and nothing else: I added the day to the column. *Saturday. Wrote this.* *Sunday. Gone before I woke. Back by dusk.* *Monday. Nine places. There.* *Tuesday. Eleven things.* *Wednesday. Gone at a quarter to five.* And I looked at the column, Joel, with the Saturday at the top of it for the first time, and I understood"
  NEW: "I did not set this down. I could not. This was a page. In her hand. With a day on it. It did not go in the back pocket of a bag. I sat at the writing table in the room they made her with the page in both hands and I did what I knew how to do with it, and nothing else: I put the day at the top of the column. *Saturday. Wrote this.* I looked at the column with the Saturday at the top of it for the first time, and I understood"
  WHY: re-added Lamar column list (kind 3, three rebuilds: p2/11:21, 16:88, 17:210); Joel vocative removed mid-entry (ruling 163)

### 19-dec-12-the-room-behind-the-wall.md

- OLD: "I had lived seventeen years in a house with a room in it and never once pushed on a wall. That is the fucking investigator I am, Joel. Weigh"
  NEW: "I had lived seventeen years in a house with a room in it and never once pushed on a wall. That is the fucking investigator I am. Weigh"
  WHY: Joel removed (ruling 163)

### 20-dec-12-kennedy.md

- OLD: "and slept badly, and I am glad of that, Joel."
  NEW: "and slept badly, and I am glad of that."
  WHY: Joel removed (ruling 163)

### 21-dec-13-panorama-cove.md

- OLD: "Joel. This is the middle of the book. I have counted the pages on both sides of this one. Everything before it I have given you as the boy who did not know. Everything after it I am going to have to give you as the boy who did. Here is Friday."
  NEW: "This is the middle of the book. Everything before it I gave you as the boy who did not know. Everything after it I have to give you as the boy who did."
  WHY: Joel removed (ruling 163); the page-counting and 'Here is Friday' announcing cut (kind 1)

- OLD: "I am not going to write it here, Joel. It is my parents'."
  NEW: "I am not going to write it here. It is my parents'."
  WHY: Joel removed (ruling 163)

### 24-dec-13-the-telling.md

- OLD: "I did what I have not done in this book, Joel, not once, not for"
  NEW: "I did what I have not done in this book, not once, not for"
  WHY: Joel removed (ruling 163)

### 26-dec-14-the-table-in-the-front-room.md

- OLD: "Joel. The first morning after. It came quietly. The voice that arrives early did not come on Saturday; I waited for it as I had waited for an engine on Wednesday and it did not come, and I am not sorry. I had not slept."
  NEW: "I had not slept."
  WHY: Joel removed (ruling 163); 'The first morning after' and 'It came quietly. The voice that arrives early' (kind 1 and kind 5, 3 of 4)

### 27-dec-14-the-midnight-ball.md

- OLD: "I set five names down with you on the first of December, under Pete's legend, and wrote *four of the five* under them, and I stood in the Club at midnight on the fourteenth and counted the founding families' chairs and it was three. The counting had got me a column and a line, and the column was finished and the line was drawn and the girl was dead on my floor, and I stood in a ballroom and counted the old families of Nevermere out of habit, Joel, as you route your eyes around a grave, and here is what I did at the Midnight Ball on the night after. I counted the fucking dresses."
  NEW: "On the first of December I set five names down under Pete's legend and wrote *four of the five* under them. In the Club on the fourteenth it was three. The column was finished and the line was drawn and the girl was dead on my floor, and I stood in a ballroom and counted the old families of Nevermere out of habit, as you route your eyes around a grave. I counted the fucking dresses."
  WHY: 'I set five names down' recap trimmed; Joel removed; 'here is what I did' lead-in cut (kind 1)

### 28-dec-14-the-door-again.md

- OLD: "Not a wall. Not a door. I want to be exact, Joel, because I know"
  NEW: "Not a wall. Not a door. I want to be exact, because I know"
  WHY: Joel removed (ruling 163)

- OLD: "Here is the line, Joel, the kind at the bottom of a part. Everything above it, I was a boy things happened to. I have given you two weeks of it and I have not improved any of it, though I have wanted to, every night, since the first. Everything below it, I am going to have to give you as a boy who did things. I did not know that on the fourteenth. I knew it by the next Saturday, and I am telling you now so that when you turn the page you turn it with what I have: a letter against a ring, a word on the back of a hand, a line drawn once in the dark, and a girl asleep on my mother's couch who said *good* to a thing I did not do."
  NEW: "Everything above this line, I was a boy things happened to. I have given you two weeks of it and I have not improved any of it, though I have wanted to, every night, since the first. Everything below it, I am going to have to give you as a boy who did things. I did not know that on the fourteenth. I knew it by the next Saturday."
  WHY: 'Here is the line, Joel' closing-ledger (kind 2, kind 7); Joel removed; the ledger of what he carries over the line cut

## C. Canon changes (rulings 165, 166, 167, 169; mother-at-desk line)

### 01-dec-08-south-cove.md

- OLD: "The Red Bricks are a path. Red brick, in a Park where every other made thing is grey stone, running from the wall of Laurel Park over the ridge and down to Flat Rock. It is where this water has always gone to lay a thing down:"
  NEW: "The Red Bricks are where this water has always gone to lay a thing down:"
  WHY: geography moved to p2/02, which owns it; also Red Bricks canon (ruling 165): no 'wall of Laurel Park ... down to Flat Rock'

### 02-dec-08-the-red-bricks.md

- OLD: "Red brick. Fired clay, the size of a man's hand, a hundred thousand of them if there are not more, laid edge-up in a herringbone a yard and a half wide and running from the wall of Laurel Park down over the ridge to the first dock lamp in Flat Rock, two miles if it is a foot, and nobody has ever measured it, or if they have they have kept the number."
  NEW: "Red brick. Fired clay, the size of a man's hand, laid edge-up in a herringbone a yard and a half wide. It starts at the dam in Laurel Park and runs the whole of the three old suburbs, out over the ridge and down along the water to the garden village of Plantation Walk. Nobody has ever measured it, or if they have they have kept the number."
  WHY: Red Bricks canon (ruling 165): begin at the dam; length is the three old suburbs, dam to Plantation Walk; 'hundred thousand' count dropped (the length now exceeds it)

- OLD: "The Bricks begin at the wall."
  NEW: (cut)
  WHY: Red Bricks canon: they do not begin at the wall; the landing is only where you get on

- OLD: "There is a landing at the foot of the wall on the Flat Rock side of the Park, old granite,"
  NEW: "You get on them at the wall. There is a landing at its foot on the Flat Rock side of the Park, old granite,"
  WHY: Red Bricks canon: the landing is where you join the path, not where it begins

- OLD: "The Bricks end. They do not fade. They end in a line, a straight edge of red across the path, and on the far side of the line is granite again, Flat Rock granite, grey and wet and ordinary, laid in a landing that goes down to the water where the first dock lamp was still burning in the fog at eleven in the morning. The brick stops at that line as though somebody had said *this far* and been obeyed since before anybody wrote it down."
  NEW: "The Park's part of the Bricks ends. It does not fade. It ends in a line, a straight edge across the path, and beside the line is a landing of Flat Rock granite, grey and wet and ordinary, going down to the water where a dock lamp was still burning in the fog at eleven in the morning. The red does not stop. It goes on along the water, through Flat Rock and out of sight toward Plantation Walk. What stops at the line is the Park's reach, as though somebody had said *this far* and been obeyed since before anybody wrote it down."
  WHY: Red Bricks canon (ruling 165): the red goes on past the landing toward Plantation Walk; what ends at the line is the Park's reach, not the path

- OLD: "looking at the line where the red stopped."
  NEW: "looking at the line."
  WHY: Red Bricks canon: the red does not stop

### 19-dec-12-the-room-behind-the-wall.md

- OLD: "My mother's desk against the inside wall, smaller, with the drawer she kept the Board's envelopes in. Paper, the good heavy paper he drew on, and the oil he used on the drawer runners so they would not speak."
  NEW: "My mother's desk against the inside wall, smaller, with the drawer she kept the Board's envelopes in. I remembered her sitting still at it, sad in a way I never asked about. The smell of the good heavy paper he drew on, and the oil he used on the runners so they would not speak."
  WHY: canon-adjacent addition (ruling: optional mother-at-desk line, unexplained); paper list trimmed

### 21-dec-13-panorama-cove.md

- OLD: "and Rachel got in beside me without being asked, and Juztin looked at her and did not say no, and we went. Up the Limerock, left at the mouth, north along the inside of the wall, with the stone dry and grey now, and I knew where we were going inside a minute and did not believe it. Panorama Cove. Kennedy lives on it. It is a long cove on the north side of the Park with a dozen docks"
  NEW: "and Rachel got in beside me without being asked, and Juztin did not say no, and we went. Up the Limerock, past the Manor, and into Panorama Cove, which opens off the channel, and I knew where we were going inside a minute and did not believe it. Kennedy lives on it. It is a long cove inside the wall with a dozen docks"
  WHY: Panorama Cove canon (ruling 169): up the Limerock, past the Manor, into the cove that opens off the channel; inside the Park; 'left at the mouth, north along the inside of the wall' removed

- OLD: "standing back from the water in the pine. The dock in front of it"
  NEW: "standing back from the water in the pine, with the red of the Bricks going by behind it. There are two houses on this water that old, and I had lived in the other. The dock in front of it"
  WHY: Panorama Cove canon (ruling 169): the Bricks pass behind the house; one of the two oldest houses with Hillside Manor (stated as Clay's fact, unexplained)

### 22-dec-13-flat-rock.md

- OLD: "Out of Panorama Cove, south along the inside of the wall, fast. The Fon Brun"
  NEW: "Out of Panorama Cove and down the channel, fast. The Fon Brun"
  WHY: route consistency with ruling 169 (cove opens off the channel; no 'along the inside of the wall')

- OLD: "Of course he knew the route; it is his water before it is anyone's."
  NEW: "Of course he knew the route. Flat Rock does not leave Flat Rock, and Juztin had, and it was still his water before it was anyone's."
  WHY: Juztin canon (optional line, ruling 166): Flat Rock does not leave Flat Rock and Juztin has

- OLD: "with the open ground of the Fairway going up on the right, brown grass and the sky, and the grey boat"
  NEW: "with the open ground of the Fairway going up on the right, brown grass and the sky, and at the head of the slope the Captive Mind, dark, and the grey boat"
  WHY: Fairway slope canon (ruling 167): the house at the head of the slope is the Captive Mind, dark

## A3. Restored after the quotation check

### 05-dec-09-rabbit-island.md

- OLD: "She said them in the voice of a thing said to yourself many times, Five Points on foot before anybody was up, home for breakfast, and then: "Coffee at the Rock. Real coffee, Clay, not this. Bridgewater for the sun going down. Tuxedo for the picture. Home.""
  NEW: "She said them in the voice of a thing said to yourself many times. "Here. Five Points, the canals, on foot, before anybody's up. Home, for breakfast, done. English Rock, for coffee at the Rock." A beat. "Real coffee, Clay, not this. The Walk, down the Cobble Way to the Gardens. Five Points again, a stick boat, lunch in the village. Bridgewater for the sun going down. Tuxedo for the picture. Home.""
  WHY: RESTORED: Book 2 ch 10:85 repeats this list ('Here. Five Points, on foot...'; 'To you I said them the same way'); kept despite audit

### 08-dec-09-the-artare-suite.md

- OLD: "A window on the lake side. My mother's good quilt, the blue one. A writing table under the window with a lamp on it. A wardrobe with nothing of hers in it, three years with her name on the door. The room was"
  NEW: "A window on the lake side, so that in the morning the light comes straight in off the open water. My mother's good quilt, the blue one. A writing table under the window with a lamp on it. A wardrobe with nothing of hers in it. Three years with her name on the door and not one thing of hers in the wardrobe. The room was"
  WHY: RESTORED: Book 2 ch 1 header quotes 'A wardrobe with nothing of hers in it ... not one thing of hers in the wardrobe' (p2/08:66-70); only 'A chair.' stays cut

## Shape and grammar fixes

### 03-dec-08-the-dock.md

- OLD: "and I watched her listen to it, and I did not."
  NEW: "and I watched her listen to it. I could not."
  WHY: shape cap ('and I did not' ratio); sense kept

### 11-dec-10-the-hospital.md

- OLD: "waiting for the word I was allowed, and I did not have it then either, and she said"
  NEW: "waiting for the word I was allowed, and I had no word then either, and she said"
  WHY: shape cap ('and I did not' ratio)

### 19-dec-12-the-room-behind-the-wall.md

- OLD: "the only time in that room she wrote about a fact and not just the fact:"
  NEW: "her one line in that room about a fact and not just the fact:"
  WHY: shape cap ('the only')

### 28-dec-14-the-door-again.md

- OLD: "it had turned against me once like a compass needle."
  NEW: "it had turned against me once, a compass needle near a knife."
  WHY: shape cap ('like a' ratio)

### 26-dec-14-the-table-in-the-front-room.md

- OLD: "and I breathed it like a boy unsure whether he would be allowed another one."
  NEW: "and I breathed it unsure whether I would be allowed another."
  WHY: shape cap ('like a' ratio)

### 05-dec-09-rabbit-island.md

- OLD: "it was on on the ninth of December"
  NEW: "it was lit on the ninth of December"
  WHY: grammar sweep: doubled word

## Collisions

- p2/05 spoken nine-place list ('Here. Five Points, the canals, on foot ... Tuxedo for the picture. Home.'): the audit says cut; kept in full. Book 2 ch 10 (`10-the-last-real-day.md:85`) has Lamar say the same list ('I said them ... To you I said them the same way'), so the Book 1 list is the thing the echo rests on. Cite: p2/05 line ~51 / book-2-entropy/10:85.
- p2/08 wardrobe lines ('A wardrobe with nothing of hers in it.' / 'Three years with her name on the door and not one thing of hers in the wardrobe.') and 'A window on the lake side, so that in the morning the light comes straight in off the open water.': kept verbatim. book-2-entropy/01-the-toast.md:27 (header comment, citing p2/08:66-70) quotes the first two. Only 'A chair.' was cut from the inventory.
- p2/11:129 'Goodnight, brother. Turn the page slowly. I did not get to.': 'Goodnight, brother.' removed (a direct address at an entry's close, same rule as Joel); 'Turn the page slowly. I did not get to.' stays. p2/08 'Goodnight, brother.' likewise removed. Neither is quoted by Books 2-4. If Chazz reads 'brother' as outside ruling 163, both are one-line restores. part-3/30:260 'Goodnight, Joel.' is untouched; Part 2 now has no goodnight address at all.
- Dev's line 'he's the only one on this water who'll hear it...' (p2/15:35) is dialogue and untouched; it keeps p2/15 over the 'the only' cap by 0.01/1k. Left as quoted text.
- p2/24 (protected): shapes counts did not rise (two 'the way', two 'That is/was', one 'the only' were there before); ratio moved by the shorter word count. Left.
- p2/28 'a man who' OVER was there before (0.73 -> 0.79/1k by ratio); left.
- p2/01 header comment for 'the voice that arrives early': the three ungrounded uses (p2/15 'she comes', p2/26 'It came quietly', p2/28 'did not arrive') were cut; the glossed use at p2/15 'in the voice that arrives early, the one I do not trust and the Machine does' stays as the single definition. p2/19:87 'as the voice comes, early' also cut.

## Notes

- Shortfall against Appendix B (about 2,900 saved vs ~8,900): every paragraph the audit names was cut or trimmed, but most carry a gesture, a fact a later book leans on, or a Week 2 interrupted run or count, so they were tightened rather than removed. Where Book 2 or 3 quotes a sentence it stayed (see Collisions). A second pass that removes whole paragraphs would need Chazz's go on the gestures: Whitney's thaw/weather in p2/03, the Rock Cafe dialogue in 05, Ron/Whitney/Kennedy arrivals in p2/09, Machine task list in p2/26.
- p2/06's three warm waters, 'sit on this side', 'He's been here a long time' all landed in p2/05. The two-line recap of places Two to Four, the 'Four is hers' line, and the payment paragraph were dropped. The folded section is ~430 words, over the ~300 asked, because the cafe's establishing senses (rule: multi-sense on first arrival) and the three waters could not both fit shorter.
- Red Bricks (ruling 165): the 'hundred thousand' brick count and the 'two miles' length statement are gone from p2/02 (a count that small contradicted the new length). Clay's walk 'two miles' stays in p2/02 line ~317 and p2/03 line ~91 as the stretch he walked. Intro paragraph in p2/01 now carries no geography.
- Panorama Cove (ruling 169): p2/21 route and cove sentence recast; p2/22 route out of the cove changed to 'down the channel' so it does not contradict. 'There are two houses on this water that old, and I had lived in the other' is the Manor clause, unexplained. No island anywhere in Part 2.
- p2/19 mother-at-desk line added: 'I remembered her sitting still at it, sad in a way I never asked about.' p2/22 Juztin line added: 'Flat Rock does not leave Flat Rock, and Juztin had.' Both optional per the brief; both are new canon-adjacent text for Chazz's eye.
- Cherokee Bend (p2/13) is its first appearance in Book 1 (no Part 1 mention), so its two sense lines stayed.
