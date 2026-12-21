# Book Four plate manifest for the official rough draft (lead, 2026-12-20, under Chazz's delegation; ruling 158).
# Same shape as assets-book3.py: key = chapter number, 0 = frontispiece; item = (absolute path, caption in Hark's voice).
# Hark's book may use images of both times: he was in both. Melancholia as itself stays unshown (no image of it exists);
# where a Nevermere image stands for the twin the caption says so in his words. Covers not chosen become plates (see end).
import os
OFFICIAL='/Users/chazzromeo/Desktop/Nevermere/Official'
RENDERS=os.environ.get('NEVERMERE_RENDERS','/Users/chazzromeo/rAI/nevermere-wt/visual/renders')
def O(*p): return os.path.join(OFFICIAL,*p)
def R(*p): return os.path.join(RENDERS,*p)
def PO(n): return R('portraits',f'portrait-{n}.png')
def FP(n): return R('portraits',f'fairway-{n}-01.png')
def PL(n): return R('places',f'place-{n}.png')
def FL(n): return R('places',f'fairway-place-{n}.png')
LP='Laurel Park'; FR='Flat Rock'
PLATES={
 0:[(PO('hark-01'),'Taken in 2002 by a boy with a camera he was not meant to have. I let him.')],
 1:[(R('covers','cover-book-4-v1b-the-door.png'),'A door in a Roman cellar, 1472. The gesture is the same at every door I have stood at since.'),
    (PL('tuxedo-train-track'),'The visible end of a line. Where it goes, Books 1 to 3 leave to this one.')],
 7:[(O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'Her drawing, built. The second time it was built it was smaller and I am not going to show you where.')],
 8:[(PL('laurels-house-lay-estate'),'The house, 1758. I am writing at the table behind the second window from the left.')],
 9:[(PL('the-wall-from-the-park'),'The Stone of Melancholia. Its twin was called the Stone of Nevermere. Each wall said: there is another.')],
 10:[(FL('tuxedo-platform-1886'),'The platform in 1886. A girl of sixteen by the water’s count got down from that train with one bag.')],
 12:[(FL('the-ball-in-december'),'The first Ball, December 1888. The water said I founded them. I named them. She founded them.')],
 13:[(PL('melancholia-door-under-the-city'),'A door under a city. I built two. This is the one that was left.')],
 14:[(FL('the-arch-at-night'),'The arch, autumn 1889. The Board found the water the next morning and gave it one name to remember.'),
     (PL('flat-rock-chamber'),'The warm room under Flat Rock. I set this door before I needed it. That is the whole of my method.')],
 15:[(O(LP,'Laurel Park-Limerock.png'),'The path, first frost, 1998. She went up it. I went the other way, to the hill.')],
 17:[(FL('limerock-house-in-snow'),'The house on the Limerock. A woman of my choosing lived on this water a hundred and sixteen years, and I am not giving you the number she kept.')],
 18:[(O(LP,'Nevermere-boats-board-launch.png'),'Grey boats, December 2002. I counted them from the hill. So did she, and her count was better.')],
 19:[(O(LP,'Laurel Park-Standing-Water-Tunnel.png'),'The way down under Flat Rock. He went along it with his hand on the wall. I had built it for that hand.')],
 21:[(R('covers','cover-book-4-v1c-the-table.png'),'Her table, her lamp, her journal closed. The hand is mine. The window looks at the wall.'),
     (PL('the-library-shelf'),'The shelf by the door. Hers is the room. Theirs are the three. This one goes last.')],
}

GALLERY_TITLE='The People and the Places'
GALLERY=[
 ('The People','people',[
  (PO('hark-01'),'Hark','Mr. Panorama, to the water. James Panorama, to a stone in the Park. I keep the first name and sign with the third.'),
  (PO('andrew-copeland-02'),'Andrew','Fifty, in 1453. Fifty the last time I saw him. I have described him. I have not explained him.'),
  (PO('laurel-lay-01'),'Laurel','Howl, before 1754. She drew the city. I built it. The water has the credit the wrong way round, and I let it.'),
  (PO('bishop-01'),'Bishop','Dale Plackers. Second of the twenty-two, and brilliant, and I trained him. Both of those sentences are mine to carry.'),
  (PO('aretha-01'),'Aretha','Older than the company that recruited the rest of us. She carried the girl across a century asleep and did not age by a day.'),
  (O('People','Nevermere-people-alicia.png'),'Alicia','Of Melancholia; a Royal. She lit the lamp in their window red. The colour of the fortress lamp is hers, not mine.'),
  (FP('hannah'),'Hannah','The girl from the school on the water. Chosen by me, dosed by me, put on a train by me. The one name the other four books never say.'),
  (FP('mr-brun'),'Mr. Brun','Sent to her by me, over for the dam works. They kept a house quietly for a century. The quiet was mostly hers.'),
  (FP('mr-panorama'),'James Panorama, 1888','What the water saw of me in the 1880s: a boat picked out of forty, and a name it would bury the next autumn.'),
  (PO('eve-laswell-01'),'Eve','The woman at the top of the path. Who she is, Sophie’s book keeps, and I keep it with her.'),
  (PO('sophie-laswell-01'),'Sophie','Two, in a ruin. Five, under a table. Twelve, at a door. Thirteen, on a path. Seventeen, in a room I did not arrange.'),
  (PO('clay-brun-01'),'Clay','Two, in the same ruin. Seventeen, with his hand on a wall. The hour between those was his and this book leaves it to him.'),
  (PO('lamar-artare-01'),'Lamar','The girl from the Revolution. Sent to find them. I put a note in a file to give her a way out, and she took the harder one.'),
 ]),
 ('The Places','places',[
  (PL('laurels-house-lay-estate'),'Laurel’s house, the island','Built 1758. Kept since. Written in, as of this year.'),
  (PL('the-wall-from-the-park'),'The Stone of Melancholia','The wall round the Park. Named for the other city so that this one would not forget it had a twin.'),
  (O(LP,'Melancholia village-cove-aerial-with-mouth.png'),'The ring','The plan, as it stands here. The other one stood the same, smaller, and does not stand.'),
  (PL('tuxedo-train-track'),'The track at Tuxedo','The near end of the line. I rode it. The last train that ran on it did not come back.'),
  (FL('tuxedo-platform-1886'),'The platform, 1886','Where she got down.'),
  (PL('melancholia-door-under-the-city'),'A door under a city','Old stone in older stone. A hand flat on it. A dark that smells of nothing.'),
  (PL('flat-rock-chamber'),'The warm room','Under Flat Rock, under the keeper of the door’s house. Set to open on one autumn a hundred and nine years on.'),
  (FL('the-arch-at-night'),'The arch','Where a man from over the mountain went into the water in 1888, and where the war came up in 1889.'),
  (O(LP,'Laurel Park-Limerock.png'),'The path','First frost, 1998. A woman at the top of it who said she was an aunt.'),
  (PL('south-cove-dec-05'),'The room on the hill','Built before it was needed. The lamp is red because a window in the other city was.'),
  (FL('limerock-house-in-snow'),'The house on the Limerock','Hers, from 1908 to May 9, 2002. A room behind a wall in it that nobody found.'),
  (PL('the-library-shelf'),'The shelf','The room they opened. The low shelf by the door. Four books and a journal.'),
 ]),
]
