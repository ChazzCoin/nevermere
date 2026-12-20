# Book Three plate manifest for the official rough draft (lead, 2026-12-20, under Chazz's delegation).
# Same shape as assets-book1.py: key = chapter number, 0 = frontispiece; item = (absolute path, caption in Sophie's voice).
# Images: Chazz's corpus at OFFICIAL and approved renders in RENDERS. Melancholia is never shown as itself (no image of it
# exists and none should); where a Nevermere image stands for the mirror city the caption says so in her words.
import os
OFFICIAL='/Users/chazzromeo/Desktop/Nevermere/Official'
RENDERS=os.environ.get('NEVERMERE_RENDERS','/Users/chazzromeo/rAI/nevermere-wt/visual/renders')
def O(*p): return os.path.join(OFFICIAL,*p)
def R(*p): return os.path.join(RENDERS,*p)
LP='Laurel Park'; FR='Flat Rock'; PW='Plantation Walk'; FP='Five Points'
PLATES={
 0:[(R('portraits','portrait-sophie-laswell-03b.png'),'Laurel took this. I am looking at the lamp.')],
 1:[(O(LP,'Sophies Perch.png'),'From the porch. The wall is the first thing the light finds.')],
 5:[(O(LP,'Laurel Park canals - 2.PNG'),'Not my city. It could be. That is the point of it.')],
 6:[(R('places','place-the-club-ball-night.png'),'The Club. He built it here in her name. I was told so across a table.')],
 10:[(O(LP,'Laurel Park-Standing-Water-Tunnel.png'),'A door under the water. Not that one. Like it.')],
 11:[(O(LP,'Laurel Park-Limerock.png'),'The first water I saw here, from a path, in the morning, at thirteen.')],
 13:[(R('places','place-south-cove-dec-05.png'),'The window from the water. The red is the lamp. I lit it every night for four years.')],
 14:[(O(LP,'Laurel Park high school side shot - 2.PNG'),'The school dock. A boy going down to the water with his hand on the wall.')],
 17:[(O(LP,'Nevermere-boats-board-launch.png'),'Grey boats on a Sunday afternoon, before any dock knew why.')],
 18:[(O(LP,'Melancholia village-cove-square.png'),'The square-dock, a quarter to five. A cup with its handle turned.')],
 19:[(O(LP,'Nevermere-house-water-door.png'),'His front room is behind that door. I was carried to it.')],
 20:[(O(FR,'Nevermere-flat-rock-the-fairway.png'),'The Fairway. He asked. I said tomorrow.')],
 21:[(O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The whole ring, from where you drew it.')],
}
