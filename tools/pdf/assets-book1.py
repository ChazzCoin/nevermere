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
