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
 5:[(O(LP,'Sophies Perch.png'),'Her porch. Three years of watching it before I told anyone.')],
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
