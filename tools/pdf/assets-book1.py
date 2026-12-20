# Book One plate manifest for the official rough draft (Chazz 2026-12-19).
# Source of truth for images: Chazz's corpus at OFFICIAL (he names them; we pick), plus approved renders in RENDERS
# and confirmed portraits. Key = episode number; 0 = frontispiece. Each item = (absolute path, caption in Clay's voice).
# Off-register notes are kept here so swaps are easy: SEASON = summer-green foliage in a December book;
# TEXT = conflicts with the prose (e.g. the clock-tower school; the text gives columns).
import os
OFFICIAL='/Users/chazzromeo/Desktop/Nevermere/Official'
RENDERS=os.environ.get('NEVERMERE_RENDERS','/Users/chazzromeo/rAI/nevermere-wt/visual/renders')
def O(*p): return os.path.join(OFFICIAL,*p)
def R(*p): return os.path.join(RENDERS,*p)
LP='Laurel Park'; FR='Flat Rock'; PW='Plantation Walk'; FP='Five Points'
PLATES={
 0:[(R('portraits','portrait-clay-brun-02.png'),'The one photograph of me from that winter that I will allow.')],
 1:[(O(LP,'Laurel Park-Step-and-Cup.png'),'The Step, the first of December. The fog in the Cup is the hot water, not the weather.'),
    (O(LP,'Laurel Park-Limerock.png'),'The way home. Then the first lamp.'),
    (O(LP,'Hillside Maner Master Image.png'),"Hillside Manor from the water. The dock is my great-grandfather's, 1908.")],
 2:[(R('places','place-school-water-dec-02.png'),'The school from the school water, eight in the morning. Two men to a door.'),
    (R('places','place-captive-mind-channel.png'),'The Captive Mind. The canal keeps going under the house. The last slip has no plate.')],
 3:[(O(LP,'Nevermere-boats-fon-brun-at-speed.png'),'The Fon Brun on the Limerock. She leaves no wake. Nobody asks why.'),
    (R('places','place-the-dam-dec-03.png'),'The dam. The only sound in Laurel Park that has never once stopped.'),
    (R('places','place-the-quarry-dec-03.png'),'The quarry, a mile up the back cut. The sky is a grey coin.')],
 4:[(O(LP,'Laurel Park-Canal-Driveway-and-Boathouse.png'),'Our basement. You come home by water and step onto your own floor.')],
 5:[(R('places','place-south-cove-dec-05.png'),'South Cove, where the houses stop. The window is maroon because the glass is old.'),
    (O(LP,'Sophies Perch.png'),'From the porch. You see the whole lake, and the shape of it, and it is not a circle.'),
    (R('portraits','portrait-sophie-laswell-03b.png'),'Sophie Laswell, at her sill. She let me take one.')],
 6:[(O(LP,'Laurel Park high school side shot - 2.PNG'),'Game Friday, the stadium side. Bridgewater.')],  # TEXT: clock tower; the prose gives columns
 7:[(R('places','place-the-club-ball-night.png'),'The Club on Ball night. Every boat in the Park comes in white.')],
 8:[(O(LP,'Nevermere-the-red-bricks.png'),'The Red Bricks. The caller walks on the left and speaks.')],
 9:[(O(PW,'Nevermere-plantation-walk-canal.png'),'Plantation Walk, the last real day.')],
 10:[(O(LP,'Nevermere-boats-board-launch.png'),'A Board launch at a dock. You hear nothing. Then it is there.')],
 12:[(O(LP,'Laurel Park Canals - 4.png'),'The Artare water, six in the morning, the twelfth.'),
     (R('portraits','portrait-rachel-snyder-04a.png'),"Rachel Snyder, in her father's coat. The morning of the letter.")],
 13:[(O(FR,'Flat-Rock-Enclosure.png'),'Flat Rock. The trees close over you and the light goes.'),
     (O(FR,'Nevermere-flat-rock-canal.png'),'The canal to the slab. Page was on the piling.')],
 14:[(O(LP,'Melancholia village-cove-square.png'),'The Village square-dock, midnight, the week everything happened.')],
 15:[(O(FR,'Nevermere-flat-rock-village.png'),'Flat Rock Village. I opened the folder in the chair by the window.')],
 16:[(O(LP,'Laurel Park-Standing-Water-Tunnel.png'),'Under the Park. The wall on the left is the lake. Nobody explains it.')],
 17:[(O(LP,'Melancholia village-cove-underwater-shop.png'),'A shop under the lake. She went down the stair ahead of me and was dry.')],
 18:[(O(LP,'Laurel Park canals - 1.PNG'),'Inside the wall, the eighteenth. The stair with the ring.')],
 19:[(O(LP,'Nevermere-boats-clays-dinghy.png'),'The dinghy, which looks like nothing. That is also the point.')],
 20:[(O(FR,'Nevermere-flat-rock-the-fairway.png'),'The Fairway, December the twentieth.')],
 21:[(O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The Village from the mountain, the last night.'),
     (O(LP,'laurel park canals - 3.PNG'),'Sunday the twenty-second. The boats coming in. Paradise held.')],
}
UNUSED_SEASON=['Laurel Park-Dinghy-Among-House-Islands.png','Laurel Park-Honeycomb-Neighborhood.png','Laurel Park-Island-Landing-and-Footbridge.png','Laurel Park-Limerock-Willow-Ceiling.png','Five Points-Village-Waterfront.png (red brick, Venetian colour)']
UNUSED_TEXT=['Laurel Park High School Side Shot.PNG (modern outboard, SENIORS lettering)']

# Back-matter gallery (Chazz 2026-12-20): the people and the places, in the narrator's voice. See visual/people-and-places.md.
GALLERY_TITLE='The People and the Places'
GALLERY=[
 ('The People','people',[
  (R('portraits','portrait-clay-brun-02.png'),'Clay Brun','Me, in the coat. The one from that winter I will allow.'),
  (R('portraits','portrait-lamar-artare-02.png'),'Lamar Artare','Hair up. The boat key had been in her teeth a second before this.'),
  (R('portraits','portrait-sophie-laswell-03b.png'),'Sophie Laswell','On the hill. The face you would pick out of fifty as the one that was listening.'),
  (R('portraits','portrait-rachel-snyder-04a.png'),'Rachel Snyder','Arms crossed. Her face doing nothing, which is how it does everything.'),
  (R('portraits','portrait-pete-mart-02.png'),'Pete Mart','Six-three, sitting back. The boy the other boys stand near without being asked.'),
  (R('portraits','portrait-kennedy-votolato-01.png'),'Kennedy Votolato','Before the sling. Her hair in her mouth, which means she is somewhere else.'),
  (R('portraits','portrait-ron-zanaty-01.png'),'Ron Zanaty','The earphones have nothing in them. He hears you fine.'),
  (R('portraits','portrait-fake-wittle-01.png'),'Fake Wittle','Standing too close to the camera. He lost something right after.'),
  (R('portraits','portrait-whitney-taylor-01.png'),'Whitney Taylor','Mid-hum. The coat is not hers.'),
  (R('portraits','portrait-matt-smith-01.png'),'Matt Smith','Shorts, in the snow. He does not explain it.'),
  (R('portraits','portrait-page-pinker-01.png'),'Page Pinker','In a doorway, as she is in every room.'),
  (R('portraits','portrait-arcadia-snyder-01.png'),'Arcadia Snyder','The first of December, at the fire. I have no later one.'),
  (R('portraits','portrait-dev-01.png'),'Dev Lavoie','He told her to trust only me if anything happened. She did.'),
  (R('portraits','portrait-huron-01.png'),'Huron','He ran into first-period chemistry with the news on the second.'),
  (R('portraits','portrait-juztin-pinker-01.png'),'Juztin Pinker',"He went with me to Hark's house on the thirteenth."),
  (R('portraits','portrait-vance-01.png'),'Vance','A freshman with a list.'),
  (R('portraits','portrait-simone-westgrey-01.png'),'Simone Westgrey','I had about an hour of her.'),
  (R('portraits','portrait-hark-01.png'),'Hark','In his door, as if the morning were arranged.'),
  (R('portraits','portrait-eve-laswell-02b.png'),'Eve Laswell','Forty-five by the hair and younger by the rest of her.'),
  (R('portraits','portrait-bishop-01.png'),'Bishop','A dead fire and a broken window behind him.'),
  (R('portraits','portrait-andrew-copeland-02.png'),'Andrew Copeland','The white suit and the green tie. Never anything else.'),
  (R('portraits','portrait-mr-votolato-01.png'),'Mr. Votolato',"Kennedy's father."),
  (R('portraits','portrait-mr-oasii-01.png'),'Mr. Oasii','He was more than one thing.'),
  (R('portraits','portrait-taylor-mr-01.png'),'Mr. Taylor','Whitney\'s father. On the balcony with the gun on his knees.'),
 ]),
 ('The Places','places',[
  (O(LP,'Hillside Maner Master Image.png'),'Hillside Manor',"Home, from the water. The dock is my great-grandfather's."),
  (O(LP,'Nevermere-the-step-and-the-cup.png'),'The Step and the Cup','The first of December. The fog in the Cup is the hot water.'),
  (O(LP,'Laurel Park-Limerock.png'),'The Limerock','The channel we all go down to get anywhere.'),
  (R('places','place-school-water-dec-02.png'),'Laurel Park High School','The school from the water, the morning of the second.'),
  (R('places','place-the-wall-from-the-park.png'),'The Wall','The Stone of Melancholia, from the Park side, at dusk. It closes every view.'),
  (O(LP,'Sophies Perch.png'),"Sophie's porch",'The rock porch. The red is the lamp.'),
  (R('places','place-south-cove-dec-05.png'),'South Cove','The dead end, the leaning pine, the maroon window.'),
  (R('places','place-cafe-mondamin-the-cup.png'),'Cafe Mondamin','A quarter to five. The cup with its handle turned.'),
  (O(LP,'Melancholia village-cove-square.png'),'Melancholia Village','The square-dock at the foot of the wall.'),
  (O(LP,'Melancholia village-held-water-ceiling.png'),'The held water','The room with the lake for a ceiling. Nobody explains it.'),
  (O(LP,'Nevermere-the-red-bricks.png'),'The Red Bricks','The caller walks on the left and speaks.'),
  (R('places','place-the-club-ball-night.png'),'The Club','Ball night. The old women at the top table do not dance.'),
  (R('places','place-artare-suite.png'),'The Artare Suite','The east guest room. The lamp is at the wrong end of the table.'),
  (R('places','place-brun-front-room.png'),'The front room',"Ours. My mother's couch, my father's chair. Empty, the way I would rather remember it."),
  (O(LP,'Nevermere-house-water-door.png'),'The water door','You come home by water and step onto your own floor.'),
  (R('places','place-rock-cafe-english-rock.png'),'The Rock Cafe',"English Rock. You're allowed. It's a wall."),
  (R('places','place-bridgewater-sunset.png'),'Bridgewater','The sun going down onto the Park from the far side.'),
  (R('places','place-snyder-house.png'),'The Snyder house',"Rachel's water."),
  (R('places','place-smith-dock-quarter-to-five.png'),'The Smith dock','A quarter to five on the tenth.'),
  (O(LP,'Nevermere-boats-fon-brun-at-speed.png'),'The Fon Brun','She leaves no wake. Nobody asks why.'),
  (O(LP,'Nevermere-boats-board-launch.png'),'A Board launch','You hear nothing. Then it is there.'),
  (O(LP,'Nevermere-boats-clays-dinghy.png'),'The dinghy','It looks like nothing. That is the point.'),
  (R('places','place-the-dam-dec-03.png'),'The dam','The high pool, the third.'),
  (R('places','place-the-quarry-dec-03.png'),'The quarry','Where the stone did not come from.'),
  (O(FR,'Flat-Rock-Enclosure.png'),'Flat Rock','From the canal you see a roofline. That is the point.'),
  (R('places','place-captive-mind-channel.png'),'The Captive Mind','The channel in under the trees. The light goes.'),
  (O(FR,'Nevermere-flat-rock-village.png'),'Flat Rock Village','The village, the fifteenth.'),
  (O(FR,'Nevermere-flat-rock-the-fairway.png'),'The Fairway','December the twentieth.'),
  (R('places','place-flat-rock-chamber.png'),'The chamber','A quarter mile under Flat Rock. The machine was warm.'),
  (R('places','place-the-library-shelf.png'),'The shelf','Past the second door. I will not say what is on it.'),
  (R('places','place-tuxedo-train-track.png'),'The track','Into the Tuxedo woods. Nobody rides it.'),
  (O(FP,'Nevermere-five-points.png'),'Five Points','Five canals and the little ones between.'),
  (O(PW,'Nevermere-plantation-walk-the-walk.png'),'Plantation Walk','The Walk. The last real day, and the last day.'),
  (O(PW,'Nevermere-plantation-walk-ozark-gardens.png'),'Ozark Gardens','On the Walk, in December.'),
 ]),
]
