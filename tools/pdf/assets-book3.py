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
 0:[(R('portraits','portrait-sophie-laswell-03b.png'),'The boy took this. I am looking at the lamp.')],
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

# Back-matter gallery (Chazz 2026-12-20): the people and the places, in the narrator's voice. See visual/people-and-places.md.
GALLERY_TITLE='The People and the Places'
GALLERY=[
 ('The People','people',[
  (R('portraits','portrait-sophie-laswell-03b.png'),'Sophie Laswell','Me. The boy took it. I am looking at the lamp.'),
  (R('portraits','portrait-laurel-lay-01.png'),'Laurel','You, at the sill. I was under the table.'),
  (R('portraits','portrait-aretha-01.png'),'Aretha','In a doorway, looking at each thing in turn.'),
  (R('portraits','portrait-alicia-01.png'),'Alicia','The laugh took her whole face.'),
  (R('portraits','portrait-hark-01.png'),'Hark','Of no year.'),
  (R('portraits','portrait-eve-laswell-02b.png'),'Eve Laswell','The family I was given.'),
  (R('portraits','portrait-clay-brun-02.png'),'Clay Brun','The boy. I said I would not describe him. The camera did it.'),
  (R('portraits','portrait-lamar-artare-02.png'),'Lamar Artare','The girl who was sent. Fair hair, up.'),
  (R('portraits','portrait-rachel-snyder-04a.png'),'Rachel Snyder','She gave me her coat.'),
  (R('portraits','portrait-pete-mart-02.png'),'Pete Mart','Uncounted.'),
  (R('portraits','portrait-kennedy-votolato-01.png'),'Kennedy Votolato','Her arm.'),
  (R('portraits','portrait-page-pinker-01.png'),'Page Pinker','In the hall door, as she was in his.'),
  (R('portraits','portrait-huron-01.png'),'Huron','He ran in.'),
  (R('portraits','portrait-juztin-pinker-01.png'),'Juztin Pinker','One of the ones who stood in the door.'),
 ]),
 ('The Places','places',[
  (O(LP,'Sophies Perch.png'),'The porch','Where this is written. The fire pit is cold.'),
  (R('places','place-the-wall-from-the-park.png'),'The Wall','From here you can see it. They call the stone by the name of the other place.'),
  (R('places','place-laurels-house-lay-estate.png'),'Your house','A wooden room, a long table, a stone sill. The first thing I kept.'),
  (R('places','place-melancholia-street-and-water.png'),'The other city','Not this one. You could not tell from here. That was the point of it.'),
  (R('places','place-melancholia-door-under-the-city.png'),'The door under the city','Steps down from the water. Nothing else to see, which is how he built it.'),
  (R('places','place-melancholia-unswept-landing.png'),'The landing','At the bottom of our street. Nobody had swept it. That is how I knew.'),
  (O(LP,'Laurel Park-Standing-Water-Tunnel.png'),'A door under the water','Not that one. Like it.'),
  (O(LP,'Laurel Park-Limerock.png'),'The Limerock','The first water I saw here, at thirteen.'),
  (R('places','place-school-water-dec-02.png'),'The school','A boy going down to the water with his hand on the wall.'),
  (O(LP,'Nevermere-the-step-and-the-cup.png'),'The Step','The boy, fourth from the left, was him.'),
  (R('places','place-south-cove-dec-05.png'),'The window','The red is the lamp. I lit it every night for four years.'),
  (R('places','place-the-club-ball-night.png'),'The Club','He built it here in your name. I was told so across a table.'),
  (R('places','place-cafe-mondamin-the-cup.png'),'The cup','Mondamin, a quarter to five. The handle turned.'),
  (O(LP,'Nevermere-boats-board-launch.png'),'Grey boats','A Sunday afternoon, before any dock knew why.'),
  (R('places','place-brun-front-room.png'),'His front room','I was carried to it. The one wrong thing in it was where the girl was looking.'),
  (O(FR,'Flat-Rock-Enclosure.png'),'The house that shows a roofline','The first board was under it.'),
  (O(FR,'Nevermere-flat-rock-the-fairway.png'),'The Fairway','He asked. I said tomorrow.'),
  (R('places','place-flat-rock-chamber.png'),'The warm room','A door, the dark, a warm room, a path. Nothing of how.'),
  (R('places','place-the-library-shelf.png'),'The shelf','Your mark is on it. Three lines from a point.'),
  (R('places','place-tuxedo-train-track.png'),'The track','The near end of the line I was told of. I never traced it.'),
  (O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The ring','From where you drew it.'),
 ]),
]
