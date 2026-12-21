# The Fairway plate manifest (2026-12-20, under Chazz's delegation). Same shape as assets-book3.py: key = chapter number,
# 0 = frontispiece; item = (absolute path, caption in Hannah's voice). Chazz: nothing from any image of the 2002 timeline;
# every image here was rendered for The Fairway from its own text (visual/prompts/fairway-*.md, cover-the-fairway-*.md).
import os
RENDERS=os.environ.get('NEVERMERE_RENDERS','/Users/chazzromeo/rAI/nevermere-wt/visual/renders')
def R(*p): return os.path.join(RENDERS,*p)
def PL(k): return R('places',f'fairway-place-{k}.png')
def PO(k): return R('portraits',f'fairway-{k}-01.png')
PLATES={
 0:[(PO('hannah'),'The dock under the willow, with the cup on the rail. I did not know I was being looked at.')],
 1:[(PL('lake-from-the-shelf'),'From the last cut. Nobody had said that it was lived on.'),
    (PL('tuxedo-platform-1886'),'Tuxedo, the end of the line. The men in the boats had not got out.')],
 2:[(PL('patio-over-english-rock'),'The patio, at the hour he called breakfast. Loud, I said.')],
 3:[(R('covers','cover-the-fairway-v2a-the-ballroom.png'),'The arch was a boathouse, and the boathouse was a ballroom.')],
 4:[(PL('school-landing-rings'),'The rings nearest the door were the Park\'s. Nobody had said so.'),
    (PL('workboat-at-dawn'),'The chandler\'s gear, dry, in a skiff that was not his. Nobody else saw it.')],
 5:[(PL('chandlers-landing-band'),'The band at the chandler\'s. I had a parcel under my arm and a tune in my head.'),
    (PL('the-post-at-dusk'),'The post. He did not wait for me, and did not look back to see whether I was there.')],
 6:[(PL('red-bricks-path'),'The Bricks. Whatever is said on them is settled by the far end.')],
 7:[(PL('dead-water-january'),'The dead water. The village boat broke it going out, with a sound like a plate.'),
    (PL('gallery-english-rock-december'),'The gallery in December. Two cups, on his account.')],
 8:[(PL('the-arch-at-night'),'The landing, a night with no party. Nobody goes through.')],
 9:[(R('covers','cover-the-fairway-v2b-the-recess.png'),'Two chairs and a lamp he did not light. The whole of what happened there is that.')],
 10:[(PL('the-ball-in-december'),'Lit in the dead season, like a ship. One high window dark on every party night, and lit that one.')],
 11:[(R('covers','cover-the-fairway-v2c-the-platform.png'),'The bench at Tuxedo. The ink is slow with the cold.')],
}
GALLERY_TITLE='The People and the Places'
GALLERY=[
 ('The People','people',[
  (PO('hannah'),'Hannah','Sixteen, by the count the water kept.'),
  (PO('mr-fairway'),'Mr. Fairway','A face older than the rest of him, that did not do much. Three years have not improved that description.'),
  (PO('sir-page'),'Sir Page','Good afternoon, as a finding.'),
  (PO('marian-pell'),'Marian Pell','A great deal of fair hair put up carelessly on purpose.'),
  (PO('clara-ashby'),'Clara Ashby','She looked at the sash and not at me. It did very well.'),
  (PO('tom-harrow'),'Tom Harrow','He looked at me as a boy looks at a new boat on the reach.'),
  (PO('lettie-harrow'),'Lettie Harrow','Four lamps at the canal-meeting, and there had been three.'),
  (PO('amos'),'Amos','With the family longer than the awning. Right about frost half the time.'),
  (PO('mr-panorama'),'Mr. Panorama','Of the island. He does not come to the parties.'),
  (PO('the-cornet'),'The cornet','The Drowned Cat, he said, and wrong in the middle.'),
  (PO('nell-ardery'),'Nell Ardery','From my city. We talked about launches.'),
  (PO('mr-brun'),'Mr. Brun','He drew while the men talked. His name is set down once.'),
 ]),
 ('The Places','places',[
  (PL('tuxedo-platform-1886'),'Tuxedo','New that year. The planks sweated resin.'),
  (PL('harrows-water-room'),'The Harrows\' water-room','A way of living set down round a slip, as a village round a well.'),
  (R('covers','cover-the-fairway-v1-the-slope.png'),'The slope, from our dock','A mile off, through the willows. Where I watched from for a summer.'),
  (PL('slope-by-daylight'),'The slope by daylight','A very large garden kept in perfect order for the use of others.'),
  (PL('patio-over-english-rock'),'The patio','Over the water. Sir Page poured for me first.'),
  (PL('school-landing-rings'),'The school','Thirty boats every morning, and the children in wet to the knee.'),
  (PL('chandlers-landing-band'),'The chandler\'s landing','Rosin and lamp-oil and tobacco, and a tune with no name.'),
  (PL('the-post-at-dusk'),'The post','Set by somebody who wanted a mark to swim to.'),
  (PL('grey-launch-at-dusk'),'The grey launch','One boat among forty. I could have picked it out, and did.'),
  (PL('red-bricks-path'),'The Red Bricks','The single road in a city with no roads.'),
  (PL('dead-water-january'),'The dead water','Nothing passes, so the leaves lie turning for weeks.'),
  (PL('gallery-english-rock-december'),'The gallery over the Village landing','The best coffee on the water, as the sign said.'),
  (PL('limerock-house-in-snow'),'The house on the Limerock','In a winter I did not see it. A house for a family, with no family in it.'),
  (PL('the-arch-at-night'),'The arch','The lake goes in under the house. I was never shown where it goes.'),
  (PL('the-ball-in-december'),'The house in December','Every window but one, and that one lit.'),
  (R('covers','cover-the-fairway-v2c-the-platform.png'),'The platform, the last morning','No smoke. I am counting.'),
 ]),
]
