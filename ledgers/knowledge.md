# Knowledge

Who knows what, when. The single highest-leverage ledger for
mystery, conspiracy, ensemble, or serialized work. Most
continuity failures are knowledge-state errors: a character
acting on what they "should" know but haven't been shown
learning, or failing to act on what they DO know.

The `continuity-discipline.md` rule reads this file. The
`/knowledge-update` skill writes to it. The `continuity-checker`
agent audits prose against it.

---

## How to use

- **One section per secret / fact.** Each section is a
  per-character × per-time matrix.
- **Matrix rows = characters.** Matrix columns = time points
  (typically scenes, or units).
- **Cell = knowledge state.** Knows / doesn't know / believes
  false version / suspects.
- **Audience knowledge is a row.** The audience is a character
  in this ledger.
- **Update after every scene** (use `/knowledge-update`).

---

## Per-secret template

```
### Secret: <name / one-line summary>

**What it is:** <a sentence>
**Source / canonical location:** <bible/<file>.md if applicable>

| Character    | Knows? | Learned (when, how)        | Believes (if false version) | Notes |
|--------------|--------|----------------------------|------------------------------|-------|
| <Character>  | yes    | <Unit/Beat, source>        | —                            | <…>   |
| <Character>  | no     | —                          | <cover story they hold>      | <…>   |
| Audience     | yes    | <Unit/Beat>                | —                            | <…>   |
```

---

## Secrets

<!-- Add per-secret sections as the story develops. Common
     categories worth tracking:

     - Identity secrets (who someone really is)
     - Backstory secrets (what happened in the past)
     - Conspiracy secrets (what's actually going on)
     - Capability secrets (what someone can actually do)
     - Object secrets (what an object actually is or means)
     - Relationship secrets (who's actually allied / enemies /
       lovers / related)

     Don't pre-author secrets the story hasn't introduced.
-->

### Knowledge event IDs

Format `K-MMDD-NN`: day of the story, then order. `-00` is a state
the prose shows Clay already holding at the start of the day. Other
ledgers cite these IDs. Paths are `manuscript/part-1-whos-the-girl/`.

**Sun Dec 1 (Ep 1)**

- **K-1201-00** (prior state shown on the page). Clay: his parents are
  dead and buried a year and a half before the writing (`01:95`;
  `04:50-52`). He found them, the morning after the night they were
  killed (`01:19`, "the morning I found them"; added 2026-12-10 per
  review #13). The ring on its chain is the last thing they handed
  him, the night before ("just a Tuesday", `04:94-98`). Four killings
  on the water in the month before Dec 1, none named by the Board
  (`01:194-215`). Lamar pressed her forehead to his neck three or
  four times that week; he logged it and drew no line (`01:244-258`).
  Pete's founding legend: he had heard it nine times before
  (`02:208-210`).
- **K-1201-01** Dock, from Pete. Present: Clay, Lamar, Pete, Rachel,
  Matt, Kennedy. The legend of the five-thousand-year-old man: Nevermere
  is man-made and almost five thousand years old. Founding families
  claimed: Snyder, Stone, Zanaty, Wittle, Taylor. One man built the
  foundation and is said to be still on the water: "Hark". Records go
  back to the year 100. Quiet for about two hundred years, then one
  Gilded Age document credits "an old man named Hark". The steam
  engine was here early, "someone had to be hiding it"
  (`02:142-191`). Kennedy hears it as new (`02:115-121, 169-177`).
  Clay does not laugh this time (`02:212-214`).
- **K-1201-02** Dock, from Arcadia. Present: the six above. McWaters is
  dead. Water-wide curfew, signed by the Board. Arcadia "hears"
  Pinkerton Law is coming; a train load is due in Tuxedo in three to
  five days (`02:270-293`). Rachel asks twice whether he is serious
  (`02:280-286`).
- **K-1201-03** Dock, observed by Clay. Lamar looks at Clay, not at
  Arcadia, when the news lands. Nov-2003 Clay reads it as "not the
  face of a girl who had just heard new news" (`02:312-332`).
  December-2002 Clay draws nothing from it on the page; the reading
  is written in November.
- **K-1201-04** Dock, observed by Clay. Kennedy: "I have to be home
  before my parents notice I am gone." She does not look at Matt, and
  he does not look at her. Flagged as such in Nov 2003, with no
  inference drawn (`02:336-353`).
- **K-1201-05** Bedroom, from Clay to Lamar. Why he never wears the
  ring: putting it on would end "the middle of the sentence". No one
  else has been told (`04:94-119`). Lamar's answer: wait until he is
  ready (`04:127-132`).
- **K-1201-06** Bedroom, observed by Clay. Lamar's hand stops an inch
  above the ring and draws back. "I thought nothing of it that night"
  (`04:149-161`).

**Mon Dec 2 (Ep 2)**

- **K-1202-00** (prior state shown on the page). Clay: Lamar told him on
  Fri Nov 29 at the Rock Cafe about a Monday Junior Board meeting
  (`05:124-126`). He knows the name Van Buuren from "a thing I built";
  it lives "in exactly one place, and the place is mine" (`05:316-326`;
  the how withheld). Sophie Laswell is a senior and a friend; she asked
  him to meet her at Mondamin at five, which she had never done
  (`07:79-88`). Ron's earphones carry no music, since eighth grade;
  Clay has never told him he knows (`06:80-84`). Huron is from the
  Park, a year younger (`06:150`). The Machine has walked the tunnels
  under the Captive Mind for a hundred and seven years and never
  reached an end (`08:171-180`). The school monitors were "the
  furniture" to him until this day (`06:38-43`).
- **K-1202-01** Balcony, from Lamar. Present: Clay, Lamar. She has a
  Junior Board project meeting (Park Walk theme, Mrs. Taylor wants it by
  Thursday); "The Board's sending somebody by"; the Board "tell[s] us
  everything" (`05:113-137`).
- **K-1202-02** Clay's dock, observed. A Board launch drops Vance at
  7:52; "The Board does not send anyone anywhere before nine"
  (`05:162-172`, flagged).
- **K-1202-03** Fon Brun, from Vance. Present: Clay, Vance. Vance is the
  Board's liaison to him (`05:197-202`). The Board's list "for the
  water", with Vance's reasons: Arcadia (first with the news before the
  Board read it; back on the water in the fall; had the curfew before
  it was signed); Kennedy and her father (father off the water three
  nights, untraced at the fuel docks); Mrs. Zanaty (to the Board twice
  since October asking); Van Buuren ("three directions and no face",
  Flat Rock); and, after a hesitation and Clay's pressing, Lamar (her
  hours; three November departures from the Park after midnight; this
  morning's meeting not on the Junior Board calendar; on the water
  since fourteen with no "before") (`05:250-398`). Clay tells Vance
  "Never heard of him" of Van Buuren (`05:331`). He sets Lamar's name
  "on a shelf": neither believes nor disbelieves (`05:417-432`). Vance
  says he does not believe it (`05:405-406`).
- **K-1202-04** LPHS entrance, observed. Fourteen Board monitors, two to
  each of seven doors, the same as any Monday, the morning after the
  curfew (`06:34-61`, flagged).
- **K-1202-05** Hallway and stairs, observed. Nobody says *who*
  (`06:73-78`). A passing junior girl says the Machine rigs games
  (`06:106-112`).
- **K-1202-06** Chemistry, from Huron. Present: Clay, Huron, the class.
  "Mr. McWaters has been found dead in his home this morning"
  (`06:161`). McWaters has a son, Donnie, at the middle school
  (`06:182-188`). Clay's arithmetic: Arcadia and the Board had him dead
  before nine Sunday; his house found him Monday morning: "eleven
  hours", flagged, no answer drawn (`06:165-180`).
- **K-1202-07** PROJECTION booth, observed. Vance arrives without being
  called: followed, or knew where to go; Clay did not ask
  (`06:224-226`).
- **K-1202-08** Stadium wall, from Pete and Neko. Present: Clay, Pete,
  Matt, Fake, Billy, Neko, Page, Vance. Bridgewater's tackle, the Dawson
  kid, has a hidden knee; their coach is his uncle (`06:313-329`).
  Clay's inference, flagged "softly": the Board knows the way the
  Machine knows; "the Board is a Machine" (`06:339-346`).
- **K-1202-09** Brun house, observed. Empty, before a quarter to five (hour not given);
  Lamar's mug on the drainboard; no word of where she is
  (`07:17-25`).
- **K-1202-10** Cafe Mondamin, witnessed. An unnamed old woman, a
  Monday regular, says "Hark" to the slough four times, rising, then
  seizes and goes on breathing the word; a medical launch takes her
  "where they take everybody", a place Clay does not know
  (`07:94-183`). The name is no longer only Pete's legend
  (`07:125-132, 210-220`).
- **K-1202-11** Cafe Mondamin, from Sophie by text. *cant make it
  tonight. im sorry. another day. —S*. No reason (`07:190-199`).
- **K-1202-12** Basement Table, from the table. Present: Clay, Evan,
  Shin, Ben, Matt Aurthur, Graham. "Five weeks": one so far
  (`08:94-110`). Clay says the killer is "not from here"; Graham:
  "Or it's always been here." Clay has no answer (`08:117-142`).
- **K-1202-13** Vault corridor, from the lantern freshman, then
  witnessed. Present: Clay, the five Basement Table members above, five
  of Sunday's seven. The corridor has an end: a metal door, floor to
  ceiling and wall to wall, no handle, hinge or seam seen; the
  temperature of a hand; smells of iron like the Step and the Cup; a
  knock goes in and does not come back; six pushing do not open it
  (`08:155-265`). The air turns warm partway down, at a fixed place
  (`08:196-197, 280-282`). The ring is not mentioned.
- **K-1202-14** Clay's bedroom, observed. Lamar in real sleep. He does
  not ask, or think to ask, where she was since a quarter to eight
  (`08:291-297`).

**Tue Dec 3 (Ep 3)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`09`-`12`).
Only Clay and Lamar are on the page. "Nov 2003" marks what Clay says he
sees now and did not see on the day.

- **K-1203-00** (prior state shown on the page). Clay: he is the Machine's
  President; six boys stood before the door the night before and he told
  them "nobody raises anything" (`09:50-52`; K-1202-13). A curfew on the
  water, a train "somewhere in the hills with men on it", and a principal
  "dead for a day and a half", the Board "had not changed the furniture"
  (`09:53-56`; K-1201-02, K-1202-06). He has not slept properly since
  Saturday (`09:40-41`; Q17). He has been through every drawer of the
  house since June and found no page saying why this house
  (`09:197-200`). He knows the old woman at Mondamin and her word and has
  told no one (`10:53-59`; K-1202-10). The Board's list and Lamar's place
  on it are not mentioned on the page today (K-1202-03). He has walked the
  vault corridor the night before (`10:124`; K-1202-13). Pete "thinks I'm
  being romantic" about the dam night (`11:188`).
- **K-1203-01** Bedroom, from Lamar. Present: Clay, Lamar. "We're not
  going." One day with nothing happening: "I want it before —", stopped;
  "Before it gets cold." (`09:44-73`). Dec-2002 Clay lets her have the
  sentence; Nov 2003 flags "I did not hear the gap then" (`09:72-73`).
- **K-1203-02** Kitchen, observed. The father's lake chart is out; she
  puts a finger down four times; "It's the only one we've got"
  (`09:113-129`). Dec-2002 Clay reads "the only day we're skipping";
  Nov 2003 flags it and does not say what he thinks it means
  (`09:126-129`).
- **K-1203-03** Hillside Manor, observed from the Fon Brun. Present: Clay,
  Lamar. The gatepost plate (name and *Laurel Park Historical Trust*, no
  date); "said to be the first home built in Laurel Park"; the Park's
  records have years for the dock, the balcony, 1895 and 1914 and none for
  the house (`09:159-180`). His parents restored it for ten years and made
  it a monument; no page anywhere says why this house (`09:182-203`).
  Clay's observation, flagged CANON? (`09:164`). From Clay's own search
  since June, not new today; new is that it is said to the audience.
- **K-1203-04** The Limerock, observed. Present: Clay, Lamar. Three
  houses she has him idle at (Fisher boathouse, old Carrow place, white
  house with a rope swing); she looks "longer than a favorite thing
  needs ... the way you look at a thing you are not going to see again"
  (`10:21-42`). Dec-2002 Clay: "I thought it was the light"; he took them
  for her favorite things (`10:35-42`). Nov 2003: "I think I know what she
  was doing now. I am not going to write it" (`10:34`).
- **K-1203-05** Melancholia Village, Clay's choice. Present: Clay, Lamar.
  He does not look at the Mondamin deck and does not tell her about the
  old woman and the word: "the first time I kept a thing from her on
  purpose" (`10:53-59`). Lamar is not shown knowing about her. She feeds
  him bread "the way she had been doing for three years" (`10:63-67`).
- **K-1203-06** The dam, Clay's own reading (no document). Present: Clay,
  Lamar (he tells her none of it). The dam is granite, the same as the
  dock and quarry, not the wall's stone; "cut *older*", bigger courses,
  tighter joints; its tool marks match those in the corridor under Flat
  Rock, which he walked the night before and did not connect until he
  stood on the dam (`10:110-131`). "Somebody held the water up *first*";
  the iron again: "the Step and the Cup and the door and now the dam"
  (`10:151-154`). He "said nothing" and would do it again (`10:149-163`).
  CANON?-flagged (`10:131`).
- **K-1203-07** The dam, from Lamar. Present: Clay, Lamar. She goes to the
  iron pin and puts her hand on it. "It still sounds like it knows
  something." "Some of it." "It told me I was going to sit here with you
  ... The first night. I didn't believe it. I was —" (the small pause) "I
  was not in a place in my life where I believed things like that"
  (`10:229-256`). She gives her age as eighteen, with a pause before it
  (`10:257-262`); Nov 2003 flags the pause and records it "the way I
  recorded the heron". Her hand flat on the granite is set beside "the
  way she had put it over the ring in the dark two nights before",
  which Clay says he thought of only now (`10:242-246`).
- **K-1203-08** The dam, retold (Nov 2003, audience). The first night:
  Clay fourteen and three weeks a Machine member, on the lip at night;
  Lamar in a small aluminum boat with a hand light; "What are you
  doing?" "Listening."; she tied to the iron pin; bread torn and shared;
  "It sounds like it knows something." "It does." "Then we'd better stay
  until it tells us." Neither asked the other's name (`10:167-225`). Clay
  "never once, until this entry, told anyone what she said"
  (`10:224-225`). Not new to Clay on Dec 3.
- **K-1203-09** The Brun quarry, observed. Present: Clay, Lamar. She goes
  first down the steps, as always; stands ankle-deep in the water; "If I
  could keep one day of all of them, I'd keep this one, and I'd keep it
  here." Clay answers "you can keep them all", "the kind of thing a boy
  says who has never had to choose" (`10:297-330`).
- **K-1203-10** English Rock passage, observed. Present: Clay, Lamar. A
  two-person-wide cut a quarter mile long, unsigned, dry; Clay, for the
  first time, does not ask who cut it (`11:43-54`). "Don't say anything"
  (`11:66`); she holds his hand "the way you hold a thing on a boat when
  the boat moves" (`11:73-74`).
- **K-1203-11** The Red Hills, from Clay to Lamar and back. Present: Clay,
  Lamar. Clay says aloud that he does not know what school is for since
  his father died and "nobody's holding the trowel" (`11:112-128`). Lamar:
  "Nobody was building you. You were building you. They were holding the
  ladder ... You're *up*. ... Look up." (`11:142-153`). "It's not over ...
  I have —" (pause) "some experience with things feeling over. They almost
  never are." "The beginning. Of the part where it's yours."
  (`11:157-167`).
- **K-1203-12** The Red Hills, from Lamar. Present: Clay, Lamar. Why it
  felt like they already knew each other: she used to think "pattern",
  now "there are people you're built to recognize ... like a lock is built
  for one key ... That's not romance. That's engineering." "Who made us."
  "I don't know, Clay. Whoever makes things. Ask the dam." (`11:195-216`).
  Nov 2003: "I am underlining these in November and I did not underline
  them in December" (`11:218-220`).
- **K-1203-13** The Red Hills, from Lamar. Present: Clay, Lamar. "What kind
  of person could you be loved into being?" "Yes." She takes his face in
  both hands, which she had never done (`11:238-251`). "I am —" (pause)
  "I am a different thing than I was when I tied up at your dam. Not
  better behaved. *Different.* Something in me that was pointed one way is
  pointed another way, and I didn't do it, and you didn't do it on
  purpose, and it's done, and it can't be undone, and I would not undo it
  if I could." Love is "the only thing that ever has" changed what a
  person is (`11:255-270`). Dec-2002 Clay takes it as love; "I did not
  extrapolate" (`11:280`).
- **K-1203-14** The Red Hills, observed. Forehead to the side of his neck,
  the way she did on the porch on Sunday; he counts; "longer than any of
  them" (`11:274-278`).
- **K-1203-15** The Artare Suite, from Clay's memory. Present: Clay,
  Lamar. The sign at a tall woman's eye height; how the east room came to
  carry her name: the fifth week of Lamar staying late, his mother's "Your
  friend", his father's index card, "No sir. It has my name on it", the
  sign painted a year later (`12:22-67`; CANON?-flagged, `12:69`). Nov
  2003: his parents gave a fourteen-year-old a room "inside five weeks";
  his father never looked at her "like a question he had been asked too
  early" but "the way he looked at a well-cut stone"; Clay has "only
  begun, only this month" to wonder whether love and that look "were ever
  two different things" (`12:74-86`). The Dec-2002 Clay does not hold the
  wondering.
- **K-1203-16** The landing, observed. Present: Clay, Lamar. At the fork her
  head turns right, a quarter turn, toward the Suite's hall, for a breath;
  "Your room." Dec-2002 Clay "thought nothing of it"; Nov 2003 reads it as
  looking at "a *time*" (`12:90-113`).
- **K-1203-17** Clay's bed, observed. She does the sheets corner by corner,
  leaves the blinds up, leaves the set at the foot of the bed off;
  "Thank you for the day"; she sleeps first, "the real one"; he lies
  awake counting what he has (`12:117-142`).
- **K-1203-18** The coda (Nov 2003, audience). Four times she stopped
  short of the end of a sentence (*Before. Eighteen. Some experience. I
  am.*) and once her head turned right; Clay did not hear them on the
  day, laid them on the page "where it fell", "The column has a name now.
  I have not written the name on it", "I am not drawing the line"
  (`12:146-171`; `12:109-113`).

**Wed Dec 4 (Ep 4)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`13`-`16`).
Clay is on the page all day; Lamar is on it only in the morning kitchen
(`13`). "Nov 2003" marks what Clay says he sees now and did not see on the
day. Nothing on the page names ETA, Hark, the ring as a key, or
Melancholia.

- **K-1204-00** (prior state shown on the page). Clay: Tuesday is "the floor
  I was standing on" (`13:94-98`; K-1203-13, -14). The Machine meets at
  seven tonight (`12:170`; `13:37`). Park Walk is due Thursday and Mrs.
  Taylor wants it first (K-1202-01; `13:76-77`). The Board's list has
  Lamar last; he shelved it (K-1202-03). He knows the name Van Buuren as
  "a thing I built" and has "mentioned it twice" without telling the
  notebook how (`15:170-179`; K-1202-00). Graham's "Or it's always been
  here" is on the table (K-1202-12). Arcadia is first on his Monday list
  (`14:171-172`; K-1202-03). Mrs. Zanaty is on the Board's list for
  asking questions (`14:200`; K-1202-03). Lamar told him on Sunday to wait
  until he is ready (`15:327`; `04:121-137`; K-1201-05). The vault door
  exists and is not connected to anything (K-1202-13). The train has not
  arrived (K-1201-02). He has not yet given the audience Whitney Taylor
  (`13:137-139`). He has been coming to the Captive Mind since he was
  fourteen and sat as President "since I had taken the President's chair"
  (`15:25-33`).
- **K-1204-01** Brun kitchen, from Lamar. Present: Clay, Lamar. She is up
  first, doing eggs in his shirt; "You have the Machine at seven. Eat
  something before Five Points"; she knows his Wednesday better than he
  does ("the boat with the blue stripe": he "bought half a boat" on Matt
  Aurthur's talking). The chart is back on its nail, hung the night before
  unasked (`13:20-61`). Dec-2002 Clay: "I thought that was luck." Nov 2003:
  "we were *already*", "on the far side of it, at seventeen" (`13:51-63`).
- **K-1204-02** The door, from Lamar. Present: Clay, Lamar. "I'll be late
  tonight"; Park Walk "is due tomorrow" and Mrs. Taylor will want it before
  the Board; "Go sneak your children out in the boat"; she knows he has
  taken the boat out after every Wednesday meeting since he was fifteen
  (`13:71-86`). She goes down the bank one step at a time, "the way she
  comes up and not the way she goes down": Dec-2002 Clay "thought was the
  cold"; Nov 2003 "have thought about since" and flags it (`13:88-92`).
- **K-1204-03** LPHS, observed. The same fourteen men at the same seven
  doors (K-1202-04); the hall's word is now *train*; a Zirconia boy swears
  he heard it "up in the cut above Tuxedo" in the night and that his
  father went out on the porch to listen; Clay does not believe him and
  writes it down; unverified (`13:107-116`). Nobody mentions Monday in
  chemistry (`13:118-119`).
- **K-1204-04** LPHS halls, observed. Lamar twice at a distance, on the
  stairs with two Junior Board girls and a roll of paper under her arm, and
  alone at the end of the long hall by the trophy cases, "looking at
  something in a case I could not see". She does not see him; he does not
  go to her. Dec-2002 Clay: "A girl looks in a trophy case." Nov 2003:
  "I am going to go and look" (`13:121-131`).
- **K-1204-05** The wall at three, observed. Present: Clay, Pete, Matt,
  Fake, Ron, Whitney. Nobody says *curfew*, *five* or *Board*; Page Pinker
  is not on the gate; Clay does not know what to do with it (`13:133-150`).
  Whitney sings under her breath; Ron listens (`13:137-142`).
- **K-1204-06** Five Points, observed. A quarter to six, no queue on the main
  cut; the decks have their chairs stacked, half the windows dark, stick
  boats racked. "Three days of curfew, and the only city on the lake had put
  its chairs up." "Fear is a thing you can see" (`14:40-65`). First time he
  has seen the fear rather than heard it (`14:9-12`).
- **K-1204-07** The back room, from Rachel. Present: Clay, Pete, Rachel,
  Matt, Fake, Ron, Whitney, Doyle. Pete counts three days without a death
  ("Nobody's dead since Sunday"); Rachel: "My brother's been out every
  night this week. ... He comes in at four. He won't say where. He won't say
  to *me*." Everyone hears and says nothing. Clay files it under Arcadia
  beside Vance's claim (K-1202-03) (`14:148-176`).
- **K-1204-08** The back room, from Whitney and Ron. Whitney's mother, who
  "never wanted" her home by dark, met her at the dock "last night" with a
  light, in her coat over her nightgown, standing there since the sun went
  down; "She didn't say what she was scared of." Ron, from the corner:
  "Mine too" (`14:180-201`). Mrs. Zanaty is the one named on the Board's list
  (K-1202-03).
- **K-1204-09** The back room, from Clay and Rachel. Present: as above.
  Clay's first statement of the position: "Nobody our age has been touched
  ... every name is a grown man or a grown woman ... somebody with a
  *chair*"; the mothers' lights "are not for you" (`14:205-214`). Rachel:
  "Your parents had chairs, Clay." Clay: "Yes. They did." Rachel, hand on
  his chest: "I'm sorry. I'm not sorry. Be careful." Nov 2003: she was
  right; the line he had drawn was "between the safe and the dead" and she
  "drew it where it belonged. Between the dead and the *next*"
  (`14:216-244`).
- **K-1204-10** The back-room door, from Whitney. "Where's Lamar tonight?"
  "Junior Board. Park Walk's due tomorrow." "On a Wednesday night." "That's
  what she said." Whitney looks "a second longer than the sentence needed";
  "Okay", "Don't fall in" (`14:252-267`). Clay's count: "two people have
  asked me where she is this week. A boy on a boat and a girl at a door."
  "That is not a pattern" (`14:269-274`).
- **K-1204-11** The back room, Nov-2003 audience and the room's view.
  Whitney Taylor is kind, sings under her breath, stops a party when she
  sings out; Pete, Rachel and Lamar have all said she is in love with Clay;
  he "did not do anything with it. I had Lamar." Ron has loved Whitney "for
  years" in silence; "everybody knew it but Whitney" (`14:106-140`). Not new
  to Clay on Dec 4 except as seen.
- **K-1204-12** The Captive Mind, observed. All six chairs filled, the Seat
  Member's empty; twenty to twenty-five Avatars along the walls, uninvited
  (`15:30-40`).
- **K-1204-13** The Captive Mind, from Shin. The Radio Room has caught
  something on the band for three nights at the same hour: "a carrier,
  then a pattern in the static, then nothing", no words; the boy on shift
  wrote a description; Shin read it out; it was filed "the way the Machine
  has filed shaped static since there was a Radio Room". Clay will not
  describe the shape (`15:51-69`). CANON?-flagged (`15:69`). Dec-2002 Clay:
  "I am asking. Not tonight" (`15:64-67`).
- **K-1204-14** The Captive Mind, from the reps. Ben Lee: Valley Hill wants
  to arm; three families in one house, boats pulled, sleeping in shifts.
  Matt Aurthur: half the Points' decks dark; the fish market closes at four
  from tomorrow. Shin: grey, unlit Board launches on Flat Rock water every
  night since Sunday. Graham: "Outside the wall we've had the chairs up
  since November" (`15:75-110`).
- **K-1204-15** The Captive Mind, from Clay. The Machine does not arm; it
  knows; eyes on every Valley Hill dock by Friday; "Nobody our age has been
  touched"; "Whoever is doing this came onto the water in the fall ... the
  only thing on this water that does not belong" (`15:114-137`). He says
  it better in the chair "and I am not proud of that" (`15:116-118`).
- **K-1204-16** The Captive Mind, observed. Graham says nothing, Ben Lee
  looks at the table, Shin at his hands: "Three of six" (Monday, one). Clay:
  they "let me have the room" (`15:139-156`). Evan: "You did well" (heard
  "from the other side", `15:162-164`). See open-questions Q59 for the
  count.
- **K-1204-17** Nov-2003 audience, the Abyss. After his parents died Clay
  built "the Abyss": five people, "the only thing in my life I have ever
  kept from Lamar", paid by a route the Machine does not see; he has seen
  four and never Van Buuren, who asked through Huron not to be met and
  plans in block capitals "in a hand I would know anywhere now and have
  never seen attached to a wrist"; the fifth is in Flat Rock. Clay "reached
  for a name" and does not know where he got "Abyss" (`15:181-207`). Monday's
  Board boy saying *Van Buuren* he told no one (`15:209-213`). CANON?-flagged
  (`15:215`). Not new to Clay on the day; new to the audience.
- **K-1204-18** The Tech Room, from the runner. Present: Clay, an unnamed
  fifteen-year-old Plantation Walk runner. The bench under the window is
  where Abyss material is left; Kango and Kongo are absent. "From Van
  Buuren ... He said in your hand" (`15:219-236`). The manila folder, soft
  at the edges, perhaps half an inch of paper, a doubled grey rubber band,
  *ARTARE* in block capitals on the tab in the hand he knows (`15:242-254`).
  Clay takes it.
- **K-1204-19** The Tech Room, Clay's act. His thumb goes under the band,
  feels it give, and stops; he puts his nose to the edge, once: "Manila and
  cold and the boy's coat. No cedar. No her ... Paper *about*"; he takes his
  thumb out, puts the folder in the back pocket of his father's leather
  school bag behind the chemistry book, band on, and buckles it
  (`15:261-293`). He did not open it and did not ask the boy anything
  (`15:299`).
- **K-1204-20** Nov-2003 audience, what he did not do. He did not ask Huron
  "the next day or any day that week" what Van Buuren had been doing on
  Lamar Artare, "and who had told him to, and what *and her family* meant"
  (`15:299-303`). He did not open it on the dock, at home or on Thursday
  (`15:303-306`). "I was *fucking afraid* ... Of the morning after I knew"
  (`15:322-325`). "She had told me on Sunday to wait until I was ready. I
  was not ready" (`15:327-329`). The phrase *and her family* has no source
  on the Dec 4 page (the tab reads one word, `15:251-254`): Q60.
- **K-1204-21** The Brun house, observed. A quarter past nine, dark, no
  lamp left on; her mug on the drainboard, the chart on its nail. "*she said
  late*": "the whole of the arithmetic" (`16:19-46`). He takes the Fon
  Brun's key and blankets and leaves the house dark "so she would have a
  light to turn on" (`16:44-46`).
- **K-1204-22** The pickups, observed. Seven people come over the rail, look
  at the dark cabin door, look at him and do not say her name; "seven people
  who, on the fourth of December, each separately decided not to ask".
  Dec-2002 Clay noticed it; Nov 2003: "They had all been asked where she was
  by then, I think. By each other ... I think they had agreed on something.
  I did not know it then" (`16:88-99`).
- **K-1204-23** The Zanaty dock, from Ron. "She's asleep. I waited till she
  was asleep": Mrs. Zanaty stood on the dock with a light the night before
  and Ron put her to bed before he broke her curfew (`16:67-73`).
- **K-1204-24** The open lake, observed. The Fon Brun can take water into
  her lower hull and sit a foot off the surface; Clay "uses it for
  curfews"; nobody else on the lake all night, no Zirconia boat, no
  fisherman, no Board launch (`16:105-128`). Whitney sings under her breath;
  Ron "did not look at her" (`16:141-162`).
- **K-1204-25** The engine box, from Rachel. Around eleven: "Where's Lamar,
  Clay?" "Junior Board. Park Walk's due tomorrow." "On a Wednesday. Till
  eleven." "Okay." (`16:166-194`). Clay holds the folder between his boots
  and says nothing; "the only person on that boat who knew what was in my
  bag was me, and I did not know either" (`16:186-190`). Count: "Three,
  Joel. A boy on a boat, a girl at a door, a girl on a bow ... I am not
  going to say what three is" (`16:198-204`). Flag: *three*, "Boxed".
- **K-1204-26** The Brun house, half past one, observed. Dark, unchanged
  since a quarter past nine; mug, chart, made bed, nobody in it; the bag on
  the chair by the door, folder inside, unopened; he sleeps alone, dreams of
  the dam (`16:231-251`). Not told: where Lamar is.

### Secret: Lamar is ETA

**What it is:** Lamar Artare is an ETA infiltrator. She was among the
ETA agents who killed the Bruns.
**Source / canonical location:** `characters/lamar-artare.md`;
`characters/supporting.md:90-91`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes | before the story | — | Canon holder. On the page Dec 1 the only residue is the look at Clay (K-1201-03) and the hand over the ring (K-1201-06). |
| Clay | no | — | Girlfriend of three years (`04:32`) | Dec 1: he records both residues and reads neither. Must not half-know in Week 1 (audit § Knowledge-curve spoilers). |
| Pete, Rachel, Matt, Kennedy, Arcadia | not shown | — | — | The Dec 1 prose gives no on-page sign. Canon puts Arcadia's suspicion and Rachel's knowing later (`characters/supporting.md:8-12`; `characters/rachel-snyder.md` Drives). |
| Audience | suspects (flagged) | Ep 1, dock (`02:312-332`) and bedroom (`04:149-161`) | — | The Nov-2003 flags point at her without naming anything. |
| Clay (Ep 2) | no | — | — | Dec 2: the Board's list names her (K-1202-03); he shelves it, neither believing nor disbelieving. Not a half-knowing: no line is drawn (`05:417-438`). |
| Vance / the Board (Ep 2) | suspect | before Dec 2, Board sources unstated | — | On the list for her hours, three November departures, an off-calendar meeting, no "before" (`05:390-398`). Vance: "I don't believe it" (`05:405`). |
| Audience (Ep 2) | suspects (flagged) | Ep 2, Fon Brun | — | "I am less sure now" of her watching the boats "the way you watch rain" (`05:103-104`). |
| Clay (Ep 3) | no | — | A girl who loves him; the day is "the whole case for the defense" (`09:28-30`) | Dec 3: he is given four stopped sentences, three long looks at houses, "pointed one way ... pointed another" (K-1203-01, -04, -07, -11, -13, -16) and reads none as a line: "I did not extrapolate" (`11:280`); "I am not drawing the line" (`12:163`). The Board's list is not mentioned on the page today. No half-knowing on the page. |
| Lamar (Ep 3) | yes | before the story | — | On the page, only residue: she tells him she is "a different thing than I was when I tied up at your dam" (`11:258-263`). She is not shown acting on anything. The spine's off-page reading ("saying goodbye without saying it") is writer-side. |
| Audience (Ep 3) | suspects (flagged) | Ep 3, all four scenes | — | Nov-2003 Clay tells the audience he thinks he knows what she was doing (`10:34`) and refuses to write it, and lays the stops and the head turn side by side (`12:157-163`). Third plant of this weight in Week 1: see foreshadow FS-01. |
| Clay (Ep 4) | no | — | A girl who is "late" for Junior Board; he holds a folder about her, unopened | Dec 4: a Van Buuren folder tabbed *ARTARE* is put "in his hand" and he does not open it (K-1204-18, -19); he sees her twice at a distance, once at a trophy case, and thinks nothing of it (K-1204-04); three people have asked where she is (K-1204-10, -25) and he names the count and draws nothing from it ("I am not going to say what three is", `16:200-202`). The Board's list is recalled, still on the shelf (`15:315-316`). Nothing is read; no line drawn on the Dec 4 page. |
| Lamar (Ep 4) | yes | before the story | — | On the page only the kitchen and the door (K-1204-01, -02): she knows his Wednesday, says she will be "late", goes down the bank one step at a time. Not shown after about 7:30 a.m. except at a distance at school (K-1204-04). |
| Whitney, Rachel (and Vance, Dec 2) | not shown | — | — | Each asks where she is (K-1204-10, -25; K-1202-03). Nothing on the page says what any of them suspects. The seven at the pickups "had agreed on something" (K-1204-22): Nov-2003 guess, not shown. |
| Van Buuren (the folder's author) | not shown | — | — | Someone in the Abyss has put together a folder under her family name and sent it up (K-1204-18); who ordered it is not on the page (`15:299-303`). Canon: Van Buuren is Hark (`bible/factions.md:140-143`); Clay does not link them. |
| Audience (Ep 4) | suspects (flagged) | Ep 4, scenes 1, 3, 4 | — | The folder (`15:242-334`), the trophy case (`13:121-131`), the dark house and "she said late" (`16:37-42`, `16:246`). The spine asks the reader to "notice" (`plot/part-1-week-spine.md:268-270`). The folder is the plot-mandated heavy plant; weight accounting in foreshadow FS-01. |

### Secret: Hark is real and still on the water

**What it is:** The founding-legend man, Hark, is real, alive and present
in Nevermere.
**Source / canonical location:** `characters/hark.md`; `bible/mythology.md`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | no | — | Folk legend, heard ten times (K-1201-00, K-1201-01) | The first night he does not laugh at it (`02:212`). |
| Pete | no | — | Legend, "loose facts, some solid" (`02:142-147`) | The teller. |
| Kennedy | no | — | Hears it as new on Dec 1 (`02:115-121`) | — |
| Lamar, Rachel, Matt | not shown | — | — | Present; no reaction on the page. |
| Audience | name only | Ep 1, dock (`02:166`) | — | Name planted; nothing explained. |
| Clay (Ep 2) | no | — | The name exists outside the legend (K-1202-10) | "Not a suspect… not a legend… not a man. A sound" (`07:217-220`). Says it once aloud, alone (`07:227-230`). |
| The old woman at Mondamin | not shown | — | — | Says it at the water until it is all that is left of her (`07:110-169`). What she knows is not on the page. |
| Audience (Ep 2) | name only | Ep 2, Mondamin | — | Episode title *Oh Hark!*; still nothing explained. |
| Clay (Ep 3) | no | — | The old woman and "a word" he keeps from Lamar (`10:56-59`) | The word is not spoken on Dec 3; he does not look at the Mondamin deck (`10:54-55`). |
| Lamar (Ep 3) | not shown | — | — | Not told about the old woman. Shown nothing about Hark. |
| Audience (Ep 3) | name only | — | — | Not repeated; "an old woman and a word". |
| Clay (Ep 4) | no | — | — | The word does not appear on Dec 4. Van Buuren, who sent the folder, is not linked to Hark or to anyone (K-1204-17, -18). |
| Audience (Ep 4) | name only | — | — | Nothing new on Hark. |

### Secret: the ring is the key

**What it is:** The Bruns' ring opens the Captive Mind vault door (and
the time machine).
**Source / canonical location:** `notes/inconsistencies.md § The ring`
(Closed)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | no | — | A keepsake. On the Step he calls it "the key to it all" as rhetoric (`04:77-81`) | — |
| Lamar | not shown | — | — | Her hand stops over it (K-1201-06). The spine reads this as her choosing not to take it (`plot/part-1-week-spine.md:128-131`); that reading is writer-side, not on the page. |
| Audience | no | — | — | Only the hand beat. |
| Clay (Ep 2) | no | — | — | Sees the door (K-1202-13); the ring is not mentioned on Dec 2 and the door is not connected to it. "Nobody builds a wall and calls it a door" (`08:259-260`). |
| Audience (Ep 2) | no | — | — | Iron at the Step, the Cup and the door, laid side by side, no line drawn (`08:234-237`). |
| Clay (Ep 3) | no | — | — | The ring is not in the Dec 3 scenes. Nov 2003 only: her hand flat on the dam stone is set beside "the way she had put it over the ring in the dark two nights before ... I did not think of that on Tuesday; I am thinking of it now" (`10:242-246`), and "the hand over the ring" is listed again in the coda (`12:109-111`). No inference drawn. |
| Audience (Ep 3) | no | — | — | Two backward cross-references to the Ep 1 hand beat (FS-03). |
| Clay (Ep 4) | no | — | — | The ring does not appear on Dec 4. The word occurs only as iron rings beside Five Points doors (`14:25`) and as Lamar's "boat key" (`13:72`). |

### Public fact: McWaters dead, curfew, Pinkerton Law

**What it is:** McWaters was killed Sun Dec 1 night. The Board has
signed a water-wide curfew. Pinkerton Law arrives by train in Tuxedo.
**Source / canonical location:** `notes/inconsistencies.md § McWaters`
(Closed); `bible/world.md:187-188`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Arcadia | yes | before he reaches the dock; source unstated | — | Says "I hear" of the Pinkertons (`02:292`). |
| Clay, Lamar, Pete, Rachel, Matt, Kennedy | yes | Dec 1, dock (K-1201-02) | — | Huron's Mon Dec 2 announcement at school comes after this. See open-questions § "McWaters: dock Sunday vs found Monday". |
| Audience | yes | Ep 1, dock | — | — |
| Clay (Ep 2) | yes, plus the official version | Dec 2, chemistry (K-1202-06) | — | "Found dead in his home this morning", eleven hours after the dock; flagged, unresolved (open-questions Q19). |
| Huron, the chemistry class, the school | yes | Dec 2 morning; Huron's source unstated | — | The hallway already had *Pinkerton* from the night before (`06:67-71`). |
| Donnie McWaters | not shown | — | — | Clay sends Huron to sit with him (`06:182-188`). |
| Clay (Ep 3) | yes | Dec 3 morning, recalled | — | "A principal had been dead for a day and a half and the Board had not changed the furniture" (`09:53-56`); "on Monday a man I knew was dead and I told three boys to pretend they were furniture" (`11:120-122`). Nothing new on the cause. "Day and a half" from the Sunday-night killing fits (Q19 unchanged). |
| Clay (Ep 4) | yes | recalled | — | "A dead man is news for one day and furniture by the third"; the hall's word is now *train* (`13:108-111`; K-1204-03). The Board's launches patrol Flat Rock "every night since Sunday" (K-1204-14). Pete: "Nobody's dead since Sunday" (`14:148`); Rachel: "the last one was a Sunday" (`14:160`), consistent with Q19. The Pinkertons have not yet "gotten off that train" (`15:134-136`). |

### Secret: Van Buuren

**What it is:** Van Buuren is the operational alias inside Clay's Abyss;
Van Buuren is Hark.
**Source / canonical location:** `characters/supporting.md:46-49`;
`bible/factions.md:140-143`; `characters/hark.md:9`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | partly | before the story; "a thing I built" (K-1202-00) | — | Knows the name as his own; does not know Van Buuren is Hark (canon reveal Dec 13). The Abyss is not named on the page. Tells Vance "Never heard of him" (`05:331`). |
| Vance / the Board | name only | before Dec 2, "from three directions" | A suspect, "no face", Flat Rock (`05:333-335`) | How the Board has it is unexplained (sheet s1e02 open question 3). |
| Audience | name only | Ep 2, Fon Brun | — | Told Clay knows the name and that he is withholding how (`05:316-321`). |
| Clay (Ep 4) | partly (more) | before the story; now told to the audience (K-1204-17) | — | Van Buuren is the fifth member of Clay's Abyss, in Flat Rock, never met, asked through Huron "not to be met", plans on paper in block capitals "in a hand I would know anywhere now" (`15:200-207`). Today Van Buuren sends a folder tabbed *ARTARE* by a runner and asks that it go "in your hand" (K-1204-18). Clay does not link Van Buuren to anyone; Monday's Board boy saying the name is remembered, told to no one (`15:209-213`). CANON?-flagged (`15:215`). |
| Vance / the Board (Ep 4) | name only | — | — | Not on the page Dec 4. How the Board has the name remains unexplained (Q32). |
| Huron (Ep 4) | yes (the go-between) | before the story | — | Named only as the one through whom Van Buuren asked "not to be met" (`15:205`) and as the person Clay "did not ask" (`15:300`). Not on the page. |
| Audience (Ep 4) | yes (the Abyss's shape) | Ep 4, scene 3 | — | Told the Abyss exists, has five, and Clay has never seen the fifth (`15:181-213`). No link to Hark. |

### Secret: the Captive Mind door

**What it is:** a giant metal door at the end of the vault corridor under
the Captive Mind; the ring opens it.
**Source / canonical location:** `bible/captive-mind.md`;
`notes/inconsistencies.md § The ring` (Closed);
`plot/part-1-whos-the-girl.md:150-163`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The lantern freshman + four of Sunday's seven | the door exists | Dec 2, found it | — | Under Clay's silence order (`08:270-274`). |
| Clay, Evan, Shin, Ben, Matt Aurthur, Graham | the door exists | Dec 2 (K-1202-13) | "There's a mechanism" (Clay) / "no mechanism" (Evan) (`08:253-260`) | Same silence order. No one connects it to the ring. |
| Audience | the door exists | Ep 2 | — | "You are going to be in them a great deal later" (`08:167-169`). |
| Clay (Ep 3) | the door exists; the corridor's tool marks | Dec 3, at the dam (K-1203-06) | — | He links the corridor's tool marks to the dam's, and the door to the iron count ("the Step and the Cup and the door and now the dam", `10:153`), and tells no one. The ring is not in the link. |
| Clay (Ep 4) | the door exists | Dec 2 (K-1202-13) | — | Not mentioned on Dec 4. The Machine's Radio Room static (K-1204-13) is not connected on the page to the vault. |

### Secret: the dam predates the wall / why this house (Clay's own inferences)

**What it is:** Two open columns in Clay's chain of dates, both Clay's
inference with no document: the dam was cut before the wall, by whoever cut
the vault corridor (K-1203-06); and Hillside Manor has no recorded building
year and no page saying why the Bruns restored it (K-1203-03, -15).
**Source / canonical location:** `bible/world.md` gives the dam only as the
meeting place and Hillside Manor only as "said to be the first home"; neither
inference is canon (both CANON?-flagged, open-questions Q38, Q36).

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | suspects | Dec 3, at the dam (`10:110-131`); since June in the drawers (`09:197-200`) | — | Tells no one. "I am building a column" (`09:202-203`). Under *why this house* he now also files "the east room in five weeks" (`12:85-86`). |
| Lamar | not shown | — | — | Clay says nothing of the dam to her (`10:145-149`). She says "Ask the dam" (`11:216`) and "It sounds like it knows something" (`10:211, 238`); the page does not show she means the stone. |
| Audience | suspects | Ep 3 | — | The tool-mark link is the day's Benchmark 1 passage. |

---

## Clay's knowledge curve, by date

The gate for parallel drafting (`files/R1-audit.md` § Recommended
order, item 6). It records what Clay knows by the **end** of each day.
**drafted** means the prose established it (cited by event ID).
**spine** means it is planned in `plot/part-1-week-spine.md` and
`plot/part-1-whos-the-girl.md`, not yet prose: a drafter reads it
as the target, and the fold replaces it with event IDs. "Must not know"
lists the traps from `files/R1-audit.md` § Knowledge-curve spoilers.
Weeks 2 and 3 are added when their spines land (added 2026-12-10).

**Standing "must not know" for Week 1:** Lamar is ETA or killed
his parents. Sophie is the girl ETA hunts (until Sat Dec 7, when the
ball puts her name to "the girl"; see that day; bounded 2026-12-10 per
review #13). Mr. Panorama is Hark. Van
Buuren is Hark. He is Andrew Copeland's alternate self. Votolato is
ETA. Pete was taken by Andrew. Melancholia is the ark. The ring is the
key. Any Nov-2003 line implying Lamar lives.

### End of Sun Dec 1 (Ep 1): drafted

- Knows: K-1201-00 to K-1201-06. Parents dead (public story: a car
  accident, `plot/part-1-whos-the-girl.md:50-51`, not yet stated on the
  page). Four killed on the water in November, the Board silent.
  McWaters is the fifth; there is a curfew; Pinkertons are due in
  Tuxedo in 3-5 days. The Hark legend, as legend.
- Has seen and not read: Lamar's look at the dock; her hand over
  the ring; Kennedy's "before my parents notice".
- Does not know: who killed McWaters, or how. Who killed his parents.
  Note: canon has him knowing that people in uniforms lettered **ETA**
  killed them (`plot/part-1-whos-the-girl.md:24-25`). Ep 1 does not put
  that on the page.
  Ep 1 does put on the page that he found them (`01:19`), so he saw
  the scene; what he saw there is not stated.
- Not recorded on any day: when Clay first holds the question "who is
  the girl?" (`plot/overview.md:47`). Ep 1 does not raise it; the plot
  gives the answer on Dec 7 but not the day the question opens
  (open-questions Q24).

### End of Mon Dec 2 (Ep 2): drafted

- Knows: K-1202-00 to K-1202-14. The Board has a list of five for the
  killings and Lamar is last on it; he has shelved it, neither believing
  nor disbelieving (K-1202-03). The Board holds the name Van Buuren,
  which he knows as his own (K-1202-00, -03). McWaters "found dead in
  his home this morning", eleven hours after the dock news, flagged and
  unresolved (K-1202-06). Fourteen monitors unchanged (K-1202-04). The
  name "Hark" outside the legend, from a stranger (K-1202-10). Sophie
  cancelled without reason (K-1202-11). The Machine's tunnels end at a
  metal door that does not open (K-1202-13). "Not from here" against
  "always been here", both on the table (K-1202-12).
- Lamar's day: "project meeting" is all she told him (K-1202-01); he
  does not ask (K-1202-14).
- Held, on the page: the ring is not mentioned on Dec 2 and never tied
  to the door. Van Buuren is linked to no one. Hark is a sound and a
  legend's name. No line drawn between Lamar's name and her absence.
- Must not know (unchanged): that the ring opens the door; that Van
  Buuren is Hark; Lamar is ETA.
- Replaces the spine entry for Dec 2. Differences from the spine: none
  of substance; Clay's "not from here" position, which the plot puts on
  Dec 4, is already stated on Dec 2 (sheet s1e02 open question 4).

### End of Tue Dec 3 (Ep 3): drafted

- Knows: K-1203-00 to K-1203-18. Nothing new on the mysteries. Place
  knowledge on the page: Hillside Manor (plate, no date, no recorded year,
  K-1203-03); the Melancholia Village bakery (K-1203-05); the dam, the
  Park as a shelf over the lake, the iron pin (K-1203-06, -08); the Brun
  quarry (K-1203-09); the English Rock passage (K-1203-10); the Red Hills
  (K-1203-11 to -14); the Artare Suite's naming (K-1203-15).
- From Clay's own observation only: the dam's granite matches the dock and
  the quarry and not the wall, it is "cut *older*", and its tool marks
  match the corridor's (K-1203-06); Hillside Manor has no recorded
  building year (K-1203-03); the Suite was given in five weeks, not yet
  read as anything on the day (K-1203-15 is a Nov-2003 wondering).
- From Lamar, what she chose to say: "a different thing than I was when I
  tied up at your dam"; "some experience with things feeling over";
  "eighteen"; the dam "told me I was going to sit here with you"
  (K-1203-07, -11, -13). Four sentences stopped short and a head turned
  at the fork, none heard or read on the day (K-1203-01, -07, -11, -13,
  -16, -18).
- Held, on the page: the old woman and the word, kept from Lamar
  (K-1203-05). The dam/corridor link, told to no one (K-1203-06). The ring
  is not mentioned on Dec 3 beyond two Nov-2003 back-references
  (K-1203-07, -18). No line drawn between Lamar and the Board's list; the
  list is not mentioned on the page. Hark, Van Buuren and Sophie do not
  appear.
- Must not know (unchanged): Lamar is ETA or killed his parents; she is
  saying goodbye; the ring opens the door; Van Buuren is Hark; Mr.
  Panorama is Hark; Sophie is the girl.
- Replaces the spine entry for Dec 3. Differences from the spine:
  the spine's place list has "a piece of Flat Rock" (`part-1-week-spine.md:198`; also `plot/part-1-whos-the-girl.md:177-178`);
  Ep 3 stays inside Laurel Park (English Rock is in the Park, bible/world.md
  lists it so). The spine's "Hillside Manor ... Brun family restoration"
  is rendered as his parents' restoration and as his own home (Q36). Nov-2003
  Clay says he "thinks he knows what she was doing" (`10:34`), which the
  spine's "she is fully present" does not say outright (Q41). The Dec 4
  entry, "Holds: an Abyss member's papers", is unchanged.

### End of Wed Dec 4 (Ep 4): drafted

- Knows: K-1204-00 to K-1204-26. A Van Buuren folder tabbed *ARTARE*, handed
  to him "in your hand" by an unnamed Plantation Walk runner, unopened, in
  the back pocket of his father's school bag (K-1204-18, -19). Three people
  have asked where Lamar is: Vance (Mon), Whitney (Wed, door), Rachel (Wed,
  boat); he names the count and will not say what it is (K-1204-10, -25).
  Arcadia is "out every night, in at four" (K-1204-07). The fear is visible:
  Five Points' chairs, mothers on docks with lights, Valley Hill families in
  one house, Board launches off Flat Rock, Bridgewater's chairs "since
  November" (K-1204-06, -08, -14). Three of six reps silently do not share
  his "outside" theory (K-1204-16). The Radio Room has filed shaped static
  three nights running (K-1204-13). The hall says *train*, unverified
  (K-1204-03). Lamar is not home at half past one and "she said late" is all
  he has (K-1204-21, -26).
- Held, on the page: the folder is not opened, no one is asked, and the
  contents are not known; "and her family" is a phrase with no source on the
  page (K-1204-20; Q60). Lamar's name is on the Board's list (shelved
  Monday) and now on a folder (shelved Wednesday); no line is drawn
  (`15:312-318`). The Abyss and Van Buuren are told to the audience; Van
  Buuren is linked to no one (K-1204-17).
- From Nov-2003 Clay only (not known on the day): the seven at the pickups
  "had agreed on something" (K-1204-22); "one at a time, going down" as a
  flag (K-1204-02); "I am going to go and look" at the trophy case
  (K-1204-04); "Where did I get the word" (K-1204-17); the Thursday forward
  hint, "I did not take it out Thursday, when she was gone all day"
  (`15:304-306`), which states Dec 5 ahead of Ep 5.
- Must not know (unchanged): anything in the papers; Lamar is ETA or killed
  his parents; the ring opens the door; Van Buuren is Hark; Mr. Panorama is
  Hark; Sophie is the girl. (Hillside Manor is not named on Dec 4; ruling 16
  allows it from Ep 4 on.)
- Replaces the spine entry for Dec 4. Differences from the spine: (1) the
  spine's "papers on Lamar and her family" (`part-1-week-spine.md:269-270`,
  `295-297`) is drafted as one folder with one word on the tab, delivered by
  an unnamed runner "from Van Buuren" rather than by a named Abyss member
  (sheet s1e04 open question 1; Q60). (2) The spine's "some suburbs
  disagree" with the outside theory (`plot/part-1-whos-the-girl.md:206-208`)
  is drafted as three reps going silent, not arguing (Q33 builds as asked;
  Q59 on the count). (3) The plot's "stadium gathering" is the wall at three.
  (4) The plot's "smoking, drinking" is a bag that clinked and a six-pack;
  nobody smokes on the page (a lost lighter only). (5) Lamar is not on the
  run, as the spine's default has it.

### End of Thu Dec 5 (Ep 5): spine

- Learns, from the Board at Vestavia: the Pinkers take over martial
  law for Laurel Park, Flat Rock and the major three do the same, and
  a train full of soldiers is coming (`plot/part-1-whos-the-girl.md:224-229`;
  roster open, see open-questions Q6). First visit to Sophie's
  hilltop fortress (maroon window, *Enemies*, fire pit). They talk
  about why she has been out of school and who Mr. Panorama is
  (`:230-245`). He first feels "who Sophie actually is"
  (`part-1-week-spine.md:324`).
- No word from Lamar all day (`part-1-week-spine.md:308-309`).
- Must not know: that Sophie is the girl, or that Mr. Panorama is
  Hark. Sophie holds back (`part-1-week-spine.md:330-332`).

### End of Fri Dec 6 (Ep 6): spine

- Daytime Cafe Mondamin with Sophie; the Bridgewater win; Honey and
  the Pot; one quiet minute with Lamar, under-narrated
  (`part-1-week-spine.md:353-363, 390-393`).
- Must not know: Pete is gone. The gang does not notice until Tue
  Dec 10 (`notes/inconsistencies.md § Pete Mart's kidnapping`, Closed).

### End of Sat Dec 7 (Ep 7): spine

- Learns: a drunk's middle-school story at the Poinsettia Ball puts
  the name **Sophie Laswell** to "the girl", and Clay catches it
  (`part-1-week-spine.md:410-411`). At Dancing in the Dark the gang
  finds Arcadia's body, and Clay holds Rachel
  (`part-1-week-spine.md:413-416`).
- Must not know: who killed Arcadia (earliest Dec 11 or Dec 13,
  open-questions Q1). Pete is still unmissed.

### Weeks 2 and 3 (spine-planned, on the writer's rulings of 2026-12-10, `files/R1-rulings.md`)

Every entry below is **spine**: planned in `plot/part-2-week-spine.md`
(Dec 8-14, cited `p2:`) and `plot/part-3-week-spine.md` (Dec 15-22,
cited `p3:`), settled where an option block exists by the rulings in
`files/R1-rulings.md` (cited "ruling N, option X"). No event IDs yet;
the fold replaces each entry with them. Nothing here is earlier than
the spine or the rulings place it. Ep 21 carries two days (Dec 21 and
Dec 22).

**Standing across Weeks 2-3.** Lamar lives, writer-side, and Clay never
learns it in Book 1 (`p3:278`, `p3:1099`, `p3:1406`). Ring: Clay wears it
from Mon Dec 9 (ruling 3; the Week 2 spine marks no RECOMMENDED between
R-a and R-b, `p2:614-622, 1295-1298`, so R-a, Dec 9, applies); he may
suspect it is the key and nobody confirms it to him
(`p2:611-613`). Melancholia as a place name (the Village, the Stone, the
Cafe) is exempt and carries no charge; the word's meaning waits for Dec
21 (ruling 5).

### End of Sun Dec 8 (Ep 8): spine

- Learns, from Rachel on the Red Bricks walk: she believes Lamar is
  hiding something and that Arcadia was looking into her, at Rachel's
  asking (`p2:153`, `p2:268-275`). Clay hears it and says nothing
  (`p2:240-241`). He suspects the girl at the centre is Sophie, without
  knowing how, and wonders who else knows (`p2:152-153`, `p2:226-228`).
  Papers on Lamar's family still unread in his bag (`p2:228, 253-254`).
- Must not know: that Lamar killed Arcadia; that Pete is gone (his
  absence goes unnoticed, `p2:228, 259`); Lamar's needle or deal
  (`p2:256`).
- Alternatives (unruled): Q8.1 (b), Rachel accuses Lamar of the murder
  outright (`p2:276-279`); the default above is (a), the spine's lean
  (`p2:280`).

### End of Mon Dec 9 (Ep 9): spine

- Learns: nothing new (`p2:348`). Clay puts the ring on, in the Artare
  Suite, Lamar watching (ruling 3, R-a; `p2:615-619`); an act, not a
  piece of knowledge.
- Must not know: as Dec 8. The last night he and Lamar sleep in the
  same bed (`p2:365-366`); the page does not mark it as such.

### End of Tue Dec 10 (Ep 10): spine

- Learns: Mrs. Smith is dead (the morning scene is the Smith house or
  Matt coming to Clay; how she dies is Q10.3, `p2:461-462`, `p2:457`). Fake
  and Kennedy were shot and live; the bullet was meant for Kennedy, Fake
  stepped in, her wound is light, she is seen to and home that night, not
  hospitalized (ruling 12, `p2:497-501`). Pete has been missing since
  Fri Dec 6 (`p2:457-458`, `p2:473-475`).
- Must not know: who took Pete; who shot (`p2:155`); that Andrew is
  involved (`p2:259`).
- Alternatives (unruled): who notices Pete first, Q10.2 (a) Rachel,
  (b) Clay counting the five in a hospital corridor (`p2:509-515`); how
  Mrs. Smith dies, Q10.3 (a) news only, (b) same incident as the
  shooting (`p2:516-521`); whether Lamar is on the page, Q10.4 (a)
  yes, the last ordinary sighting (spine lean), (b) no (`p2:522-528`).

### End of Wed Dec 11 (Ep 11): spine

- Learns: Whitney is dead and Ron is gravely wounded and alive; he
  was there (`p2:549-553`, `p2:647-649`). Ron was ETA-aligned and
  Whitney's death turned him (ruling 13; `p3:186, 1058-1062`). The door
  opens to him when he walks up to it: the time-machine vault, the first
  door; machine and vent seen, nothing further opened or named (ruling
  3; `p2:564-569`, `p2:606-613`). Arcadia told Dev to trust only Clay
  (Dev; `p2:561-563`). A Pinker says Lamar murdered Arcadia, and that
  the Pinkers watched and stood down on Arcadia's order; Clay hears it
  and sets it aside (ruling 1, option 11-A (A); `p2:570-572`,
  `p2:583-597`, `p2:650-652`). Lamar cannot be found; he finds Rachel
  in her place (`p2:629-631`).
- Must not know: that Lamar is ETA or killed Arcadia (the sentence is
  heard, not accepted; ruling 1); where Lamar is (with Hark, never
  shown, `p2:634-635`); that Whitney was Hark's Godrick (`p2:636-639`);
  that the ring is the key (he may suspect, `p2:611-613`); the deeper
  threshold and the library (`p2:609-611`).
- Mr. Wittle and Sam Lovato are dead; Clay learns it today at the
  Captive Mind weekly, or on Dec 12 (see alternatives; `p2:556-558`,
  `p2:701-712`).
- Alternatives (unruled): Q11.1 (a) news of Mr. Wittle and Sam Lovato
  at the Captive Mind Dec 11 (spine lean for Wittle if budget holds),
  (b) held to Dec 12 (`p2:701-712`); Q11.5 how Ron's turn reaches
  Clay: the only route the spine offers is (b) Ron tells Clay something
  on English Lane only an insider would know (`p2:734-742`; the spine
  leaned (a), "not this week", which ruling 13 overrides on the day but
  not on the mechanism).

### End of Thu Dec 12 (Ep 12): spine

- Learns: Lamar's letter, read as farewell, not confession (ruling 1,
  option 12-A (A); `p2:791-800`); found by Clay and Rachel (`p2:760`),
  written Dec 7 (ruling 31). It holds an account of the night his
  parents died, which he reads as a girl remembering the worst night of
  his life; he does not catch the second reading (`p2:794-798`), and
  *fight back ... avenge them* (`p2:765-766`). The hidden room off his
  parents' office: files on every friend and every friend's family, a
  database of the lake (`p2:770-773`). "Royal" is an organization
  sworn to protect a young girl living on the lake; he gets it half
  right and does not yet know his parents were Godricks (`p2:774-778`).
  A single page on an untraceable man; he guesses Hark, and guesses Hark
  leads the ETA, which is wrong (`p2:779-781`, `p2:841-842`). Kennedy
  comes to him with evidence about her father; he has her followed and
  scouts with her; the mission does not confirm it (`p2:782-786`,
  `p2:842-844`). A Day of Mourning is in the title (`p2:787`; its form
  is Q12.3, below). The name Mr. Panorama keeps turning over
  (`p2:863`).
- Must not know: that the letter was planted as Hark's exit cover
  (`p2:760-762`, `p2:829-832`); that his guess about Hark leading the ETA is
  wrong (`p2:781`, `p2:848`); that his parents were Godricks
  (`p2:776-777`); that Votolato is ETA (`p2:785-786`); "Melancholia"
  appears nowhere in the room (`p2:777-778`); where Lamar is
  (`p2:872`); Sophie is the girl (the shape is there, the click is held
  for Dec 13, `p2:822-826`).
- Alternatives (unruled): Q12.3 the Day of
  Mourning: (a) public and lake-wide, with a roll-call of Mrs. Smith,
  Whitney, Mr. Wittle and Sam Lovato, (b) the gang's own private day
  (`p2:883-892`); Q12.5 whether Nov-2003 Clay has caught the
  letter's second reading: (a) no, he reads it as he read it then, (b)
  yes, forward hint in tone only (`p2:898-905`); Q12.6 what sends him to
  Mr. Panorama: (a) a file points there, (b) his own leap
  (`p2:906-915`); Q12.7 Whitney's Godrick role: (a) her file in the
  hidden room is unlike the others, (b) Hark tells him Dec 13
  (`p2:916-921`); Q11.1 (b) puts Mr. Wittle and Sam Lovato's news here
  rather than Dec 11.

### End of Fri Dec 13 (Ep 13): spine

- Learns, from Hark and the Pinkers at Mr. Panorama's: Mr. Panorama is
  Hark, the Pinkers have long known him; Hark tells him a family
  secret, a question his parents taught him, and Clay confirms it
  (`p2:939-942`). Sophie is the girl;
  protect her at all costs (`p2:943-944`). He rescues her from the boat
  in Flat Rock; Van Buuren hands her over and shows his face
  (`p2:945-951`). From Huron and then Lamar herself, in his house:
  Lamar was ETA and killed Arcadia; this is the first time Clay knows
  (ruling 1, option 13-A (A); `p2:954-958`, `p2:971-975`). He sees her
  fall, is pulled from the room in the chaos, and never sees the body
  again; Lamar is dead to him (ruling 4, option 13-C (A); `p2:1030-1039`,
  `p2:1069`). From Hark, in fragments Clay pulls and turns over (ruling
  2, option 13-B (A); `p2:982-1000`): time is a god, "the mother nature
  of the universe. Always wins"; the word Alignment; the Oust, by which
  Born Curious (founded 2,829 AD by a team led by Andrew Copeland) was
  taken over by Bishop and became the ETA; that Hark has lived about
  five thousand years; that Clay's parents were Godricks, of the
  Sacred Society called the Royal Godricks (`p2:985-998`). That night
  he realizes Hark and Van Buuren are the same man (`p2:961-962`,
  `p2:1071-1072`).
- Must not know (ruling 2, option 13-B (A); `p2:1001-1010`,
  `p2:1072-1074`): that he is the boy or Andrew Copeland's alternate
  self; Melancholia and the ark; the catastrophe; Sophie's origin
  beyond "the girl"; the library; that Lamar lives or that her death
  was staged; that Pete was taken by Andrew; that Votolato is ETA; who
  the telling partner is (`p2:1064`).
- Alternatives (unruled): Q13.5 whether Hark names Andrew Copeland:
  (a) yes, as BC's founder only, (b) "the founder", unnamed until Week 3
  (`p2:1151-1155`; `p2:990-992` lists the name under what Hark may say,
  and `p3:430-431` conditions Dec 16 on (a)); Q13.3 the partner:
  (a) present and unnamed, (b) named (`p2:1137-1143`); Q13.1 the safe
  question: (a) the writer supplies it, (b) Clay will not write it
  down (`p2:1126-1130`); Q12.7 (b) puts Whitney into Hark's telling.

### End of Sat Dec 14 (Ep 14): spine

- Learns: all of Dec 13, plus that the Abyss opened the vault door
  without him, by their own means: the first door, relocked to anyone
  without the ring (ruling 3, option 14-B (A); `p2:1197-1208`,
  `p2:1230-1231`). A Midnight Ball is held, a real society ball with
  the old families closing ranks (ruling 7, option 14-A (A);
  `p2:1181-1190`). The Machine meets in his living room; the assignment
  is to find the ETA (`p2:1242-1244`).
- Must not know: as Dec 13; the deeper threshold, which answers only to
  Sophie and him, stays shut and unnamed (`p2:1206-1208`); who Clay is
  waits for Dec 21 (`p2:1227`); Lamar is "dead", casket closed Dec 15
  (`p2:1224`, `p2:1263`).
- Alternatives (unruled): Q14.1 who goes to the ball: (a) Clay alone,
  (b) Clay with Rachel (`p2:1274-1280`); Q14.2 whether Sophie goes down
  the tunnel: (a) no (spine lean), (b) yes (`p2:1281-1287`).

### End of Sun Dec 15 (Ep 15): spine

- Learns: the funeral and the graveyard, with Sophie a step behind
  him: Lamar's tombstone, closed casket (ruling 4; `p3:210-212`,
  `p3:274-278`). Evan Stone brings word of a man captured trying to
  reach the room at the end of the tunnel, Oasii (`p3:217-219`). From
  Oasii, the war's shape and not its history: the ETA is in Nevermere in
  force, wants the girl, Bishop is real and close, the killings are
  chosen, not random (15-A, CHOSEN, ruling 33; `p3:235-239`). Votolato
  is tailed through innocuous places, speaks to a suspicious figure, and
  walks into a clothing store in Flat Rock Village and does not come out
  (`p3:224-227`, `p3:296-300`). Clay suspects Votolato; he does not know
  (`p3:300`). He opens the Dec 4 papers on Lamar's family tonight
  (Q15.3 (a), ruling 33; contents flagged `<!-- CANON? -->` and kept
  short of what the confession gave, `p3:367-378`). Nobody says why the
  casket is closed (Q15.1b (a); `p3:354-359`).
- Must not know: Melancholia and the ark (15-A, ruling 5; `p3:240`);
  the boy (`p3:241`); Votolato is ETA (`p3:242`, `p3:304`); Oasii's
  Godrick side (`p3:243`, `p3:289`); that Lamar lives (`p3:278, 288`).

### End of Mon Dec 16 (Ep 16): spine

- Learns, from his interrogators in the white room: the ETA wants
  Hark's location and the girl's (`p3:402-404`, `p3:484-486`). From the
  woman: the ETA hunts a *boy* Lamar had been searching for, "possibly
  Pete"; Clay has nothing to give and does not know about a boy
  (`p3:405-408`, `p3:486`). From Simone Westgrey in the next cell: she
  is Hark's agent, sent to save him; Bishop was once Hark's protege and
  travel partner and they broke over Alignment as a gift or a weapon;
  the house is the ETA's and they are hunting a girl whose face they do
  not know (16-B (A), CHOSEN, ruling 33; `p3:409-411`, `p3:452-459`).
  Simone dies in his arms in the breakout (`p3:415-417`). From Pete,
  that night: he was taken at Honey and the Pot by a man in a white suit
  and a bright green tie, Andrew Copeland, taught "the ways of a
  traveler", and sent back to help protect Clay and Sophie; he came back
  with Mr. Taylor, Mr. Bruce and the Pinkers (16-A, ruling 10;
  `p3:422-430`). Clay does not see Andrew; Andrew is never on the page
  (ruling 10; `p3:556-558`). Sophie was moved to her fortress while he
  was gone (15-B (B), CHOSEN; `p3:263-267`, `p3:472-474`).
- Must not know: that he is the boy or Andrew's alternate self; he
  reads the woman's "boy" as Pete and "protect Clay and Sophie" as the
  job Hark gave him Dec 13 (`p3:432-447`, `p3:493`); where or when Pete
  went; Pete's account of Bishop's machinery; anything of Lamar's exit
  (`p3:432-436`); Howl, Melancholia, why Hark wants Clay alive beyond "he
  said you matter" (`p3:457-459`); where the white room is, he never
  learns (Q16.2 (a); `p3:545-550`); the woman's name (`p3:551-555`).

### End of Tue Dec 17 (Ep 17): spine

- Learns: the house fills with Pinkers, Royals, the gang and Rachel and
  they vow to protect Sophie (`p3:570-573`). The ETA attacks; Mr.
  Votolato reveals himself as ETA, seen across the water or the lawn
  (Q17.1 (a); `p3:576-579`, `p3:690-698`). The house falls; the
  defenders escape through a secret passage; the ETA takes Sophie,
  Rachel and Page Pinker, because they cannot tell which girl is she
  (ruling 26, 17-A; `p3:580-583`, `p3:595-601`, `p3:644-647`). Mr.
  Fisher and Willason Pinker are dead (ruling 26; `p3:602-608`). Eve
  Laswell is among the Royals, unexplained, an aunt protecting a niece
  (Q17.2 (a); `p3:699-703`). The Captive Mind's bunker opens and the
  younger members go below; Clay's house has its own bunker (ruling 27,
  17-B; `p3:615-621`).
- Must not know: where the girls are held (the Dec 18 plan gives it);
  who gave the house away; Oasii's side; the boy (`p3:650-651`);
  Eve is Sophie's future self (`p3:592-593`, `p3:703`).

### End of Wed Dec 18 (Ep 18): spine

- Learns: the Valley Hill house is an allies' hideout, kept up behind a
  ruined face, reached through Illene and Laila (`p3:717-723`,
  `p3:761-762`). The Machine meets, suburb by suburb, and the allies
  from Valley, Bridgewater and Plantation will fight (`p3:726-733`,
  `p3:762-763`). The girls are held in his own house; Oasii, brought
  from the Brook as the man who knows the ETA, tells them (Q18.1 (a),
  ruling 27; `p3:764-767`, `p3:805-813`). The plan: back to Clay's house
  to ambush the ETA and rescue the girls (`p3:734-735`). Kennedy's
  decision about her father forms tonight, seen only in what she does
  and does not do (`p3:736-739`). Who is dead and who is taken is
  counted aloud (`p3:724-725`, `p3:775-778`).
- Must not know: as Dec 17; Bishop's face (`p3:768`); whose house this
  is (Q18.2 (a), unstated; `p3:814-816`); Oasii's side; the boy;
  Melancholia (`p3:767-768`).

### End of Thu Dec 19 (Ep 19): spine

- Learns, at Clay's house (ruling 27, 19-A): the girls are bait in the
  room, bound, when Bishop speaks (19-D; `p3:911-915`). Bishop is real
  and led the ETA; Clay sees his face (`p3:843-844`, `p3:936-937`). His
  doctrine only (19-C, ruling 27): in the future the two of them can't
  live; a power that shouldn't be touched by man; humanity's destiny
  isn't in living forever or a miracle for life; "this is playing God";
  Clay and Sophie as loopholes (`p3:845-848`, `p3:891-898`). Bishop
  also says, "Your parents did not save the world, Clay. They prolonged
  the crime that destroyed it" (`p3:848-851`); Clay hears it as threat
  or riddle, not history (ruling 32). He leaves knowing he and Sophie
  are "the two of them" and not why (`p3:907-909`, `p3:943-945`).
  Kennedy kills her father and then Bishop, and Clay watches both
  (`p3:854-857`, `p3:939`). Oasii does something in the trap Bishop's
  right hand would not; Clay learns he is on their side by what he sees
  and by the word Godrick, said as they get out (19-B, Q19.2 (a),
  ruling 27; `p3:874-883`, `p3:992-998`). Sophie, Rachel and Page are
  recovered; the Pinkers get Clay and Oasii out (`p3:858-860`,
  `p3:941`). Nobody on Clay's side dies (Q19.1; `p3:987-991`).
- Must not know: why the two of them; Melancholia; the ark; the boy;
  Andrew's alternate self (`p3:945-947`). Bishop does not say "Humanity
  already ended because it deserved to end" or "Nevermere is an illegal
  appeal" (ruling 27, 19-C; `p3:899-906`), nor Melancholia, 1889, the
  word ark, the library, or the name Dale Plackers. Sophie says nothing
  on the page (`p3:916-917`).

### End of Fri Dec 20 (Ep 20): spine

- Learns: Simone, Mr. Fisher and Willason Pinker are buried
  (`p3:1013-1014`). At Simone's grave Hark stands at a distance and has
  one short exchange with Clay, oblique: "one day you'll have to recount
  all of this" or similar; the phrase *Book of Alignment* is not said;
  Clay sees the calm as grief (20-C, ruling 27; `p3:1067-1078`).
  Matt tells him Ron is dead, killed in his hospital bed; Clay goes and
  sees the room after (20-B (A), CHOSEN, ruling 33, Q20.1 (a);
  `p3:1045-1052`, `p3:1101-1103`, `p3:1149-1155`). He already knew Ron
  had been ETA-aligned and turned (since Dec 11, ruling 13;
  `p3:1058-1063`, `p3:1106-1107`). Preparations for Park Walk; the
  Fairway with Sophie, the first kiss; he feels she is more than he
  thought, and is not told (`p3:1021-1030`, `p3:1103-1104`). He sleeps
  at Sophie's house (Q20.2 (a); `p3:1156-1161`).
- Must not know: who he is; Melancholia; the ark; the library
  (`p3:1107-1108`); who came for Ron or how they knew (`p3:1095`);
  that Lamar lives (`p3:1099`).

### End of Sat Dec 21 (Ep 21): spine

- Learns, from Sophie, on her back patio, in her own register ("She
  names what she has to name, and stops"; ruling 2, ruling 5, 21-A, 21-B;
  `p3:1179-1190`, `p3:1203-1226`): that he is the boy she was always told
  she would find; that two children were taken from the burning village
  and Hark took them from Bishop; that he is Andrew Copeland's alternate
  self and the one the prophecy means, fated to save a girl who can
  "unlock everything"; Melancholia, the paired ark, where she was raised,
  its fall in 1889, and Aretha and Alicia dying so she could escape
  forward to about 1998; that Nevermere is an ark; that she knew Howl and
  Hark before 1807 and why she is called The Howl; why she withdrew from
  school; what lies past the second door; and that the same megalithic
  walls ringed Melancholia (`p3:1227-1247`, `p3:1250-1252`, ruling 27).
  Her side, and how she knew him (`p3:1323`). At night, after Sunset
  Arrival, he and Sophie alone open the deepest door and find the
  library, and he stands in it (ruling 3, 21-C, Q21.1 (a); `p3:1198-1201`,
  `p3:1259-1285`, `p3:1455-1461`). Clay can now see that Lamar was
  hunting the girl and found him, as far as Sophie's telling and Lamar's
  confession reach (`p3:1306-1310`).
- Must not know: that Lamar lives; where Melancholia was; the train
  track; the stone's origin; the catastrophe's name; Andrew's pre-cycle
  origin; the archive's name; the contents of Howl's journal
  (`p3:1248-1257`, `p3:1327-1330`); that Eve Laswell is Sophie's future
  self (21-D (B), CHOSEN; `p3:1287-1297`, `p3:1323-1324`).

### End of Sun Dec 22 (Ep 21): spine

- Learns: nothing new (`p3:1411-1413`). The dock with the nine
  (`p3:1365-1368`, `p3:1425-1426`); the stories of the ones they loved,
  among them Fake's father, killed Dec 11 for the side Fake took a
  bullet for (Q18.3 (a); `p3:822-825`).
- Must not know: that Lamar lives (`p3:1406`); the same list as Dec 21.
  The future student in the library is the coda, outside the journal;
  Clay does not know it (ruling 28; `p3:1381-1391`).

---

## Open / unanchored knowledge events

<!-- Sometimes a character learns something but the writer hasn't
     yet decided which secret it points at. Log here as
     temporary; promote to a secret entry when the picture
     clears. -->

---

## See also

- `bible/mythology.md` — many secrets are mythology
- `bible/factions.md` — secrets often have faction-level holders
- `characters/` — character files note secrets they hold
- `ledgers/foreshadow.md` — how each secret gets planted before
  it's revealed
- `ledgers/negative-space.md` — off-page learning events
- `continuity-discipline.md` rule reads this file
- `/knowledge-update` skill writes to it
