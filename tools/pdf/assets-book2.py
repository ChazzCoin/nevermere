# Book Two plate manifest for the official rough draft (lead, 2026-12-19, under Chazz's delegation).
# Same shape as assets-book1.py: key = chapter number, 0 = frontispiece; item = (absolute path, caption in Lamar's voice).
# Images: Chazz's corpus at OFFICIAL and approved renders in RENDERS. Captions assert nothing the chapters do not.
import os
OFFICIAL='/Users/chazzromeo/Desktop/Nevermere/Official'
RENDERS=os.environ.get('NEVERMERE_RENDERS','/Users/chazzromeo/rAI/nevermere-wt/visual/renders')
def O(*p): return os.path.join(OFFICIAL,*p)
def R(*p): return os.path.join(RENDERS,*p)
LP='Laurel Park'; FR='Flat Rock'; PW='Plantation Walk'; FP='Five Points'
PLATES={
 0:[(R('portraits','portrait-lamar-artare-02.png'),'Taken by you. I did not know you had the camera. I knew where you were standing.')],
 1:[(O(LP,'Hillside Maner Master Image.png'),'The porch where the toast was. Fourteen minutes and some seconds.'),
    (O(LP,'Laurel Park-Limerock.png'),'The Limerock, the long way home. Sixty-one willows from the mouth to the bend.')],
 2:[(R('places','place-school-water-dec-02.png'),'The school from the water, eight in the morning. The meeting was not at the school.')],
 3:[(R('places','place-the-quarry-dec-03.png'),'The quarry, a mile up the back cut. You wanted to walk. We walked.')],
 5:[(O(LP,'Sophies Perch.png'),'The house up the hill. I never went to it.')],
 7:[(O(PW,'Nevermere-plantation-walk-the-walk.png'),"Plantation Walk. Rachel's water, before.")],
 8:[(R('places','place-the-club-ball-night.png'),'The Club on Ball night. I came in white, with my shoes in my hand.')],
 9:[(O(LP,'Nevermere-house-water-door.png'),'The water door. I knew that house by the sound of the door.')],
 10:[(O(PW,'Nevermere-plantation-walk-canal.png'),'The last real day. I finished every sentence.')],
 11:[(O(LP,'Melancholia village-cove-square.png'),'The Village square-dock, a quarter to five. The brazier was lit.')],
 13:[(O(LP,'Nevermere-boats-board-launch.png'),'A Board launch. Four minutes and some seconds from the path to the floor.')],
 16:[(O(LP,'Laurel Park-Standing-Water-Tunnel.png'),'Under the Park. The wall on the left is the lake. Nobody explained it to me either.')],
 18:[(O(LP,'Laurel Park high school side shot - 2.PNG'),'The school. The records are kept by the year a child came into it.')],
 19:[(R('places','place-the-dam-dec-03.png'),'The dam, the third of December. You listened. I timed it. An hour and fifty-one minutes.')],
 21:[(O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The whole ring, from above. I will be allowed back to it one day.')],
}

# Back-matter gallery (Chazz 2026-12-20): the people and the places, in the narrator's voice. See visual/people-and-places.md.
GALLERY_TITLE='The People and the Places'
GALLERY=[
 ('The People','people',[
  (R('portraits','portrait-lamar-artare-02.png'),'Lamar Artare','Me. You took it. I did not know you had the camera.'),
  (R('portraits','portrait-clay-brun-02.png'),'Clay Brun','You, in the coat, counting.'),
  (R('portraits','portrait-rachel-snyder-04a.png'),'Rachel Snyder','Arms crossed at me. She was right to.'),
  (R('portraits','portrait-pete-mart-02.png'),'Pete Mart','On the dock, before.'),
  (R('portraits','portrait-kennedy-votolato-01.png'),'Kennedy Votolato','Before the sling.'),
  (R('portraits','portrait-ron-zanaty-01.png'),'Ron Zanaty','Hearing everything.'),
  (R('portraits','portrait-fake-wittle-01.png'),'Fake Wittle','Too close, as always.'),
  (R('portraits','portrait-whitney-taylor-01.png'),'Whitney Taylor','Humming something I did not know.'),
  (R('portraits','portrait-matt-smith-01.png'),'Matt Smith','Shorts in the snow.'),
  (R('portraits','portrait-page-pinker-01.png'),'Page Pinker','In the hall door.'),
  (R('portraits','portrait-arcadia-snyder-01.png'),'Arcadia Snyder','The first of December. You know why there is no later one.'),
  (R('portraits','portrait-sophie-laswell-03b.png'),'Sophie Laswell','The girl on the hill. I watched the porch, not her.'),
  (R('portraits','portrait-hark-01.png'),'Hark','His hands were still and not warm.'),
  (R('portraits','portrait-andrew-copeland-02.png'),'Andrew Copeland','He sat on the floor with me and was in no hurry.'),
  (R('portraits','portrait-bishop-01.png'),'Bishop','The suit, no coat, the dead fire.'),
  (R('portraits','portrait-dale-plackers-01.png'),'Dale Plackers','He read my own account back to me in a good voice.'),
 ]),
 ('The Places','places',[
  (O(LP,'Hillside Maner Master Image.png'),'Hillside Manor','Your house. The porch where the toast was.'),
  (R('places','place-artare-suite.png'),'The Artare Suite','The east guest room. I moved the lamp.'),
  (O(LP,'Laurel Park-Limerock.png'),'The Limerock','We skipped and went down it.'),
  (R('places','place-the-wall-from-the-park.png'),'The Wall','The first thing I was told about and the last thing I understood.'),
  (O(LP,'Sophies Perch.png'),'Her porch','Three years of looking up at it.'),
  (R('places','place-snyder-house.png'),'The Snyder house',"Rachel's water."),
  (R('places','place-smith-dock-quarter-to-five.png'),'The Smith dock','A quarter to five.'),
  (O(LP,'Nevermere-house-water-door.png'),'The water door','I knew the house by the sound of the door.'),
  (O(LP,'Melancholia village-cove-square.png'),'The Village','The slough, a quarter to five. The brazier is lit.'),
  (O(LP,'Nevermere-boats-board-launch.png'),'The launch','The one that came for me. Two men in grey, a leather folder.'),
  (O(LP,'Melancholia Village mere-held-water-passage.png'),'The passage','Under the Village. The walls are the lake.'),
  (R('places','place-the-club-ball-night.png'),'The Club','Ball night. I was there in white and barefoot.'),
  (O(LP,'Nevermere-boats-fon-brun-settled.png'),'The Fon Brun','Settled at the senior dock, the cabin lit under the water.'),
  (O(PW,'Nevermere-plantation-walk-canal.png'),'Plantation Walk','The canal, the last day.'),
  (O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The ring','The whole of it. I will be allowed back one day.'),
 ]),
]
