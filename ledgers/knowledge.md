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
  (`05:120-121`). He knows the name Van Buuren from "a thing I built";
  it lives "in exactly one place, and the place is mine" (`05:309-319`;
  the how withheld). Sophie Laswell is a senior and a friend; she asked
  him to meet her at Mondamin at five, which she had never done
  (`07:77-86`). Ron's earphones carry no music, since eighth grade;
  Clay has never told him he knows (`06:80-84`). Huron is from the
  Park, a year younger (`06:150`). The Machine has walked the tunnels
  under the Captive Mind for a hundred and seven years and never
  reached an end (`08:173-182`). The school monitors were "the
  furniture" to him until this day (`06:38-43`).
- **K-1202-01** Balcony, from Lamar. Present: Clay, Lamar. She has a
  Junior Board project meeting (Park Walk theme, Mrs. Taylor wants it by
  Thursday); "The Board's sending somebody by"; the Board "tell[s] us
  everything" (`05:109-132`).
- **K-1202-02** Clay's dock, observed. A Board launch drops Vance at
  7:52; "The Board does not send anyone anywhere before nine"
  (`05:157-165`, flagged).
- **K-1202-03** Fon Brun, from Vance. Present: Clay, Vance. Vance is the
  Board's liaison to him (`05:189-194`). The Board's list "for the
  water", with Vance's reasons: Arcadia (first with the news before the
  Board read it; back on the water in the fall; had the curfew before
  it was signed); Kennedy and her father (father off the water three
  nights, untraced at the fuel docks); Mrs. Zanaty (to the Board twice
  since October asking); Van Buuren ("three directions and no face",
  Flat Rock); and, after a hesitation and Clay's pressing, Lamar (her
  hours; three November departures from the Park after midnight; this
  morning's meeting not on the Junior Board calendar; on the water
  since fourteen with no "before") (`05:242-391`). Clay tells Vance
  "Never heard of him" of Van Buuren (`05:324`). He sets Lamar's name
  "on a shelf": neither believes nor disbelieves (`05:410-425`). Vance
  says he does not believe it (`05:398-399`).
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
  (`07:92-181`). The name is no longer only Pete's legend
  (`07:123-130, 208-218`).
- **K-1202-11** Cafe Mondamin, from Sophie by text. *cant make it
  tonight. im sorry. another day. —S*. No reason (`07:188-197`).
- **K-1202-12** Basement Table, from the table. Present: Clay, Evan,
  Shin, Ben, Matt Aurthur, Graham. "Five weeks": one so far
  (`08:96-112`). Clay says the killer is "not from here"; Graham:
  "Or it's always been here." Clay has no answer (`08:119-144`).
- **K-1202-13** Vault corridor, from the lantern freshman, then
  witnessed. Present: Clay, the five Basement Table members above, five
  of Sunday's seven. The corridor has an end: a metal door, floor to
  ceiling and wall to wall, no handle, hinge or seam seen; the
  temperature of a hand; smells of iron like the Step and the Cup; a
  knock goes in and does not come back; six pushing do not open it
  (`08:157-267`). The air turns warm partway down, at a fixed place
  (`08:198-199, 282-284`). The ring is not mentioned.
- **K-1202-14** Clay's bedroom, observed. Lamar in real sleep. He does
  not ask, or think to ask, where she was since a quarter to eight
  (`08:293-299`).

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
  (`09:217-220`). He knows the old woman at Mondamin and her word and has
  told no one (`10:51-58`; K-1202-10). The Board's list and Lamar's place
  on it are not mentioned on the page today (K-1202-03). He has walked the
  vault corridor the night before (`10:126`; K-1202-13). Pete "thinks I'm
  being romantic" about the dam night (`11:215`).
  *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); `09:50-52` now reads "nobody speaks of it past the boathouse door".*
- **K-1203-01** Bedroom, from Lamar. Present: Clay, Lamar. "We're not
  going." One day with nothing happening: "I want it before —", stopped;
  "Before it gets cold." (`09:44-73`). Dec-2002 Clay lets her have the
  sentence; Nov 2003 flags "I did not hear the gap then" (`09:72-73`).
- **K-1203-02** Kitchen, observed. The father's lake chart is out; she
  puts a finger down four times; "It's the only one we've got"
  (`09:134-151`). Dec-2002 Clay reads "the only day we're skipping";
  Nov 2003 flags it and does not say what he thinks it means
  (`09:148-151`).
  *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); the chart now has seven marks, matching the seven stops (Q48).*
- **K-1203-03** Hillside Manor, observed from the Fon Brun. Present: Clay,
  Lamar. The gatepost plate (name and *Laurel Park Historical Trust*, no
  date); "said to be the first home built in Laurel Park"; the Park's
  records have years for the dock, the balcony, 1895 and 1914 and none for
  the house (`09:181-200`). His parents restored it for ten years and made
  it a monument; no page anywhere says why this house (`09:202-223`).
  Clay's observation, flagged CANON? (`09:186`). From Clay's own search
  since June, not new today; new is that it is said to the audience.
  *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); `09:201` now reads "My family has held the house" (ruling 30).*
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
  purpose" (`10:51-58`). Lamar is not shown knowing about her. She feeds
  him bread "the way she had been doing for three years" (`10:62-66`).
- **K-1203-06** The dam, Clay's own reading (no document). Present: Clay,
  Lamar (he tells her none of it). The dam is granite, the same as the
  dock and quarry, not the wall's stone; "cut *older*", bigger courses,
  tighter joints; its tool marks match those in the corridor under Flat
  Rock, which he walked the night before and did not connect until he
  stood on the dam (`10:112-133`). "Somebody held the water up *first*";
  the iron again: "the Step and the Cup and the door and now the dam"
  (`10:151-154`). He "said nothing" and would do it again (`10:149-163`).
  CANON?-flagged (`10:133`).
- **K-1203-07** The dam, from Lamar. Present: Clay, Lamar. She goes to the
  iron pin and puts her hand on it. "It still sounds like it knows
  something." "Some of it." "It told me I was going to sit here with you
  ... The first night. I didn't believe it. I was —" (the small pause) "I
  was not in a place in my life where I believed things like that"
  (`10:245-272`). She gives her age as eighteen, with a pause before it
  (`10:273-278`); Nov 2003 flags the pause and records it "the way I
  recorded the heron". Her hand flat on the granite is set beside "the
  way she had put it over the ring in the dark two nights before",
  which Clay says he thought of only now (`10:260-262`).
  *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); the age is now *seventeen* (`10:274-278`), not eighteen (Q44).*
  *Corrected again 2026-12-10 per ruling 36: the prose was restored to "the pause before *eighteen*" (`10:274-278`); she says eighteen, her age is seventeen, and the pause is her tell. The Q81 note above that the prose says seventeen is superseded.*
- **K-1203-08** The dam, retold (Nov 2003, audience). The first night:
  Clay fourteen and three weeks a Machine member, on the lip at night;
  Lamar in a small aluminum boat with a hand light; "What are you
  doing?" "Listening."; she tied to the iron pin; bread torn and shared;
  "It sounds like it knows something." "It does." "Then we'd better stay
  until it tells us." Neither asked the other's name (`10:167-241`). Clay
  "never once, until this entry, told anyone what she said"
  (`10:240-241`). Not new to Clay on Dec 3.
- **K-1203-09** The Brun quarry, observed. Present: Clay, Lamar. She goes
  first down the steps, as always; stands ankle-deep in the water; "If I
  could keep one day of all of them, I'd keep this one, and I'd keep it
  here." Clay answers "you can keep them all", "the kind of thing a boy
  says who has never had to choose" (`10:313-345`).
- **K-1203-10** English Rock passage, observed. Present: Clay, Lamar. A
  two-person-wide cut a quarter mile long, unsigned, dry; Clay, for the
  first time, does not ask who cut it (`11:43-54`). "Don't say anything"
  (`11:66`); she holds his hand "the way you hold a thing on a boat when
  the boat moves" (`11:73-74`).
- **K-1203-11** The Red Hills, from Clay to Lamar and back. Present: Clay,
  Lamar. Clay says aloud that he does not know what school is for since
  his father died and "nobody's holding the trowel" (`11:139-155`). Lamar:
  "Nobody was building you. You were building you. They were holding the
  ladder ... You're *up*. ... Look up." (`11:169-180`). "It's not over ...
  I have —" (pause) "some experience with things feeling over. They almost
  never are." "The beginning. Of the part where it's yours."
  (`11:184-194`).
- **K-1203-12** The Red Hills, from Lamar. Present: Clay, Lamar. Why it
  felt like they already knew each other: she used to think "pattern",
  now "there are people you're built to recognize ... like a lock is built
  for one key ... That's not romance. That's engineering." "Who made us."
  "I don't know, Clay. Whoever makes things. Ask the dam." (`11:222-243`).
  Nov 2003: "I am underlining these in November and I did not underline
  them in December" (`11:245-247`).
- **K-1203-13** The Red Hills, from Lamar. Present: Clay, Lamar. "What kind
  of person could you be loved into being?" "Yes." She takes his face in
  both hands, which she had never done (`11:265-278`). "I am —" (pause)
  "I am a different thing than I was when I tied up at your dam. Not
  better behaved. *Different.* Something in me that was pointed one way is
  pointed another way, and I didn't do it, and you didn't do it on
  purpose, and it's done, and it can't be undone, and I would not undo it
  if I could." Love is "the only thing that ever has" changed what a
  person is (`11:282-297`). Dec-2002 Clay takes it as love; "I did not
  extrapolate" (`11:307`).
- **K-1203-14** The Red Hills, observed. Forehead to the side of his neck,
  the way she did on the porch on Sunday; he counts; "longer than any of
  them" (`11:301-305`).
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
  (`12:154-175`; `12:109-113`).
  *Corrected 2026-12-10 (Q81): the prose was edited after the fold (commit d736a4c); where this entry says eighteen, the prose now says seventeen.*
  *Corrected again 2026-12-10 per ruling 36: the prose was restored to "the pause before *eighteen*" (`10:274-278`); she says eighteen, her age is seventeen, and the pause is her tell. The Q81 note above that the prose says seventeen is superseded.*

**Wed Dec 4 (Ep 4)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`13`-`16`).
Clay is on the page all day; Lamar is on it only in the morning kitchen
(`13`). "Nov 2003" marks what Clay says he sees now and did not see on the
day. Nothing on the page names ETA, Hark, the ring as a key, or
Melancholia.

- **K-1204-00** (prior state shown on the page). Clay: Tuesday is "the floor
  I was standing on" (`13:101-105`; K-1203-13, -14). The Machine meets at
  seven tonight (`12:174`; `13:37`). Park Walk is due Thursday and Mrs.
  Taylor wants it first (K-1202-01; `13:83-84`). The Board's list has
  Lamar last; he shelved it (K-1202-03). He knows the name Van Buuren as
  "a thing I built" and has "mentioned it twice" without telling the
  notebook how (`15:168-177`; K-1202-00). Graham's "Or it's always been
  here" is on the table (K-1202-12). Arcadia is first on his Monday list
  (`14:169-170`; K-1202-03). Mrs. Zanaty is on the Board's list for
  asking questions (`14:198`; K-1202-03). Lamar told him on Sunday to wait
  until he is ready (`15:325`; `04:121-137`; K-1201-05). The vault door
  exists and is not connected to anything (K-1202-13). The train has not
  arrived (K-1201-02). He has not yet given the audience Whitney Taylor
  (`13:144-146`). He has been coming to the Captive Mind since he was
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
  (`13:78-93`). She goes down the bank one step at a time, "the way she
  comes up and not the way she goes down": Dec-2002 Clay "thought was the
  cold"; Nov 2003 "have thought about since" and flags it (`13:95-99`).
- **K-1204-03** LPHS, observed. The same fourteen men at the same seven
  doors (K-1202-04); the hall's word is now *train*; a Zirconia boy swears
  he heard it "up in the cut above Tuxedo" in the night and that his
  father went out on the porch to listen; Clay does not believe him and
  writes it down; unverified (`13:114-123`). Nobody mentions Monday in
  chemistry (`13:125-126`).
- **K-1204-04** LPHS halls, observed. Lamar twice at a distance, on the
  stairs with two Junior Board girls and a roll of paper under her arm, and
  alone at the end of the long hall by the trophy cases, "looking at
  something in a case I could not see". She does not see him; he does not
  go to her. Dec-2002 Clay: "A girl looks in a trophy case." Nov 2003:
  "I am going to go and look" (`13:128-138`).
- **K-1204-05** The wall at three, observed. Present: Clay, Pete, Matt,
  Fake, Ron, Whitney. Nobody says *curfew*, *five* or *Board*; Page Pinker
  is not on the gate; Clay does not know what to do with it (`13:140-157`).
  Whitney sings under her breath; Ron listens (`13:144-149`).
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
  beside Vance's claim (K-1202-03) (`14:146-174`).
- **K-1204-08** The back room, from Whitney and Ron. Whitney's mother, who
  "never wanted" her home by dark, met her at the dock "last night" with a
  light, in her coat over her nightgown, standing there since the sun went
  down; "She didn't say what she was scared of." Ron, from the corner:
  "Mine too" (`14:178-199`). Mrs. Zanaty is the one named on the Board's list
  (K-1202-03).
- **K-1204-09** The back room, from Clay and Rachel. Present: as above.
  Clay's first statement of the position: "Nobody our age has been touched
  ... every name is a grown man or a grown woman ... somebody with a
  *chair*"; the mothers' lights "are not for you" (`14:203-212`). Rachel:
  "Your parents had chairs, Clay." Clay: "Yes. They did." Rachel, hand on
  his chest: "I'm sorry. I'm not sorry. Be careful." Nov 2003: she was
  right; the line he had drawn was "between the safe and the dead" and she
  "drew it where it belonged. Between the dead and the *next*"
  (`14:214-242`).
- **K-1204-10** The back-room door, from Whitney. "Where's Lamar tonight?"
  "Junior Board. Park Walk's due tomorrow." "On a Wednesday night." "That's
  what she said." Whitney looks "a second longer than the sentence needed";
  "Okay", "Don't fall in" (`14:250-265`). Clay's count: "two people have
  asked me where she is this week. A boy on a boat and a girl at a door."
  "That is not a pattern" (`14:267-272`).
- **K-1204-11** The back room, Nov-2003 audience and the room's view.
  Whitney Taylor is kind, sings under her breath, stops a party when she
  sings out; Pete, Rachel and Lamar have all said she is in love with Clay;
  he "did not do anything with it. I had Lamar." Ron has loved Whitney "for
  years" in silence; "everybody knew it but Whitney" (`14:104-138`). Not new
  to Clay on Dec 4 except as seen.
- **K-1204-12** The Captive Mind, observed. All six chairs filled, the Seat
  Member's empty; twenty to twenty-five Avatars along the walls, uninvited
  (`15:30-40`).
- **K-1204-13** The Captive Mind, from Shin. The Radio Room has caught
  something on the band for three nights at the same hour: "a carrier,
  then a pattern in the static, then nothing", no words; the boy on shift
  wrote a description; Shin read it out; it was filed "the way the Machine
  has filed shaped static since there was a Radio Room". Clay will not
  describe the shape (`15:51-68`). CANON?-flagged (`15:68`). Dec-2002 Clay:
  "I am asking. Not tonight" (`15:64-67`).
- **K-1204-14** The Captive Mind, from the reps. Ben Lee: Valley Hill wants
  to arm; three families in one house, boats pulled, sleeping in shifts.
  Matt Aurthur: half the Points' decks dark; the fish market closes at four
  from tomorrow. Shin: grey, unlit Board launches on Flat Rock water every
  night since Sunday. Graham: "Outside the wall we've had the chairs up
  since November" (`15:73-108`).
- **K-1204-15** The Captive Mind, from Clay. The Machine does not arm; it
  knows; eyes on every Valley Hill dock by Friday; "Nobody our age has been
  touched"; "Whoever is doing this came onto the water in the fall ... the
  only thing on this water that does not belong" (`15:112-135`). He says
  it better in the chair "and I am not proud of that" (`15:114-116`).
- **K-1204-16** The Captive Mind, observed. Graham says nothing, Ben Lee
  looks at the table, Shin at his hands: "Three of six" (Monday, one). Clay:
  they "let me have the room" (`15:137-154`). Evan: "You did well" (heard
  "from the other side", `15:160-162`). See open-questions Q59 for the
  count.
- **K-1204-17** Nov-2003 audience, the Abyss. After his parents died Clay
  built "the Abyss": five people, "the only thing in my life I have ever
  kept from Lamar", paid by a route the Machine does not see; he has seen
  four and never Van Buuren, who asked through Huron not to be met and
  plans in block capitals "in a hand I would know anywhere now and have
  never seen attached to a wrist"; the fifth is in Flat Rock. Clay "reached
  for a name" and does not know where he got "Abyss" (`15:179-205`). Monday's
  Board boy saying *Van Buuren* he told no one (`15:207-211`). CANON?-flagged
  (`15:213`). Not new to Clay on the day; new to the audience.
- **K-1204-18** The Tech Room, from the runner. Present: Clay, an unnamed
  fifteen-year-old Plantation Walk runner. The bench under the window is
  where Abyss material is left; Kango and Kongo are absent. "From Van
  Buuren ... He said in your hand" (`15:215-232`). The manila folder, soft
  at the edges, perhaps half an inch of paper, a doubled grey rubber band,
  *ARTARE* in block capitals on the tab in the hand he knows (`15:239-251`).
  Clay takes it.
- **K-1204-19** The Tech Room, Clay's act. His thumb goes under the band,
  feels it give, and stops; he puts his nose to the edge, once: "Manila and
  cold and the boy's coat. No cedar. No her ... Paper *about*"; he takes his
  thumb out, puts the folder in the back pocket of his father's leather
  school bag behind the chemistry book, band on, and buckles it
  (`15:258-291`). He did not open it and did not ask the boy anything
  (`15:297`).
- **K-1204-20** Nov-2003 audience, what he did not do. He did not ask Huron
  "the next day or any day that week" what Van Buuren had been doing on
  Lamar Artare, "and who had told him to, and what *and her family* meant"
  (`15:297-301`). He did not open it on the dock, at home or on Thursday
  (`15:301-304`). "I was *fucking afraid* ... Of the morning after I knew"
  (`15:320-323`). "She had told me on Sunday to wait until I was ready. I
  was not ready" (`15:325-327`). The phrase *and her family* has no source
  on the Dec 4 page (the tab reads one word, `15:248-251`): Q60.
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
  the dam (`16:231-264`). Not told: where Lamar is.

**Thu Dec 5 (Ep 5)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`17`-`20`).
Clay is on the page all day; Lamar is not on it at all. Sophie is on it
only in the evening (`19`-`20`). "Nov 2003" marks what Clay says he sees
now and did not see on the day. Nothing on the page names ETA, Hark, the
ring as a key, or Melancholia as a lost place; "Mondamin", "Melancholia
Village" and the Cafe are place names (ruling 5). Mr. Panorama is a name,
a card and a family; never a face.

- **K-1205-00** (prior state shown on the page). Clay: Lamar is not at the
  house; her mug is on the drainboard, the blinds up since Tuesday, the
  bag on the chair (`17:16-18`; K-1204-26). He holds the folder tabbed
  *ARTARE*, unopened, in the bag (`17:159-161`; K-1204-19). The Board put
  Votolato on its list "on Monday" for three unaccounted nights in November
  (`17:151-153`; K-1202-03). Mrs. Taylor stood on her dock with a light on
  Tuesday night; Whitney told him "in a back room in Five Points the night
  before" (`17:138-142`; K-1204-08). He has said "not from here ... came
  onto the water in the fall" twice in two days (`17:295-297`; K-1202-12,
  K-1204-15). He knows Mr. Wittle as Fake's father, and as a past President
  of the Machine (`17:106-108`), and the Laswell aunt "by sight" as the one
  who "came onto the water with the girl four years ago and bought the
  hill" (`17:124-126`). He knows the maroon window as the Laswell house
  since he was thirteen (`18:56-75`). He knows Panorama as a name for land:
  "the cove, the old island nobody lands on, a family that was ancient when
  the founding families were young and that nobody has seen in my lifetime"
  (`17:354-358`; Panorama Cove is Matt's and Kennedy's water, `02:362`). He
  holds 1913 from his father: "The only time outside law ever stood in the
  Park. A few months. One death." (`17:230-231`). He has smelled iron at the
  Step and the Cup, the door "the temperature of a hand", and counts
  (`18:203-207`, `18:203-204`; K-1202-13, K-1203-06). He knows the Poinsettias
  as "the girls' Machine", the Ball a Saturday in December, "two or five of
  the fifty" taken in (`20:166-176`). He has been to the Step and had "the
  form of a question" on Sunday (`20:277-281`; `01:566-575`). Sophie
  cancelled Monday by text and gave no reason (`19:25-27`; K-1202-11). He
  noticed her absence from school Monday and did not ask (`19:32-34`;
  `07:81-84`).
- **K-1205-01** Brun kitchen, observed. Present: Clay. He wakes alone,
  says it "once"; the blinds are up "because she had left them up on
  Tuesday"; her mug is still on the drainboard and he washes it and puts it
  away: "I am not going to tell you what that was like, because I do not
  know." He eats standing. Nov 2003: "The bed is not the entry"
  (`17:11-22`). Not told: where she is.
- **K-1205-02** Clay's dock, from Vance. Present: Clay, Vance. The Board's
  grey envelope, the wax seal ("the wall, in wax"), one card in a
  secretary's hand: the Board "requests" him at Vestavia at eleven; a
  monitor will excuse him. Vance: "They didn't tell the liaison office.
  They don't, when it's the whole table." Clay: *requests* is a word the
  Board does not use (`17:26-53`). Vance says nothing on the run in.
- **K-1205-03** LPHS and the lawn, observed. Present: Clay, one of the
  fourteen monitors. Third period: a grey coat in the doorway; Clay is
  walked, under escort, through the hedge gate to Vestavia, "the biggest
  house in Laurel Park", the Board's, "next door" to the school; the school
  is 1914 and "Nobody has ever told me a year for the house" (`17:57-80`).
- **K-1205-04** Vestavia, the room, observed. Present: Clay, the Board's
  seven. A mahogany table with the wall inlaid in a lighter wood; seven
  chairs on the far side, one on the near. Left to right as Clay reads it:
  Mr. Wittle (center; President of the Board, before that of the Machine);
  Mr. Fisher (Vice President; breathes through his mouth); a woman "I knew
  by sight and had never been introduced to", gray hair short, reading
  glasses, "amused ... in the way a person is amused who has read the last
  page", the card *E. Laswell*, Treasurer; Mr. Smith (Matt's father);
  Mr. and Mrs. Taylor in black (Whitney's parents); Mr. Votolato, far
  right, Kennedy's father, "on a list", "sitting at the Board's table"
  (`17:84-170`). Clay "let the room through my nose once": cigar, floor wax,
  cold ash, and under it lavender he places later as the Treasurer's
  (`17:94-98`, `17:128-129`). He sits, bag at his feet with the *ARTARE* folder
  in it (`17:157-161`). His reading of Votolato: two true things that do not
  fit, "the shelf you put them on is the wrong shelf" (`17:163-168`).
  CANON?-flagged (`17:170`); roster per ruling 6, Q6.
- **K-1205-05** Vestavia, from Mr. Wittle. Present: as K-1205-04. "As of
  tonight, the Pinkers hold Laurel Park. Every dock, every gate, the wall
  walk, the school. Martial law is the phrase." Flat Rock and Plantation
  Walk "have the same arrangement with their own people"; Zirconia, Valley
  Hill and Five Points "are standing up what they have"; the train comes in
  to Tuxedo: "Soon. Days ... it has men on it ... those men are *ours*. The
  Board called them ... They are the Board's hands, lengthened." Clay
  recognizes *lengthened* as his father's word and remembers his father sat
  at this table (`17:183-204`). The train is not yet here (K-1201-02,
  K-1204-03).
- **K-1205-06** Vestavia, from Mr. Wittle: the three asks. (1) No Machine
  boy on the water after dark, "not on a dock, not in a boat, not sitting
  down in his hull past the mouth of the Limerock with his running light
  off" (Clay "did not move": the Board knows the Fon Brun's sit-down;
  K-1204-24; Q75). (2) The Machine's eyes are the Board's, the same hour,
  through the liaison. (3) The Board "would like the Machine to understand
  that it is *protected*", that "nothing that has happened on this water in
  five weeks has touched a child", and the Board "has kept it that way
  before" (`17:206-222`). Wittle looks at his paper for the first time on
  the third.
- **K-1205-07** Vestavia, from Clay and Mr. Wittle: 1913. Clay: "1913 ...
  My father told me. The only time outside law ever stood in the Park. A few
  months. One death." Wittle: the Board "brought in the law for it, and the
  law stood here until the Board was satisfied, and then it left ... *We
  have done this before.*" Fisher stops breathing through his mouth for a
  moment (`17:224-237`). Wittle adds: speak to the reps before Friday's
  game (`17:322-323`); Clay says he will.
- **K-1205-08** Vestavia, Clay's arithmetic. In 1913 the Board brought law
  for one death; in 2002 it "let four men die on the water in a month and
  read no names, and brought outside law in on the fifth. Both of those
  cannot be the same Board." Either 1913 was a different Board, "or 1913
  was not one death. Or this is not five." "I am not going to tell you
  which. I did not know on Thursday" (`17:241-268`). Flag: *1913. One death.
  Underlined until the paper gives* (`17:270`). Dec-2002 Clay holds the
  inference open; Q71.
- **K-1205-09** Vestavia, from Eve Laswell. Present: as K-1205-04. "What does
  the Machine *think*? ... Who does the Machine think is doing this?" She
  asks it of "six suburbs' worth of boys at a table under a house in Flat
  Rock every Wednesday" who "talk, and you sit at the end of it and listen"
  (`17:274-292`; Q58, Q75). Clay has his answer ("Not from here. Came onto
  the water in the fall") and does not give it; he says "The Machine thinks
  what the Board tells it to think, ma'am. That's what it's for." She says
  "Of course it does." Clay: she "knew my answer and asked anyway. And I did
  not give it. I do not know which of those two is the flag. Both"
  (`17:294-318`). Wittle "almost smiled".
- **K-1205-10** Vestavia, observed: the close. Mrs. Taylor, standing: "Give
  Whitney our love", which "landed on me like a hand, because I knew about
  the light and she did not know I knew". Mr. Smith does not look up (he
  did not look at Clay "once in the hour", `17:131-133`). Votolato "nodded to
  me, once, a father's nod, the nod of a man whose daughter has been on your
  boat". Nov 2003: "I have thought about that nod more than I would like"
  (`17:322-329`). Not told: why Smith avoids him.
- **K-1205-11** The lawn, observed and recalled. Present: Clay (the monitor
  has left him under the flags, `17:331-335`). Seven chairs counted; where an
  eighth would go, "the table ran on another yard ... and there was no chair,
  and there was a card": *Panorama*. Clay "had seen the card when I sat" and
  reads it "in my head, from the lawn" (`17:337-352`). Dec-2002 Clay: "I did
  not know what it meant"; the name is a place, "*The Panorama place.* Not a
  person. But somebody had set a card for one" (`17:354-363`). Flag: "I am
  going to ask somebody about that tonight, and I already know who"
  (`17:365-367`). CANON?-flagged (`17:354`); Q64, Q69.
- **K-1205-12** The wall, from Sophie by text, at a quarter to three: *tonight.
  come up. the window — you know which. the stair under the leaning pine,
  then straight up. dont bring the big boat. —S*. "That is the summons I
  obeyed, Joel. Not the Board's" (`17:371-377`).
- **K-1205-13** The Brun kitchen, Clay's choice. Present: Clay. Home "four
  minutes"; the dinghy key and a hooded coat; the bag put on the table, looked
  at, picked up again and carried: "I do not know why ... I carried a folder
  with her name on it up a mountain to another girl's window, and I did not
  open it there either" (`18:17-29`). The house is "dark, held, her mug put
  away because I had put it away".
- **K-1205-14** South Cove, observed. The cove "does a thing coves do not do
  in the Park, which is end" a quarter mile past the Snyder dock: houses
  stop, docks stop, black pine to the water, "the wall is somewhere in those
  trees" (`18:39-47`). The window: "Everybody in Laurel Park knows the
  window": maroon, lit "every night", since he was thirteen; the dock boys
  call it "a lighthouse, or a Pinker post, or the Panorama place, or a dare";
  nobody has gone up, "there is no up"; he took it for the Laswell house and
  "the second question is where Nevermere keeps everything" (`18:53-75`).
  CANON?-flagged (`18:76`); Q65. Passing the Snyder dock he does not look at
  Rachel's lit window, to avoid being followed (`18:82-90`).
- **K-1205-15** The leaning pine, observed. Last tree before the rock, lying
  out over the water; under it a stone stair, five steps, the bottom one
  under water, "the same arrangement as Mondamin's"; an iron ring "worn where
  a line goes, worn smooth". Clay: "Longer than four years. Much longer ...
  I know what a hundred years of hands does to iron" (`18:92-109`). He ties
  the dinghy to it. Flag: *the ring under the pine, worn.*
- **K-1205-16** The climb, observed. Forty minutes straight up through packed
  needles, no switchbacks, bare rock twice; "right both times, and I do not
  know how" (`18:117-131`). Halfway his palm hits cut stone: "*the* wall",
  from inside. It smells "of nothing. Cold stone and pine", unlike the iron
  at the Step and the Cup; his nose to it once; "I think the iron is not the
  stone's. I think the iron is something the stone is *near*" (`18:133-154`).
  The path runs beside the wall fifty yards, "used ... as a rail", on his
  right going up (`18:156-160`).
- **K-1205-17** The rock face, observed. A face "about as high as my house";
  at the top the window, "not maroon" close: "a window with a lamp in it" (the
  color is the old thick glass and a low red-shaded lamp). Past a half-drawn
  curtain "a surface ... black, matte, with pale marks on it in rows and
  loops". The house is built into the rock and "you would not know there was
  a house unless the window were lit". A cut stair and an iron rail to a
  ledge under the sill. From the ledge his own house's light is "one I had not
  left on, so that I could not find it". The glass is warm: "the second warm
  thing in a week that should have been cold", the door under Flat Rock the
  first (`18:164-204`). Two knocks; the curtain moves (`18:206-208`).
- **K-1205-18** Sophie's room, from Sophie. Present: Clay, Sophie. She opens
  the sash from the bottom, "the old way". Small, grey sweater too big, bare
  feet on stone in December, dark hair down, no makeup, a thin gold chain at
  her throat "going down under the sweater to something I could not see";
  the small smile "I have since learned she keeps for about three people".
  "You found the pine." "I've told four people about the pine. You're the
  first one who came." "Take your boots off. The floor's warm" (`19:14-62`).
  Dec-2002 Clay on her: "the quiet one"; not seen "very hard" till Thursday
  (`19:25-37`).
- **K-1205-19** Sophie's room, observed. Back wall living rock, three plaster
  walls "the color of a shell"; a maroon floor lamp "that I had been looking
  at from my balcony for four years and that was, up close, a lamp"; a low
  bed against the rock, covers thrown back; a small television on a chair at
  the foot of the bed, on, sound nearly off, blue on the ceiling. "I had been
  in that room on Sunday. Not this room. The *shape* of it": the wrong side of
  a canal. He does not go to the bed (`19:70-90`). Smell: chalk, "something
  burnt and sweet", and faint lavender, "a Board member in a bedroom on a
  mountain" (`19:92-102`). Not told: why the room is warm.
- **K-1205-20** The chalk wall, observed and from Sophie. The fourth wall, floor
  to ceiling, flat black, written in white, yellow and a grey-gone blue in "a
  hand that was small and upright"; legible words (*water*, *before*, "a
  column of dates with no years on them, only days") that do not make
  sentences; between them "loops and bars and a shape like a bird's foot that
  came back and back". Sophie: "Don't. You'll try to read it and you'll get a
  headache and you'll think it's about you." "Is it?" "Some of it ... Most of
  it's about the show" (`19:106-133`). CANON?-flagged (`19:135`); Q66.
- **K-1205-21** Sophie's bed, from Sophie: *Enemies*. An hour a week on a
  dish-only channel about two families at war so long nobody remembers why;
  "the one where nothing happens" (Pete); Whitney tried it and stopped; Sophie
  has watched every episode more than once, told "as though it were a
  confession" (`19:139-156`). The scene: eleven seconds, run back three
  times; a woman at a kitchen table, a man's hand sets a cup of coffee with
  the handle turned toward her, "the first one he's turned" in four seasons
  (eleven cups, handle toward himself before). "That's the whole war, Clay.
  That's the end of it ... I'll remember the cup." She is "*happy*" (`19:158-203`).
  Clay: "How do you know that's the end of it." "Because I've seen how things
  end. You can always tell from the small ones. Nobody ever watches the small
  ones." Flag: she was talking about television, "recorded ... the way I
  recorded *seventeen*" (`19:205-213`). Q67.
- **K-1205-22** Sophie's room, Clay's attention. For the rest of the episode
  Sophie narrates the nothing ("watch where he stands ... that's the third
  time they've shown that boat and it's never had anybody in it"); Clay's
  attention "went to the window twice ... to the dark down there where my own
  house was with no light in it", "the way your hand goes to a pocket"; he
  does not take out his phone: "There was nothing on it." "I am not going to
  say more about that" (`19:217-239`). Lamar is not named.
- **K-1205-23** Sophie's room, from Sophie: the invitation. "You're sitting
  like a guest." "I am a guest." "You're the first one. I don't know how
  guests sit ... Come outside. I'll show you why the house is here." A seam
  in the rock wall becomes a door; cold, wood smoke, and "the whole of
  Nevermere below us in the dark" (`19:243-259`).
- **K-1205-24** The rock porch, observed. A natural shelf "the size of my
  dock", a low built stone wall at the lip, a fire pit ringed in the Park's
  granite with a fire "already laid and going", an old leather loveseat with
  a blanket, two chairs nobody sat in, no roof. All seven suburbs on black
  water, "Five Points' lit stone in the middle", Bridgewater's far shore,
  and the wall's whole perimeter, "a ring on the water with the Park inside
  it like a thing being kept" (`20:16-41`). "It is not a circle. I had always
  assumed a circle." He will draw it "when I can hold a pencil steady; I have
  tried twice tonight" (`20:46-49`; Q70). They share a blunt (`20:53-63`).
- **K-1205-25** The porch, from Sophie: why she is out of school. "I was asked
  not to be." "By your aunt." "By someone I trust more than the Board ...
  That's not an answer. I know it's not. It's the one I have." Is it the
  killings? "Yes." Is she in danger? "Everyone on this lake is in danger.
  I'm just the one who was told." Clay does not ask by whom twice
  (`20:72-99`). Q72.
- **K-1205-26** The porch, from Sophie: Mr. Panorama (discussed, not told).
  Clay: "Who's Mr. Panorama?" The stick stops in the air; "Where did you hear
  that name *today*?"; "The Board. There's a card on the table with it. A
  place, and no chair." "There's always been a card ... Since before the Board
  was the Board. My aunt says they argued about taking it off in the sixties
  and nobody would be the one to lift it." "Who is he?" "Nobody sees him." "It's
  the one everybody has. Ask Pete. Ask Mr. Wittle." "There's a family. Old.
  Older than the five your friend Pete lists at fires. There's land ... There's
  a card at the Board's table. And there's a man, or there isn't, and if there
  is he's old, and nobody sees him." "Do you?" She looks at the lake and does
  not answer. "Ask me something else." Clay asks something else
  (`20:103-152`). Flag: *she did not say no*, "Underlined. Boxed"
  (`20:154-156`). No face, no link to anyone; Q69.
- **K-1205-27** The porch, from Sophie: the Poinsettias, and Eve. Clay asks
  what they think of the water. "They think what they always think. That it's
  been handled before. That's not the same as thinking it'll be handled
  again ... They think the old way is the only one anybody remembers how to
  do." "Mr. Wittle says what he's told." Then: "You said it yourself. To my
  aunt. At the table. *The Machine thinks what the Board tells it to think.*
  She told me. She liked it. She said it was the first sensible thing a
  Machine president had said at that table in thirty years." He had not told
  her he was at the table. "She tells me everything. She's my aunt ... I
  wanted to know what you'd say when you were sitting in a room full of people
  who could make you say anything" (`20:160-207`). Clay: "a girl who knew what
  he'd said at a table and a feeling in his chest he did not have the word
  for" (`20:209-214`). He does not know Sophie leads the Poinsettias; she
  speaks of them as "they".
- **K-1205-28** The porch, from Sophie: what the Board will do. "They'll bring
  the train in. Tuxedo, in the dark, so nobody counts the men. The Pinkers
  hold the Park and the Board says *protected* and reads no names. They'll
  stand men at the doors and the men won't check anything. They'll let the
  schools stay open ... They'll hold the Ball Saturday ... they'll make a
  *point* of holding the Ball ... And they'll tell your Machine it's
  protected, and they'll mean it, and it won't be ... And then somebody our
  age will die, and they'll say *unprecedented*, and it won't be that either."
  "How do you know all that?" "I don't know it. I've just seen how things end.
  You can always tell from the small ones." Nov 2003: "every word of it was
  true by the following Thursday ... I have decided twice and changed my mind
  both times" (`20:218-258`). Q67.
- **K-1205-29** The porch, Clay's inward second question. He had known her four
  years and not asked "a second question". "I asked the second question. Not
  out loud. In myself. *Who is this.*" He gets "the *form* of one. The
  silhouette of a building in fog. The same shape I had on the Step on Sunday
  night" (`20:262-284`; `01:566-575`). "I am flagging that and I am not drawing
  from it."
- **K-1205-30** Sophie's room, from Sophie: leaving. "Mondamin. Tomorrow.
  Daytime, so you can't say I cancelled." "You did cancel." "I did. I'm sorry.
  There was something I had to [stops] there was a reason." "Why did you ask me
  up?" "Because you're the one who'd find the pine. I needed to know if I was
  right about that. Before." "Before what?" "Go home, Clay. Keep the wall on
  your left going down" (`20:288-313`). The chain still goes down under the
  sweater (`20:291`).
- **K-1205-31** The descent, observed. Fifty yards of wall under his hand, "cold
  and smelling of nothing"; the tree, the ring, the boat. Sitting in the boat,
  "the window went out. Just once. The lamp. Off, and after a few seconds on
  again". "A hand on a switch. I am recording it" (`20:317-329`).
- **K-1205-32** The Brun house, observed. Home by South Cove and the Limerock;
  "the Pinkers held the Park and I did not see one"; the house dark, no light
  turned on; the bed made, nobody in it; the bag on the chair, unopened; he
  lies down in his clothes "which I never do", blinds up, "the chalk still in
  my nose", and sleeps (`20:331-345`). Not told: where Lamar is.
- **K-1205-33** Nov-2003 audience, the day's count. "A table and a hill. Two
  rooms with maps of the wall in them, one in mahogany and one in chalk. Two
  women who knew my answer before I gave it. And nobody in my bed." "Friday has
  a football game in it. I am going to try to let it" (`20:347-352`). The
  chalk wall is not described as a map on the page (`19:106-133`); Q66.

**Fri Dec 6 (Ep 6)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`21`-`24`). Clay is
on the page all day; Lamar from about four on the dock; Sophie in the daytime
cafe only. "Nov 2003" marks what Clay says he sees now and did not see on the
day. Nothing on the page names ETA, Hark, the ring as a key, Melancholia as a
lost place, or Andrew; "Mondamin", "Melancholia Village" and the Cafe are place
names (ruling 5). Pete is on the page until `24:91` and not missed: Clay
believes him on the island with the fire (`24:200-206`). The man in the white
suit is not on the page.

- **K-1206-00** (prior state shown on the page). Clay: he told the Board on
  Thursday "the Machine thinks what the Board tells it to think"
  (`21:89-95`; K-1205-09); Wittle asked him to speak to the reps before
  Friday's game (`21:79-81`; K-1205-07); Sophie said the men would "stand ...
  at the doors and ... won't check anything" and the schools would stay open
  (`21:58-61`; K-1205-28); she cancelled Monday and named "Mondamin" for today
  (`21:122-123`; K-1205-30; K-1202-11); he had been up the hill the night before
  and knows her room, the maroon lamp, the chalk (`21:178-180`, `21:253-256`;
  K-1205-18 to -20). He carries the bag, the folder unopened, and has not told
  anyone of the Board's three asks (K-1205-06, -32). He has "decided on
  Wednesday ... that I was going to be a person who did not ask her things"
  (`22:41-46`; K-1204-19, -25). Lamar has not been in the house since Wednesday
  morning (`21:23-27`; K-1205-01, -32). The Pinkers "hold" the Park as of Thursday
  night (K-1205-05).
- **K-1206-01** The Brun house, observed. Present: Clay. He wakes alone in his
  clothes, the blinds up, the canal "the color of a knife"; "Nobody had come in.
  The other side of the bed was the made side"; he goes down to look for a mug on
  the drainboard "for three mornings" and finds only his own from Thursday; washes
  it; takes the bag to school because "I had stopped liking the house with things
  in it I had not read". The Fon Brun stays on her lift; he takes the dinghy: "I
  have started to think, brother, that this is going to be a story in which the
  boats matter" (`21:20-37`). Not told: where Lamar is.
- **K-1206-02** The Limerock and the senior dock, observed. Present: Clay, the
  Pinkers (unnamed to him in the scene beyond the word). Two low grey launches,
  no names, a man standing in the bow of each in "a long coat the color of the
  hull", through the Limerock at a walking pace; four more on foot at the senior
  dock, two to a side, beside the Board's monitors, "so that you walked up out of
  your boat between two colors of grey and under the flags". "They did not
  check anything. Not a bag. Not a face." (`21:41-58`.) CANON?-flagged
  (`21:58`); Q82.
- **K-1206-03** Clay's reading of it. He ties it to Sophie's "men at the doors
  and the men won't check anything", "watched ... come true in under twelve
  hours", and feels "A small cold satisfaction and under it a smaller colder
  question: *who else guessed it*". "(Flag: *men at the doors. Checked nothing.
  Thursday night she said it.* I am going to keep a count of her sentences and
  what they do.)" (`21:58-68`). Q67 (her foreknowledge).
- **K-1206-04** The school, observed. Open on Friday, as she said; Nov 2003: "the
  honest answer through the following Thursday is all of them" (`21:74-77`).
  Dec-2002 Clay does not yet have the later days.
- **K-1206-05** The office telephone, Clay's act. Present: Clay (the reps by
  telephone; a monitor outside the glass). "Three sentences, the Board's, not
  mine": he says them to Evan Stone, Shin and Ben Lee, "and all three said yes
  the way you say yes to the weather". Matt Aurthur he "could not raise"; he does
  not call Graham ("I would see Graham across a field"). He carried them "without
  changing a word" and notices: "I noticed it and I did not stop. That is the
  truest sentence I have about myself in the first week of December" (`21:79-99`).
  The content of the three sentences is not on the page (Q88). Not told: whether
  they are the three asks (K-1205-06) or the closing line; whether the eyes on
  Valley Hill (K-1204-15) were mentioned.
- **K-1206-06** The slough and the step, observed. Present: Clay, six old people.
  He leaves school at ten past two in the dinghy; the village "blue at noon and
  stayed blue"; nine steps; the iron ring "worn to a bright on its underside,
  where a thousand lines have gone round it, and nowhere else. Somebody has tied
  to it every day since before my grandfather. I had never looked. I was looking
  at iron that week" (`21:103-131`; K-1202-13, K-1203-06). The old people at the
  brazier, six, "in the chairs they have held since before I was born".
- **K-1206-07** Cafe Mondamin, from the old people and the waitress, observed.
  Present: Clay, six old people, the waitress. Sophie comes down the alley on
  foot at about half past two; the old people look at her "the way the old people
  of the Park look at one of their own": a man with a cane lifts his cup an inch;
  "a woman I have known by sight my whole life and never spoken to said,
  'Sophie,' with no question in it"; the waitress brings a pale, steaming,
  sweet-smelling drink unasked and Sophie thanks her by name. The old people "were not surprised to see her. I was. I am recording that I
  was." Sophie: "Mornings. Not this late. This is for you."
  Clay's flag: she "has a life in the Park that is not at the school, and the
  old people are in it, and I am not" (`21:135-171`). Not told: how long, or why.
  Ruling 44: she arrived about 1998.
- **K-1206-08** Sophie in daylight, observed. Sitting she is "a head under me";
  "in daylight the grey of her eyes had some green in it that the maroon lamp had
  not shown"; she keeps her coat on; she does not speak until he does, and "this
  was going to be the shape of every hour I ever spent with her" (`21:178-185`).
  Nov 2003 forward hint, a vantage line only.
- **K-1206-09** The cafe, from Sophie: the Pinkers. "I saw the boats." "They
  didn't check anything." "No ... They won't." "You said that Thursday." "I did say
  that Thursday ... You can stop keeping score, Clay. It's not a hard show to
  watch." Clay: "I was keeping score ... she knew I would not [stop], and she let
  me, and that was a kindness I did not have a name for at the time" (`21:187-204`).
  Q67.
- **K-1206-10** The cafe, from Sophie: Q35 answered. "Monday ... You asked me
  here. You've never asked me anywhere in four years. Then you cancelled." "Because
  you'd looked at my window for four years and never come ... I wanted to know
  whether you'd come if you were asked. So I asked." "And then I was asked not to
  ... By the same person I told you about. I don't argue with him on a Monday. I
  argued with him on a Thursday." "You came up the hill. That answered it ...
  Whether you'd come." Clay: "*she asked, she was told not to, she argued on
  Thursday and won* ... The person she trusts more than the Board is a person she
  can argue with. I do not know what that narrows. I know it narrows something"
  (`21:208-244`). New to Clay: the person is a "him" (K-1205-25: "someone I trust
  more than the Board"). Who is not said; Q72. Q35 is answered on the page.
- **K-1206-11** The cafe, observed: chalk. "On the sleeve of the grey sweater where
  it came out of her coat, when she lifted the cup ... I put the air of it to my
  nose, once, and did not pretend I was doing anything else — chalk." She sees
  him; she pushes the sleeve down "with two fingers, the way you would cover a
  bruise you were not ashamed of but did not care to discuss" (`21:248-261`;
  K-1205-20 for the chalk wall).
- **K-1206-12** The cafe, from Clay and Sophie: the dock roll call. "Who's going to
  be on your dock tonight." Clay: "Pete. Rachel. Matt and Kennedy. Fake, if he can
  find the dock. Ron. Whitney. Arcadia, Rachel's brother, and his girl, if he's
  speaking to any of us this week." "And Lamar." "If she comes." "Hm," Sophie
  said, "and that was the whole of her opinion on Lamar Artare, then and for a long
  time after" (`21:265-287`; Nov 2003 for "a long time after"). The list is the last
  complete roll call with Pete before the pontoon's nine (`22:305-313`). Sophie
  asks nothing more about Lamar.
- **K-1206-13** The cafe, from Sophie: the Ball and the island. "The Ball's
  tomorrow." "I know when the Ball is." "Every senior girl in the Park goes to the
  Ball, Clay." "You're not every senior girl in the Park." "Tomorrow I am." The cup
  set down handle toward Clay "which I noticed, which she saw me notice". "I won't
  be at the island after. Don't look for me." "I wasn't going to." "Good." "Go win
  your game." "I don't play." "I know you don't play. Go win it anyway." (`21:291-313`.)
  Two old coins put beside the cup; the waitress looks at them in her palm "for a
  half second longer than coins need"; the woman who said her name says it again
  "under her breath, the way you say a name you are keeping track of"
  (`21:307-320`). Not told: what the coins are. Q96.
- **K-1206-14** Nov 2003 audience, the cafe's close. "One hour, in daylight, in
  public, with a girl the whole Park had decided for four years not to see — and
  six old people who had seen her all along." "It was, Joel. For about five hours,
  it was [a football game]" (`21:324-336`).
- **K-1206-15** Clay's dock, from Lamar. Present: Clay, Lamar. He lights the fire
  early, "because the house was dark behind me and I did not want to be in it"
  (`22:7-21`). Lamar comes "down the dock — from the house, from the dark house I
  had walked through twenty minutes before and found nobody in", in "my old fleece,
  with the hood up". "You lit it early." "You're here." "Where else." He does not
  ask where she was Thursday: "I had decided on Wednesday, on the way down from the
  Captive Mind with a folder in my bag, that I was going to be a person who did not
  ask her things, and I was still being him. He had been easy to be for two days"
  (`22:25-46`). "I noticed this time" the hood; "I am putting the flag beside the
  Sunday flag" (`22:48-53`; `02:64`, `02:245`). Not told: where she was Thursday or
  today.
- **K-1206-16** The dock, observed: the arrivals. Present: Clay, Lamar, Whitney,
  Ron, Fake. Whitney sings coming up the canal "not for anyone"; kisses Lamar and
  Clay; Clay: "Your parents send their love" "because I had been told to"; "They
  would" (`22:62-71`). Ron with the earphones in: "I had known for a year what was
  on Ron's earphones, which is nothing, and had never said so to him and never
  will" (`22:73-77`; `06:79-84`). Fake, "Mr. President", holds on a second long,
  pats his coat: "Lost your lighter." "That was Monday." "I know it was Monday.
  I'm telling you I've lost it"; stands close enough to Ron that Ron takes one
  earphone out (`22:79-92`; Fake's lighter, `06:299-300`).
- **K-1206-17** The dock, observed: Arcadia and Dev. Present: as K-1206-16 and
  Arcadia, Dev. "Arcadia came in the cat ... a second shape in the boat under the
  sister's coat, and it was Dev. You have not met Dev. Dev Lavoie, Arcadia's. The
  superintendent's daughter." They tie at the house end, "forty feet from the
  fire"; Arcadia does not come to the fire, hands in pockets, "looked down the
  length of my dock at the people on it". Clay "took it as me": he had not gone
  back to Arcadia "the way I said I would"; he raises a hand and gets one back,
  "the hand you raise to a car". "Lamar had her back to him the whole time he was on
  that dock, and I did not count that, because I had decided not to count her."
  Flag; "I am leaving it as I took it" (`22:96-126`; `02:389-397`; `03:15-18`).
  Dev is first on the page; the superintendent as her father is canon
  (`characters/supporting.md:74-76`). Not told: what Arcadia was looking at.
- **K-1206-18** The dock, observed: the pontoon. Present: as above and Matt,
  Kennedy, Pete, Rachel. "Twenty-four feet of porch with a roof on it and a bar
  under the roof and two hundred horses"; Matt drives, in shorts, bald head bare;
  Kennedy "in a coat to her ankles with the front piece of her hair already in her
  mouth"; Pete in the stern with a bucket: "*Captain!*" Fake; Pete comes off onto
  the granite a foot out; "You're early, Mr. President." "I lit it early." "Of
  course you did." "Who's hit the school?" "Nobody had hit the school. Nobody ever
  has" (`22:130-166`). CANON?-flagged (`22:139`): the Smiths' pontoon; Pete and
  Rachel picked up at South Cove; Q83.
- **K-1206-19** The dock, from Pete: the golf-ball ritual. "A green plastic range
  bucket, from the Fairway over in Flat Rock ... sixty-odd scuffed balls" and "a
  seven-iron with a wooden shaft and a leather grip gone black with hands. Pete's
  father's. Mr. Mart has been in the ground longer than my parents and Pete does
  not talk about him"; "every game night since we were fourteen" each of them hits
  one at the lit stadium, "a mile and a quarter of open black water". "Rule is ...
  nobody leaves this dock on a game night till somebody's hit the school. We've
  never left. We're still here. Who's up." Whitney first ("Water. Next."), Ron
  ("That one's in the end zone"), Fake (second swing, off the iron basket, it
  rang), Kennedy ("Absolutely not"), Matt, Rachel (three), Lamar, Pete ("Still
  here. Alright. Load up."), then Clay last, unwatched: "I have never once in four
  years heard the splash. I am recording that I did not hear it Friday"
  (`22:170-258`). CANON?-flagged (`22:183`); ruling 27; FS-34; Q84.
- **K-1206-20** The dock, observed: Lamar's shot. "She took the club in both hands
  with the hood still up and set her feet the way my father set his, which she
  could only have learned by watching him on that dock, and she hit the ball out
  straight and low and even, and she watched it the whole way until the dark took
  it, and she said, quiet, to nobody, 'Water,' before Pete could." Clay: "I do not
  trust what I find there ... There was nothing in it that night ... I am not
  touching it" (`22:228-243`). Nov-2003 withholding; no inference drawn on the day.
- **K-1206-21** The dock, observed: Pete and the fire. He breaks the bed "with the
  back of the seven-iron", rakes the coals to the center, sets "two splits across
  them for the morning"; "You alright, Clay" / "Yeah" ("the sentence Pete has said
  to me more than any other sentence since we were thirteen"); "He was satisfied
  with the fire ... Pete Mart, on the sixth of December, satisfied with the fire"
  (`22:262-275`).
- **K-1206-22** The dock, from Rachel: the question. Rachel, who "does not" stop,
  stops in front of Lamar: "Where were you yesterday?" Lamar, from inside the hood:
  "Here and there." "Your here or your there?" Clay: "Rach"; Rachel: "I'm asking
  her, Clay"; Whitney begins to sing; Rachel lets it go. Clay: "I stepped between
  them. I want that recorded in my own hand ... I did not do it for Lamar. I did it
  because I did not want to hear her answer in front of Rachel Snyder." "(Flag:
  *Rachel asked. I stepped in.* The flag is on me.)" (`22:277-301`; K-1204-10,
  -25.) Not told: what the answer would have been. Q74.
- **K-1206-23** The dock, loading, counted. "Nine on the pontoon: me, Lamar, Pete,
  Rachel, Matt at the wheel, Kennedy, Fake, Ron, Whitney. Arcadia would follow in
  the cat with Dev; he said so, from the house end, which was the only thing he
  said on my dock that night." Lamar's hand in his coat pocket "which she had not
  done since the channel on Sunday"; the coals banked behind; Whitney sings
  "properly this time, with the words in ... it was hers"; Fake: "Did anybody see
  where I put my ticket" (`22:305-326`). This is the last count of the night
  (`23:279`). Slip: the last hand in a pocket was Tue Dec 3 (`11:23-25`); Q94.
- **K-1206-24** The lake, observed. At six, black and flat, "two hundred pairs of
  red and green going the same direction"; a grey Pinker launch "came up our port
  side at twice our speed and put the light across us, bow to stern, Matt's bare
  head to Pete in the stern, and held it there for a count of three". Fake:
  "Friendly." Rachel: "They're not here to be friendly." Clay: "*they are not
  checking anything. They are counting.* I did not say it. I am saying it now."
  "(Flag: *the launch ... Men who check nothing are not useless. They are doing a
  different job.*)" Lamar's hand in his pocket "had gone still" (`23:14-53`).
  Q93 (the curfew).
- **K-1206-25** The game dock and the path, observed. The wooden game dock "older
  than the apron"; boats raft "a hundred deep" over the Lees' boat and a Flat Rock
  boat; lanterns up through the pines, "the lights got brighter ... the band got
  louder ... the crowd got louder", "the one place in the Park where the louder it
  gets the less afraid I am". Pete: "People made room for him without looking to see
  who it was ... Captain of Laurel Park. It is not a title anybody gave him. It is a
  thing the path does." Lamar "had the hood down", her arm through his: "exactly the
  girl I had tied up at the dam for ... I promised Rule Number One I would put the
  good in with the rest" (`23:106-140`; `10:165-223`; `01:364`).
- **K-1206-26** The gates, observed. "Eight. I counted. Two to a gate, four gates,
  in the long grey coats, with the Board's monitors beside them in the shorter grey";
  no tickets, "Nobody has ever taken tickets at our gate"; Fake "walked in without
  the ticket he had lost". "They watched our faces. Not our hands, not our bags ...
  the way a man reads the numbers on houses on a street he has been given an address
  on." Pete went past "with his arms up". Clay: "I took it, Friday, as men off a
  train learning a town. I am leaving it as I took it" (`23:119-143`). He does not
  say whose train.
- **K-1206-27** The stadium, observed: the bowl; Graham. Granite "cut down into the
  hill behind the school ... holds fifteen thousand on a cold night"; "Steps, not
  seats"; "a third of Bridgewater across the field". The gang seated student side
  eleven rows up; Pete on the rail; Ron with one earphone out ("which I had never
  seen him do at a game and took for the cold"); Kennedy under Matt's arm; Rachel
  walking the step with her flask; Whitney and Lamar heads together. Graham Canova
  at the Bridgewater rail "in a coat too light for the night"; "He touched two
  fingers to his temple ... and I did the same back, and that was the Board's three
  sentences delivered to Bridgewater". "*Or it's always been here.* He said that on
  Monday. He touched two fingers to his head on Friday. I am keeping them in the
  same drawer" (`23:146-193`; `08:127-139`). Stadium seats: "ten thousand seats" at
  `06:276`; Q94.
- **K-1206-28** The game, observed. "Down at the half"; Pete "kept the section on
  its feet"; "I stood when Pete stood, which is a thing I have done since I was
  thirteen". The third quarter, "the only football I have ever kept": a boy "I had
  known since kindergarten", from the twenty, "eighty yards"; "the bowl *knew*
  before he was through, Joel, the whole fifteen thousand of us rose on the same
  breath a half second before there was anything to rise for". "I have been in that
  bowl a hundred nights and I had never noticed it before ... I noticed it because a
  girl in a cafe had told me I could stop keeping score and I had not stopped."
  "(Flag: *the bowl stood up early.* I do not know what drawer this goes in. I have
  made a new one.)" (`23:197-228`; Q67.) Won by a touchdown, "Bridgewater on our
  twelve"; Lamar "put her face in my shoulder and screamed into my coat"; Fake's arms
  round them; "Pete, on the rail, had both arms up to the towers with the lit cloud
  going up round him, and was not shouting ... I did not know Friday that I was taking
  [the picture]" (`23:230-240`).
- **K-1206-29** The win, observed and from Lamar. The word goes down the bowl
  "mouth to mouth": *Honey and the Pot* ("Every Bridgewater win. The island. Nobody
  decides it; it is decided"); Pete: "Island. Load up." At the top of the game dock
  Lamar, "her hand flat on my chest": "I'm going with Whit and the girls. We've got
  the fitting at eight. I'll come to the island after. An hour." "You're coming." "I'm
  coming ... Save me the rock." Clay: "I did not know which rock. I knew which rock.
  The one at the far end where the lanterns give out." She goes with Whitney and
  "three senior girls I knew by their dresses more than their names" on a girl's boat.
  "I did not count us going aboard. You do not count at a win" (`23:243-279`). Q90
  (the hour of the fitting); Q86 (the count).
- **K-1206-30** The island, observed. No name "on any chart I have seen" and "no
  owner on any paper the Park has ever produced", "a mile past our canal mouth, a low
  wooded rock about an acre across with a stone beach on the lee side"; "some year
  before my grandfather was born the boys and girls of Laurel Park decided it was
  theirs"; "I have asked four grown men why it is called [Honey and the Pot] and been
  given four answers"; fire rings "older than the fire rings at my dock"; "four
  hundred wet coats"; Matt puts the pontoon "against a Five Points launch"; "the Eminem
  one from the movie that had come out that fall ... singing it to itself in a round";
  "I put the whole thing to my nose, once" (`24:22-58`). Unflagged texture, Q96.
- **K-1206-31** The island, from Pete: the last sight of him. "Pete had the big fire
  ... the center ring ... whoever holds it holds the island ... without once
  appearing to want to"; "a pallet ... breaking it with his boot and feeding the fire
  by the slat"; "six-three". "*Mr. President.*" He puts "a cup in my hand that he
  took out of another man's hand"; "You were on your feet. The whole third quarter.
  I saw you." "You stood up. I stood up." "Course you did." His hand on the back of
  Clay's neck, "warm from the fire". "Drink that. Don't ask what's in it." "honey and
  something that burned". Rachel takes his other arm; "he turned to her and said
  something into her hair that made her stop walking, which is the only thing I have
  ever seen do that, and I went up the beach with my cup" (`24:62-91`). Not told:
  what Pete said (Q91); that this is the last time. Nothing in the prose marks it.
- **K-1206-32** The island, the hour, observed. Fake "had found his lighter ...
  it was not my lighter, and he had no idea whose it was"; Ron on the stern of the
  Lees' boat, both earphones in, "watched the fire the way you watch a television you
  cannot hear", one out: "Good night for it"; Matt "to his knees in his shorts because
  somebody had said he would not", Kennedy "about to say a thing she had been
  not-saying all week, and she did not say it" (`24:95-111`). Arcadia and Dev "about
  ten", "tied to the outside of the raft and did not come ashore", "the sister's coat
  over both of them, Arcadia's face turned toward the beach"; Clay raises his cup, "He
  did not see it, or did not raise his" (`24:112-117`). Clay: "I was happy ... I had
  a folder in a bag on a chair at home that I had not opened and a wall of chalk on
  a hill I could not read and a boy at the end of my dock I had not gone back to ...
  and I was happy, and I was a fucking fool, and I do not think, eleven months on,
  that the second cancels the first" (`24:118-126`; K-1205-20).
- **K-1206-33** The far rock, from Lamar: the one quiet minute. "She came at
  eleven." The girls' boat; "Lamar in the bow with the hood up"; she goes to "the
  far end of the island, where the lanterns give out ... the rock goes down into the
  lake in one piece with no beach", takes her shoes off, "and I went and found her
  there because she had told me to." "Here," she said, and moved over. "We did not say
  anything for about a minute." "You're good, Clay. You were always good." "You're
  drunk." "A little." "She put my hand on the rock between us, flat, and put hers over
  it, and left it there." "That is all of it. I have it. I keep it where I keep the
  channel" (`24:130-159`; `03:124-139`). Dec-2002 Clay: "a strange clear moment" is
  the spine's phrase, not the prose's; the page says only "I have it". Nov 2003 does
  not say what it was. Not told: that it was a goodbye (negative-space Unit 6).
- **K-1206-34** The rock, from Lamar: leaving. "She went back into the lanterns
  about midnight, because the girls' boat was going — the fitting at eight": barefoot,
  shoes in hand, "put the hand without the shoes on my chest, flat, the way she had at
  the game dock, and said, 'Go to bed, Mr. President'", and "went up the stone into
  the light, and I watched her until the light took her. I did not see her again that
  night. I am going to say that the way I said it and not another way" (`24:163-172`).
- **K-1206-35** The island, observed: it comes apart. A pallet fire up twenty feet and
  put out with a bucket of lake; a Flat Rock boy in the water "came up and was pulled
  out and was fine"; "a Pinker launch came round the island, slow, twice, with the
  light going across the beach and the boats and the faces, bow to stern ... and
  nobody said what we were all thinking, which was that men who are counting a
  football game had come out to count a party"; the boats go "from the outside in"
  (`24:176-193`). Q93.
- **K-1206-36** The beach, from Rachel, and Clay's reading: "Rachel went with her
  brother ... She came across the beach with Arcadia's coat round her and said,
  'Clay. Tell him I went with Arc,' and I said I would, and she went out across the raft
  to the cat and did not look back at the fire. She never did tell me who *him* was. I
  knew who. Pete stays. Pete has stayed on that island with the center fire after every
  Bridgewater win since we were fourteen, until it is down to a bed ... everyone who has
  ever been to Honey and the Pot knows that you do not wait for Pete ... He comes in on
  somebody's boat at dawn, or he sleeps on the rock. So nobody waited for Pete. Nobody
  ever does" (`24:195-206`). Clay believes Pete is on the island. He did not see Pete
  after `24:91`; he does not say so. Not told: that Pete is gone. FS-35.
- **K-1206-37** The pontoon home, observed. "The pontoon went about one. Matt at the
  wheel, bare-headed. Kennedy asleep against the roof post ... hair out of her mouth
  for the first time all night. Fake beside me, closer than the bench required, going
  through his coat for the lighter that was not mine. Ron on the stern with the
  earphones, facing back toward the island ... with the big fire still going in the
  center of it, taller than a man, the only thing on the lake still lit from inside.
  Whitney was gone with the girls' boat. Lamar was gone with them." Clay at the rail,
  "the stadium going by on its hill with the towers off", "a Friday in which I did not
  think about anything", "for the first time since my parents" (`24:210-228`). Five
  aboard; no count (the sheet's "six" is a slip, Q94). Clay names the five on the page.
- **K-1206-38** Clay's dock, observed. "Matt put me on my dock at twenty past one. The
  coals Pete had banked were still warm under their two splits; I put my hand over the
  basket and felt it. The house was dark ... The bed was made and nobody was in it, and I
  got in with my clothes off this time and lay there with the blinds up and the canal grey
  and the smoke of two fires in my hair, and I slept the way I had not slept since the
  fall" (`24:230-239`; `22:269-272`). He does not look for Lamar or note her absence. Pete
  is not mentioned at the dock beyond the coals.
- **K-1206-39** Nov 2003 audience, the day's count. "The cafe in daylight. The dock. The
  game. The island. We won. I was happy. A girl in a cafe told me to stop keeping score and
  I did not. A girl on a rock told me I was good and I believed her. I am leaving the day
  where it fell. Saturday is the Ball. You will have Saturday next. Goodnight, brother. We
  won" (`24:243-253`). Vantage lines only (`22:122-128`, `23:141-143`, `23:240-240`,
  `24:159`, `24:250`): none states a solution.

**Sat Dec 7 (Ep 7)**

Paths for this block are `manuscript/part-1-whos-the-girl/` (`25`-`28`). Clay is on the page all day; Lamar at five
on his bed and then at the Ball until a few minutes past midnight; Sophie at the top table and on the walk only;
Rachel, Whitney, Ron, Fake, Matt, Kennedy and Dev at the Ball and the boathouse; Arcadia found dead at the end. "Nov
2003" marks what Clay says he sees now and did not see on the day. Nothing on the page names ETA, Hark, the ring as a key,
Melancholia as a lost place, Andrew, the needle or the letter; the Poinsettias are not named in the prose. Sophie
is placed (top table, the walk) and named by a drunk boy; Clay knows who she is as a person and not what she is
(ruling 37). Who killed Arcadia, when and where is not on the page and Clay does not know (ruling 1). Pete is
not on the page and not missed (K-1207-22).

- **K-1207-00** (prior state shown on the page). Clay: Pete is on the island with the fire, "He'll be at the dark"
  (`27:161-164`; K-1206-36); Lamar left the island on the girls' boat about midnight "for" the fitting at eight
  (`25:32-36`; K-1206-34); Arcadia "looked at me on Sunday as though he knew a thing about me I did not, and had
  looked down my dock on Friday the same way" (`25:85-89`; K-1201-03; K-1206-17); he told himself on Friday he would go to
  Arcadia "Saturday, then" (`25:73-78`); Sophie said "Tomorrow I am [every senior girl]" and "Don't look for me" at the island
  (`26:174-175`; `27:104-106`; K-1206-13); he has kept a count of her sentences since Friday (`28:241-243`; K-1206-03); the
  folder is in the bag, unopened, "the fourth day" (`25:46-48`; K-1204-18; K-1206-01); Mondamin's old people know Sophie
  (`26:180-184`; K-1206-07); the Pinkers count and check nothing (K-1206-24). Mrs. Taylor's "Give Whitney our love" and Eve's
  question at the mahogany table are in his head (`27:32-33`; `26:148-150`; K-1205-09; K-1205-10).
- **K-1207-01** The Brun house, morning, observed. Present: Clay. "I woke well ... with two fires in my hair and honey still in my
  mouth"; the blinds up; "Nobody beside me. I had known there would not be." The fitting is at eight in the Club ballroom,
  "the girls had gone off the island for it at midnight ... no boy has ever seen one" (`25:23-38`). Closes Q90 on the page: the
  fitting is Saturday morning. Not told: where Lamar slept.
- **K-1207-02** The daylight, observed. Present: Clay. Chicory coffee in his mother's tin; "the bag on the kitchen chair with the
  folder still in it, which I looked at and did not touch, for the fourth day"; the Fon Brun put down off her lift at nine and run to
  the boathouse fuel, "you do not take a girl to the Ball in a boat with a quarter tank" (`25:46-51`). The folder stays shut.
- **K-1207-03** Billy and the list, observed. Present: Clay, Billy. At ten on Clay's dock: "the Machine's Saturday list, dues and
  dock slots and two freshmen who had not come to the Monday table and would be spoken to"; the reps "had all called back and said the
  same thing, which was that they had told their boys what the Board wanted told"; Billy "who had stood in a projection booth with me
  five days before and been told to be furniture". Flag: "That was the Machine's last ordinary day. I did not know it" (`25:53-65`;
  `06:215-256`). Forward hint, Nov 2003 only. Not told: what the reps told their boys.
- **K-1207-04** The confession, from Clay. "I had told you, in the first entry, that I would come back to Arcadia at my fire pit alone";
  "I had Saturday free until five. I had a boat with a full tank. South Cove is twelve minutes from my dock at idle. I did not go."
  Reasons listed ("the real one"): Arcadia had looked at him "as though he knew a thing about me I did not" on Sunday and on Friday and he did
  not want "to be looked at like that again before a dance". "I would go Sunday ... he would tell me whatever it was that was making his face
  do that, and I would be the President about it." "I put a boy off until Sunday." "I am not going to say the rest of that sentence"
  (`25:69-100`; `02:385-396`). Not told: what Arcadia had to say.
- **K-1207-05** Flat Rock, observed. Present: Clay. At one: "the Board's three sentences had a fourth under them that Mr. Wittle had not said and
  Shin had heard anyway, which was that the Captive Mind's slips were to be counted and the house dark on the night of the Ball";
  he counts the slips, locks the boathouse door, does not go down the stair; "a boy with a bag he will not open and a door under a mountain he will
  not go back to ... calling it the President's business" (`25:104-111`; K-1206-05). New: the fourth sentence; how Shin heard it is not on the page (Q119).
- **K-1207-06** Lamar on his bed, observed. Present: Clay, Lamar. At five, one light upstairs; she sits on the end of his bed in "the dress",
  plain white, "no lace at the throat, no sleeve", hair up, hands in her lap, shoes off beside her, looking at the window with the amber going out of
  the canal; she does not turn at the stairs or at the door. "I had never in three years seen her sit still ... Nothing going. The stillest I ever saw
  her." Clay: "*she is nervous about the walk.* That is what I had. That is what I did with it." Flag: "I am putting the flag down and I am not writing
  under it ... the last flag I get to leave alone" (`25:121-160`). Not told: how long she had been there, where she had been, that anything had
  happened. FS-01; negative-space Unit 7.
- **K-1207-07** Lamar and Clay in the room, observed. "You're here" ("the sentence we had") / "Where else. ... You smell like the boathouse." / "I was at
  the boathouse." / "I know you were at the boathouse. Come here."; "her face did the thing it does, which is arrive all at once, already
  arranged"; her hands flat on the front of his coat "the way she had on the game dock and the rock"; "Zip me." "She was zipped. She knew she was
  zipped." He leaves his hands on the back of the dress, "over the bones of her back", as the canal goes "from amber to grey" and "neither of us moved"
  (`25:163-190`; `22:25-53`; `23:235`; `24:165-166`). Not told: what the zip was. Not read.
- **K-1207-08** The jacket and the boat, observed. Present: Clay, Lamar. His father's dinner jacket, sleeves "taken up for him in 1989" by his mother
  and let down by Clay "in the kitchen with her scissors on Saturday afternoon", the old hem "a shade darker, a half inch above the cuff"; Lamar
  "said nothing about it and put her thumb on it once, on the left sleeve, and then took her thumb away"; she carries her shoes; the Fon Brun down the Limerock
  "in the last of the light", her hand in his coat pocket; "I was happy ... and the world was in order. ... It is the last canal" (`25:194-213`). Nov 2003.
- **K-1207-09** The Club and the Pinkers, observed. Present: Clay, Lamar, the Park. "The Laurel Park Country Club House sits on its own point on the lake side of the
  Park, a long white building with columns down the water face and a dock as wide as the building ... a lantern on every third piling" (`26:9-15`; CANON?-flagged,
  `26:17`; Q113). Every boat on the water "for the second night running ... this time the current was dresses ... nobody singing. Nobody sings going to the Ball."
  The Pinkers at the dock, "two to a door, the long grey coats, beside the Board's men in the shorter grey, taking nothing, reading faces"; a launch off the point with
  its light "bow to stern". "I did not count the men ... I am recording that I chose not to." Flag: "The only night I made that choice." Clay ties the Fon Brun
  "not badly; I want that on the page against what comes later" (`26:17-43`; K-1206-24).
- **K-1207-10** The Club dock, observed (Week 1 register). Present: Clay, Lamar. Lamar "walked the way the water comes up a stone stair"; the lanterns take her
  "one at a time ... handed the same girl eleven times and finding her new eleven times"; "She was not from here. I have told you that"; "she went up that dock in
  white like she had built it, and ... the Park made room for her the way the lantern path makes room for Pete". At the top she stops, turns, looks back down the
  dock "and she breathed in once, through her nose, slow, the way you take in a thing you mean to keep, and she said, 'Alright,' to herself, not to me". "I was the
  luckiest man on the water ... I was not wrong about that" (`26:59-112`; `10:165-223`). Not told: what she was taking in. Nov 2003 only for "knowing what I know".
- **K-1207-11** The ballroom and the top table, observed. Present: Clay, Lamar, the Ball. The water face "all glass"; "pale wood, old, laid in a pattern you do not see when it is
  full of people and do see when it is not"; the coffered ceiling "and inside each square a figure in gilt that I had been looking up at since I was six and never once
  asked about"; "three hundred candles"; gardenias "in December" ("a thing I put to my nose, once, going through the door"). The top table on the low dais under the
  biggest gilt square: "the *old* women ... eleven of them in black and dark green with their hands in their laps, and among them, at the center, in reading glasses, Eve Laswell"
  (`26:116-152`). Clay names Eve as "the only amused person in the room" on Thursday (K-1205-09). Not told: what the old women are.
- **K-1207-12** Sophie placed, observed. Present: Clay, Lamar, Sophie, Eve, the eleven. "Placed. Not seated"; "At her aunt's right hand, at the center of the top table ...
  among eleven old women none of whom was looking at her and all of whom, I would swear to you, knew to the inch where she was"; white, "the chain at her throat going down into the
  dress", "her hair down, as it had been on the hill"; "looking at the room the way she had looked at her own chalk wall". She finds Clay: "She lifted her chin, a
  quarter inch. *You came.* I lifted mine. *You said every senior girl.* She looked away first ... the whole of what passed between us all night." Flag: "Six old
  people at a brazier knew her name. Eleven old women at the top of the Ball knew her place. I have two rooms now in which the old of this Park know Sophie Laswell and I
  do not know why ... the same drawer" (`26:152-184`; K-1206-07; K-1206-13). Not told: why; what the table is. FS-26; FS-32; FS-39.
- **K-1207-13** The chord, observed. Present: Clay, the Ball, Whitney. "The Club has a piano older than the building and a band that comes every year ... the opening
  is one chord, held, on the piano alone ... and the room stops"; Whitney, across the room with her mother, "her mouth went to the shape of it, the way your hand goes to a
  rail ... *she always lands there*"; "the note she comes to rest on" when she sings on the canal, "I had known that for ten years without knowing I knew it" (`26:188-214`). Flag:
  "It goes with the bowl standing up early: the drawer for things a room knows before it is told" (K-1206-28). Not told: what the note is.
- **K-1207-14** The first dance, observed. Present: Clay, Lamar. "It is for everyone; the walk is for the girls." Her hand on his shoulder "where my mother's hem showed"; "I am a boy
  who holds on, and I held on, and she moved us"; the room "in a slow gold wheel"; "the eyes on me — on me, not past me". He looks up once: the gilt square over the floor's
  center holds "a star — five points, worked into the coffer in a line that goes in and over and under itself without a break" and thinks "*that is one line*"; "Look at me, not
  the ceiling." "There was nothing in her face ... nothing arranged in it ... It is the one I keep" (`26:217-267`; CANON?-flagged, `26:250`; Q114). He reads a figure, not a name; he does not name
  a pentagram. Nov 2003: "I have had that face in front of me every night since."
- **K-1207-15** The stopped floor, observed. Present: Clay, the Ball. The chord again, the band stops; "You look down when the music stops ... the floor, with the dancers standing still ... had
  a pattern in it I had been dancing on my whole life and never seen, pale wood on paler, going out from the center under the star in a shape I am not going to try to draw for you tonight. I
  will draw it. Not tonight." Flag: "Boxed, and the box underlined" (`26:271-284`). Not told: what the shape is. Pairs with `20:46-49`.
- **K-1207-16** The walk's form, from Clay. "Nobody in Laurel Park has ever explained the walk to anybody"; a woman at the top table stands, "never the same woman two years running and she
  is never young"; no speech; each girl in white with "a woman of her family one step behind", up the floor to the top table, stops, "the old women look at her, and she turns, and walks back.
  ... Fifty times." "I have never, until I sat down to write this page, asked myself what the old women are looking *at*" (`27:7-24`; CANON?-flagged, `27:8`; Q115). Not told: what they look at.
- **K-1207-17** Whitney and Kennedy on the walk, observed. Whitney fourth, "Mrs. Taylor a step behind her in the black she had worn to Vestavia", walks "the way she sings, without looking"; "the old women
  looked at her for what I would swear was longer than they had looked at the three before"; Mrs. Taylor's face "did nothing"; Clay thinks of "*give Whitney our love* like a hand". Kennedy, a sophomore, at the
  side "with Matt's arm round her and her hair in her mouth" (`27:28-38`; K-1205-10).
- **K-1207-18** Rachel alone, observed. "Rachel walked alone ... with nobody behind her ... the room, which does not speak, did something under the not-speaking ... a thing a room does with four hundred breaths when a
  girl walks fifty yards of pale wood with nobody's hand near her back, and the room knows why, and does not say." "Rachel, who cannot sit, who walked the dock bench every Sunday of my life, stood dead still in front of
  eleven old women with her chin up ... and let them look at a Snyder with no Snyders behind her, and then she turned, and walked back, and did not run. I have never been prouder of anyone" (`27:40-58`). The page does not
  say why nobody walks behind her; the Snyder parents are unsettled (Q15; ruling 58). Not told: why the room knows.
- **K-1207-19** Lamar alone, observed. "I had never in three years once thought about who would walk behind Lamar Artare at the Ball ... Nobody behind her." "Whatever that room knew about the Snyders, it had known for years, and it did not
  need telling. Lamar's — I did not know what stood behind Lamar, or did not. I had never asked. I had a girl in my bed for three years whose family was a name on a boat and a suite in my house"; Eve, "the one in the center, with the
  reading glasses", looks "a half second longer than the sentence needed, the way she had looked at me on Thursday"; Lamar "did not look at me on the way". Flag: "*two girls walked alone. I had only ever thought about one of them.* The flag is on me"
  (`27:62-88`; K-1205-09; `15:301`). Not told: why Lamar has no one; what Eve saw. FS-30; Q116 (ruling 64: Eve's look is to be cut at the final read-through; the page carries it until then). Not read.
- **K-1207-20** Sophie walks last, observed. Present: Clay, Sophie, Eve, the old women. "From the top table, not the doors ... walked the floor the *wrong way*, toward the doors, with Eve Laswell a step behind her in her reading glasses and
  her lavender, and turned at the doors, and walked back up to the old women, and they looked at her." "I noticed that she walked last and from the wrong end and that nobody in the room seemed to find that strange, and I noticed that I found it strange, and
  I noticed that the two facts did not fit, and I put them in the drawer with the brazier and the top table." She passes "within six feet of me going back. She did not look. She had told me on Friday not to look for her and I had taken it to mean
  the island" (`27:92-106`; K-1206-13). Not told: what her walk is. FS-26; FS-32.
- **K-1207-21** The names, observed. "The woman at the top table — not Eve; the oldest, a woman I have known by sight at Mondamin my whole life and could not name for you — ... read four names off nothing, off the air, in a voice that did not
  carry and that every person in the room heard. Four. Of fifty." The four come up alone, "no mothers", given "small, red, held low"; nobody claps; "that was the Park's secret society inducting its daughters in front of four hundred people ... and I had
  watched it every year of my life and thought it was a dance." "Whitney was the second name" (CANON?-flagged, `27:128`; Q117). Whitney comes back "with the red thing held low in her two hands ... the face of a girl who has been handed a note in class and told not to open
  it until she is home. She did not look at her mother. She looked at Ron ... and Ron took one out." Clay: "I do not know what drawer." "The other three names I knew and am not going to give you; they have their own volumes. Not Rachel. Not Lamar" (`27:110-141`).
  Not told: what Whitney was given; what the Poinsettias do (not named). FS-32; K-1205-27 ("two or five of the fifty").
- **K-1207-22** The back of the room, observed. Present: Clay, Fake, Matt, Kennedy, Ron, Rachel, Lamar. "Fake was there, closer to me than the bar required, with a glass he had already lost once. Matt had brought Kennedy back and she stood in the dark with her
  hair out of her mouth for once, listening. Ron at the edge, one earphone out, since the names." Rachel "said, to nobody, 'He'll be at the dark,' and I said, 'He's always at the dark,' because Pete has never once in his life done the Ball and has never once missed what
  comes after it, and that was the whole of what anyone said about Pete that night." Lamar "came and stood against me with a glass. The walk was in her still ... a kind of hum, the thing a bell does after ... She put her shoulder under my arm" (`27:145-169`). Pete is
  expected "at the dark" and nowhere else; nobody counts him in the boathouse (K-1207-29, -33). Clay does not miss Pete. Not told: that Pete is gone. FS-35.
- **K-1207-23** The drunk's story, observed. Present: Clay, Lamar, Fake, Matt, Kennedy, Ron, Rachel, the drunk boy and two others. "A boy I have known since kindergarten, whose name I am going to leave off", telling two others: "You remember in middle school, the one who came in. Eighth
  grade. Just — showed up, in the fall, nobody knew from where. Always in the back. Never at anything ... I don't think I heard her say ten words the whole of eighth. Rarely showed up. You'd go a week. And then one day, I swear to God, one day in ninth she just — fit. Like she'd always been there ...
  I had the *biggest* ... thing for her you have ever seen. Two years. I used to think about why she never came to anything. Parties. Nothing. Never once. I used to make up reasons." One boy guesses a name, wrong; "'No. No. *Laswell*. Sophie Laswell. The one up the hill.'" (`27:171-200`).
  Matches `characters/sophie-laswell.md:43, 62` (arrived about 1998, ruling 44).
- **K-1207-24** The catch, from Clay. "I caught it the way you catch a glass that has gone off a table"; "I did not catch a fact. I had had coffee with Sophie Laswell on Friday. I knew the hill. I knew the back of the room; I had put her there myself, in this notebook, in the second entry — *the quiet one in the back
  of every room she has ever been in*. What I caught was a *shape* ... the exact thing I had been telling five reps and a mahogany table for a week as a theory. *Not from here. Showed up in the fall. Nobody knew from where. The one thing that did not belong.* I had said it about men on a train. He said it about a girl
  ... the girl who had sat across a brazier from me twenty-four hours before." "The shape of my own sentence in somebody else's mouth, pointed at somebody else." "I did not do anything with it ... It went somewhere I had not built yet, and I have been building it since." Flag: "A drunk boy's love story ... the question it left in me
  was not *who is she* — I knew who she was; I had her number in my coat — but *who else in that room caught it.*" (`27:204-240`; `07:81`; `20:270`; ruling 37). Clay has the name (Sophie Laswell, already his) and the shape; not what she is, not why the old of the Park place her. Not told: who else caught it; what the shape means.
  Mismatch on "the name": see open-questions Q118. FS-14; FS-39.
- **K-1207-25** The empty chairs, observed. Present: Clay. "The top table was empty at the center. Eve Laswell's chair and the one at her right hand, both pushed in, both neat, while the ten old women round them had not moved. I had not seen them go. The walk had been twenty minutes before. They had
  been there for the names and they were not there for the story" (`27:244-251`). Not told: where they went, why, whether either heard. FS-26; negative-space Unit 7.
- **K-1207-26** Lamar's glass, observed. Present: Clay, Lamar. "Lamar had heard it ... her glass stopped. She had been drinking and she was not, and the glass was at the height of her collarbone and stayed there, and she did not look at the boy and she did not look at me." "I do not know what she heard ... I did not put the two together,
  because I was seventeen and happy and the band was playing and she said, into my shoulder, a second later, 'Dance with me,' and I did" (`27:256-266`). Not read. Not told: that she caught it "differently" (spine `:410-411`). FS-01; FS-39.
- **K-1207-27** The second dance and the end of the Ball, observed. "We danced again. I am not going to give you that one. It was good and it was ordinary and I have the first one"; the band "until midnight"; the chord a third time; "the oldest woman stood at the top table and sat down again, which is how the Ball ends, and the old women got up and went out through
  the doors at the far end in their black and their dark green and did not look back"; "somebody at the back said the thing somebody always says ... '*Dark.*'"; "four hundred people in white and black went down the stairs to the boathouse" (`27:270-285`).
- **K-1207-28** Dancing in the Dark, the room, from Clay. "Dancing in the Dark is older than anyone at it." Under the Club's water face, "down a stone stair from the dock": "a long room with the lake at one end through doors the height of the ceiling, and slips down both sides for the Club's launches, and between the slips a floor of old wide planks, oiled black"; on Ball night "the
  launches are moved out, and the lights are left off, and the big doors are opened on the lake, and somebody puts a stereo on the stern of a boat tied outside"; "you can see the shape of a person a foot off and nothing of their face"; the music a half beat late; "the only hour of the year in Laurel Park when nobody is reading anyone's face. I had never once asked myself why the Park needed an hour like that"
  (`28:17-42`; CANON?-flagged, `28:30`; Q120). Clay "had been going since I was fifteen" (`28:37-38`).
- **K-1207-29** The stair, the dance and the lost minute, from Clay. Present: Clay, Lamar (last on the page). "We went down the stair together. I had her hand ... at a few minutes past midnight on the eighth of December by the clock and the seventh by the Park, which does not change the day until you have slept." "her face against my neck the way
  she does when she is going somewhere on the exhale, and we danced like that, not moving much, for what I would have told you was a long time. Then I did not have her." "I do not know when ... Not a hand leaving a sleeve. Not a word. I have gone back into that dark every night for a year with a lamp and I cannot find the minute. There is no minute. There is her, and then
  there is Ron saying my name" (`28:46-68`; `p2/01:36-45`). Not told: where she went or why; whether she was taken or left (Clay does not say). FS-01; negative-space Unit 7; Q121.
- **K-1207-30** Ron, observed. Present: Clay, Ron. "Ron does not say my name"; "in ten years I can count on one hand the times he has said my name without being spoken to first"; Ron "had gone, the way he goes, to the back — the last slip on the left, where the planks meet the stone and the lake door does not reach — ... and then he had taken them out. Both. I know because I
  heard the cord." "Clay." twice, at the volume you say a name across a table. Clay goes "through the dark with my hands out ... to the back left slip where the lake light did not reach", Ron "with his back to the stone and the cord of the earphones hanging down out of his fist, looking at the floor": "'Don't,' he said. 'Don't step.'" (`28:72-102`). Q122 (Ron's "ten years").
- **K-1207-31** Arcadia found, observed. Present: Clay, Ron, Fake. Fake "had the lighter — the one that was not mine, that was nobody's — and he struck it, because Fake strikes a lighter when a room goes quiet". "On his side. On the planks, at the edge of the last slip, with his face to the stone and his back to us and one arm under him and the other out along the boards with the hand open. In his
  shirt. No coat." "I was on my knees on the planks with my hand on his shoulder turning him toward the flame, and he turned the way a thing turns that is not going to help you turn it" (`28:104-124`; K-1206-32). No wound is described. Not told: cause of death; who; where he died.
- **K-1207-32** The two things at once, from Clay. "He was cold. Not cool. Cold, the way the ring on my mirror is cold — colder than the air round it, a cold that has been in a thing for hours and is not going anywhere. I had my hand on his neck under the jaw ... and there was nothing under my fingers, and the nothing was cold." "He had been dead for hours. / I had put him off until Sunday for a
  tank of fuel." "I had spent the day on my father's sleeves ... and he had been lying on these planks going cold through the walk and the names and the first dance and the second, under the floor I was dancing on, under the star, the whole fucking time I was the luckiest man on the water ... I danced on him." Flag: "*cold. Hours.* He did not die at the dark. He died in the day. Boxed. I am going to need this and I do not want it" (`28:126-153`).
  Clay's inference: Arcadia died in the day, not at the party (ruling 1 gates who and when: Dec 13). The body lay "under the floor I was dancing on" is Clay's reading of "going cold through the walk"; the page does not say it lay there all day (Q123). The simile "is cold" is present tense: the ring on the mirror in Nov 2003 (ruling 3: he wears it from Dec 9; Q124).
- **K-1207-33** The room knows, observed. "The music went on, on the boat outside, and the dancing stopped, from the back slip outward like a stone dropped in a pool"; "somebody said *the lights*, and somebody found them. The boathouse has lights, on a board by the stair that nobody had touched on Ball night in a hundred years"; "the long room came up white and flat all at once, and four hundred people ... stood on oiled planks with their faces back, and
  looked." "A boy in a white shirt on the floor at the back slip. Two boys on their knees beside him. A third standing against the stone with a cord in his fist" (`28:157-175`; `p2/01:21-22`; ruling 61). Pete is not seen among the four hundred; nobody mentions him.
- **K-1207-34** Rachel, observed. Present: Clay, Rachel. "She was at the doors, at the lake end ... I saw her face change across sixty feet of planks ... I saw her understand it from the far end of the room, before she could have seen him, from nothing but two boys on their knees and where they were kneeling"; four hundred people "moved for her the way the lantern path moves";
  "she hit me. Not a blow. Her whole weight, all at once, the way a dock takes a boat that has come in too fast"; "her face in my father's jacket and her two hands in fists on my back and the sound she was making was not a sound I am going to write down, and we went down." Clay holds her on the planks, "Arcadia a yard off" (`28:179-203`; `p2/01:20-23`).
- **K-1207-35** Dev, observed. Present: Clay, Rachel, Dev. "Dev was standing over us. In his coat — the sister's coat, the one he had come onto my dock in on the first of the month, too big across her shoulders with the sleeves down over her hands. He had put it over the two of them in the cat on Friday night and she had gone home in it, and she had come to the Ball in it over her dress, alone, because he had not come to her dock at six to bring her, and nobody
  had thought anything of that, because he was a sophomore and sophomores do not come when they say." "She put one hand on Rachel's hair. That is all she did" (`28:205-216`; `02:258`; `22:99-100`; `24:112-117`, `24:196-199`; K-1206-17, -32, -36). Not told: whether Dev knows more. FS-35 (the second unnoticed absence).
- **K-1207-36** The Pinkers, the Board and Fisher, observed. Present: the room. "Six of them, in the long coats, and behind them two of the Board's men in the short grey, and behind *them*, in a dinner jacket, breathing through his mouth, Mr. Fisher." "They did not ask anyone anything. Six men came down a stone stair into a room with four hundred witnesses and a dead boy and did not ask one question." Two kneel; one speaks to Fisher; Fisher
  looks at the boy "for the length of a breath" and the room and says "in the voice a man uses when he has been handed a sentence and told to say it": "This is unprecedented" (`28:220-235`; K-1205-04, -28; ruling 61). Not told: what the Pinker said to Fisher.
- **K-1207-37** Sophie's last sentence, from Clay. "*They'll say unprecedented. And it won't be that either.* A girl on a mountain with a blanket round her, on Thursday ... I had kept a count of her sentences for two days as though it were a game, and the last one had just been said over a dead boy by the Vice President of the Board, in a dinner jacket, breathing through his mouth, and it was word for word, and I was on a floor, and the count was finished." Flag:
  "Her word. The last of them. I have nothing to put under this flag" (`28:237-250`; `20:222-239`; K-1205-28; K-1206-03). Clay: "Sophie's" prediction has now come true in every particular (the train, the doors, the schools, the Ball Saturday, a death "our age", "unprecedented"); he does not say what that means. Not told: how she knew. FS-26.
- **K-1207-38** Arcadia carried out, observed. "Four of the long coats, one at each corner of him, the way you carry a boat ... onto the dock and down to a grey launch with no name on it that was already there, that had been there, I think now, since before anyone turned on the lights." Clay: "'Where are you taking him,' and the coat did not stop and did not look down and did not answer, and nobody in that room knew, and nobody in that room asked again, and
  I have asked since and I have not been told." Flag: "*where they take everybody.* Second time. The first was a Monday, on a deck" (`28:254-267`; `07:179-183`; K-1202-10). The launch goes "without a light on it"; the stereo stops; "Fisher said something to the Board's men, and the Board's men began, very quietly, to send people home" (`28:269-274`). Not told: where.
- **K-1207-39** The close, from Clay. "That is where I am going to leave it, Joel. On the floor. The next hours are arithmetic ... it is the second week's arithmetic"; "the first week ends on the oiled planks of a boathouse with the lights just come on, with Rachel Snyder's whole weight against me and her brother a yard off, still ours for one more minute before the stair filled with grey, and Dev's hand on her hair, and Ron against the stone with the cord in his fist
  ... and Fake with a lighter that was nobody's still burning in his hand". "There is a name in me from the back of a room that I have written once tonight as a drunk boy said it and am not going to write again as my own. There is a girl who was against my neck and then was not. There is a boy on a floor who had a thing to tell me and told the planks instead." "I was the luckiest man on the water. I am leaving that where it fell too. Goodnight"
  (`28:278-310`; K-1208-01, -33). Mismatch: Clay has written "Sophie Laswell" in his own voice at `26:182` and `27:211` (Q118).
- **K-1207-40** Nov 2003 audience, the day's count. "I woke well." "A tank of fuel and my father's sleeves." A girl on the end of his bed. The last canal. A girl up a lit dock who breathed in once. A star in one line over a floor that goes round. Two girls who walked alone. A drunk's love story. A glass at a collarbone. "Dance with me." A minute that does not exist. A boy cold on the planks. "Unprecedented." "Where are you taking him." Vantage lines only
  (`25:11-19`, `25:65`, `25:97-100`, `25:156-160`, `25:213`; `26:49-53`, `26:109-112`; `27:87-88`, `27:233-234`; `28:60-68`, `28:283-285`, `28:305-310`): none states a solution; the page does not say who killed Arcadia.

**Sun Dec 8 (Ep 8)**

Ep 7 (Sat Dec 7) not yet drafted; its fold goes before this block. (Ep 7 folded 2026-12-10, above.) Paths are
`manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; Week 1 files are cited bare
`NN:lines`. Clay is on the page all day; Lamar from about half past six; Rachel from the kitchen to the
dock; Sophie, Pete and Hark not at all. "Nov 2003" marks what Clay says he sees now and did not see on
the day. Nothing on the page names ETA, Hark, Melancholia as a lost place, the ring as a key, Andrew, the
needle or the letter; Sophie is not named (Clay "is not writing the name tonight", `p2/04:146`). Pete is
not on the page and not missed (see K-1208-09, -16). What Ep 8 says happened on Sat Dec 7 is marked
"recounted; Ep 7 undrafted": Ep 7's fold will govern it.

- **K-1208-00** (prior state shown on the page). Clay: Arcadia is dead and was found Saturday night
  ("a dead boy's house across the water with his sister in it", `p2/01:81-82`; recounted; Ep 7 undrafted).
  Rachel "broke" on him at the after-party, "Rachel's weight coming onto me all at once like a boat taking
  water" (`p2/01:20-24`; recounted). Lamar was with him "for the first half of the night" and he cannot find
  the minute she went (`p2/01:38-45`; recounted). A drunk's story "in the back of a room" about "a girl in
  middle school who never came to parties" gave him a name, "caught ... the way you catch a dropped glass"
  (`p2/04:139-145`; recounted; ruling 37 supplies the name, Sophie Laswell; he does not know what she is). The
  folder from the Dec 4 handover is in the bag, unopened (`p2/03:19-22`; K-1204-18, -19; K-1205-32; K-1206-01).
  The ring has hung on the mirror seven months (`p2/04:50-51`; ruling 40; K-1201-05, -06). From Ep 2: "her
  hours" (K-1202-03; `05:383`); "where they take everybody", a place he does not know (K-1202-10;
  `07:179-183`); Arcadia in his older sister's coat (`p2/01:198-201`; `02:258`); Lamar's face at "McWaters"
  (K-1201-03; `p2/04:96-98`); the Dec 1 "not tonight" (`p2/03:298-302`; `03:136`). He believes Pete is where
  Pete goes (K-1206-36).
  [Ep 7 check, 2026-12-10: holds, with one mismatch. Arcadia found dead "a few minutes past midnight" (`28:49-89`); Rachel "hit me" with "her whole weight" (`28:179-203`, K-1207-34); Lamar with him until the stair (`27:166-169`, `28:46-68`); the drunk's story (`27:171-200`); Dev's coat (`28:205-216`, "the sister's coat, the one he had come onto my dock in on the first of the month", `02:258`). Mismatch: this entry says the story "gave him a name"; Ep 7 has him catch "a *shape*", having known the name Sophie Laswell since Ep 2 (`27:211-225`; Q118).]
- **K-1208-01** The hours after Saturday, from Clay's own account (recounted; Ep 7 undrafted). He refuses to
  re-tell the night ("You have it. I cannot carry it twice", `p2/01:18-25`) and gives "the arithmetic of the
  hours after": Rachel to South Cove "a little after three", Dev in the stern; he ties the Fon Brun "badly",
  sees them into the house, does not go in; "I did not look for Lamar ... I do not know when she left ... I am
  recording that. I am not reading it. Not this entry" (`p2/01:27-47`). Forward hint, Nov 2003 only. ECHO
  `p2/01:26`.
  [Ep 7 check, 2026-12-10: holds. "I did not look for Lamar" and "I do not know when she left" agree with `28:60-68` ("There is no minute"). "A little after three" and the boat to South Cove are not on the Ep 7 page (it stops on the floor, `28:278-287`: "The next hours are arithmetic"). The hours between the lights and three are the arithmetic Ep 7 hands to this entry.]
- **K-1208-02** The Brun house at dawn, observed. Present: Clay. He runs home alone in the Fon Brun ("against the
  rule"); the house dark; her side of the bed "Cold, the way a thing is cold that has not had anybody in it for
  hours"; "Her boat was not at the foot of the bank"; he does not go down to the water or "down the right-hand
  hall and try the door with her name on it. I never did go down that hall; it was hers"; sleeps "maybe two
  hours" in his clothes (`p2/01:51-64`). He records two facts and does "nothing with them". Q103.
- **K-1208-03** The thaw, observed (`p2/01:68-83`): "water running off the roof"; "false springs" (his father's
  word); canals up an inch; fog at chest height till noon. He goes to South Cove in the dinghy because "a dead
  boy's house ... and you go" (`p2/01:77-83`).
- **K-1208-04** South Cove and the Snyder dock, observed. Present: Clay (in the dinghy), two Board men. The wall
  on his left "weeping ... Strike that. A wall does not weep. A wall drains" (`p2/01:89-103`); eleven boats on a
  dock for four, "the shape" he knew from his own dock in May (`p2/01:110-116`); a grey launch backs off, "Board
  grey, Board canopy", two men in grey coats with "a leather folder between them"; "One of them looked at the
  dinghy, and at me in it, and looked away"; "They had come to my house too, in May ... a folder then too. I do not
  know what is in the folder. I have never known anyone who signed one to tell me" (`p2/01:118-130`). CANON?-flagged
  (`p2/01:132`); Q97. Not told: what the folder holds. FS-33.
- **K-1208-05** The dock, from Page Pinker. Present: Clay, Page. Two fingers exchanged; "She's up. She hasn't been
  down." "Dev was. Dev's in the kitchen now ... She walked last night." "Dev found her at four. On the end of the
  dock. In her coat, with her shoes in her hand ... She was looking for his boat" (`p2/01:136-167`). Clay knows what
  "walked" means (Rachel sleepwalks, `p2/01:154-159`). First time Page Pinker is on the page.
- **K-1208-06** The Snyder kitchen, observed. Present: Clay, nine people none Snyders, Mrs. Zanaty, Dev, Whitney.
  Mrs. Zanaty at the stove, three loaves out and a fourth in; the smell "let through my nose once, standing on the
  mat" (`p2/01:171-191`); no parent on the page (CANON?, Q15; `p2/01:193`). Dev at the dark end of the table, a cup
  she is not drinking, "in his coat" (`p2/01:195-205`). Whitney making coffee in the good cups; "she did not sing"
  (`p2/01:209-218`). Whitney: "Ron's on the dock. The far end. He's been out there since seven. He's listening to the
  water" (`p2/01:220-221`). Ron on his heels, hands in pockets, earphones in, "No music in them. There has never been
  music in them", turned toward where the launch went (`p2/01:223-232`). Clay does not go out to him.
- **K-1208-07** The kitchen, from Fake. Present: Clay, Fake, Whitney. Fake hugs him from behind, "longer than you
  hold on to a man"; "You got her home. Dev said. Okay."; stands "about four inches from my face" and pats himself
  down; has lost "the boat keys ... I came in on the boat"; "did I ride over with Whitney?" / "Then I don't have
  keys" (`p2/01:236-260`).
- **K-1208-08** The silence about Arcadia, observed. Present: the kitchen. "Nobody said his name ... in the twenty
  minutes I stood in it. They said *she*. They said *upstairs*. They said *the Board came* and *who's bringing the
  ham*." Clay: "so fucking proud of us and so ashamed of it"; "I have told you the Board does not go quiet for one
  death ... *Neither do we.* We go quiet for all of them. Somebody taught us, and it was not me; I only passed it
  on." Flag: *who taught the Park to go quiet*; "The two of them are starting to touch" (`p2/01:264-283`; `06:362-375`
  for the Dec 2 stadium wall). FS-09 Ep 8 additions.
- **K-1208-09** Pete, Clay's assumption. Present: Clay (alone with the thought). "I thought he had probably been here
  at dawn and gone again, the way Pete goes when a thing is too big for his hands ... He would be back by noon with
  grease to the elbow and a reason. That is what I thought. I am putting down what I thought" (`p2/01:287-292`). Not
  told: that Pete is gone (K-1206-36; FS-35). The first of two mis-explanations (Q86, Q-W3 (a)).
- **K-1208-10** The summons, from Rachel. Present: Clay, Rachel, the kitchen. She comes down at twenty past nine
  "dressed to go out", boots, "her father's old canvas coat", hair wet (`p2/01:296-309`; CANON?, Q15); across nine
  people: "Walk with me." / "Where." / "The Bricks." The kitchen goes still: Mrs. Zanaty's spoon stops, Whitney with a
  cup in each hand, Fake closes his mouth, Dev's hands come "flat on the table" (`p2/01:311-338`). Clay has "never been
  taken to the Bricks": "Nobody in three years had once stood in a doorway and told me to walk." "Okay" (`p2/01:337-350`).
- **K-1208-11** The rules of the Bricks, from Clay's father at eleven (recalled; `p2/02:71-102`). The caller walks on
  the left; the caller speaks and the other is silent "until the last brick"; nobody stops or turns; what is said stays
  on the Bricks; they enforce themselves. Clay breaks the fourth by writing it to Joel: "you count as nobody, in the best
  sense I have of the word." CANON?-flagged (`p2/02:100`); Q98. The verb "to red brick" (`p2/02:89`; Q99).
- **K-1208-12** The Bricks and the passage, observed. Present: Clay, Rachel. A hundred thousand hand-sized fired bricks,
  edge-up, herringbone, a yard and a half wide, wall to the first dock lamp in Flat Rock, "two miles if it is a foot";
  "Everything in Laurel Park is granite ... And then there is one path. And it is brick"; "Granite is *found* ... Brick
  is *made*"; "the only thing inside the wall that admits it was built by people" (`p2/02:19-67`). A granite landing, four
  steps, "not on any chart my father owned"; "in the wall there is a way through" (`p2/02:106-122`); "one hole" in the whole
  perimeter, which he has walked "end to end, twice, the second time with a lantern and a notebook", two people wide, a
  hundred feet long, with no name (`p2/02:124-146`). In the dark middle, "I put my nose to it once ... Nothing. Wet rock.
  Cold. Not iron; not the Step, not the Cup, not the door under Flat Rock that was the temperature of a hand" (`p2/02:154-174`).
  CANON?-flagged (`p2/02:122`); Q100. FS-08, FS-12, FS-37. Q105, Q106.
- **K-1208-13** On the Bricks, from Rachel: Arcadia and the fall. Present: Clay, Rachel. First words on "the first brick
  that had sky over it": "I asked him to look at her." "He'd been looking at her since the fall because I asked him to. He
  told everybody it was nothing, he and Dev, nothing. I had gone to him in the fall and I had said, *something is wrong
  with Clay's girl and nobody on this water will look at it with me*, and he said, *I'll look*, and he looked"
  (`p2/02:179-206`; ruling 14: younger brother at home). Rachel to Clay: "You count things ... you have never in three
  years looked at her" (`p2/02:213-217`). ECHO `p2/02:207`; Q20 note.
- **K-1208-14** On the Bricks, from Rachel: Lamar's engine. "I don't sleep ... I know every engine on this water ... *hers*.
  Small outboard. She keeps it lean. It catches on the third stroke, every time ... going *out* the mouth of the Limerock
  with nobody else on the water. Going out. Not coming home. In a curfew. I have heard that engine go out at three more times
  since the fall than I have fingers to count it on, and I have never once heard it come back before light" (`p2/02:232-244`).
  Clay "looked at the bright edges" of the wet bricks. Untested (Q108). Nov 2003: it "was the voice I think she had been using on
  the end of her dock at four in the morning" (`p2/02:227-230`).
- **K-1208-15** On the Bricks, from Rachel: the Junior Board. "Project meetings ... Monday mornings. Junior Board. There is a
  Park Walk committee. I asked. It meets Thursdays at lunch in the Board annex ... There is no Junior Board anything at seven in
  the morning on a Monday and there never has been and you *know* that ... and you let her tell you *project meeting* and you
  nodded" (`p2/02:250-256`; K-1202-01; Q27). Clay hears it "rhyme" with Vance's "hours" on his own boat on the second
  (K-1202-03) and "put it on the shelf where I had put the first one, and I shut the shelf. The shelf had two things on it. I did
  not look at whether they were the same thing" (`p2/02:258-267`).
- **K-1208-16** On the Bricks, from Rachel: Pete. "Pete's giving me room. He does that. He knows I can't — he knows me."
  Clay nods ("That is not allowed, and I did it"); "*he'll be at the dock tonight with grease to the elbow*" (`p2/02:276-283`).
  Not told: that Pete is gone. The second mis-explanation, and the first time Rachel is on the page without Pete since Dec 1
  (FS-35).
- **K-1208-17** On the Bricks, from Rachel: what Arcadia said Friday. "He told me Friday. Before the game, before we were on the
  pontoon. He got me by the arm at the house end of your dock, with everybody going down to the boat and you counting us, and he
  said it in my ear, *I've got something. I'm not telling you. I'm telling him. Saturday, after the ball, I'll find him and I'll
  tell him myself, because he won't hear it from you and he won't hear it from me, he has to hear it from somebody who isn't us.* I
  said *what is it*. He said *Saturday*" (`p2/02:293-300`; ECHO `p2/02:302`; Ep 6 `22:303-309`). CANON?-flagged (`p2/02:302`);
  Q101; Q92 answered. Clay, at the other end of the dock, heard none of it (`22:306-309`).
- **K-1208-18** On the Bricks, from Rachel: the sentence she does not finish. "He didn't find you. You were there and he was there
  and he was going to find you and he didn't, Clay, he —"; "I am not saying she —"; "I don't *know* that. I know he was looking at her.
  I know he got close to something. I know he said *Saturday*. I know he's dead. That's all I know. I am not saying the other thing, I
  will never say the other thing, I am saying she is *hiding* something, and my brother was looking at it, and now he isn't looking at
  anything, and you are going to go home tonight and she is going to be in your bed and you are not going to look either"
  (`p2/02:304-323`). Rachel does not say *killed*. Q8.1 (a) taken (Q102). FS-38. Q104 ("he was there").
- **K-1208-19** At the last brick, Clay's act. "You can talk now." He "did not use" the first word he had been allowed in two miles:
  "I did not tell her she was wrong. I did not defend Lamar ... I did not say she was right either ... exactly what the wall had
  given me in the hole. Nothing." Rachel: "Okay." She steps off onto the granite and goes down to the water (`p2/02:337-368`). Nov 2003:
  "I am not going to tell you what I think of that now ... He is the one I promised you. He gets to be as slow as he was"; "the path
  does not make you honest. It only makes you walk" (`p2/02:372-393`).
- **K-1208-20** The walk back, observed. Present: Clay, Rachel, Page. Through the hole in silence; the fog lifting "like a sheet being
  taken off furniture"; "Eleven boats had become fourteen"; Rachel up her dock "without looking back"; Page lifts two fingers
  (`p2/02:397-411`).
- **K-1208-21** The Brun house, afternoon, observed. Present: Clay. "Daylight-empty. Her boat was not at the foot of the bank"; he
  changes his coat; "the bag was on the chair where it had been since Wednesday with the papers in it I had not opened, and I looked at
  the bag the way you look at a bag" (`p2/03:15-23`; ECHO `p2/03:24`; Q110). Not told: what is in the folder.
- **K-1208-22** The dock, from Kennedy. Present: Clay, Matt, Kennedy, Rachel. Matt's boat at a little after five with no running
  light; Matt in a fleece and shorts, "bald head pink"; Kennedy with "the front piece of her hair already in her mouth" and a tin;
  Rachel last, "did not look at me and did not need to ... holding to [okay]", walks the bench perimeter (`p2/03:47-71`). Kennedy:
  "My mother. She made them this morning. She didn't know him. She just made them." ... "She didn't ask where I was going." Matt
  "did not look at her when she said that" (`p2/03:75-93`; K-1201-04). Clay: "I am not doing anything with it."
- **K-1208-23** The dock, from Matt. "They took him where they take everybody." / "Where is that." / "I don't know. I thought you'd know."
  Clay did not know either; "I have since found out. I am not giving it to you tonight." Flag: *where they take everybody*, "Second
  time. Nobody at the fire knew" (`p2/03:97-126`; K-1202-10). The legend is not told; "the four of us ... around it" (`p2/03:97-109`).
  Not told: where. FS-09 Ep 8 additions.
- **K-1208-24** The dock, Rachel listening. Present: Clay, Matt, Kennedy, Rachel. She walks the bench and looks "out at the mouth of
  our water" each time she comes to the canal side, "listening to the water for a boat"; Clay: "I did not look at the mouth of the
  water ... I did not turn my head toward it once" (`p2/03:130-146`). Kennedy at "a quarter past six": "I have to be home before my
  parents notice I'm gone", "to the fire", "an hour" in, where on other Sundays she said it at ten or eleven; nobody moves
  (`p2/03:148-159`). Clay "put it in the column where I had put it on the first".
- **K-1208-25** Lamar's engine, heard. Present: Clay, Matt, Kennedy, Rachel. "Out on the Limerock, coming down, small ... I did not
  listen to it ... I did not once ... let myself count the strokes. I shut my ears to the third one the way I had shut the shelf on the
  Bricks." Rachel "stopped walking ... which Rachel does not do, and she listened to the whole of that engine come in" (`p2/03:163-185`).
  Clay holds the third stroke as Rachel's claim and tests nothing (Q108).
- **K-1208-26** Lamar and Rachel, observed. Present: Clay, Matt, Kennedy, Rachel, Lamar. Lamar ties "at the inside of the dinghy", comes up
  "with a thermos in both hands and her hood up". "It rearranged itself. Not the people. The *dock* ... The fire drew better ... Matt's
  shoulders came down off his ears. Kennedy put the lid back on the tin." Lamar goes to Rachel first, thermos down, "both hands on Rachel's
  arms above the elbows, the way you hold a person who might fall or might swing", says "Three or four words. Low", unheard by Clay; Rachel
  "stood it ... and she said, in a voice I have never heard Rachel Snyder use before or since: 'Thank you.'" (`p2/03:189-238`). Not told: the
  words. FS-01, FS-38.
- **K-1208-27** Lamar, observed (Clay's reading). She sits against his side, opens the thermos, "chicory, from behind my mother's flour, in my
  mother's thermos, so she had been in my house that day after all, at some hour I had not been"; "You're cold" (`p2/03:240-245`). "She was
  calm ... I have tried other words for it in eleven months and they are all worse"; "looks at things, a beat too long"; "warm and present and
  said almost nothing, and the dock was better for her being on it". Clay: "I did not read her ... If you want to know what a man looks like who
  is choosing, brother, and does not know he is choosing ... He is drinking coffee." "(Flag: nothing. I have no flag for this. I am leaving the
  space where it would go.)" (`p2/03:249-272`). Not told: where she was. Q103.
- **K-1208-28** The leaving, observed. Rachel "asked Matt to take her home at seven. She did not ask me"; at the edge of the dock "she turned
  and looked back at the fire ... the way you look at a room you are leaving and expect to see different the next time you walk into it"; "Night,
  Clay ... You good?" / "I'm good." / "Thank your mother" (`p2/03:276-294`). Then Lamar: "Come in. It's cold." "Not permission. Just the weather"
  (`p2/03:298-312`; `03:136`). FS-24 payoff context; FS-38.
- **K-1208-29** The room, observed. Present: Clay, Lamar. The stairs ("her one at a time, me two"), "We went left. I did not look right. She did not
  look right" (`p2/04:14-27`); the bag by its strap to the floor under the window so her coat can have the chair, "not the first night I had moved
  that bag so that something of hers could have the chair" (`p2/04:31-39`; Q110); the ring "on the corner of the mirror ... no stripe of light ...
  It was where it had been for seven months, and I let it be" (`p2/04:43-51`; ECHO `p2/04:52`; FS-03); the sheets "corner by corner"; blinds up;
  the set at the foot of the bed not on (`p2/04:55-62`; K-1203-17).
- **K-1208-30** The room, from Lamar. "How is she." / "She walked," I said. "She needed to walk." "Every word of that was true." / "Good,"
  Lamar said. Clay does not say "the Bricks": "I was protecting the shelf. If I had said *the Bricks* she would have asked what Rachel said. And I
  would have had to open it" (`p2/04:64-90`). Lamar had not asked where he had been "on the dock or on the stairs or in the room" (`p2/04:66-70`).
- **K-1208-31** Lamar's voice, Nov 2003 reading. "On the first of the month I gave you her face when Arcadia said *McWaters* ... I am now giving
  you her voice, on the eighth, asking after Arcadia's sister ... the kindest voice I have ever heard her use, and ... steady, and ... there was
  nothing in it that the boy in the bed could have held up to the light and called by a name. She was calm." Flag: "*how is she.* Beside *not
  tonight*. Beside *there he is*. The column of her small sentences is getting long and I have not drawn a line through any of them"
  (`p2/04:94-111`; K-1201-03). FS-01.
- **K-1208-32** Clay does not do the arithmetic. She sleeps first, "face turned into my neck", the real sleep. "Two columns of hours" from "a boy on
  my boat and a girl on the Bricks"; "a woman asleep against my neck whose boat had not been at the bank at dawn and had been at the bank at dusk
  and who had been in my mother's kitchen at some hour between to fill a thermos"; "I did not add them. I did not ask where she had been Saturday night,
  or Sunday morning, or any of the three-in-the-mornings since the fall" (`p2/04:115-137`). Q103.
- **K-1208-33** The name, held. "A name. A drunk had said it Saturday ... in a story about a girl in middle school who never came to parties, and I had
  caught it ... and I had the question that comes with it, which is not *who is she* but *who else in that room caught it*. I am not writing the name
  tonight. I did not write it on the eighth either. It is not hers, and it does not go on the shelf; it goes somewhere I have not built yet"
  (`p2/04:139-150`; recounted; Ep 7 undrafted; ECHO `p2/04:150`; ruling 37). "Not hers" is Lamar's. Not told: what the girl is, who hunts her. FS-39.
  [Ep 7 check, 2026-12-10: mismatch (small), Q118. `27:171-240` has Clay catch "a *shape*", the shape of his own "not from here" sentence, and says "I knew who she was"; the name Sophie Laswell is one he has written throughout Ep 2-7 (`07:81`; `26:182`; `27:211`). Ep 7 closes "a name in me ... that I have written once tonight as a drunk boy said it and am not going to write again as my own" (`28:299-301`), and this entry says "I am not writing the name tonight" (`p2/04:146-147`). The two agree with each other and disagree with Ep 7's own text at `26:182` and `27:211`. Everything else holds: the middle-school story (`27:185-200`), "who else in that room caught it" (`27:239-240`), "somewhere I had not built yet" (`27:233-234`), "does not go on the shelf" (`27:231-233`).]
- **K-1208-34** Nov 2003 audience, the day's count. "A kitchen that went still at a word. Two miles of red brick through the only hole in the wall, and a
  girl laying it down, and me saying nothing at the end. A fire with four of us around it and then five. A shortbread tin. A thermos of my mother's
  chicory. The ring on the mirror in the dark with no moon to find it. And her, asleep ... calm." "A man who has just been handed two lists about the woman
  in his bed and does not do the arithmetic is either a fool or in love. I have had eleven months and I have not decided which." "I have gone back to that
  ceiling more than I have gone back to any room in this house but one, and I am not going to tell you which one yet" (`p2/04:150-170`). FS-40. Vantage
  lines only: none states a solution.

**Mon Dec 9 (Ep 9)**

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Clay and Lamar are the only two on the page all day; the Rabbit Island man, the Rock Cafe proprietor, the stick-boat man and the
Bridgewater dock boy have a line or a look each. Rachel is named by Lamar and recalled by Clay; Pete is named once ("Pete's legend"); Rachel, Whitney, Ron, Matt, Kennedy, Fake, Sophie, Hark and the Board are not on the page. "Nov 2003" marks what Clay says he sees now
and did not see on the day. Nothing on the page names ETA, Hark, Melancholia as a lost place, the ring as a key, Andrew, the needle or the letter; Sophie is not named. The spine's KNOWLEDGE-BY-DATE for Dec 9 is "unchanged from Dec 8" (`plot/part-2-week-spine.md:349`);
the one change is a state, not a piece of knowledge: Clay puts the ring on (K-1209-30).

- **K-1209-00** (prior state shown on the page). Clay: Arcadia is dead and "a boy was dead a day and a half" (`p2/05:98`; K-1208-00, -08, -23); Rachel's whole case heard and refused (K-1208-13 to -19), "two miles on red brick the morning before" (`p2/05:98-100`);
  the Dec 4 folder is in the bag, unopened (K-1208-21, -29); the ring is on the mirror, seven months (K-1208-29). Lamar is in his bed, calm (K-1208-30 to -32). He believes Pete is where Pete goes (K-1206-36; K-1208-09, -16): Pete is not on the page today. [The Ep 8 end state matches the Ep 9 open: Clay's bed, Lamar beside him,
  the bag on the floor under the window (`p2/04:33-36`; `p2/08:109`), the ring on the mirror (`p2/04:43-51`; `p2/08:113`).]
- **K-1209-01** The frame, Nov 2003 audience. "I have known for eleven months. I know what it was and I know what it was the last of ... I have had to learn, this week, how to write a day as the boy who lived it and not as the man who knows what it cost." "It was the last good day. There. Now let me give it to you
  as if I did not know that." Clay allows it once, at the top (`p2/05:9-29`). The reason is never given. FS-01; FS-09.
- **K-1209-02** The proposal, from Lamar. Present: Clay, Lamar. Half past four, her hand flat on his chest in the dark: "We're not going." (the sentence of Tue Dec 3, `09:44`; K-1203-01). "It's Monday." / "I know what day it is." "Rachel is not going to be at school. Nobody from South Cove is going to be at
  school. Half the Park is going to be in that kitchen again by nine and the other half is going to be on the water pretending they aren't going to be. Nobody is going to need the President of anything today, Clay. The building stays up." "I want a day. Not the Park. All of it. Everything on the water, in one day, before the light and
  after it. I've had it in my head for a week." "Nine places." / "That's not a day. That's a chart." Clay "did not argue" and says why: "A boy was dead a day and a half ... and I had given her nothing, and ... the girl the case was about said *we're not going* and I got up and went"; "I was glad to go ... both of those are true"
  (`p2/05:33-106`). Q9.1 (a): Lamar proposes. Nothing says he sent word to school or the Machine. FS-01.
- **K-1209-03** The preparation, observed. Present: Clay. Her side of the bed "not warm"; "two mugs filled on the counter and the Fon Brun's key was not on its nail"; his father's chart left on its nail: "On Tuesday she had put her finger on it seven times; on Monday she had the whole lake in her head and did not need the paper ...
  thought it was a thing to be proud of her for" (`p2/05:78-87`). Later: the breakfast "laid ... before four" (`p2/06:24-25`). She had been up "for some time". Not read as control; the Nov-2003 line is "she had timed us to miss them. I did not think about that" (`p2/06:28-29`). FS-01.
- **K-1209-04** The water at five, observed. Present: Clay, Lamar. The Fon Brun "low and dark" with the running light only, "a foot off the surface" (`p2/05:110-123`); no boat on the lake from the Park to Tuxedo: "I want you to have that as a fact and not as a mood" (`p2/05:125-133`). The curfew "had been on for eight days"; "There were Board
  launches somewhere; there were men in grey on docks; there had been, if a Zirconia boy was to be believed, a train" (`p2/05:127-130`). Public-fact row. FS-07.
- **K-1209-05** Tuxedo and Rabbit Island, observed. Present: Clay, Lamar, the man. The smallest suburb, "the one they added last and liked least"; "nobody from the Park goes to Tuxedo unless they are going to the drive-in or going to the train, and there had not been a train in anybody's lifetime until, if the Zirconia boy was right,
  that week"; flag: *the only suburb the track reaches is the one nobody goes to*, put down (`p2/05:140-157`). The island: one dock, one building, no name, a yellow window on "at five" every morning; the man says "Brun" and puts down two cups; coffee only (`p2/05:159-196`). He has never said *Mr.* ECHO `p2/05:134`.
- **K-1209-06** First light, and the way she looked, observed. Present: Clay, Lamar. The line of light crossing the lake and climbing her; Clay's burst starts "twice" and "did not come. It stopped where the line of light stopped. I am leaving the stop in" (`p2/05:200-215`). She looks at "*all* of it ... slowly, the way you look at a room before you turn
  off the light in it"; "I thought she was happy. I am writing down that I thought that." Flag: *she looked at all of it. Under the three houses* (`p2/05:230-231`; the three houses are Ep 3's long looks, `10:21-42`, K-1203-04). The room-before-the-light is Nov-2003 reading. FS-01.
- **K-1209-07** The nine, from Lamar. "Here. Five Points, the canals, on foot ... Home, for breakfast, which is done. English Rock, for coffee at the Rock. Real coffee, Clay, not this. The Walk, down the Cobble Way to the Gardens. Five Points again, a stick boat, lunch in the village. Bridgewater for the sun going down. Tuxedo for the picture. Home."
  "It's all the lake. That's the point ... I want to see it all in one day. With you. I have never done that. Three years and I have never once seen the whole thing at once." Q9.2 (a): Rabbit Island is coffee, the balcony is the meal (`p2/05:235-255`).
- **K-1209-08** "She finished every sentence", Nov 2003. "On Tuesday I counted four places where she stopped short ... *Before. Eighteen. Some experience. I am.* ... On Monday ... she did not stop short once ... I did not hear the difference on the day, and I hear it now, on the page, like a clock that has stopped ticking in a room
  you have sat in for years" (`p2/05:257-269`; K-1203-18). Flag: *she finished every sentence. I do not know what I am flagging* (`p2/05:271-272`). Not told: why. FS-20. [Internal: `p2/08:56-57` has her stop once, at the Suite door; see K-1209-27 and Q142.]
- **K-1209-09** Five Points at seven, observed. Present: Clay, Lamar. "The city that admits to being a city, empty: the chairs still stacked from Wednesday"; she stops him at a door with an iron ring and puts her hand on it, "did not say why". "Forty minutes, and I could draw you every bridge" (`p2/06:14-20`; ECHO `p2/06:21`; `14:25-26`).
- **K-1209-10** The breakfast, observed. Present: Clay, Lamar. Laid "on the balcony table under a cloth, cold things, bread and ham and a jar of my mother's fig preserve I did not know was there"; she takes the cloth off "at nine ... 'Sit.'"; "the school boats long gone up it; she had timed us to miss them. I did not think about that. I thought about the
  fig preserve" (`p2/06:22-30`). Not told: how long she had known the jar was there. FS-01.
- **K-1209-11** Stop four, withheld. "Four is hers. I am keeping it. There was hot water, and we were late to the Rock because of it" (`p2/06:32-35`). Not told: anything else. Clay refuses it by his own choice.
- **K-1209-12** The Rock Cafe's back wall, Clay's own reading (no document). Present: Clay, Lamar. "The back wall of the Rock Cafe is the mountain ... the living rock of the hill that English Rock is named for, grey and seamed and not finished, with the tool marks still in it. Somebody cut a room into a mountain and put a coffee pot in it."
  "English Rock is the only place in the Park that admits what it was built *against*"; "You go into the rock when the weather is coming, and you want to be inside something that cannot be moved. What weather, Joel." "I do not have the answer. I have the back wall." Flag: *the wall is what they built. English Rock is where they went* (`p2/06:60-104`).
  CANON?-flagged (`p2/06:106`; Q132). FS-08; FS-47.
- **K-1209-13** The warm water, observed and tied. Present: Clay, Lamar. A waist-high iron pipe in the back wall; the water "warm. Not hot ... The temperature of a hand"; he had put his fingers under it "when I was twelve, when my father brought me" and "understood on Monday" because "I had put my palm flat on a door under Flat Rock eight days before and it had
  been the same temperature, and I had stood on the Step a week before that with the Cup breathing iron up at me ... it is all the same water" (`p2/06:108-124`). He does not put his nose to it ("because she was watching me and she was happy"), then flags it "where she cannot see": *The Cup. The door. The Rock. The column has four in it. I am not
  drawing the line ... where it would go is *under the whole Park*, and I am putting the pen down on that* (`p2/06:126-138`). CANON?-flagged (`p2/06:139`; Q133). The day arithmetic ("eight days", "a week before that") and the count of "four" are loose: Q139. FS-12; FS-27.
- **K-1209-14** The proprietor, observed. Present: Clay, Lamar, the man. The coffee "black, in a thick white cup ... a taste I have never been able to name ... Iron, maybe. The mountain"; "The man who runs it knew her; he said 'Miss Artare' and nothing to me ... I am going to let [it] be a man knowing a regular customer, because that is what it was on the day"
  (`p2/06:142-151`). CANON?-flagged (`p2/06:152`; Q133). Not told: how often she has come. FS-01.
- **K-1209-15** At the Rock, from Lamar. "She put her hand flat on the rock ... the way you rest a hand on a dog": "It's warm." / "It's always warm." "I like that about it. Everything else in this town, somebody put there. The dock. The wall. Your house. Somebody decided, and then there it was. This was here first. They came and sat down next to it."
  "I know what you were thinking. You had the face." "When you come here without me, sit on this side. The wall's warmer." Clay laughs and reads it as *when you skip school alone*: "a small thing to say over coffee and I took it as a small thing." Nov 2003: "I have had eleven months with that sentence, Joel. It has not gotten smaller." Flag boxed
  (`p2/06:153-185`). FS-01; FS-19. Lamar's "everything else in this town, somebody put there" includes "the wall" and "your house"; nothing on the page says she knows more than Clay does about who.
- **K-1209-16** The bill, from Lamar. She pays at Rabbit Island and the Rock ("She would pay at every one of the nine"); at the Rock she leaves a bill under the cup "that would have bought the table": "He's been here a long time." The man says nothing; "I did not say anything, and I have since" (`p2/06:189-202`). Clay names it as the pattern of the day.
- **K-1209-17** The tool marks, Clay's own reading (no document). Present: Clay (Lamar in the door). He goes back, puts his hand "where hers had been", "warm, the way she had said", and reads the tool marks: "They are the dam's. ... whoever cut the dam cut the back of the Rock Cafe, and the corridor under Flat Rock, and I have now put my hand on all three
  inside of eight days"; he does not tell her. "That is the fucking pattern, brother ... I went." (`p2/06:206-223`; K-1203-06). CANON?-flagged, the one-builder claim (`p2/06:223`; Q134). Told to no one. FS-17; FS-12.
- **K-1209-18** The Walk and the Gardens (stop six), observed. Present: Clay, Lamar. The Cobble Way "in the Park's grey granite, not brick, and my knees knew the difference from the day before"; the Gardens "bones: box hedge cut square, beds turned, the fountains off, and a long glasshouse with the panes gone white with breath"; "She walked me through all of it at the
  pace of a woman reading"; her hand flat on the glasshouse door; "An hour" (`p2/07:14-24`).
- **K-1209-19** The stick boat and lunch (stop seven), observed. Present: Clay, Lamar, the stick-boat man. "The second time through Five Points in a day, and the town up now"; "she looked at every door"; late lunch on a deck over the main cut, fish, "Bread she tore. She did not say anything at lunch that I can use" (`p2/07:26-40`; ECHO `p2/07:40`; "Bread torn without asking" is on Ep 3's list of her small acts, `12:146`).
- **K-1209-20** Bridgewater, Clay's own reading (no document). Present: Clay, Lamar. "Bridgewater is not ours ... the eighth town on the lake and not one of the seven ... a beach, which none of the seven has, because the seven are stone to the waterline and Bridgewater, alone on this lake, is sand." "If you build a lake, you build its edges ... the one shore
  on this water that is not stone ... is the one shore that is not ours. Bridgewater is the edge nobody built." He ties it to Pete's legend ("the whole place is man-made", `02:146`) and to Graham Canova's "Mine have been across the water watching you for a hundred years" (`08:135-137`), "and I did not think of Graham Canova once until I was writing this page"
  (`p2/07:46-88`; ECHO `p2/07:56`). Flag: *the edge nobody built. Under the wall. Under the dam.* CANON?-flagged (`p2/07:90`; Q136). He does not know what it means. FS-14; FS-08; FS-17.
- **K-1209-21** The beach faces the Park, from Lamar's choice, observed. "You cannot watch the sun set from the Park ... From Bridgewater you watch the sun go down *onto the Park* ... You are watching it from the one place on the lake that was never in it." "She knew that. She had known that for a week" (`p2/07:90-109`). The orientation
  against the Suite's morning sun is Q143. FS-01.
- **K-1209-22** The lake keeps the light, observed. Clay's burst "The lake took the light ... she was lit along one edge by the water and not the sky, from below"; "Joel. I am sorry. I have been doing so well. That is not the beach ... The water held the light longer than the sky did. She watched the water. I watched her watch it." He leaves both versions "this
  once" (`p2/07:130-153`).
- **K-1209-23** "Don't sell the house", from Lamar. Present: Clay, Lamar. "Don't sell the house." / "Why would I sell the house." / "I don't know. People do. Something happens and they sell the house and go and live somewhere that doesn't have the thing in it ... Don't. Whatever happens. Stay in the house." / "Nothing is going to happen to the house, Lamar."
  / "I know. I'm just saying it." Then, finished: "You should be in that house. It's yours. It was always going to be yours. Stay in it." He says "all right ... the way you say all right to a thing that does not need saying." Flag filed under *why this house* (`p2/07:157-187`). Not told: what she knows. FS-01; FS-16; FS-19. He has no reading of it on the day.
- **K-1209-24** "I looked", Nov 2003 and Rachel's last stair line. "Rachel had said, on the last stair of the Bricks, *you are going to go home tonight and she is going to be in your bed and you are not going to look either.* I looked ... for fourteen hours ... And what I saw was a girl having the best day of her life ... I cannot find the place where she showed me anything
  but a girl on a beach with cold hands who did not want the sun to go down. If it was there, she put it where I could not reach it" (`p2/07:191-222`). Rachel's line is `p2/02:320-322`, said on the brick path (the stair is `p2/02:289-291`); "the last stair" is loose (Q144). Not flagged: "There is nothing to flag." Note: he says he looked at her "as hard as I have ever looked at a wall or a dam or a door". FS-01.
- **K-1209-25** The first lamp, from Lamar. "The lamps came on along the Park shore ... the first one was ours. I knew it by where it was. I had left it on." "That's us." / "I know. I was waiting for it." She keeps looking "at the dark shape of the Park with the one light in it that was ours, for a long time after there was nothing left to see": "I knew what she was
  looking at. She was looking at home." Nov 2003: "that was the one time all day I was right about what she was looking at, and that I was right for the wrong reason" (`p2/07:226-246`). Not told: the wrong reason. FS-01.
- **K-1209-26** The drive-in, observed. Present: Clay, Lamar. "We call it the drive-in. Nobody has ever driven to it ... a screen on tall posts at the back of a shallow lagoon ... forty mooring buoys ... a horn on the post in front of you"; Flag: *the drive-in, with no drive* (`p2/08:13-24`; CANON?, `p2/08:26`; Q137). "Nine boats in the lagoon, nine more than I expected"; "The picture
  was the one about the man who stops believing and the shapes cut in the field and the water in the glasses, the only one Tuxedo had" (*Signs*, not named; `p2/08:26-31`; CANON?, `p2/08:32`; Q138; sheet Q9.3). She watches with the thermos lid in both hands, her shoulder against his; he "does not remember the end of the picture at all". "Then home, across the black lake, low, with nobody on it" (`p2/08:33`).
- **K-1209-27** The landing and the Suite door, from Lamar. Present: Clay, Lamar. "She went right ... She did not turn her head. She did not stop at the fork. She came up the last stair and went right, down the short hall toward the one door with the painted sign on it, with my hand in hers, as if right were the way we had always gone" (`p2/08:37-47`; ECHO `p2/08:48`;
  K-1203-16; K-1208-29). "Here. Tonight." / "The suite." / "It has my name on it" (in "the voice she had used to my father, three years before, standing in front of an index card"; `12:55-62`). "I want to sleep in the room they made me, Clay. One night. Before —" and "that is the one time all day she did [stop], and she did not finish it" (`p2/08:49-57`).
  Flag: *before. The same word she stopped on Tuesday morning* (`09:68`). FS-20; FS-18; FS-01.
- **K-1209-28** The Artare Suite, observed. Present: Clay, Lamar. "I had never slept in the Artare Suite ... It was a room with her name on it" (`p2/08:65-71`); the east room, a lake-side window ("in the morning the sun comes straight in off the open water"), "My mother's good quilt, the blue one", a writing table under the window with a lamp, a chair, "A wardrobe with nothing
  of hers in it ... She had never kept anything there"; "The lamp was on the other side of the table from where it had always been. I noticed it the way you notice furniture. I moved it back" (`p2/08:76-89`). She does the sheets corner by corner and leaves the blinds up (`p2/08:93-96`). "I am going to give it to you once, plainly, because you are going to be in it again and I would
  rather you knew it on a good night" (`p2/08:73-75`; echo of `12:17-27`). Not told: the lamp's meaning, why nothing of hers is there. [The Dec 7 letter is not on the page; ruling 31; FS-18.] FS-18.
- **K-1209-29** The two things in his room, observed. Present: Clay. He crosses the landing to his own room "dark, the canal side": "the bag on the floor under the window ... with the folder in the back pocket behind the chemistry book, with her name on the tab, unopened since Wednesday. And the ring on the corner of the mirror." "A dark room with two things in it that were about her. One from my parents.
  One from a hand I know and have never seen attached to a wrist. One I had never been able to put on. One I had never been able to open ... I am not going to tell you I weighed them ... My hand went to the mirror" (`p2/08:98-124`; ECHO `p2/08:126`; K-1204-18, -19). The folder stays shut; he does not read the tab's name aloud. FS-23; FS-03.
- **K-1209-30** The ring put on, observed. Present: Clay, Lamar (watching). "The ring was cold the way only metal gets cold ... I did not put it to my nose. I did not look at it." Back in the east room, before her on the bed's edge, he puts the chain round his neck and does the clasp "without thinking"; "it caught, and the ring came down against my chest under my shirt, and it was cold,
  and then it was not." "I did not cry." Her line from the first night of December, "you'll do the clasp without thinking, and you won't cry, and that's the morning": "It was not morning. It was eleven at night in a room with her name on the door. I have decided she was close enough" (`p2/08:126-150`; ECHO `p2/08:151`; `04:127-132`; K-1201-05). **He wears the ring from here** (ruling 3, R-a).
  Not told: that the ring opens anything; he does not link it to the door or to Lamar's hand over it (K-1201-06). FS-03.
- **K-1209-31** "There.", from Lamar. "She did not move. She sat on the edge of my mother's quilt with her hands in her lap and watched a boy she had known for three years put on a thing he had not been able to put on for seven months, and her face did not do anything ... She watched me the way she had watched the water from Rabbit Island that morning, all of it, slowly, and when
  the clasp caught and my hands came down she said: 'There.'" "The way my mother said it over a finished seam. The way my father said it when a stone sat true. A word for a thing done, said by the person who has been waiting for it to be done. I heard that in it on Monday and I thought it was love, and I am not telling you it was not. I am telling you it was *there*."
  It joins the column of her small sentences (*there he is*, *not tonight*, *how is she*, *there*; K-1201-03; K-1208-31): "one more line in it than I can carry" (`p2/08:154-182`). Flag: *there.* Not told: what she was waiting for. FS-01; FS-03.
- **K-1209-32** The night, observed. She sleeps first, "the real one, heavy on the exhale ... her face in my neck, and under her face the ring, which I could feel against my chest with every breath she took, cold and then warm and then only there." He does not sleep: "I did not do the arithmetic and I did not do the flags and I did not do anything ... I let it be the last good day for as long as it
  would hold, and it held until the light" (`p2/08:186-201`). "Then she put her hand out, and I came to her, and the rest is ours" (`p2/08:186`). The arithmetic he does not do is Dec 8's (K-1208-32).
- **K-1209-33** Nov 2003 audience, the close. "I know what the next entry has in it. You do not. I am going to let you have one more night of not knowing, the way I had one. It is the only thing I have left to give you from Monday that is still whole." "Goodnight, brother. Sleep in the east room with us. It is warm." (`p2/08:203-210`). "Tenth place ... not on the list and is the one I have been
  writing toward all week" (`p2/07:255-257`). Vantage lines only: none states a solution. FS-01.

**Tue Dec 10 (Ep 10)**

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/09` to `p2/12`); Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #37 reopen. "Nov 2003" marks what Clay says he sees now and did not see on the day. All eight (Clay, Lamar, Matt, Kennedy, Fake, Whitney, Ron, Rachel) are on the page, with Page Pinker and two brothers, Mr. Smith (silent), Mr. and Mrs. Votolato, Mr. Wittle and a nurse; Huron is a voice by telephone. Sophie is named once, in Clay's head. Nothing on the page names ETA, Hark, Melancholia as a lost place, the ring as a key, Andrew, the needle or the letter. The spine's KNOWLEDGE-BY-DATE for Dec 10 is "+ Mrs. Smith dead . Fake and Kennedy shot, alive . Pete missing since Fri Dec 6" (`plot/part-2-week-spine.md:407-537`). Options taken: Q10.1 (a), Q10.2 both, Q10.3 (a), Q10.4 (a).

- **K-1210-00** (prior state shown on the page). Clay: the end of Ep 9 holds: Clay wears the ring (K-1209-30; "the whole of Monday at once", `p2/09:34-36`), Lamar beside him in the east room of the Artare Suite, the Fon Brun at the dock (`p2/09:175`), the folder unopened on his own bedroom floor (K-1209-29; recalled `p2/12:223-227`). He believes Pete is where Pete goes (K-1209-00); he has not missed him. He knows Arcadia is dead, killed "a day and a half" before Monday. "The first real sleep I had had since Saturday" (`p2/09:29-30`) agrees with `p2/04:121` and with `p2/08:194-201` ("I did not sleep ... until the light"). Match.
- **K-1210-01** The frame, Nov 2003 audience. "I told you I knew what this entry had in it. I am going to give it to you the way it came, which is in pieces, from the water, before I had my eyes open." (`p2/09:11-13`); "this is the first entry where I have felt the old language go out from under me" (`p2/09:99-102`). The Ep 9 close ("I know what the next entry has in it", `p2/08:205`) is paid. Vantage lines only: none states a solution. FS-51.
- **K-1210-02** The engine and the ring, observed. Present: Clay, Lamar. A boat "I knew the way you know a neighbor's dog", run hard, no care in it, coming down the Limerock "too fast for the Limerock"; the wake hits the dock first; the dinghy knocks twice (`p2/09:17-24`). He wakes in the east room, ring on his chest, "forgotten for the length of a breath" (`p2/09:26-38`). She is already at the window. FS-03; FS-53.
- **K-1210-03** "It's Matt.", from Lamar. Present: Clay, Lamar. "She had the quilt around her ... and she said, without turning around, in the voice she uses for things that matter: *It's Matt.*" (`p2/09:40-44`). Nov 2003 adds it to the column of her small sentences "before I had my eyes open, as though she had already known what engine it was" (`p2/12:212-217`); he writes "I am not reading any of them. I am telling you I had them" (`p2/12:217`). Not told: how she knew. The prose has him awake, hand on the ring, and the boat at the dock before she speaks (`p2/09:26-44`), against "before I had my eyes open" (`p2/12:214`): Q151 item 3. FS-53; FS-01.
- **K-1210-04** Mrs. Smith is dead, from Matt. Present: Clay, Lamar, Matt. On the Brun bank at ten past seven, in the fleece and shorts, bald head bare, frost on the grass, "not shivering", "warm as a stove": "My mother." Then, level: "They found her at five. In the kitchen. My father found her. The Board's there. The Pinkers are there. I didn't want to be there. I didn't know where else to go." (`p2/09:48-85`). Not told: how, when, by whom. Q10.3 (a). FS-02 (the adults); FS-04.
- **K-1210-05** Lamar and Matt, observed; the register fails. Present: Clay, Lamar, Matt. She ties his line off properly, cuts the engine, puts Clay's coat on Clay (not Matt) "the way you put a coat on a child", takes Matt's two hands; Matt's face "did the thing it had not done for me" (`p2/09:87-95`). Clay reaches for the Week 1 sentence for her, "And it did not hold" (`p2/09:104-118`), and asks the page: "Where did she learn to do that? ... *that is a thing somebody taught her*" (`p2/09:122-131`). "(Flag: nothing. Not yet. I am putting the question on the page without a flag, because I do not know what kind of question it is.)" (`p2/09:133-134`). Not read: no answer is offered, no line drawn. FS-53; FS-01.
- **K-1210-06** The count in the kitchen, Clay's own. Present: Clay, Lamar, Matt. "McWaters. Four before him in November. Now a woman ... whose husband had a chair at a table I had sat across from five days before"; "My theory held *perfectly* ... a theory that keeps being right about who dies is not a theory, it is a list" (`p2/09:148-160`); Flag: *adults with chairs. Still holding* (`p2/09:162-163`; the theory is Ep 4's, `14:204-210`, `15:115-119`). **Nov 2003 only:** "You will have noticed who is not in that count ... A boy in a white shirt on a boathouse floor three nights before ... I left him out so the theory would hold. I am telling you that I left him out. I am not telling you why, because on the tenth I did not ask" (`p2/09:165-171`; ruling 53; `p2/12:258-261` names the omission again). The prose gives Arcadia as "seventeen" (`p2/09:167`; Q150). FS-02.
- **K-1210-07** The Smith house, observed. Present: the eight, Page, two brothers, Mr. Smith, the men in grey. On the Limerock, north, past the school water, before the Fisher boathouse; the Board's grey launch, two Pinker boats, a medical launch with its light off; "the second dead house I had come to in three days, and the Pinkers were at both" (`p2/09:185-195`; CANON?-flagged `p2/09:193`; Q146). Clay: "armed Pinkers who had not been able to keep a woman alive in her own kitchen"; Wittle's *protected* and Sophie's *it would not be* "both" in him (`p2/09:197-205`; ECHO `p2/09:206`). The kitchen closed, two men in grey, "a sheet over something on the far side of the table that I did not look at" (`p2/09:209-213`); the smell he had known "once before, in May, in my own house", breathed past through his mouth on purpose (`p2/09:215-219`). FS-36; FS-07.
- **K-1210-08** Mr. Smith does not look, observed. A chair by the window, back to the room, hands on his knees, looking at the lake; not at Clay, Matt or the men in grey. Clay: "the not-looking was not about me. It was how the man was" (`p2/09:221-230`). Flag moved: "*Mr. Smith does not look.* I had it under *the Board* on Thursday. I am moving it. I do not know where to." (`p2/09:232-233`; `17:132`, `17:326`). Not told: that he is of the Sacred Society's adult network (`bible/factions.md:240-247`); writer-side. FS-09 (orphan).
- **K-1210-09** The arrivals, observed. Kennedy at eight, alone, "hair dry for once and not in her mouth"; Fake at half past, in a borrowed boat, "having lost his own keys again or still"; Whitney and Ron at nine with Mrs. Zanaty's bread; Rachel at ten in Matt's boat, her father's canvas coat, arms crossed, "she did not look at me and she did not look at Lamar", who "held" Matt (`p2/09:237-272`). Ron on the dock with Page "with his earphones in and nothing in them" (`p2/09:255-259`; ruling 73). Rachel's brother "still wherever they take everybody" (`p2/09:268-269`; FS-46; ruling 42).
- **K-1210-10** "Eight of us", Clay's own count, left standing. "Clay, Lamar, Matt, Kennedy, Fake, Whitney, Ron, Rachel. I have just read it back and it is correct ... I am going to leave the number where it is." (`p2/09:276-294`). Paid at `p2/12:88-91`: Pete is the one not in it. FS-35.
- **K-1210-11** The shooting, observed. Present: the eight (Matt at the top of the bank for the shots, then down), Page, two brothers, Mr. Smith in the window (`p2/10:15-114`). "A quarter to five." An engine out on the Limerock from the north "with no light on it, in the grey", not slowing; Page off her piling first; "I saw a shape stand up in it" (`p2/10:50-65`). Fake, "four inches from Kennedy's shoulder", turns, puts himself between her and the water, "the way you step to block a draft"; two shots; Fake down, Kennedy behind him (`p2/10:69-96`). Page fires four times, her brothers after; "one of hers hit something that was not water"; the boat goes on toward the mouth of the Park water (`p2/10:100-108`). Clay: "I am going to give you only what I saw" (`p2/10:71-73`). **Not told, and not concluded:** whom the shot was meant for (Q10.1 a, the page is silent; the Week 3 gate holds: he does not conclude he was a target), who the shooter was, why. FS-54; FS-55.
- **K-1210-12** Fake and Kennedy hurt, observed. Fake on his back, eyes open, one hand high on his right chest, red, "the expression Fake's face has when he has lost something": "Clay. I think I dropped —" (`p2/10:118-136`); Kennedy sitting up, left hand over her right arm above the elbow, "He stepped. He stepped in front of me." (`p2/10:138-145`). **Fake's wound:** high on the right of the chest, blood on the hand (`p2/10:122-125`). **Kennedy's wound:** outside of the right arm above the elbow, through and out (`p2/10:139-141`, `p2/10:171-173`). FS-55; ruling 12.
- **K-1210-13** Lamar's field care, observed. Present: Clay, Lamar, Fake, Kennedy, Rachel, Pinkers. Clay's coat folded as a pillow, Clay's hand pressed over Fake's ("Keep it there. Harder than that. Don't let him move his hand."), the Pinkers sent for a boat and a radio in a tone he "did not know she had", a blanket from somewhere, Kennedy's arm stripped and bound above the wound: "It went through ... the outside of your arm and out. You're going to be fine. Look at me." (`p2/10:149-177`). Clay: "four things in forty seconds that none of the rest of us knew how to do"; "I do not know where Lamar learned any of that ... the sentence I used to have for her did not come ... and the question was *where*. I did not ask it. I am asking it here." (`p2/10:179-187`). No flag, no answer. FS-53; FS-01.
- **K-1210-14** Matt after, observed. He comes down the bank, "found out at a quarter to five in the evening that the day was not finished with him", puts his arm round Kennedy and "looked at the water. Like his father. I am putting that down. I am not doing anything with it." (`p2/10:191-204`). Orphan. FS-09.
- **K-1210-15** The launch, observed. "Eleven" minutes, by Ron; Whitney holds Fake's free hand and talks "low, the way she sings"; two men in white with a board; Lamar lifts Clay's hand off Fake's, "Let them." Fake: "Clay, where's my —". Kennedy "walked onto the launch", hair "not anywhere near her mouth" (`p2/10:208-233`). Clay's own "Fake, you —" is never finished, "the length it was" (`p2/10:239-251`). FS-55.
- **K-1210-16** The hospital, first seen, observed. Clay has "never once been inside it" in seventeen years: "My parents did not go there" (`p2/11:14-17`). A long low building on the water, four slips, doors that open themselves, a corridor "the color of skimmed milk"; the smell "once and not again": "I did not let it through my nose. I am telling you I noticed it. I am telling you I turned my face from it" (`p2/11:21-32`; CANON?-flagged `p2/11:20`; Q147). Fake behind one door, Kennedy behind another with Rachel. The nose beat is refused twice on purpose (here and `p2/09:215-219`); the Smith kitchen at `p2/09:140` is the place to restore one if the lead wants it.
- **K-1210-17** The sink and the count of eleven, observed. Lamar "had never been in the building either" and knows where the sink is, "which door the nurse would come out of and how long Fake would be behind his", has a chair for Whitney and water for Matt "before either of them knew they wanted one", washes Fake off his hands "finger by finger, the way my mother washed clay off me" (`p2/11:54-61`). Clay "counted the things she had done since ten past seven that morning that none of the rest of us would have known how to do, and I got to eleven" (`p2/11:63-71`); flag "*eleven.* Under *where did she learn it*. The two of them are the same flag and I know it." (`p2/11:73-74`). He does not read it. FS-53.
- **K-1210-18** The nurse, from the nurse. Present: the five, Clay answering "I am" to "who is with him" (`p2/11:78-85`). "Through, high on the right side, in and out. A lung. A great deal of blood. They had him. He was going to live. He was not going to be getting out of a bed for some time ... until his father came." (`p2/11:90-94`). Fake's family "a father at the Board's table and a name none of us had ever once said in front of him" (`p2/11:81-83`). Not told: what the name is; Fake's family's side (writer-side; ruling 43). FS-55.
- **K-1210-19** Lamar's nod, observed. "Lamar looked at me, and nodded, once, the way you nod at a thing you had already arranged in your head and are glad to see arrive. I am recording the nod. I am not reading it." (`p2/11:100-104`). Whitney's face in her hands; Ron's hand on the back of her neck ("which I had never once seen him do") (`p2/11:98-99`). Orphan-weight plant. FS-53; FS-01.
- **K-1210-20** Kennedy home, from Rachel and observed. At a quarter to seven on her own feet, arm in a sling; Rachel: "Through and through. The outside of the arm. Eleven stitches. She's going home." (`p2/11:108-117`). Her parents "came through the hospital doors ... coats open and their faces undone"; "they had noticed, and ... it had taken a bullet" (`p2/11:121-128`). Mr. Votolato gives "the nod he had given me across the Board's table on Thursday" (ECHO `p2/11:136`; `17:327-329`), "did not ask what had happened. He did not ask who."; "We're going home." (`p2/11:136-142`). Flag: *he did not ask who*, filed "under *the Board*. I do not like how heavy that column is getting. I am putting it there anyway." (`p2/11:144-146`). Not told: that Votolato is ETA (writer-side; ruling 74's VOTOLATO box is Dec 17). Ruling 12 met. FS-06.
- **K-1210-21** Mr. Wittle at the bedside and in the corridor, heard. Present: the five, Mr. Wittle. He comes "at seven" by the Board's launch, "still and exact, a tall man in a dark coat who had never lost a key", goes past them "as though we were the furniture" into Fake's room for twenty minutes (`p2/11:150-162`). To Clay alone: "My son tells me you kept your hand on him." / "Lamar told me where to put it." (`p2/11:166-172`). "He looked at Lamar. It was a short look. I am not going to tell you what was in it, because I did not know then and I have only guesses now" (`p2/11:174-176`). "This is unprecedented ... On a dock, in the Park, under our hand. The Board will be saying so tonight. I wanted you to hear it from me first." (`p2/11:178-180`). "Go home, Mr. Brun. The water after dark is not the Machine's this week. I said that to you at a table and I am saying it to you here." (`p2/11:207-208`). Clay's two "Yes sir"s. **Not told:** that Mr. Wittle is of the Sacred Society (ruling 43; Fake learns Dec 11); what the look meant (ruling 51: a plant). FS-52; FS-45.
- **K-1210-22** "Unprecedented", the second saying, and Sophie, Clay's own. "I had heard that word twice before he said it": Fisher on Sat Dec 7 "word for word", and Sophie on the rock porch Dec 5 "with a blanket around her" (`p2/11:182-191`; `28:234-240`; `20:226-239`; ECHO `p2/11:205`). "Fisher had been handed the sentence. Wittle said it to me on purpose, as a thing he had decided" (`p2/11:193-194`; ruling 61). **The Sophie catch:** "what I felt was not vindication and not fear. It was that I wanted her there. Sophie ... I do not know why I have written *wanted*, and I am looking at it ... and I am leaving it." (`p2/11:195-203`). Her prediction (the train in the dark, *protected*, men at doors who check nothing, the Ball held as a point, a death "our age", *unprecedented*) is recalled in the text as a list that includes "bring the train in in the dark" (`p2/11:188-191`); the page does not say the train has come (owed by Ep 12, FS-07). Not told: how she knew; what she is. FS-26; FS-45; ruling 46.
- **K-1210-23** Lamar at his side for three hours, Nov 2003. "She sat beside me on a bench with her shoulder against my arm for three hours ... composed and useful and kind, and she was the one who always knew what to do, and I could account for every minute of her ... from the window of the east room at seven to the bench at ten. There is no gap ... It is the last day I can say that about." (`p2/11:220-235`). "I am leaving the sentence there. You know what I do with sentences like that. I am not going to do it tonight." (`p2/11:237-238`). Vantage line only: it says there are days afterward with gaps and nothing of why. Q10.4 (a). FS-53; FS-01.
- **K-1210-24** "Where's Pete?", from Rachel. Present: the five, Rachel (after three hours of walking the corridor "the way she walks a bench", arms crossed, her father's coat). "Where's Pete?" Nobody answers. "Where is Pete." "the sound a thing makes when it goes through a floor" (`p2/11:242-258`). **First time anyone says it on the page** (Q10.2: Rachel asks). FS-35.
- **K-1210-25** The not-answering, observed. Matt: "He's — isn't he with —" and stops, "because the end of the sentence was *you*, and he was looking at Rachel"; Whitney: "He wasn't at the Smith house ... I kept thinking he was coming and I'd look up"; **Ron takes both earphones out**, "held them in his fist": "I haven't seen Pete since Friday." (`p2/12:24-43`). "Five people discovering at the same moment that they had each been standing on a hole for four days and calling it floor" (`p2/12:16-19`). Clay says he "has never once seen him take them out in company" (`p2/12:36-38`); Ep 7 shows both out at the Ball and "the cord of the earphones hanging down out of his fist" (`28:81-100`): mismatch, see Q149. FS-35.
- **K-1210-26** The count, Clay's own, "the chain". Fri Dec 6: Pete at Honey and the Pot, "Matt had him on the pontoon; Whitney had him at the fire with a bottle; I had him at the beginning of the night, laughing, the Captain ... After that nobody had him" (`p2/12:55-62`; ECHO `p2/12:64`). Sat Dec 7: Rachel, "He wasn't there. He didn't come. I thought — after Friday, I thought he was —", "with somebody else" (`p2/12:64-70`; ECHO `p2/12:71`). Sun Dec 8: Clay's own *he's fixing a boat*, "he'll be at the dock tonight", "I did not count the sixth, because I had decided where he was" (`p2/12:72-80`; `p2/01:281-290`; `p2/02:276-283`; `p2/03:97-109`). Mon Dec 9: "I did not think of Pete Mart once ... Nine places and he is not in one of them" (`p2/12:82-86`). Tue: "eight of us" (`p2/12:88-89`). "Four days." (`p2/12:91`). Nov 2003: "I had counted boats on a dock and bricks on a path ... and I had not counted my best friend. That is the fucking arithmetic, brother." (`p2/12:112-117`). FS-35.
- **K-1210-27** Pete lives alone, Clay's own account. "His parents are dead. They have been dead since before any of this. He lives in the Mart house alone, at seventeen, with the Captain's name on him ... There was us. We were the ones who were supposed to notice, because we were the only ones there were." (`p2/12:95-110`; CANON?-flagged `p2/12:107`; Q148). Canon: both parents deceased pre-show (`characters/pete-mart.md:29-30`, `characters/supporting.md:104`); the *alone* is the drafter's inference.
- **K-1210-28** Rachel's corridor, observed. Her pacing, one flat line each pass: "He'd have called me." / "He doesn't go four days. He doesn't go *one*." / "I thought he was giving me room." / "I *told* Clay he was giving me room." She stops in front of Clay "waiting for the word I was allowed" and says "Okay" "for the third time in three days" (`p2/12:126-155`; `p2/02:276`, `p2/02:365`). She "had cried for six hours on Saturday night" (`p2/12:126-127`; `p2/01:307`). Not told: what she knows or thinks of Lamar (her case, K-1208-13 to -19, is not repeated on the page; she does not look at Lamar, `p2/09:263-264`). FS-38; FS-24.
- **K-1210-29** The Mart house, from Whitney, Ron and a Pinker brother. Clay sends them in the Zanaty boat; "back inside the hour": "The house was dark. The boat was not in the slip. Nothing was wrong in it except that nobody had been in it since Friday morning; the Friday coffee was still in the pot." (`p2/12:164-171`). Nothing else is reported (no disturbance, no note). Not told: who took him, that anyone did, Andrew. FS-35.
- **K-1210-30** Huron, Clay's own action. At the telephone at the end of the corridor, "at eleven at night": "four words ... *Pete Mart. Since Friday*, and he said *yes sir* and hung up"; "I am not going to tell you what Huron did with those four words, because I did not see it, and because the Abyss is mine to tell you about and not tonight." (`p2/12:173-178`; ECHO `p2/12:178`). The Abyss is now sent. Not told: what Huron finds.
- **K-1210-31** The Board and the cost, Clay's own. "I told Page. Page told the Board, I suppose. There is no one else to tell. There are no police in Nevermere ... when a boy goes missing in this town, the people who go looking for him are the people who did not notice he was gone." (`p2/12:180-185`). Page is asked by Rachel to take her home (`p2/12:199-200`). The Board's search, if any, is not on the page.
- **K-1210-32** Matt, "the first one up the bank", heard. "He'd have been at my house. Today. If he was anywhere. He'd have been the first one up the bank." Clay: "Every one of us had been waiting all day for Pete to come up the Smith bank, and none of us had said so, and none of us had wondered why he did not." (`p2/12:187-193`). Whitney's "I'd look up" (`p2/12:28-29`) is the same act.
- **K-1210-33** The midnight run, observed. "We went home at midnight": Matt to the Smith house with Whitney and Ron, Rachel to South Cove with Page "who asked for it"; Clay and Lamar in the Fon Brun, "low, with the running light, on the water after dark against a Board president's word to my face, and I did not think about his word once. There were men on the Park's docks. None of them stopped us." (`p2/12:197-204`). She drove "all day" (`p2/12:206`). Ring "under my shirt", Fake's blood "in the creases of my knuckles where the sink had not got it" (`p2/12:206-208`). FS-33; FS-36; Q140 (the Board's ask, now acknowledged and broken on purpose).
- **K-1210-34** The east room, the night, observed. "We went right. The east room. I did not look left at my own door, where the bag was, and the folder in it, with her name on it, that I had not opened on the worst day of the month any more than on the best one." She does the sheets, no quilt turned down, "we got under it in our clothes"; "She put her face in my neck over the ring and I felt her go heavy on the exhale, the real one, almost at once, as if the day had cost her something too" (`p2/12:221-232`). He does not sleep and does not count (`p2/12:232-235`). The folder is still unopened (K-1209-29). FS-23; FS-03.
- **K-1210-35** The day and the line, Nov 2003 audience. A list of the day (a boy in shorts at the dock saying *my mother*, a woman under a sheet, two shots, Kennedy walking onto a launch, a corridor and *unprecedented* "in a girl's word", Rachel's question, a dark house with Friday's coffee) and "her, asleep, with her face over the ring, and every hour of her accounted for" (`p2/12:239-248`). "Everything above the line, I could still have told myself a story about. A principal. Adults with chairs, and a dead boy kept out of the count so the chairs would hold. Something from outside the water that the Pinkers would find. A girl who knew what to do. A boy who was giving his girl room ... Everything below the line, I could not." "Turn the page slowly. I did not get to." (`p2/12:252-268`). This is the act-break (the halfway point, `plot/part-2-week-spine.md` "The halfway point"). Vantage lines only: none states a solution. FS-51; FS-01.

**Wed Dec 11 (Ep 11)**

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/13` to `p2/16`); Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #38 reopen. "Nov 2003" marks what Clay says he sees now and did not see on the day. On the page: Clay all day; Kennedy, Matt, Ron and Whitney (scene 1, Whitney until she is killed); Evan, Graham, Ben Lee, Shin, Matt Aurthur, the freshmen and the forty along the wall (scenes 2-3); Dev (scenes 2-4 to the launch); Juztin Pinker (scene 3); Rachel (scene 4), with Page Pinker a shape on the dock and her brothers named in the boathouse. Lamar is not on the page; Fake, Huron, Mr. Wittle, Sam Lovato, Pete and Sophie are mentioned only. Nothing on the page names ETA, Hark, Andrew, Melancholia or Sophie as the girl; the ring is not said to open the door. The spine's KNOWLEDGE-BY-DATE for Dec 11 is "+ Whitney dead . Ron wounded . Ron's turn, from Ron (R1 §38) . Wittle and Lovato dead (option) . the door opens to him . Dev's message . the Pinker's accusation (heard, not accepted) . Lamar missing" (`plot/part-2-week-spine.md:647-659`). Options taken: 11-A (A), 11-B (A), Q11.1 (a), Q11.2 (a), Q11.3 (a), Q11.4 (a), Q11.5 per ruling 38, Q11.6 (a), Q-W4 (a).

- **K-1211-00** (prior state shown on the page). Clay: the end of Ep 10 holds: the east room of the Artare Suite with the ring on (K-1210-34), the Fon Brun "where she had put it at midnight" (`p2/13:38-39`), the dinghy in the slip, her small boat "tied inside the dinghy since Sunday night" (`p2/13:39-40`; Dec 8, `p2/03:188`), the folder unopened on his bedroom floor (recalled `p2/16:205-208`). The lamp moved back Mon night (K-1209-28) is found moved again. He believes Pete is missing, not taken (K-1210-24 to -29). Kennedy home with a sling (K-1210-20); Fake in the hospital (K-1210-18). Seam: Ep 10 ends "I did not sleep" (`p2/12:232-235`) and Ep 11 opens "She was gone when I woke" (`p2/13:16`); the review's note 9; reconcilable, not closed (Q165).
- **K-1211-01** The frame, Nov 2003 audience. "I drew a line at the bottom of the last page and told you to turn it slowly. You have turned it. Here is what is on this side." (`p2/13:11-12`; pays `p2/12:268`). "I have been writing for two nights" (`p2/16:10`); "eleven months" (`p2/13:265`, `p2/16:238`); "Goodnight, Joel." (`p2/16:263`). Vantage lines only: none states a solution.
- **K-1211-02** The empty east room, observed. Present: Clay. Grey, no sun; the quilt on her side "turned back, not thrown back ... the way you turn a quilt when you are leaving a bed and mean the bed to be all right about it"; boots gone from the foot of the bed, coat gone from the chair; the lamp on the far side of the writing table "again, the side it had not been on for three years until Monday, and I had moved it back Monday night, and it had moved again"; the ring "gone warm in the night", noticed when it swings (`p2/13:16-36`). "The house was holding its breath ... for nobody." Not told: where she went, when. FS-57; FS-50; FS-01.
- **K-1211-03** Her boat gone; he counts her, Clay's own. On the dock in his socks: the Fon Brun, the dinghy, "Her boat, the small one, tied inside the dinghy since Sunday night, not there." *The eighth, gone before I woke. The ninth, there all day. The tenth, there all day. The eleventh, gone before I woke.* "I counted her. Not Monday's arithmetic, what a man has. The other way. The way I count rooms ... I did it in my socks, Joel. I had not decided to ... I did not like it ... and I have not stopped." Flag: the eleventh beside the eighth, "not writing anything under them" (`p2/13:38-57`). Nov 2003: "I have not stopped." FS-57; FS-01; FS-53.
- **K-1211-04** The morning, Clay's own. "I waited for an engine until nine. I went to the hospital and stood outside Fake's door twenty minutes and did not go in, because he was asleep and I did not know what my face was doing. I came home and waited for an engine until two." "A boy who had waited eight hours for a sound." (`p2/13:61-66`). Not told: that Mr. Wittle is dead (he learns at the table, K-1211-18); that Fake does not know (K-1211-20). FS-55.
- **K-1211-05** Cherokee Bend for Mrs. Smith, observed. A stone landing, a sitting wall, bare oaks, the water, on the Limerock side south of the school (`p2/13:70-79`; CANON?-flagged `p2/13:79`; Q154). "On Wednesday it was for Mrs. Smith. Nobody called it ... by three o'clock forty of us were, in coats, with thermoses and nothing to say" (`p2/13:79-87`). The five: Matt "on the wall, bareheaded, in a coat for once, because Whitney had put it on him"; Kennedy, right arm in a sling under her coat, sleeve pinned, "who had told her parents she was going to school"; Ron, earphones in, "standing where he could see the water"; Whitney, coffee for forty "out of the Zanaty thermoses and her own and two she had borrowed", "a hand on the back of a neck here and a shoulder there, the way she does. The way she did." (`p2/13:89-101`). "Rachel was at South Cove with her own house to be in. Fake was in a bed. Pete was not anywhere." (`p2/13:103-104`; ECHO `p2/13:105`). Matt "would not be in the Smith house with the Board's men in the kitchen and his father in the chair by the window" (`p2/13:81-83`). FS-04; FS-35.
- **K-1211-06** Nobody asks for Lamar, Clay's own. "Lamar was not there, and nobody asked. On the eighth Rachel had asked. On the eleventh, forty people who had all seen her drive the Fon Brun to a dead woman's house the day before did not ask me where she was, and I did not say, and I noticed that nobody asked, and I noticed that I was glad ... I had never once been glad not to be asked about her." (`p2/13:106-113`). Not told: that she is missing in any sense beyond his own morning. FS-57; FS-01.
- **K-1211-07** Kennedy on Fake and on herself, from Kennedy. "He asked for you. On the boat. He said *where's Clay* and then *where's my*, and he never says what." She sat an hour with Fake that morning; "I looked at his face a whole hour, Clay, and I couldn't tell you one thing about it I didn't already know ... I'm done waiting for people to notice me. I noticed him. That's what I've got." Her good hand comes up toward her hair "and went down again, because the hair was out of reach, or because she had decided" (`p2/13:117-132`). FS-55.
- **K-1211-08** Whitney's idea, and "not without her", Clay's own and heard. "Coming up on four ... Whitney came back along the wall with the empty thermoses hanging off her fingers": "Let's go up. ... The Hills. I want to see it from up there. The whole thing at once. I don't want to do it alone and I don't want to go home yet, and neither does he." (`p2/13:136-152`). Clay: the English Rock passage "a Tuesday eight days before, with her ahead of me in the dark cut" and her hand reached back, *don't say anything* (Dec 3, `11:40-70`); "I thought *not without her*, like a boy, and then I thought ... *where is she, then, that I would have to*." He goes: "All right. The Hills." (`p2/13:157-174`). Nov 2003: "I have heard it told three ways since and in two of them it was mine" (`p2/13:136-137`). FS-57; FS-01; FS-53.
- **K-1211-09** The Lane, observed. "English Lane, at dusk, in the cold": the stone worn to a shine, house-fronts and the mountain with its doors and "every light a kitchen"; he lets the Tuesday's smell "through my nose once ... onions and woodsmoke and somebody's bacon and under it the cold mineral smell the stone gives off in December", to learn whether it was the same with five as with two: "It was the same. The street did not know." The shape: Whitney and Matt ahead, her arm through his; Kennedy behind "like she is late"; Ron at his shoulder on the mountain side, earphones in, watching the doors; Clay last on the house side, "the boy who counts rooms, walking last ... looking at the back of one girl's head and thinking about another." Whitney singing "the low thing with no words" (`p2/13:178-204`; `11:21-37`). Nose beat, Ep 1 form.
- **K-1211-10** The ambush, observed. Present: the five; the three men. "A place where English Lane narrows, two hundred yards short of the passage ... mountain on both sides for the length of a boat. They were in it." Three, in coats, "not Park. I knew it the way you know a boat is not from your water by its sound." "They stood wrong." Nobody speaks. "A sound, flat, that went into the stone the way the freshman's knock went into the door, and did not come out." Whitney down "the way a coat slides off a chair"; Matt down with her arm in his; Ron "past me up the middle of the street at the three men with nothing in his hands and his earphones still in", gets to the first; "The second sound"; Ron "on his knees in the gutter, and then onto his side, and his earphones came out and lay on the stone with the cord between them". Kennedy has Matt by the collar. Clay: "standing on the house side of English Lane with my hands at my sides ... I watched three men look at the five of us, and I watched them decide. They did not finish it. I do not know why." Doors open in the mountain, lights, a woman's voice; the three go "not running, up the Lane toward the passage" (`p2/13:208-270`). Flag: *they went up the passage*; "the Park had *Night of the Red Hills* by Thursday morning; I did not choose it. We never got there." (`p2/13:272-274`). The word "shot" is not used; the agenda gives the hour "a quarter past four" (`p2/14:122-123`). **Not told, and not concluded:** who the three were, whom they came for, that they were ETA, why they stopped. FS-04; FS-58; Q11.2 (a).
- **K-1211-11** Whitney is dead, observed. "I went to Whitney first. That is wrong. Ron was alive and Whitney was not, and I knew it before I had moved." On her back on the stone, head in Matt's lap, eyes open, "the thermoses still hooked on the fingers of her left hand. I took them off her fingers, one at a time, and set them on the stone in a row. I do not know why." "I did not look for where she was hit." Matt "making a sound I will not write down" (`p2/13:278-292`). Taken after Ron, "A different way. I am not going to give you the different way." (`p2/13:363-364`). **Not told:** where she was hit; that she was Hark's Godrick (writer-side); that she was "top of the ETA's list"; any reason. FS-04 payoff drafted; FS-43.
- **K-1211-12** Ron's wound and Kennedy's hand, observed. "Kennedy, with one arm, had got him onto his back in the gutter and had her good hand flat on him below the ribs and her whole weight on it, and I do not know where she learned that either, and I am not flagging it, because I do. She had watched a woman do it on a dock twenty-four hours before." "Clay. Here. Your hand here." Clay's hand where hers was; she "put it back on top of mine"; "The stone under him was going dark" (`p2/13:294-304`; `p2/10:149-177`). Clay: "I had put my hand on Fake's chest the day before because Lamar had told me where to put it, and nobody told me on Wednesday, and I did not look" (`p2/13:290-292`). FS-53.
- **K-1211-13** Ron's words, heard (ruling 38; CANON?-flagged `p2/13:345`; Q155). Present: Clay, Ron, Kennedy; Matt beside Whitney. "I was with them." Clay thinks he means Whitney; Ron's head moves, no. "*Them.* ... The ones. Doing this. Since the summer. I told them things. Where we were. Who was where. Not this. Not her. They said it was never going to be —" (the sentence goes); "I'm done. Tell them I'm done. Whoever you tell." Then, "his hand on my wrist and Kennedy's on mine": "I'd have told you. I had them in the whole time. ... I heard everything anybody said. All of you. For years. I was going to tell you what I heard." (`p2/13:308-343`). **Not told, and not conclusive:** who "them" are (no ETA, no name), that Ron brought the three to the Lane, what "never going to be" ended with. Ron "had stopped being it on a street in the dark because of a girl he had loved since before he could say so" (`p2/13:345-351`) is Nov-2003 Clay's reading. FS-56 payoff drafted; FS-04.
- **K-1211-14** The non-reading, Clay's own and Nov 2003. "I am not reading it for you. I heard a boy I had known since the first grade tell me, with my hand inside him, that he had been a thing I did not have a word for ... and I did not think one thought about it, Joel, not one, until I was a quarter mile under a mountain with another man telling me another thing, and I will give you that when I get there." "I did not understand it on English Lane, and I understood it by the time I got to the door under Flat Rock that night, and I am not going to help you with it past that." (`p2/13:308-310`, `p2/13:345-351`). At the door: he sets it down with Juztin's sentence (K-1211-34). Ron "since the first grade" against Ep 10's "since the second grade" (`p2/12:34`; Q162). FS-56.
- **K-1211-15** The launch, the earphones, observed. "The launch came. Somebody in a kitchen had a radio, or ran. Eleven minutes, Kennedy said afterward, and I do not know how she knew, because Ron was the one who counted and Ron was on the stone." Two men in white, a board; "I took my hand off him when they told me to without anybody having to lift it." Matt on the launch because Kennedy told him to; Kennedy with him; Clay on the Lane with four thermoses and the earphones, "a woman with her hands under her apron looking at me"; he puts the earphones in his coat. "I have them. They are in the drawer of this desk. There has never been anything in them." (`p2/13:355-373`). FS-56.
- **K-1211-16** Whitney, the thing he does not have, Nov 2003. "I do not have her. I have Fake's *where's my* and Ron's *mine too* and Kennedy's hair and Matt's shorts in the frost ... the only thing I have is the singing, the low thing with no words, coming up a canal not for anyone, and I cannot write it down. It does not go on a page." Her last day: the coat on Matt, coffee for forty, a hand on people's necks. "The Park buried the rest." (`p2/13:377-391`). "Ron's *mine too*" leans on a one-off line in Ep 4 (`14:196`; ruling 83: the callback is lightened at the read-through; Q163). FS-43; FS-04.
- **K-1211-17** The dinghy to Flat Rock, Clay's own. "I ran the dinghy to Flat Rock with Whitney's blood on my coat and Ron's earphones in the pocket of it, alone, after dark, on the second night in a row I had been told by a Board president's mouth not to be on the water after dark, and I did not think about his word once." The table "is Wednesday. I had not missed a Wednesday since I took the chair ... the table was the one room in Nevermere where I knew what I was for." "I went to the table to be the chair." (`p2/14:9-26`; ruling 35). The Board's ask (Q140) is broken again, on the same terms as Dec 10 (K-1210-33). FS-33.
- **K-1211-18** The empty chair and the two deaths, from Evan. Present: the six at the oak, the forty along the wall. "Six chairs. Evan at my right. Graham, Ben, Shin, Matt Aurthur." The Seat Member's chair empty ("empty most Wednesdays"); "Evan looked at it ... and I knew. Not what. That." "Say it." / "Mr. Wittle. This afternoon. The Board's men found him at four." / "Where." / "They haven't said. Page Pinker brought it to the boathouse at six and she didn't say and I didn't ask. There was a man with him. Sam Lovato. They haven't said who he is to us either. They said *and Sam Lovato* like we'd know, and nobody at this table knows." (`p2/14:30-76`; CANON?-flagged `p2/14:76`; Q156; ruling 59). **Not told:** where, how, by whom; who Sam Lovato is. Clay: Stephen Wittle "had stood in a corridor the color of milk at seven o'clock the night before and told me that his son had told him I kept my hand on him, and had said *unprecedented* in a girl's word", and "he was dead, and I was not" (`p2/14:79-85`; K-1210-21, -22). FS-04 payoff drafted; FS-52 closed by his death; FS-45.
- **K-1211-19** The theory struck, Clay's own. "He had the President's chair before any of us. I had sat across a mahogany table from him six days before and counted him among the safe, because he had a chair and was from here ... It was wrong. It was wrong at four o'clock on Wednesday afternoon with a man found I did not know where. I am telling you that I was glad it was wrong ... felt *relief*, because a thing that is wrong can be put down." Flag: *adults with chairs.* "Struck through. Not moved. Struck. First flag in this book I have struck, and it was a man's life that did it, and his son is in a bed and does not know." (`p2/14:87-103`). Nov 2003: Mr. Wittle "had the President's chair before any of us". FS-09 (the chairs flag closed).
- **K-1211-20** "Does Fake know", from Evan. "No. Nobody's gone. The Board said they'd send someone. I didn't think — ... I thought it should be you. And you were on English Lane." Clay: "I did not go to the hospital that night, Joel ... Fake Wittle lay in a bed with a hole through him and nobody who loved him came to tell him his father was dead, because I was somewhere else being the chair." (`p2/14:105-116`). At midnight Clay still thinks Fake is "not knowing, I thought then, that his father was dead" (`p2/16:222-224`). **Not told:** who tells Fake and when (writer-side: the night of Dec 11, off the page, ruling 43 and ruling 59); that Mr. Wittle was Sacred Society. FS-55; FS-52.
- **K-1211-21** The agenda, the standing order, Clay's own and the table's. "Four lines, because it was four lines": Whitney Taylor "dead on English Lane at a quarter past four, three men, not Park, gone up the passage"; Ron "at the hospital, through the side, alive at six; Kennedy and Matt with him"; Fake, "the same as the day before"; Mrs. Smith; Mr. Wittle; Sam Lovato; "Pete Mart, since Friday; Huron out since eleven the night before with three of the Abyss and nothing." Graham: "That's two days." / "That's not a list of adults with chairs." Clay: "Nobody our age walks anywhere tonight. Not the Lane. Not the Bricks. Not a dock after dark that isn't your own. Boats, with lights, two to a boat, and the boat goes home and the boy goes inside ... I've told you what I think twice at this table and I was wrong both times." (`p2/14:120-153`). Flag: *I was wrong both times* (`p2/14:155-157`). "Nobody said *appear normal*. Nobody said *the Pinkertons will find it*." Graham thanked on the page (`p2/14:142-145`). FS-35; FS-22.
- **K-1211-22** Dev comes down, observed. "During the dock fund" a girl at the bottom of the basement stairs "in a coat too big for her with the collar up ... and it was Arcadia's [girl]": "I need Clay." "No girl had ever come down those stairs during the table. Not forbidden." Clay walks the length of the room "with forty boys watching the President of the Machine leave the agenda for a girl, and I did not care ... a week before I would have." The superintendent's daughter; "come across the lake alone in the dark on the third day after" (`p2/14:161-193`; ECHO `p2/14:177`; "the third day after" is the fourth, ruling 84, Q164). He had seen her "three times that month": Fri Dec 6 on his dock by Arcadia's boat; in the cat at Honey and the Pot; Saturday at the end of the Ball (`p2/14:170-177`). Evan "started to say something about the table" and stops when Clay's hand is on the oak. FS-38.
- **K-1211-23** Dev's message, from Dev (CANON?-flagged `p2/14:229`; Q157). In the Machine's kitchen, "the coat with her hands in the pockets": "He told me something. In October. After he started looking at things. He said, *if anything happens to me, Dev, you don't go to the Board and you don't go to my sister and you don't go to your father.* He said that about my *father*, Clay. He said, *you go to Clay Brun. Only Clay. He's the only one on this water who'll hear it and not already know what he thinks about it.*" She waited because "Everybody says you're hers" and "you came back from the Bricks and went home with *her*". Why now: "Because Whitney's dead ... He didn't give me anything to give you. He said *trust only Clay*. I'm here. I don't know if I do." Clay: "I don't know what I think about it. About any of it. He was right about that much." / "Okay." (`p2/14:197-239`). Flag: *not the Board, not his sister, not her father*, laid "beside the three men on the Lane who were not Park, and I am not drawing anything between them ... the not-drawing is getting harder, and that this is new" (`p2/14:248-252`). "Okay" as "the Snyder word" (`p2/14:241-242`). **Not told:** what Arcadia "started looking at", what he knew. FS-38; FS-59; FS-02.
- **K-1211-24** The freshmen's tests, from Shin. At the stair-top "at nine o'clock on a Wednesday" with an unlit lantern: "The freshmen. And Evan. We've been — ... going down. Since the second. Not alone. Never alone, and the table knew, you said *tell the table* and we told Evan, and Evan said yes." "Tests. Temperatures. Sounds. We took a stethoscope out of the Lab. We chalked it. ... It hums, Clay. Not every night. Tonight. Graham put his hand on it an hour ago and took it off like a stove, and it isn't hot, it's the same as it always is, hand-warm." Clay, "a dead girl's blood drying on my sleeve", "the thing the Machine had been walking downhill toward for a hundred and seven years", his hand flat on his chest over the ring, "warm. It had been warm all day": "All right. Light it." (`p2/14:256-293`; `08:268-276`; ruling 59: the door left open and the table's watch). FS-27; FS-03.
- **K-1211-25** The corridor and the chalk, observed. Eleven with lanterns "Evan, Shin, Graham, the four freshmen who found it, two more who had come down since, me, and at the back ... Dev Lavoie in her dead boy's sister's coat"; "the only person not Machine who has ever walked it, that I know of, and I took her down without asking the table" (`p2/15:15-29`; CANON?-flagged by ruling 59). "A grid, nearly, white on the dark metal, letters at the crossings in a freshman's hand and numbers beside the letters ... the temperatures were all the same. *H.* Hand-warm, every square, a hundred squares." "We needed to know if it was the same all over." Clay is "angry at the chalk, and I knew while I was angry that if I had been down here nine nights with a stethoscope instead of on Rabbit Island and in the Rock Cafe and at a drive-in with no drive, I would have chalked it too." (`p2/15:33-60`). Dec 2's order "Not to a brother. Not to a girl" (`08:268-276`) is not recalled (Q162). FS-27.
- **K-1211-26** What he heard and smelled before he touched it, observed. "Nothing. Shin had said *it hums*, and I stood three feet from it and heard nothing." The freshman with the stethoscope: "It's quieter." "I let it through my nose once. Iron. The Cup in December, the Step, the door on the second. And under the iron, this time ... Old oil, and something warm. The smell a boat engine leaves in a closed boathouse an hour after it has been run. I smelled a machine before I saw one. I did not know it then." Flag: *oil, under the iron.* "On the second, iron only. Something had been run." (`p2/15:64-82`). Nose beat, Ep 1 form. FS-12; FS-58.
- **K-1211-27** "She never asked", Clay's own, at the metal. "I walked up to it. I did not put my hand out. Every boy in the corridor has told it since with my hand out, flat, and it is wrong ... hands in my coat pockets, the left one closed on Ron's earphones, the ring under my shirt, warm, and I was thinking ... *not without her*, again, the Cherokee Bend thought, because in nine days of sleeping beside her I had not said one word to her about the door, and she had not asked, and in three years of knowing that the Machine walks downhill she had never once asked me what toward, and I had not noticed either silence until now, a yard from the metal, and it stopped me." Flag: *she never asked.* "I am not drawing the line. For the first time in this book I have had to say that I am not drawing it, instead of just not drawing it. That is the eleventh." (`p2/15:177-191`, `p2/15:170-181`). Lamar was not at the Captive Mind on Dec 2 (`08:291-299`, she is in his bed): the sheet's corrected version. Q: "nine days" against Dec 2 (Q162). FS-01; FS-53; FS-57.
- **K-1211-28** The door opens, observed (CANON?-flagged `p2/15:138`; Q158). Present: Clay, Evan, Shin, Graham, the freshmen and Dev (eleven in all by the page's first count, `p2/15:17-18`). "A sound that *came back* ... Low. Not loud. The sound of a very large thing deciding, and it went through the floor and up my legs and into the ring on my chest, and the ring — what I felt, not what I think — moved. Once. Against me. The way a compass needle moves when you bring the knife near." Then the seams: "lines in the metal, where the chalk grid was not ... a grey light like the lake at six in the morning"; "the door went in ... a hand's width, with a sound like a breath let out, and then the face broke along the grey lines into pieces each the size of a man, and the pieces went back and away from each other into the mountain". "Nobody behind me made a sound. None of them remembers breathing." (`p2/15:102-138`). He stopped "a yard from it with my hands in my pockets". **Not told:** why it opened. FS-03; FS-27; FS-58.
- **K-1211-29** The room, observed. "A room the size of a church cut out of the mountain, the tool marks going up the walls out of lantern reach. And full ... of *a* thing, filling the room the way water fills a cup ... Metal, dark, the color of the door. Curved where you expected flat. Pipes, if they were pipes, as thick as my body, going from it into the floor and the walls and up into the dark. Nothing moving. Nothing lit ... hand-warm, Joel, the whole of it." High on the far side "a hole in the rock the size of a door, round, going away into the mountain. Air was moving in it." He does not name anything in it, "because nobody has named it to me and I have not gone back"; nobody goes in; "I did not want to go in without her." (`p2/15:140-168`). "A room under Flat Rock that had been shut since before the Park had a wall" (`p2/15:163-165`). Ruling 3 held: nothing beyond the first room, no deeper threshold, no library. FS-58.
- **K-1211-30** Evan's question and the ring unsaid, heard and Clay's own. "What did you do." / "Nothing. I walked up to it." / "You walked up to it on the second." / "All the way. On the second I had my hand flat on it and my shoulder in it with five of you. Tonight I never touched it." "Nobody said *the ring*. I did not say it. I had said it myself to a hundred people on a cliff in the fog on the first of December, *this little guy is the key to it all* ... I had a ring my parents handed me the night before they died, that I had worn two days, and a door that had not opened for six boys with their shoulders in it and opened for one boy with his hands in his pockets, and I am putting those two things side by side the way I put the eighth beside the eleventh, and looking at where they are." (`p2/15:185-208`; ECHO `p2/15:209`; reopen #38; Ep 2 `08:225-247`). **Suspected, not confirmed:** the ring and the door (11-B (A)). Ep 1 has the ring held up to "seven freshmen ... on the Step, in the snow" (`04:75-81`), not "a hundred people" (Q162). FS-03 payoff, partial.
- **K-1211-31** Dev at the door, heard. "He'd have wanted to see this." "Nobody asked who." The only thing she says under the mountain (`p2/15:210-214`). FS-59.
- **K-1211-32** Juztin Pinker comes, heard. "Nobody heard him come. A man came down a quarter mile of corridor under Flat Rock in boots and nobody heard him until he was behind Dev and said my name. The Captive Mind has never once been walked into by anyone the Machine did not bring, and it was that night, by a man with a gun under his coat." He looks past Clay into the room "the length of a breath, and his face did not do anything, and that is the thing I remember best about the whole night". "Clay. We need to talk." / "Say it." He says it in front of "eleven boys and a girl" on purpose, "so the Machine would hear it and not only me": "I really don't know how to tell you that your girlfriend murdered Arcadia." (`p2/15:218-243`). Canon line, used as written (`plot/part-2:132-143`). **Heard, not accepted** (ruling 1, 11-A (A)). FS-01; FS-02; FS-60.
- **K-1211-33** Juztin's account, heard (CANON?-flagged `p2/15:278`; ruling 59). "Arcadia knew she was up to something. He had us follow not only him, but her as well. Leading them to the same place on Saturday. ... I don't know what Arcadia saw. But Lamar came after him because of it. We were told not to intervene. Arcadia believed something bigger than his life or her life was worth it." "You watched." / "We were told not to intervene." / "By a boy." / "By the boy who asked. He was a Snyder, and he asked right, and we were already on the Park. He said if it came to it we were to let it come to it. He'd rather be dead and have it known than alive and have it kept. I don't know what *it* is, Clay. I'm telling you what we saw: her following him, and him going down, and her going away." (`p2/15:250-276`). Clay does not look at Dev ("one of the things on this page I regret", `p2/15:260-263`). **Not told:** what Arcadia saw; where "the same place" is; how he died. Cut under ruling 59: Juztin's ring line and his "knew the way down" plant. FS-60; FS-02.
- **K-1211-34** The set-down, Clay's own. "I heard it the way I heard Vance on the second of December say *Lamar* at the bottom of a list on my boat with the sun not up. The way I had carried a folder with her name on the tab in the back pocket of my father's bag for a week and not opened it. The way I had heard, two hours before, with my hand inside him, Ron Zanaty tell me he had been with *them* since the summer." "Both at once. A boy I had known since the first grade and a girl I had known since the dam, and in one night two men had told me what they were, and I did the same thing with both. I set them down. Not beside each other. Not in a column. I did not do the flags. I set them down the way you set down a thing too hot to hold." (`p2/15:280-308`). "Two hours before" is about five (Q162). FS-01; FS-56.
- **K-1211-35** "Where is she", Clay's own; the 4:45 sighting, heard (CANON?-flagged `p2/15:278`; ruling 59). In "the voice that arrives early": "Where is she." / "We don't know." / "You followed her Saturday." / "To the water. Then we lost her. The Board's had men on the Park's docks since last night. One of them saw a small boat with no light go out the mouth of the Limerock at a quarter to five this morning. He didn't know whose. I do. We did not follow it, because the Board has us on the Park, and because the last time one of us followed her a boy died." Clay: "A quarter to five. I had woken at six and waited for an engine until nine, and until two. I had been counting her since my socks on the dock, Joel, and a man I did not know had the number, and gave it to me in a mountain, and it was not a number I wanted." "I don't know whose" is the Board man's; "I do" is Juztin's. FS-57; FS-33.
- **K-1211-36** The order, heard and Clay's own. "Then I'm going home. You're coming, all of you the Board can spare. She'll come back to the house. She always comes back to the house. I believed that when I said it." Juztin: "Yes sir," "the way Huron says it", "and I understood that the Pinkers had just taken an order from a boy, and I did not ask why." They go up; **Evan stays at the open door** with Shin and two freshmen "because somebody had to" (`p2/15:326-340`; ruling 59). FS-60; FS-03.
- **K-1211-37** The boathouse, from Dev. "You didn't ask him if it was true." / "No." / "Why." / "Because I know what I'd do if I believed it. And I don't know yet what I'd do if I didn't. So I'm going home to find out which one I am." Dev: "He said you'd hear it and not already know what you thought. ... I don't know if that's a good thing, Clay. I think he thought it was." She gets into the launch (`p2/15:342-360`). Clay holds Ron's earphones "in my fist in my pocket" since the door (`p2/15:351-352`). FS-59; FS-01.
- **K-1211-38** The way home, observed. "We came up the Limerock at eleven with no light, the dinghy and the Pinkers' launch behind it, and the Park had men on every dock I passed and not one of them stopped us, and I knew now why they did not." The Fon Brun "where she had left it"; the dinghy's slip; "the empty place where her boat had been" (`p2/16:16-24`). "There was a light in the kitchen. I thought *she came back*." (`p2/16:26-30`). FS-33; FS-57.
- **K-1211-39** Rachel at the table, observed. "Rachel Snyder, at my mother's table, in her father's canvas coat, with both hands around a cup of coffee she had made in my kitchen and had not drunk, and Page Pinker's shape outside the window on the dock behind her where she had put herself to see the way in." "I know. Page told me. At six." "I've been here since seven ... four hours with the lights on so you'd see them from the water and know somebody was in the house. I didn't know if you'd come back here or go to —" and she does not say *her*. Whitney "made me a cup of coffee on Sunday. In my kitchen. When nobody was making anything ... That's the whole thing I've got about Wednesday. She made me a coffee on Sunday and I didn't drink it either." Clay sits "across from her, in my father's chair, with my coat on" (`p2/16:32-63`). Page tells Evan at six and Rachel at six (Q162). FS-38; FS-24.
- **K-1211-40** Rachel's hold, heard (CANON?-flagged `p2/16:117`; Q160). "You're not going out on that water tonight ... Page knows. She told me what her brother was going to tell you, she knew before he went down there ... you'd come up that dock and get your coat and go looking for her." "Where." Clay has no answer. "She left here. At a quarter to five. Page's brother told Page. She left here, Clay, in the dark, with no light, the morning after she slept in the room with her name on it, and you waited eight hours for an engine, and Whitney's dead, and Arcadia's dead, and Pete's gone, and I am *not* ... I am not losing one more person on that water tonight. I'm not. I can't. I don't care what she did or didn't do. I don't care what you believe. You're not going." "The cruelest thing anyone said to me in December and she said it quietly." (`p2/16:67-116`). She takes his coat off "the way Lamar had put it on me on the dock on Tuesday morning", puts it on his father's chair "with the blood on it", takes his wrist: "Upstairs." (`p2/16:118-125`). Her "news that Arcadia has been murdered" is cut (ruling 1). Not told: what Rachel suspects of Lamar beyond "what she did or didn't do" (K-1208-13 to -19). FS-38; FS-24.
- **K-1211-41** He has no "where", Clay's own. "I went through the places I knew to look for Lamar Artare, and I had them in a row ...: the dam; the hill; the Step; Rabbit Island; the back booth at the Rock Cafe; the ninth place with no drive. And I understood ... that every one of them was a place she had taken *me*. I did not know one place of hers that she had not shown me first. Three years. I did not know where she slept when she was not in my house. I did not know what water she came down at three in the morning when Rachel heard her engine. I had never asked, because she had never needed me to, and I had called that love, and I had been proud of it." "I did not have a where." (`p2/16:86-99`). "It is the second thing on the eleventh I did standing still." FS-57; FS-53; FS-01.
- **K-1211-42** Upstairs, observed. "My room. Not the Suite ... I did not go right at the fork. I did not look right. The door at the end of the short hall with her name on it was shut, and the room behind it had a quilt in it turned back on one side, and a lamp on the wrong side of a table, and I went left, with Rachel's hand on my wrist, to the room over the canal where I grew up." She takes his boots off, takes hers and her father's coat off, lies "on top of the blankets, in her clothes ... facing me and took my wrist again": "I'm going to hold on to you until it's light, and if you get up I'm getting up, and Page is on the dock, and her brothers are in the boathouse, and the Board's got men on every dock between here and the wall." Flag: *Rachel's hand on my wrist.* "Three people held my wrist on the eleventh and not one of them was her." (`p2/16:129-159`). FS-24.
- **K-1211-43** The column, Clay's own, the first time. "I did the flags ... *The eighth. Gone before I woke. Back by dusk. Did not say where. The ninth. There all day. Nine places. Drove. Said* there. *The tenth. There all day. Knew the engine from the window. Knew where the sink was. Knew where to put my hand. Eleven things. The eleventh. Gone at a quarter to five, by a man who saw. No light. Out the mouth of the Limerock, where Rachel hears her go. Never asked what was at the bottom of the tunnels. Not once. Vance's list. Rachel's case. Arcadia's* something. *A man under a mountain saying* murdered." "I had it in a column, Joel. For the first time. Her, in a column, with the other things, in the hand I use for everything else ... and I hated it ... the column did not say anything he did not already have, it only put it in a row." "I put the Pinker's sentence at the bottom of the row. I put it where I keep the papers ... Not believed. Not refused. Kept, in the back pocket of a bag, behind a chemistry book, with a grey rubber band around it, for a morning when I could hold a pencil steady. I did not finish the column." (`p2/16:163-210`). The Pinker's sentence is kept beside the unopened folder (K-1209-29); the folder itself is not opened. FS-01; FS-53; FS-23.
- **K-1211-44** The sleep, Clay's own and Nov 2003. "I fell asleep ... I did not go out on the water and find Lamar. I did not lie awake until the light the way I had lain awake in the Suite on Monday because I could not bear to lose a minute of her ... the next thing I knew it was grey, and Rachel was asleep with her hand still closed on me, and I had slept six hours on the night a man told me she was a murderer." "That is the fucking truth of the eleventh, brother. Not the door. Not the room under the mountain. Not Whitney on the stone, or Ron's *them*, or the empty chair. A boy was told the worst thing about the person he loved, and set it down, and slept." "I have asked myself for eleven months what kind of boy does that. I have two answers. One is the kind who did not believe it. The other is the kind who did, somewhere under the column, and could not stand to be awake with it. I am not going to tell you which ... I have stopped being sure they are two different boys." (`p2/16:214-245`). Nov 2003 vantage line; the cuss is self-judgment. FS-01; FS-53.
- **K-1211-45** The day and the sign-off, Nov 2003 audience. "A quilt turned back. A low thing with no words coming up a street. Three men who stood wrong. A boy in a gutter saying *them*. An empty chair, and a girl at the bottom of the stairs in a coat too big for her. A door that opened for a boy with his hands in his pockets. A sentence, set down. A hand on my wrist that was not hers. Sleep. Thursday has the dead in it. All of them, in a row, the way the Park does it. I am going to go and look at what the column says in daylight." (`p2/16:249-263`). The Thursday forward hint: Dec 12 carries the dead. FS-51.

**Thu Dec 12 (Ep 12)**

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/17` to `p2/20`); Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #39 reopen (the Saturday letter, ruling 59, the folder, the east room) and the #101 reopen (rulings 83-84). "Nov 2003" marks what Clay says he sees now and did not see on the day. On the page: Clay all day; Rachel (scenes 1-2, to the Snyder dock); Page Pinker (scene 2 a voice, scene 4 a shape); Kennedy (scene 2 in her parents' boat, scene 4 at his dock); Eve Laswell reading, Fisher speaking, Mr. Votolato standing, Matt, Mrs. Zanaty, Whitney's parents, Dev (heard), the eleven Pinkertons and the Pinkers' line (scene 2); Mr. Votolato at his dock and at Vestavia (scene 4, seen at a distance). Lamar, Fake, Ron, Pete, Sophie, Hark and Mr. Panorama are mentioned only. Nothing on the page names ETA, Arcadia's killer, Godricks, Melancholia, the girl as Sophie, or who Clay is; the ring is not said to open anything. The spine's KNOWLEDGE-BY-DATE for Dec 12 is "+ the letter (farewell) · the hidden room · "Royal" = an order protecting a girl · Hark-page (guess: Hark leads the ETA, wrong) · Kennedy's suspicion (unconfirmed)."

- **K-1212-00** (prior state shown on the page). Clay: the end of Ep 11 holds: the ring on his chest (the fourth night), Lamar gone a second morning, the folder unopened in the bag, Whitney dead and Ron wounded, the Pinker's sentence "kept", Rachel's hand on his wrist, Page on the dock; Ron's earphones in his coat (K-1211-15); "I did not finish the column" (K-1211-43). **Match** (`p2/17:11-28`; `p2/18:9-12`; `p2/19:166-170`), with one seam: Ep 11 ends with him waking to grey and Rachel "asleep with her hand still closed on me" (`p2/16:229-230`) and Ep 12 opens "I woke at six with a hand not on my wrist" and Rachel gone (`p2/17:11-26`); a second waking, unmarked (Q180 item 9). Rachel's sleepwalk, "held to Dec 12" (ruling 59; K-1211-00), is **not** a first on the page: Ep 8 has it told (`p2/01:152-163`; Q180 item 1).
- **K-1212-01** The frame, Nov 2003 audience. "Thursday, December 12, 2002." (`p2/17:7`); every scene opens "Joel." and the last closes "Goodnight." (`p2/20:299`); "I have asked her since whether she remembers any of it" (`p2/17:56`); "I have read it back for two nights ... I do not understand it tonight" (`p2/19:138-143`); "I have had two nights to find a better one [reason]" (`p2/20:212-213`); "It is where it has been every day since" (`p2/17:301`). Vantage lines only: none states a solution.
- **K-1212-02** The waking, observed. Present: Clay. "I woke at six with a hand not on my wrist ... for a breath ... I thought the hand that was not there was hers ... the Monday feeling, the Suite feeling, and then I remembered whose hand it had been, and that it was gone too." Rachel's father's coat on the floor, her boots by his, her blankets "simply left, the way a person leaves a bed who did not decide to"; his door open (`p2/17:11-28`).
- **K-1212-03** Rachel sleepwalks, observed (the first time Clay *sees* it on the page). At the fork, grey, in her clothes and socks, "with her arms at her sides and not crossed", eyes open, face turned right "toward the one door with the painted sign on it"; "She did not turn. She did not hear me. I know that now and I did not know it then." She walks the short hall, pushes the Suite door and goes in. "She does not [remember]. She has done it since she was small, she says, and has never once remembered where she was going." (`p2/17:32-60`; ECHO `p2/17:60`). The page has the sleepwalk told on Dec 8 as something "everybody who has known Rachel since the seventh grade knows", eyes open, answers if spoken to (`p2/01:152-163`): Q180 item 1. FS-24; FS-38.
- **K-1212-04** The wardrobe and the envelope, observed (CANON?-flagged `p2/17:90`; Q167). Present: Clay, Rachel. The east room as it was on the eleventh (quilt turned back "from the morning before", the lamp "on the wrong side of the table", `p2/17:66-69`); "The wardrobe with nothing of hers in it ... Three years with her name on the door and not one thing of Lamar's in the wardrobe, and I had thought that strange on Monday night for the first time" (`p2/17:73-76`; against Ep 9's "I did not think it was strange on Monday", `p2/08:80-83`: Q145 item 4; Q180 item 2). Rachel opens the left-hand door with her eyes open; an envelope is pinned inside "at the height of a tall woman's eye. One pin, through the top corner ... a plain envelope, the kind my mother kept in the kitchen drawer for the Board's dues", *Clay.* "in a hand I would know on the far side of a lake in the dark" (`p2/17:71-89`). FS-50.
- **K-1212-05** Rachel wakes, observed. Third time of her name: "She came back into her face all at once, the way the lights came up in the boathouse"; arms crossing; "Where —" / "Oh" / "That's for you." (`p2/17:91-100`). The lights in the boathouse are the Ball's (Ep 7 `28:166-170`).
- **K-1212-06** The letter, part 1: gone, and look, then stop. "If you are reading this I have gone, and I have gone the way I came, by water, before light, and I am not coming back to this house. I know what you are going to do when you have read that. Do it, and then stop. I mean that. Look, because you will not be able to not look, and then stop looking, because you will not find me, and because every hour you spend on the water looking for me is an hour I did not go to buy you." (`p2/17:118-124`). Written Saturday Dec 7 (ruling 31), read as farewell, not confession (ruling 1; 12-A (A)). Clay does not send anyone after her (`p2/17:121-124`; sheet open question 2).
- **K-1212-07** The letter, part 2: no why. "I am not going to tell you why. You would want the why first. You always want the why first, Mr. Brun, and you build the rest of the house on it, and I have watched you do it for three years and loved you for it ... I will tell you what I can. It is not much. It is more than I should." (`p2/17:126-131`).
- **K-1212-08** The letter, part 3: the small details. "They will tell you it is protected. It is not. They will tell you it has been handled before. It has not been handled; it has been waited out, and this time it will not wait. Do not be on the water after dark. Not for me. Not for anyone. Keep Rachel close to you. She is right about more than you know and wrong about the one thing she is sure of, and she will not believe that from me, so you will have to carry it for her. Do not sell the house. Stay in it. I mean that the way I mean the rest of this page, not the way a girl says a thing. ... It is the safest place on this water and your parents knew that, and so does everyone who matters, which is why none of them have ever come through the door." (`p2/17:133-143`). "Protected" and "handled before" are the Board's Dec 5 and Dec 10 words (`17:186-188`; `p2/11:207-208`); "Do not sell the house. Stay in it." is the first saying on the page and Monday's on the sand the second (reopen #39; `p2/07:161-177`); what Rachel is "sure of" is not given (her case is Ep 8 `p2/02:224-314`). FS-49; FS-24.
- **K-1212-09** The letter, part 4: the ninth of May (CANON?-flagged `p2/17:191`; Q167). "The ninth of May. I was at your dock at six because I always was, and the house was wrong before I had tied up. The kitchen light was off and the hall light was on ... I sat in the boat and knew, and I did not come up, and I have never told you that I sat there. You came out at ten past. ... You had your mother's chair pushed back from the table in your face. ... she pulled in every chair in that house every night of her life ... Your father had his coat on. You have never asked whether he was going out or had come in. I want you to know that I have thought about that coat every day since." (`p2/17:148-164`). Clay reads it as a girl remembering his worst morning from beside him; he does not catch a second reading and the narration hints at none (Q12.5 (a)). Must-not-know: that Lamar was in the room on May 9; that Lamar is ETA.
- **K-1212-10** The letter, part 5: the ring, and "I was wrong to tell you to wait". "The night before, they gave you the ring. Your mother took it off his neck at the table and closed your hand over it and said something I could not hear from the door. You have not worn it. Wear it. Do the clasp without thinking, and do not wait for a morning; I was wrong to tell you to wait." (`p2/17:166-170`; ECHO `p2/17:192`). Pays Ep 1 `04:127-132` ("you'll do the clasp without thinking"); Ep 9's "There." follows (`p2/08:126-169`). Written Dec 7, two days before he wears it. FS-03.
- **K-1212-11** The letter, part 6: "Read them in order". "You will find things in this house. Your parents kept things. Read them the way you read everything, Clay, in order, with the page where it fell, and do not improve them, and when you have read them you will know more about me than I have ever told you and less than you think." (`p2/17:172-176`). Clay obeys it to the letter in scene 3 ("because I promised a girl on a page I would", `p2/19:106-107`). FS-16.
- **K-1212-12** The letter, part 7: no apology; "Fight back ... Kill them all. Avenge them." "I am not going to say I am sorry, because you would hear it as a girl saying a thing, and it is not that." / "Here is the last of it, and it is the only order I will ever give you. Fight back. With everything you have, with everyone you have, with the house and the water and the boys at the oak and the girl who walks in her sleep. Fight back with everything. Kill them all. Avenge them." / *Lamar.* / *Saturday.* (`p2/17:178-189`). "The girl who walks in her sleep" is Rachel; the Ep 8 page has Rachel walking the night of Dec 7-8 (`p2/01:152-163`). FS-01.
- **K-1212-13** Clay reads it, observed. "I read it once. I read it again with my thumb over the last five lines. Then I turned it over ... nothing on the back, and I looked at the one word under her name." (`p2/17:195-204`). Rachel sees him look at it: "Rachel sees everything a person does with their hands."
- **K-1212-14** Rachel's arithmetic, heard. "She wrote you goodbye on Saturday ... The night my brother — ... The night Arcadia died. She wrote this on Saturday night, and pinned it in a wardrobe, and then she stayed four days. She took you round the whole lake on Monday with this in a wardrobe. She slept in this room with you *under* it. Twice." (`p2/17:213-218`). "Clay." / "I heard you." Rachel says "the night Arcadia died" and does not say who killed him; "twice" is Mon and Tue nights (K-1209-30; K-1210-34).
- **K-1212-15** He does not set it down, Clay's own. "You have watched me set two things down this week. I did not set this down. I could not. A man in a mountain had said a sentence ... and a boy on a street had said *them* ... and they were things men had *said*. This was a page. In her hand. With a day on it." He adds the day to the column: *Saturday. Wrote this. / Sunday. Gone before I woke. Back by dusk. / Monday. Nine places. There. / Tuesday. Eleven things. / Wednesday. Gone at a quarter to five.* (`p2/17:226-245`; K-1211-43). The two set down on Dec 11 are Juztin's sentence and Ron's *them* (K-1211-34). Not drawn: the line.
- **K-1212-16** *Held*, not lied to, Clay's own and Nov 2003. "I understood that I had spent the best day of my life being driven round a lake by a girl who had already written me this, and I did not feel what you would think. I did not feel lied to. I want that on the record even though it is not to my credit. I felt *held*. The way I had felt on Rabbit Island with the light climbing her ... and I knew what I was feeling was wrong, and I felt it." Flag: *Saturday.* "I have not drawn the line and I am telling you, for the second day running, that I am not drawing it, and that it is harder today than yesterday, and that I know what it means that I have to keep saying so." (`p2/17:247-262`; Rabbit Island: `p2/05:208`).
- **K-1212-17** "Who's *them*", Rachel and Clay. Rachel, reading it standing: "*Kill them all.* ... She means it. That's not a girl saying a thing either." / "Who's *them*, Clay." Clay: "I don't know. I don't know who *them* is." The reason he gave nothing: "a boy in a gutter had said the same word sixteen hours before with my hand inside him, and now a girl who had gone before light had written it as if it were a name, and I had been handed the word twice in a day and did not have the first idea what it was the name of." (`p2/17:266-288`). He does not tell Rachel what Ron said; the page does not say she knows it (K-1211-14; "sixteen hours" from a quarter past four on Dec 11 is about eight on Dec 12, which fits the reading "at eight", Q180 item 3). Rachel folds his fingers over the letter "the way my mother had folded my fingers over the ring": "Then that's the first thing. Not her. *Them.*" (`p2/17:290-295`).
- **K-1212-18** The letter against the ring, Clay's own. "I put the letter in my shirt, against the ring. It is where it has been every day since. ... a ring on his chest from his dead parents and a letter on top of it from the girl who watched him put the ring on, and both of them warm, and both of them from hands I had never once asked a second question of. Then I put the lamp back." (`p2/17:299-307`). The lamp: his own act (reopen #39). The girl who watched him put the ring on is the Dec 9 Suite (`p2/08:126-169`). FS-03; FS-50.
- **K-1212-19** The train is in, from Page (CANON?-flagged `p2/18:46`; Q168). Present: Clay, Rachel, Page. "The train came in. ... Three this morning. Tuxedo. In the dark. ... Forty men, or sixty. Nobody counted. The Board had the platform cleared and the lamps off and they came off it and onto the Board's launches and they were on the water before the Park was up. There's one at the foot of every dock on the Limerock that has a Board family on it. They don't check anything. They stand there." Clay looks: "at the foot of the Snyder dock across the water, a man in a long coat who was not Park and was not a Pinker, standing the way a post stands." (`p2/18:9-27`). He had not seen it arrive. FS-07.
- **K-1212-20** Sophie's prediction, complete, Clay's own (ECHO `p2/18:44`). He quotes her Dec 5 sentences (`20:231-232`) and says "the thing I had thought was finished went on without me and put the train in" (`p2/18:29-37`); "Every word of it was true by the following Thursday. I wrote that sentence in the Thursday entry a week ago and I did not know what I was writing. I am not adding to the flag. There is nothing left to add to it. It is complete." (`p2/18:39-42`). Against the page: the Board "reads no names" and "the schools stay open" in her sentence (Ep 5 `20:231-232`) while Dec 12 closes the school and reads five names (Q180 item 10). FS-26; FS-07. Ruling 46: oddness, not a reading.
- **K-1212-21** The Board's called a day, and Fisher, from Page (CANON?-flagged `p2/18:78`; Q169, Q171). "And the Board's called a day. ... No school. No Machine, no Poinsettias, no Board. Noon, at the school dock, they read the names. Everybody's to be on the water in front of it, in boats, with lights, in daylight. ... He wants you there." / "Who." / "Fisher. ... He's president as of six this morning. He went to the hospital at eight and told Fake himself. I thought you'd want to know somebody had." / "he had done it right, Page said, he had sat an hour, and Fake had asked him where his keys were." (`p2/18:50-72`). Ruling 6 made Mr. Wittle president and Fisher vice president; Mr. Wittle died Dec 11; Ep 17 later has "Mr. Fisher, the Board's vice president" (`p3/11:134`: Q180 item 11). Rulings 43/59 have Fake told on Dec 11 off the page: Q171.
- **K-1212-22** Clay and the hospital, the second day, Clay's own. "I had been going to go. ... I had the letter in my shirt and I had been going to go to the hospital first, before anything, before the names, and sit with Fake and say the thing I had not said the night before, and a Board vice president had done it for me at eight o'clock while I was reading a letter in a wardrobe, and in my head he was still in the dinner jacket he had worn on Saturday, because that is the last way I had seen him ..." "I did not go to the hospital on Thursday either. I am putting it in the column with Wednesday. Two days. ... the reasons were good both days, and I have stopped believing in good reasons." (`p2/18:63-77`). The ruling 83 clause is in. Ron is not named in the paragraph ("Fake and Ron in beds", `p2/18:126`); Ep 14 has Clay at both beds on the 14th (ruling 90).
- **K-1212-23** The school dock at noon, observed. Present: Clay, Rachel, the Board, eleven Pinkertons, the Pinkers, three hundred boats. "Boats. Three hundred, Rachel said; I made it fewer and did not argue ... tied off each other three and four deep across the whole width of the school water ... Lights on. In daylight." "this was what the Board was for, after all: not to find anyone, not to stop anything, but to tell a frightened town what to do with its hands." "Men in long coats on the school dock. Eleven. I counted. Not Pinkers; the Pinkers stood apart, in their own line, with Page at the end of it, and the two lines did not look at each other" (`p2/18:81-107`). Flag: *two lines of coats that do not look at each other.* "The Board's old hand and the Board's new one. I am going to leave it." FS-07; FS-33; FS-36.
- **K-1212-24** The Board on the dock and the gang in the boats, observed (ECHO `p2/18:114`). "Fisher in front, in the dinner jacket's daytime brother. Mr. Votolato at the right-hand end ... with his hands behind him. Eve Laswell beside Fisher with a sheet of paper. No Smith. No Wittle." The Fon Brun, second row, Rachel in the bow in her father's coat, Clay at the wheel, nobody in the stern; Matt alone in the Smith boat "bareheaded, with the coat Whitney had put on him still on"; Kennedy with her parents in the Votolato boat, "sling under her coat, hair in her mouth, looking at the dock and not at her father on it"; Dev "behind us in the cat; I heard the Mercury"; Whitney's parents "in a boat I did not know", the Zanaty boat tied to it, Mrs. Zanaty alone with bread under a cloth "for a dock that did not need bread"; "Pete not anywhere. Lamar not anywhere. Fake and Ron in beds." "Nobody asked. I have stopped noticing that nobody asks." (`p2/18:109-128`). Kennedy's hair here against `p2/20:39-41`: Q180 item 4.
- **K-1212-25** The names, observed and heard (CANON?-flagged `p2/18:162`; Q170). Eve Laswell reads: "Thomas McWaters." "Margaret Smith." "Whitney Taylor." "Stephen Wittle." "Samuel Lovato." The water did not move; Matt did not move; one sound from Whitney's mother, then Mrs. Zanaty's hand on the cloth; Fisher stood and Mr. Votolato "stood with his hands behind him ... his face did nothing" while his president's name was read; Kennedy looked at the dock: "I did not know then what I was looking at in either of them, and I am not going to tell you I did." (`p2/18:132-160`). Clay learns the given names Thomas (McWaters) and Margaret (Mrs. Smith) and Samuel (Lovato); "Stephen" is on the page already (`p2/14:80`; Ep 5 `17:283`).
- **K-1212-26** Samuel Lovato, Clay's own. "I had heard the name once, the night before, across an oak table from Evan Stone, *and Sam Lovato*, like we'd know ... a man had lived on this water my whole life and died on it the day before and I did not know what he looked like. Not a face. Not a dock. Not a suburb. A name read aloud over my head that I had not known belonged to anyone until it belonged to a dead man." Flag: "a space here the size of a man for whoever does." (`p2/18:164-181`; K-1211-18; Q156). He does not learn who Sam Lovato was. FS-04.
- **K-1212-27** Who is not read, Clay's own. "She did not read Arcadia. I noticed that, and Rachel noticed it ... I understood that Arcadia had been read on Saturday, by Fisher, in one word, and that the Board did not read a name twice. She did not read the four from November. I noticed that too." (`p2/18:183-188`). Ep 7 has Fisher say "This is unprecedented", not Arcadia's name (`28:234-235`): Q180 item 10. "The four from November" is Ep 5's four dead in a month (`17:241-269`).
- **K-1212-28** Fisher's words, and the turn, heard. "The Board has done this before. ... And it is done. There are men on the water now who are not ours and who answer to no one here, and they will stay until it is finished, and it will be finished. ... Go home before dark. Stay there. That is the whole of what the Board asks of you, and the Board has never asked it before." (`p2/18:190-199`). Sophie's *The old way is the only one anybody remembers how to do* (`20:184`): "I did not flag it ... because there was nothing left to verify, and because for the length of a breath on the school water I wanted her in the stern of the Fon Brun with the blanket around her so badly that I turned round to look, and the stern was empty ... I am not going to tell you what I think that was. ... I am recording that I turned round." (`p2/18:208-221`). Ruling 46's one touch for the scene. Sophie is not named in the scene ("a girl on a porch"). "Not ours and who answer to no one here" against Wittle's "those men are *ours* ... They answer to this table" (Ep 5 `17:200-203`): Q180 item 18. FS-26.
- **K-1212-29** Rachel on the way home, heard. "I'm going home tonight. ... You'll sleep. You did last night. You don't need me for that. ... I'm going to go and sit in my kitchen and read the letter again in my head, and then I'm going to come back tomorrow, and we're going to find out who *them* is. That's what I've got, Clay. Pete's gone and my brother's gone and I've got *them*." At the Snyder dock "the man in the coat looked at the Fon Brun and at her and at me and did not check anything." "Go through your parents' things. She said you'd find things. She wasn't a girl saying a thing about that either." (`p2/18:229-247`). FS-24; FS-38.
- **K-1212-30** The office, not entered since the ninth of May, Clay's own. "I had not been in my father's office since the ninth of May. ... A boy who counts rooms had a room in his own house he would not count. ... I had walked past that door four times a day for seven months the way I routed my eyes around the ring ... The letter asked me to. *You will find things in this house.*" He stands in the hall "at two", "harder than the door under Flat Rock. That one had opened for me. This one I had to open." (`p2/19:9-22`).
- **K-1212-31** The office rendered (CANON?-flagged `p2/19:42`; Q172). "My father's drafting table under the lake window, tilted, with a sheet still on it under the clips. His stool. The wall of flat drawers where the house's drawings live ... My mother's desk against the inside wall, smaller, with the drawer she kept the Board's envelopes in. Two chairs. The smell." "Paper, the good heavy paper he drew on. The oil he used on the drawer runners so they would not speak. And under it, seven months on ... *them*. I did not put anything to my nose. I did not need to. The room had been holding it for me." (`p2/19:26-40`). The Board's envelopes in the mother's drawer are the letter's envelope (K-1212-04). The nose beat is refused on purpose and said.
- **K-1212-32** The plan, and the wall, Clay's own. "The sheet on the drafting table was the house ... the drawing from the restoring ... The inside wall. The one my mother's desk stood against. ... On the drawing it was two feet thick. Nothing in this house is two feet thick but the outside stone. An inside wall is a hand's width of lath and plaster; I put my fist through one when I was nine." "it took me four minutes to see it" (`p2/19:44-60`). The sheet was "left under the clips on the ninth of May".
- **K-1212-33** The passage, observed (CANON?-flagged `p2/19:94`; Q172). He moves the desk ("it had never been heavy; she moved it to sweep"), pushes the green plaster, thinks of the freshmen on the second, "*somebody made it to be opened*" (Ep 2 `08:261`), stops pushing and "did what he would have done, which is look": the green trim "did not meet. A gap. The width of a pencil" at the corner nearest the drafting table; "a catch in it, a small iron thing"; "I pulled it the way you pull the pin on the dam [Ep 3 `10`], and a door the width of my shoulders that had been a wall swung in on runners he had oiled so they would not speak." "That is the kind of fucking investigator I am, Joel." (`p2/19:64-92`). The one cuss of the day is on himself.
- **K-1212-34** The room and the boxes, observed. "Narrow ... two feet less a hand ... as long as the office ... lit when I found the switch by one bulb my father had wired himself, and lined on both long sides, floor to ceiling, with shelves ... full ... of files." Boxes, "Grey, the kind the Board uses, labelled in his capitals along the spine": SNYDER, ZANATY, TAYLOR, SMITH, WITTLE, VOTOLATO, MART, FISHER, STONE, CANOVA, LEE, AURTHUR, LASWELL. "Every family on the dock. Every family at the oak. Every family at the mahogany table. In alphabetical order, Joel, which is how I knew it was his and not hers, because she filed by what mattered and he filed by the letter." (`p2/19:98-115`). The list as given is not alphabetical (Q180 item 13). Thirteen boxes; no box for the Brun house itself and none for ARTARE (K-1212-38).
- **K-1212-35** SNYDER, withheld (CANON?-flagged `p2/19:128`; Q173). "my parents had kept a file on Rachel's family since before Rachel was born. Deeds. Boats. Who married whom and when. Arcadia's birth, with a date, in my mother's hand. Rachel's sleepwalking, in my mother's hand, with a year beside it and the word *kitchen*. The year the parents — and I am stopping there, and I am putting the file back, and I am not telling you what my parents' file says about Rachel's, because Rachel has not read it and it is not mine to give you before it is hers." (`p2/19:117-126`). The file has something on the Snyder parents; Q15 (their fate) is untouched. FS-24; FS-38.
- **K-1212-36** TAYLOR: Whitney's one sheet, observed (CANON?-flagged `p2/19:151`; Q174; rulings 64, 83). "Every other box ... was years deep ... Whitney Taylor's family had its box like the others, deeds and boats and a marriage, and then Whitney's own folder inside it, and Whitney's folder had one sheet in it, and the sheet had her name at the top in my father's capitals and no date and nothing under the name." "I am recording that my father had started a page on Whitney Taylor and had written nothing on it, and that I put it back exactly where it was and shut the box and stood in a two-foot room and could not breathe for a while." Flag: *Whitney's sheet.* "Her name and nothing." (`p2/19:128-151`). The unknown-hand dated version is cut (ruling 83). Clay does not know why; Whitney's Godrick role is not on the page. **Leftover:** `p2/19:322` still has "A sheet for a dead girl with a date on it in a dead man's hand" (Q180 item 6). FS-43.
- **K-1212-37** VOTOLATO, not taken down, Clay's own. "I did not take down VOTOLATO. ... with Kennedy's hair in her mouth on the school water in my head, and I did not take it down, and I am going to tell you tonight why I wish I had." (`p2/19:154-157`). Again in scene 4: "I did not take the real one down off the shelf this afternoon" (`p2/20:204-208`). FS-06.
- **K-1212-38** No ARTARE, and where the folder is, Clay's own (ECHO `p2/19:177`; Q60). "There was no ARTARE. I looked. I went along the spines twice with my finger. A, and then AURTHUR, and then the box after it was CANOVA. ... Three years in this house with her name on a door upstairs and no box in the room where he kept everyone." "I knew where it was. It was in a manila folder with a grey rubber band around it in the back pocket of his school bag behind a chemistry book on the floor of my bedroom over the canal, where it had been since the fourth of December, unopened, because I had not been able to. It had not come out of this room. A boy of fifteen had put it in my hand at the Captive Mind, with the name on the tab in a hand I know and have never seen attached to a wrist, and I had put it in the bag myself ... and buckled it. I stood in his room and understood that the one name this house should have had on a shelf in alphabetical order, it did not have, and that the only copy I knew of had come to me from somebody else's hand." "I did not go upstairs and get it." Flag: *no ARTARE.* "Beside *the east room in five weeks*" (Ep 3 `12:85`). (`p2/19:159-182`). The father-carried-it inference is cut (reopen #39). The folder is on the floor of his own room, unopened, not fetched. FS-23; FS-16; FS-10.
- **K-1212-39** The ledgers, observed. "Ledgers, tall, bound in the green cloth the Board uses, twenty of them, and I opened one, and it was the lake. ... Every dock in Nevermere, by suburb, by canal, with the house and the family and the boats and the year the dock was built and the year the boat was bought, in two hands, his and hers, going back further than either of them had been alive, so that the first pages were in hands I did not know, copied, and the last pages were in hers, and the last entry in the last ledger was a boat bought in Flat Rock in the first week of May." "My parents had the lake in a room." Flag: *they kept the lake.* "Under *why this house*." (`p2/19:186-204`). FS-16.
- **K-1212-40** ROYAL, observed (CANON?-flagged `p2/19:231`; Q175). A box "on the top shelf, alone, not alphabetical, not labelled with a family. One word on the spine in his capitals. ROYAL." Before Thursday it was a joke the Park made about the Bruns, "the first house in Laurel Park, *the royal family*"; "my father had let them say it and never once said it himself, and I had thought that was modesty." Inside: "Papers in a hand I did not know, old, and a sheet on top in my mother's hand, newer, with a list of names on it that I knew and names that I did not, and a line at the top ... *Sworn to the girl. Until she is grown or until it is finished, whichever is first.*" "An organization. Not a family. Not a joke on a dock. ... the thing they were sworn to was a girl, on this water, who was not grown." (`p2/19:208-238`). The spine's beat 3: "Royal" is an order sworn to protect a young girl; he gets it half right (his parents' Godrick side is Dec 13, ruling 2). No name on the list is given. "Melancholia" is not in the room. FS-01; FS-16; FS-26.
- **K-1212-41** *The girl*, no name written, Clay's own (ruling 37). "I did not write a name under *the girl*. I had a name. I had had it since Saturday night, when a drunk said it on a walk and I caught it as a shape, and I had asked a second question about a girl on a porch on a Thursday and had got the form of an answer and not the answer ... I am not writing it down here either. Not because I do not have it. Because I do not know what kind of page this is, and until I do, she is a girl I have known for four years who lets the rest of us talk, and I am going to keep her that." Flag: "*the girl.* I have drawn a box around these two words and left the inside of the box empty. You will know when I fill it. I will tell you the day." (`p2/19:240-258`). Sophie is never named in the scene (rulings 37, 70). "I will tell you the day" is a promise for Dec 13 (the click). FS-26; FS-39.
- **K-1212-42** The man on the sheet, observed and Clay's own (CANON?-flagged `p2/19:300`; Q176). "One sheet. A man. No name. A description, in my father's hand, of a man seen on the water, and then a list ... of every place my father had looked for him and found nothing. No deed. No boat. No dock. No birth in any register the Board keeps. No school. No marriage. No death. Seen, by my father, three times, at a distance, and by my mother once, and a note beside her once in her hand ...: *he knew I had seen him, and he let me.*" "Dead-ends, all the way down the sheet, in his capitals, each one with a date, going back years." Clay's two theories, written "on the back of his sheet": first, *Hark* (Pete's Dec 1 legend; the stranger saying the name to the water; a man "who built this water and could not leave it"); second, "that a man who does not exist on paper and has been on this water longer than the records is the man that *them* answers to ... that the thing Ron was with and the thing Lamar wrote in capitals had a man at the top of it, and that my father had been looking for the man, and had not found him, and was dead." "believed on the twelfth and for some days after". "I am not going to tell you tonight what I think of it now. You will see." (`p2/19:262-306`). Right on the first, wrong on the second (writer-side; the ETA is never named). "Lamar wrote in capitals": the letter is not in capitals (Q180 item 14). FS-05.
- **K-1212-43** The box carried out; the inventory at four, Clay's own. "I put the sheet back where it was. I did not put the ROYAL box back. I carried it out and set it on the drafting table under the lamp ... turned off his bulb and swung his wall shut on his oiled runners, and moved my mother's desk back against it". On his father's stool: "A letter in my shirt with a day on it. A column with the day at the top. A lake in twenty ledgers. A family of boxes with one box missing and a folder upstairs I had not opened in its place. A sheet for a dead girl with a date on it in a dead man's hand. A man on a page who did not exist. And a word. *Royal.*" (`p2/19:310-325`). Nobody has been told of the room; Rachel's "Go through your parents' things" sent him.
- **K-1212-44** Kennedy comes to Clay, observed. "Kennedy came at dusk, alone, in the Votolato boat, with one arm, and tied up at my dock with her teeth. ... Eleven stitches and the sleeve pinned, a boat her father did not know she had taken, up the Limerock past a Pinkerton at every Board dock on the one day the Board had asked the lake to be home before dark ... 'I need you to find something out.' ... 'I don't want to be in your house for this.' ... 'I don't want to be anywhere with a chair in it.'" (`p2/20:9-33`). Her hair goes in her mouth "first": "I had not seen it there since Sunday night" (`p2/20:37-41`; against `p2/18:118`: Q180 item 4). FS-06.
- **K-1212-45** Kennedy's account, from Kennedy (CANON?-flagged `p2/20:83`; Q177). "Tuesday night. After the hospital. He took me home and my mother put me in the bed and he said he was going to the Board. He didn't go to the Board. I know what the Board's launch sounds like and I know what ours does. He took ours. He was gone four hours. He came in at two and he'd been on the water, Clay, I could smell it on him from the top of the stairs, that cold smell the lake has at night, and he went in the office and shut the door." In the morning "He said the Board. He looked at me and said it. ... My father has never once looked at me while he told me a thing." Clay: "That's not evidence, Kennedy." / "No. ... This is." (`p2/20:45-62`).
- **K-1212-46** The ticket and the key, observed and heard. "A square of card. Stiff, cream, with a printer's border. A clothier's ticket, the kind you get when you leave a coat to be altered, with the shop's name at the top in script and a number, and under the number a date and a time written in by hand. The shop was in Flat Rock Village. The date was the tenth. The time was a quarter past eleven at night." Kennedy: "Nobody leaves a coat at eleven at night ... It was in his coat. The one he had on. I went through his pockets at six this morning while he was on the dock with the Pinkerton, and I'm not sorry". Clay: "I put it to my nose once, because it is what I do and because I wanted to know, and it was cedar, the smell a good clothier's gives a coat, and under it, faint, the cold lake smell she had meant, which a card does not pick up from a coat unless the coat has been out in it a long time." The key: "a key on his ring for a boat we don't have. Brass. Not ours, not the Board's. ... It wasn't there in the summer." (`p2/20:64-88`). The shop is unnamed on the page; whether Kennedy keeps the ticket is not stated (sheet open question 9). FS-06.
- **K-1212-47** "Someone on you", Clay's own and heard (CANON?-flagged `p2/20:118`; Q178). "I am going to have someone on you. From tonight." / "On *him*." / "On you." "You went through your father's coat this morning and took a boat he didn't know you'd taken up a river full of men who answer to no one here, with one arm, to tell the President of the Machine your father lied to you. If he is what you think he is, then you are the one on this water who knows it, and you are a sophomore with eleven stitches, and I am not losing —" "I heard Rachel's sentence coming out of me and I let it, because it was the right one. 'I am not losing one more person on this water. There'll be a boy on you. You won't see him. That's not a thing I'm asking.' ... 'Neko.' Billy and Dash were on the Pete work with Huron. Neko was the one who could sit in a boat for six hours and not be a shape." "'Fine,' Kennedy said. It was the first time anyone had said *fine* to me that week who meant it." (`p2/20:92-121`). The two things Clay does are the guard and the scout; Kennedy's "And the second thing" is the scout.
- **K-1212-48** The scout, observed (no CANON? flag of its own; the sheet's flag 12 requires it not confirm). "The shape of nothing happening." The Fon Brun "with the running light on because the Board had said *with lights* and because every Pinkerton on every dock would have stopped a dark boat"; Kennedy in the stern under his coat, hood up; Page behind "not asked, not refused"; the Votolato dock "at six", "His boat in the slip; the kitchen lit; the Pinkerton at the foot"; "We tied up in the dark on the far side of the canal under a willow and sat. Forty minutes." At a quarter to seven "his kitchen light went off and his dock light came on and Mr. Votolato came down his own dock in a coat and got into his boat ... turned up the Limerock, north, toward the school water." "He went to Vestavia ... the Board's landing beside the school ... he went in by the side door, and the lamps were lit in the room with the wall inlaid in the table, and he was in there two hours with Fisher and the others ... at a quarter to nine he came out, and got into his boat, and went home" (`p2/20:127-174`). "He had gone to the Board. On the one night I followed him, Mr. Votolato went exactly where he had told his daughter he was going on the night he had not." Clay is on the water after dark, which Lamar's letter and Fisher's order both ask him not to be (Q180 item 12); the boat accounting is Q180 item 5.
- **K-1212-49** "Probably the true one", heard. "That doesn't mean anything." / "No." / "He knew. He saw the boat gone and he knew I'd —" / "Maybe." / "Or it's a Thursday and he went to the Board because the Board's president is dead and that's where a Board man goes." Her hair went in. "I hate that one." / "Because it's probably the true one." / "Probably." He puts her off at her dock with his coat on her; "the kitchen door opened before she reached it, and her father stood in the light of it, and looked past her at the Fon Brun on the water, and at me, and did not check anything, and shut the door." Flag: *he looked at the boat, not at her.* (`p2/20:176-208`). Nothing is confirmed (Votolato is revealed Dec 17). FS-06.
- **K-1212-50** Why Clay did not tell Kennedy of the room, Clay's own. "the room had a box with her name on it. VOTOLATO, in my father's capitals, years deep, between TAYLOR and WITTLE, and I had stood in front of it at three in the afternoon and not taken it down ... I was not ready for a Votolato to be the first person on this water I opened that room to. ... It is a coward's reason and I am giving it to you as one. I will open the box tomorrow. I am writing that so that you can hold me to it." (`p2/20:212-226`). Kennedy knows nothing of the room.
- **K-1212-51** Two men nobody sees, Clay's own (Q12.6 (b); Q179). Eleven p.m., the office, on his father's stool with the ROYAL box on the drafting table under the lamp "and I did not open it again": "A card at the Board's table with a place and no chair, since before the Board was the Board. *Mr. Panorama.* ... A girl on a porch had said that to me a week ago and had looked at the lake when I asked her if *she* did. And a sheet in my father's hand about a man who did not exist on paper and had been seen, and had let himself be seen ... I am not saying they are the same. I did not think so on Thursday night and I am not telling you tonight. I am saying I sat with two things that had the same shape, a man nobody sees ... and that at eleven o'clock on the twelfth I was done with that. I was going to ask." The Pinker "whose oldest had come down a quarter mile of corridor to tell me what they saw, and had said *Yes sir* to a boy" (Juztin; reopen #39, ruling 59): "I was going to ask him where Mr. Panorama was. I did not know what I would ask Mr. Panorama when I found him." Flag: "*Mr. Panorama.* I have had the card on the page since the fifth. I am turning it face up." (`p2/20:230-276`; Ep 5 `17:338-365`, `20:100-148`). FS-25.
- **K-1212-52** The day and the sign-off, Nov 2003 audience. "A girl asleep on her feet at a fork. A letter pinned where nothing of hers had ever been, with a day at the bottom. A train in the dark, as promised. Three hundred boats with their lights on at noon and a name read over them I had not known belonged to anyone. A wall two feet thick on a drawing I had seen a hundred times. My parents' lake, in ledgers. A box that said ROYAL. A sheet with a man on it. A card with a quarter past eleven on it in a coat. A father who went exactly where he said. A boy put on a girl. And a card at a table, turned face up." "I slept in my own bed with the letter and the ring on my chest, and nobody's hand on my wrist, and I did not sleep well, and I am glad of that, Joel. It is the first thing all week I have been glad of that I should be. Friday I am going to find Mr. Panorama." (`p2/20:280-299`). FS-25.

**Fri Dec 13 (Ep 13)**

Paths are `manuscript/part-2-death-of-the-first-crusade/`, cited `p2/NN:lines` (`p2/21` to `p2/24`); Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #40 reopen (ruling 76); the sheet is `ledgers/episodes/s2e06-dec-13.md` (its summary lines for scene 21 "six Pinkers", scene 23 "a man who saw it" and the boathouse clause, and scene 24 line One's "what he knows of her" are the pre-reopen text; the prose is the record). "Nov 2003" marks what Clay says he sees now and did not see on the day. On the page: Clay all day; Rachel (to the telling); Hark, Juztin, Page and four more Pinkers (the cove); Kennedy (seen on the Votolato dock; in the kitchen from three); Sophie (from the grey boat on); Huron and Lamar (scene 3); the grey man (scene 2); the four men in no coats (scene 3); the partner, silent (scene 4); Neko (a shape on the dock and in the kitchen). Pete, Fake, Ron, Matt, Mr. Votolato, Dev, Evan and the Machine are not on the page; Arcadia, Whitney and the dead are mentioned. Clay learns nothing here about Melancholia, the ark, the catastrophe, who he is, Andrew's name, the ring's role, the Bruns' killers, Votolato, who took Pete, or that Lamar lives; "dead" is what his page holds (ruling 4; 13-C (A)).

- **K-1213-00** (prior state shown on the page). Clay: the end of Ep 12 holds: the letter "under it against the ring" (`p2/21:35-36`; Ep 12 `p2/17:299-301`); Rachel returns "at seven, as she said she would", in her father's coat (`p2/21:25-26`; Ep 12 `p2/18:237-238`, `p2/18:115`); Page on the dock (`p2/21:33-43`; Ep 12 `p2/20:230-231`); Kennedy at her dock with her arm and a Pinkerton at its foot (`p2/21:71-74`; Ep 12 `p2/20:194-200`); Neko on her (`p2/23:27-28`; Ep 12 `p2/20:114-116`); the question for Mr. Panorama "to ask Juztin where he is" (`p2/21:28-39`; Ep 12 `p2/20:262-273`); the card "turned face up" (Ep 12 `p2/20:275-276`) and the two theories about the man on the sheet standing (Ep 12 `p2/19:282-303`). **Match**, with four seams: (1) Ep 12 ends with Clay's coat on Kennedy at her dock "still on her" (`p2/20:194-196`); Ep 13 has him "in my coat" going down to Page (`p2/21:35`), "my phone in my coat" (`p2/21:273`) and the coat "on the back of my father's chair where Rachel had put it on Wednesday night" (`p2/24:227-228`): the coat is back with no return on the page (Q183 item 1; Q180 item 16). (2) The VOTOLATO box, "I will open the box tomorrow" (`p2/20:225`), is not mentioned on Dec 13 (the sheet's open question 12; ruling 77: stays a plant for Dec 17). (3) "I wrote it on the back of [the sheet] at a drafting table at midnight and put it on a shelf behind a wall" (`p2/21:183-185`) against Ep 12 `p2/19:282-303` (written in the room, the sheet put back at four before the eleven p.m. stool): Q183 item 3. (4) "I let your father see me four times ... eleven years" (`p2/21:189-192`) against Ep 12's sheet, three by the father and one by the mother, "going back years" (`p2/19:267-280`): Q184. The ROYAL box's place is not mentioned Dec 13 (on the drafting table by default).
- **K-1213-01** The frame, Nov 2003 audience. "Friday, December 13, 2002." (`p2/21:7`); "This is the middle of the book. I have counted the pages on both sides of this one ... Everything before it I have given you as a boy who did not know. Everything after it I am going to have to give you as a boy who did" (`p2/21:11-17`); "I have been putting this entry off for three nights" (`p2/21:15-17`); "I have tried this one eleven ways and I am giving you the twelfth" (`p2/23:11`); the sign-off "you are on the other side of the middle now, and so am I. Turn the page." (`p2/24:289-293`). Vantage lines only; none states a solution. "I have asked since" (`p2/23:232`; `p2/24:28`) puts the asking after December; the answers are withheld.
- **K-1213-02** Rachel at seven, observed and heard. "Rachel came at seven, as she said she would, in her father's coat, and put the kettle on in my kitchen without asking, and said, 'Well?'" / "I'm going to ask the Pinkers where Mr. Panorama is." "She did not laugh. I want that on the page." / "Page's on the dock." (`p2/21:25-33`). Clay tells Rachel his plan; she does not question it. Rachel knows the name Mr. Panorama (the card; she was at the Mourning, not at the Board's table: not on the page how).
- **K-1213-03** Page and the answer, heard. "I want to see Mr. Panorama. Tell Juztin." / "He knows. He's been waiting since Wednesday." (`p2/21:39-43`). "Page looked at me the way she looks at a way in." The Pinkers hold the ask as already known; "since Wednesday" is the Pinkers' reading of Clay's day (Dec 11), not stated. Nov 2003: nothing.
- **K-1213-04** Juztin comes, heard. "Juztin came at nine in the launch with no light, alone, and did not tie up ... 'Bring your own boat. You'll want it after,' and I did not ask what after was" (`p2/21:47-52`). Rachel gets in beside him "without being asked, and Juztin looked at her and did not say no". Forward hint, S1 (the sheet's list).
- **K-1213-05** The way to the head of the cove, observed. "Up the Limerock. Left at the mouth, north along the inside of the wall, with the thaw gone off it now and the stone dry and grey" (`p2/21:54-56`); "I knew where we were going inside a minute and did not believe it." Panorama Cove: "Kennedy lives on it. Matt's boat has waited at her dock a hundred nights ... a long cove on the north side of the Park with a dozen docks along the near shore and the far shore nothing, pine to the water, and at the head of it, where the cove narrows and turns and you cannot see from any dock, there is a place nobody goes ... the same reason nobody lifts the card off the Board's table ... You do not go to the head of Panorama Cove. Nobody tells you not to." (`p2/21:59-69`; CANON?-flagged `p2/21:70`; Q185).
- **K-1213-06** Kennedy sees them pass, observed. "We passed the Votolato dock. Kennedy was on it, with her arm, with a Pinkerton at the foot of it and her father's boat in the slip, and she saw the Fon Brun go by behind a Pinker launch toward the head of the cove and her hair came out of her mouth and she did not wave." Flag: "she was on my dock by three and I want you to know she saw where we went" (`p2/21:71-78`). Mr. Votolato is not on the page; his boat is in the slip (Ep 12 `p2/20:138`). "Behind a Pinker launch": Juztin's launch ahead with the Fon Brun astern (`p2/21:47-57`).
- **K-1213-07** The house, observed, "Once, Joel, and badly" (CANON?-flagged `p2/21:95`; Q186). "Stone. Not our stone; older, darker, the grey-black of the Step and the Cup, set without mortar that I could see, two storeys with a roof of slate gone green, standing back from the water at the head of the cove in the pine with a dock in front of it that was not a dock the way mine is a dock. One stone slab. A ring in it. The same ring as the one under the leaning pine below her window, iron, worn smooth. I had seen two of them now and I knew whose hand had set them before I had tied to it, and I tied to it." (`p2/21:82-93`). The ring "the Step, the Cup" stone is FS-12; "I knew whose hand had set them before I had tied to it" is Nov-2003 Clay's: whose hand is not said (FS-12; the iron rings are the Step's, the Cup's and the door's iron, Ep 1 and Ep 11).
- **K-1213-08** Five Pinkers on the slab, observed. "All of them. I had thought *the Pinkers* for seventeen years and I had meant a family the way you mean a weather, and here was the weather standing on a stone in a row: Juztin, and three men I knew by shape and had never had a name for, who I am going to call by the names Page gave me afterward, Willason and Roytoy and Tinanthony, and Page herself, who had come up behind us in a boat I had not heard. Five Pinkers on a stone, with their coats open, not looking at us. Looking at the house." (`p2/21:97-106`). The five names are canon (`bible/factions.md:286-293`); the mother is cut (ruling 76; reopen #40). Nov 2003: Page gave Clay the three men's names "afterward".
- **K-1213-09** Hark given once, observed. "Old the way the stone was old. Not frail. A man who had been tall and had decided at some point to be less so. White hair cut short. A face that had been in weather for a very long time and had stopped remarking on it. Grey clothes, good, plain, of no year. Hands folded." "He looked at me the way the old woman at Mondamin had looked at the water." "Clay Brun." / "Sir." (`p2/21:108-129`). "The voice was careful. Patient. A little tired, the way a thing is tired that has been going a long time and has further to go." Clay does not say "Hark" yet.
- **K-1213-10** The safe question, heard and withheld (Q13.1 (b); CANON?-flagged `p2/21:155`; Q187). "Your father asked me a question once. On the water, from his boat to mine, the second time he saw me. He thought it was a question. It was not. It was a thing he had been taught to say to a man he was not sure of, and he said it well." Hark "said it"; Clay will not write it: "It is my parents'. My mother taught it to me in the kitchen when I was seven ... and my father made me say it back to him on the dock until I had it, and they never once told me what it was for ... an old man in a door ... said the first half of it to me in my mother's words, and I said the second half back in my father's ... It is the one thing of theirs I have that nobody else has read." (`p2/21:131-153`). "I answered him." (`p2/21:155`). Clay learns: the question is real, Hark has the first half, Clay has the second; what it is for is not said.
- **K-1213-11** The laugh, observed. "And the Pinkers laughed ... Five of them, on a stone, in a row, with their coats open, laughing. Not at me. I knew that even then. The way men laugh at a thing they have bet on and won. Juztin put his head back. Page put her hand over her mouth." Hark: "They knew. They have known since before you were born. They wanted to see what you would do ... You did what your father did. You said it as if you meant it and you did not know what it meant. Come inside." (`p2/21:155-168`). Clay learns the Pinkers have known the question since before he was born; "the Pinkers' tie to Hark" is now shown (not explained).
- **K-1213-12** The room in one line, observed. "Books to the ceiling. A fire. Paper. The smell of a place where paper has been kept warm for a very long time: woodsmoke and old paper and under them something I did not have on Friday and have now, and will give you tonight, at the end." (`p2/21:172-176`). The nose beat is deferred and paid at one a.m. (K-1213-54). He did not sit; Rachel stood in the door "with her arms crossed" and the Pinkers did not come in (`p2/21:178-179`).
- **K-1213-13** "You came to ask me about a sheet of paper", heard. Clay: "I had not told anyone about the sheet. Not Rachel. Not Kennedy. I had written on the back of it at a drafting table at midnight and put it on a shelf behind a wall and shut the wall." / "How do you know about the sheet." / "Because I let your father see me four times, and he wrote it down each time, and he was a man who wrote things down ... He looked for me for eleven years, Clay. He had every boat on this lake in a book and he could not find one man, and it troubled him, and I let it, because a man who is troubled by a thing looks after it. He looked after you." (`p2/21:181-194`). Clay learns Hark let the parents see him on purpose (Ep 12's "he let me") and that his father looked after Clay for a reason; Hark does not say why. Q184 (four; eleven); Q183 item 3 (midnight).
- **K-1213-14** "I am the card on the table", heard. "You're Mr. Panorama." / "I am the card on the table. Yes." / "And you're the man on the sheet." / "Yes." "I had put them side by side on a stool at eleven o'clock the night before and had not drawn the line, and the line drew itself in a room full of books before I had my coat off. I am recording that I did not feel clever. I felt the way you feel when a stair is not where your foot thought it was." (`p2/21:196-208`; Ep 12 `p2/20:257-258`). Clay learns: Mr. Panorama is the man on his father's sheet (his Ep 12 first theory right; the second, that Hark leads *them*, is corrected by implication at K-1213-45).
- **K-1213-15** "They call him Hark", heard. "There's a name. In a legend. Pete tells it at fires." / "I know the legend." / "They call him Hark." The old man's face moves "for the first time ... a man hearing a boy say a word the boy's father had never once said to his face." / "They do. We can have a beer sometime about why." (ECHO `p2/21:224`; `02:166-167`). "I have not been able to hear Pete's legend since without hearing it in this voice." (`p2/21:210-227`). Clay learns: Mr. Panorama = Hark (the legend's man, Ep 1). FS-05; FS-25. Hark does not say he is five thousand years old here; that is K-1213-47.
- **K-1213-16** What Hark knows of the box, heard. "Your father's room has a box in it ... The box says Royal. You have read it. There is a line on a sheet in your mother's hand, and the line says *sworn to the girl*, and you have stood in a two-foot room with it in your hands and not written her name, and that is to your credit, and it is over." (`p2/21:233-238`). Hark has the room, the box and what Clay did in it (Ep 12 `p2/19:222-258`). Clay does not ask how; "I had stopped being surprised by that around *two*" (`p2/24:134-135`). Whether Hark has a source (Sophie, the Pinkers, the partner) is not on the page.
- **K-1213-17** The girl is Sophie Laswell, heard (CANON?-flagged `p2/21:247`; Q188; ruling 37; FS-66). "The girl is Sophie Laswell. You have known her four years. You climbed to her window eight nights ago. She is the thing on this water that every one of the dead died near, and she is the thing *they* are here for, and she has known it every day of her life, and she has sat in the back of every room you were in and let you talk. Protect her. At all costs. I am not going to tell you what that means yet. You are going to find out this afternoon." (`p2/21:238-245`). Clay learns: the girl in the box is Sophie; "every one of the dead died near" her; she is what *they* want; she has always known. He does not learn what she is, where she is from, or why (ruling 2; 13-B (A)). "This afternoon": Hark states it forward; it is Sophie's taking (K-1213-20), which Hark had foreseen or arranged (Q199 item 6).
- **K-1213-18** The inside of the box, Clay's own. "Here is the inside of the box, Joel, and it is a girl in a grey sweater who passed me a thing on a porch without looking and said *ask me something else*, and I did." "She didn't tell me." / "No. She will. Not today." Flag: *she will. Not today.* "The column with no name on it has a name now ... and I am not writing it on the column tonight either." (`p2/21:249-267`; Ep 12 `p2/19:240-258`). Clay's "I will tell you the day" (`p2/19:257-258`) is paid here: the name Sophie is in his own voice from this scene (the heading at `p2/22:177`).
- **K-1213-19** The call, observed. "'Call her,' he said. I had my phone in my coat ... because you did not call Sophie; Sophie cancelled you by text and you climbed. I called her ... I listened to it ring. It rang. It rang. It rang out at her end, Joel, and the old man unfolded his hands." (`p2/21:271-287`). Clay learns only that she does not answer. Hark's unfolded hands are the cue; the page does not say Hark knew she was taken (Q199 item 6).
- **K-1213-20** The boat leaving the step, observed. "The Fon Brun, Juztin aboard, Rachel in the stern. The Pinkers' launch ahead with four in it. Page behind in hers." Out of the cove, south along the inside of the wall; "Juztin did not tell me where. He did not need to. There is one hill in Laurel Park with a maroon window in it." South Cove, "the Snyder dock with its Pinkerton", "the leaning pine, the last tree before the rock, and under it the step and the ring. A boat was leaving the step." "Long. Low. Grey, the grey the Board's launches are, so that for one breath I thought it *was* the Board's, and then I saw that it had no name on it and no flag and that the three men in it were not in long coats" (`p2/22:16-47`). "A shape in the bottom of the boat between them that was not a man ... Juztin saw it when I saw it. He did not say *Sophie*. He said, 'Go,' and I went." (`p2/22:49-53`). Clay learns, by sight: Sophie is in the grey boat. The taking itself is never seen.
- **K-1213-21** The Fon Brun can run, Clay's own (ECHO `p2/22:68`). "It can run flat out ... with its lower hull flooded so that it sits down in the water and does not pound, and it can turn inside its own length at speed, and none of that is what it was built for. It was built so that a boy could get home quiet ... my father's quiet boat caught a boat built to run inside four minutes, and ... I do not know what that says about my father, and ... I have put it in the column." (`p2/22:57-67`). Forward hint, S2. The Fon Brun's flooded hull is Ep 8's (`p2/01`) and Ep 2's (`05`); the speed is new.
- **K-1213-22** Flat Rock at thirty knots, observed. "Down the Limerock with the willows going over. The mouth. The gap in the wall where the Limerock goes out ... And then we were out of Laurel Park and the water changed." "Granite. Everything. The canals are cut, not dug, and they turn where the stone made them turn ... a man in the door with a mop who did not have time to be surprised ... I did not know Flat Rock's canals ... Juztin, at my shoulder, was saying the turns a half-second before the boat ahead made them. *Left. Right. Left here.* He knew the way. Of course he knew the way. I have told you about the Pinkers and the way down." (`p2/22:69-114`). The last sentence leans on a plant line cut at Ep 11 (ruling 59): Q183 item 4.
- **K-1213-23** The stop below the Fairway, observed. "I stopped it at the bend below the Fairway. I did not decide to ... I put her bow across its bow the way you put a hand across a door, and the grey boat hit us. Not hard." Rachel down and up; "Juztin was already over the side." A man in the water "not swimming"; a man at the wheel "with his hands up"; "A fourth man. I had counted three ... the fourth had the third by the hair from behind with a forearm across his throat, and the third was not fighting, had stopped fighting, and the fourth man let him go and he went down into the bottom of the boat the way a coat slides off a chair, and the fourth man looked up at me." (`p2/22:118-145`). Clay learns: a fourth man killed one of the three (the "dead man in the next boat", `p2/22:211`). Forward hint, S2: the stop below the Fairway (Dec 20).
- **K-1213-24** The face, given once and withheld (CANON?-flagged `p2/22:173`; Q189). "A man of no age. Grey, like the boat; grey coat, grey hair under a grey cap pulled down, a face that could have been fifty and could have been seventy and had been arranged, I thought even then, to be neither. Not tall. Nothing you would see twice. A face you would forget on a dock and I have not forgotten it, Joel, I have it, every line, and I am not going to describe it further than that, because I have learned since what it costs the man to be seen and I am not going to spend it for him on a page." (`p2/22:149-162`). Nov 2003: "I have learned since what it costs the man to be seen." The page does not say who the grey man is at this point.
- **K-1213-25** "Take her. Go home. Don't stop.", heard. "He looked at me for the length of a breath. Then he reached down ... and lifted the shape that was not a man and held it out to me across the gap between the boats, the way you hand a thing across water, and said: 'Take her. Go home. Don't stop.'" (`p2/22:164-171`). Clay learns: the grey man rescues, and tells him to go home. The words are canon-adjacent drafter's words (flag 5; `bible/factions.md:140-144`).
- **K-1213-26** Sophie handed across, observed. "Her hands tied in front of her with cord, her mouth taped, her grey sweater, her hair over her face, her weight. I took her weight across the water and she came into the Fon Brun against my chest and I got her down onto the deck in the stern beside Rachel, and when I looked up the grey man was not in the grey boat." "He was not in the water that I could see. He was not on the barge. Juztin was in the grey boat with the man with his hands up and the man in the bottom and did not look round for him, and I understood that Juztin was not going to look round for him, and I did not ask why." Flag: *the fourth man.* "Nobody counted him onto the boat and nobody saw him off it ... I am going to come back to it tonight." (`p2/22:177-193`). Clay learns: Juztin does not look for the grey man; the Pinkers know something about him they do not say (K-1213-54).
- **K-1213-27** The cord, the knife, the tape, observed. "I cut her hands free. My father's knife, the one that lives in the Fon Brun's cabin for line. The cord was good cord, boat cord, and I cut it the way you cut a line under load, away from the hands ... she brought them up and took the tape off her own mouth, slowly, the way she does everything, as if the tape had been put there for her and she was taking it off because the time for it was over." (`p2/22:197-204`). Physical: cord-marks "going red on the wrists" (`p2/22:238`), "dark" by the front room (`p2/23:36`).
- **K-1213-28** The long look and "Ask me something else", heard (reopen #40, ruling 46). "The long look. The one from the sill, the one from the porch ... Not fear. Not relief. That is what was in it. A girl who had just been cut loose in a boat with a dead man beside it ... with neither of the two things in her face that should have been there, and I could not read what was there instead, and I am not going to pretend on this page that I could." "You came," Sophie said. / "Yes." / "He said you would." / "Who." She did not answer. "Ask me something else." "I did not. For the first time, I did not ... this is the one thing on the thirteenth I did right, and that I did not know it then." (`p2/22:206-240`). Clay learns: Sophie knows someone who said he would come; he does not ask. Ruling 46 held: oddness, not foreknowledge.
- **K-1213-29** Rachel's line, heard. "Rachel, beside her, uncrossed her arms and put her coat over Sophie's shoulders. 'Take us home, Clay,' Rachel said. 'She said don't stop.'" "I took us home." (`p2/22:242-247`). "She said" is the grey man's line; Rachel did not hear Sophie say it: a pronoun slip (Q183 item 7; review #48 note 5).
- **K-1213-30** The catch: *right*, Clay's own, Nov 2003 voice (ruling 46). "Her weight. Across the water ... I have carried Rachel Snyder on a boathouse floor and I have carried Whitney Taylor's thermoses off her fingers and I had never carried Sophie Laswell anywhere, in four years ... I had her whole weight for the length of a breath ... the only thing I have is that it was *right*, the way a word is right, the way a line is right when the stone sits true, and that I have no business writing that about a girl on the day I am about to give you, and I have written it, and I am leaving it." Flag: *right.* "I am leaving it with the other one from the corridor, the one I called *wanted*." (`p2/22:251-268`; Ep 10 `p2/11:195-203`). Second of three catches (K-1213-53).
- **K-1213-31** My house, three p.m., observed. "Rachel took Sophie up the bank with her coat on her. Page was on the dock already; she had got there before us, I do not know how, and she stood at the top of the bank and looked at Sophie coming up it and her face did a thing I had never seen a Pinker's face do, and then it stopped doing it. Kennedy was in my kitchen." (`p2/23:17-25`). Neko on the dock behind her "looking at the water as if he had happened to be passing, which is what Neko is for"; she had seen the boats at nine, put her coat on and "told her father she was going to Rachel's" (`p2/23:27-32`; Ep 12 `p2/20:92-120`). Clay does not ask how long she sat there.
- **K-1213-32** The front room held, observed. "The fire I had not lit in a week, lit. Sophie on my mother's couch with Rachel's coat still on her and a blanket over that, with her hands in her lap and the cord-marks going from red to dark, saying nothing, looking at the fire. Rachel on the arm of the couch with her arms crossed. Kennedy in my father's chair with her hair in her mouth. Page in the door to the hall where she could see the kitchen and the stairs and the front door at once. Me standing. The Pinkers on the dock. Juztin gone back to the cove for the old man; he had said *he'll come*" (`p2/23:34-42`). "the thing to say was *who were they* and the one person who knew was looking at the fire" (`p2/23:46-47`). "About forty minutes."
- **K-1213-33** Huron's news, heard (CANON?-flagged `p2/23:74`; Q190; rulings 74, 76, 1). "He came up the bank running ... 'Lamar's in danger.' ... 'She's — Clay, I've been looking for Pete for three days and I came in past the school dock this morning and the Pinkers were saying it. Out loud. On the dock, to anybody with a boat. They're saying she's —' He stopped ... 'She killed Arcadia. They say they saw it. I'm sorry. She killed him, and they're saying so where the whole school can hear, and they're —'" (`p2/23:56-73`). Clay learns from Huron: the Pinkers are saying it publicly; no eyewitness is named, no place for Lamar on Dec 11-12 (ruling 1). Huron found nothing on Pete (not said).
- **K-1213-34** "I had heard the sentence before", Clay's own. "Thirty-six hours before, under a mountain, from a man in boots, and I had put it where I keep the papers. I had heard a boy in a gutter say *them* and I had put it beside the sentence. I had read a letter with a Saturday at the bottom of it and had put the Saturday at the top of a column and not drawn the line under it. I had set a thing down three times in three days, Joel, and here it was a fourth time ... You can set a thing down. You cannot keep it there. That is the fucking cost of it. It gets up, and it walks in." (`p2/23:75-88`; Ep 11 `p2/15:237-333`; `p2/14:122-123`; Ep 12 `p2/17:187-189`). The cuss is for the setting-down. Q183 item 5 ("thirty-six").
- **K-1213-35** Lamar through the front door, observed. "The front door of my house, which nobody uses, which opens onto the path and the pine and not the lake, and which she had never once in three years come through, because she came by water ... Lamar came through the front door. Huron stopped talking. Page's hand went inside her coat and stayed there. Kennedy's hair came out of her mouth. Rachel stood up off the arm of the couch. Sophie did not move ... her face did nothing, and Lamar looked at her once, the length of a breath, and I did not know then what passed and I know now that something did, and I am not going to tell you what I think it was. Then Lamar looked at me." (`p2/23:98-117`). Nov 2003: "I know now that something did."
- **K-1213-36** The confession, heard (CANON?-flagged `p2/23:160`; Q191; Q13.4 (a); rulings 1, 4, 62, 76). "'Clay.' / 'Lamar.' / 'I killed him. Arcadia. He saw me go into a house and come out of it and he was going to tell you, and I could not have you told by him.' She said it the way she had said *there*. A thing done, said by the one who had done it. 'I am what they are. I have been theirs since before the dam. I was sent here. I was not sent for you.' / 'Lamar —' / 'I can't live with it.' Flat. Not frightened. 'I can't live with you knowing it, and now you know it, and so.'" (`p2/23:121-138`; ECHO `p2/23:160`). **Clay learns, from Lamar herself, for the first time, that she killed Arcadia** (13-A (A); ruling 1: Arcadia only, FS-01). He learns she is "what they are" (ETA, though the word is not said by her until Hark says it, K-1213-45), that she was sent, and that she was not sent for him. No where, no when, no cause (ruling 62); "He saw me go into a house and come out of it" does not say whose house. Her words say nothing of his parents (ruling 76; FS-61). Clay does not answer her but "Lamar —".
- **K-1213-37** The hand, the needle, the fall, observed (ruling 77: an object, never the word for her death). "Her right hand was closed ... the way she holds a thing she is about to give you. I thought she had something for me ... I thought she had brought me something, the way she brought bread. 'Don't —' she said. Her hand opened. Something fell out of it onto my mother's floor, small, bright, and rang once on the boards, the way a pin rings. I am going to tell you what I saw and no more than what I saw. A needle. Not a sewing needle. The other kind. And she went down." (`p2/23:140-158`). Clay learns: a needle fell; she fell. The page does not say what the needle held or what it did; Clay does not call it anything (ruling 77).
- **K-1213-38** On the floor, Clay's own. "I was on the floor with her. I do not remember crossing the room. I remember her head, and my hands, and that she was warm, and that her eyes were open and looking at a place over my shoulder where there was nothing, and that I said her name in the ordinary voice, the voice I had said it in on the dock on the ninth of May, and then not in the ordinary voice. I remember Rachel saying *Clay* from somewhere. I remember Huron ... standing over us with his mouth open, having been right." (`p2/23:162-172`). Rachel is the one other person the page puts at the confession of her brother's killing; her reaction is not written (Ep 14's opening carries it, ruling 76).
- **K-1213-39** The men in no coats, "Let them. Come away.", observed and heard (CANON?-flagged `p2/23:207`; Q192; 13-C (A), ruling 4). "The front door, which nobody uses, had men in it. Not Pinkers. Not Pinkertons. Men in no coats I knew, four of them, who had come up the path through the pine and not the water, and who came into my front room as if they had been sent for and knew the house, and Page did not stop them and her hand came out of her coat empty. Juztin was behind me ... 'Let them,' he said. In my ear. The thing Lamar had said to me on the Smith dock with my hand on Fake's chest when the launch came. *Let them.* 'Clay. Let them. Come away.' I did not let them. I want that on the record. I held on to her, and Juztin Pinker ... lifted me off the floor of my own front room with my hands still reaching, and turned me, and walked me backward out of the room into the hall, and the men in no coats closed around the place on the floor where she was, and I saw her hand once, on the boards, open, and then I saw four backs, and then I saw the hall. That is the last time I saw her ... That is the last time I saw Lamar Artare." (`p2/23:180-206`; Ep 10 `p2/10:222-223`). Clay learns: Juztin and Page let the men take her; he never sees her again. He does not know who the men are.
- **K-1213-40** The empty room, observed. "They did not let me back into the room ... The hall. Juztin's hands. Rachel beside me, not crossing her arms, holding my wrist again, the same wrist. Kennedy in the kitchen door with both hands over her mouth, which I had never seen her do. Page at the foot of the stairs, not looking at the front room, looking at me. Sophie, in the door of the front room, standing, with the blanket gone and Rachel's coat on her, with her back to the room and her face to me." "Then the front room was empty, and the fire was going in it, and there was a blanket on the floor by the couch, and nothing else on the floor, nothing, not a mark on the boards, and my mother's needle-tin was on the mantel where it had been since May and the needle that had rung on the floor was not anywhere." "I did not ask where they had taken her. I have asked since. I have not been told." Flag: *where they take everybody.* "The third time ... this time it was my floor." (`p2/23:210-237`; FS-46). Clay learns nothing of where; he files it under "where they take everybody" (Ep 2, Ep 7), the Board's, which is wrong and his (the sheet's open question 7). Huron is not placed after the fall.
- **K-1213-41** The bottom stair, Clay's own. "I sat on the bottom stair ... I did not count. I did not flag. I did not reach for the sentence, or the other sentence, or the column. I did not do the arithmetic and I did not refuse the arithmetic. I sat on the stair with my hands open on my knees, the way hers had been open on the floor ... Rachel held my wrist, and Sophie stood in the door of the front room with her back to where it had happened and did not come to me and did not look away, and the lake went dark in the window." Juztin: "He's here." "I got up." (`p2/23:241-261`). The register for Lamar goes quiet from here (`voice/register-arc.md`).
- **K-1213-42** The telling's room, observed. "The blanket picked up off the floor by Kennedy and folded over the arm of the couch ... Sophie back on the couch, in Rachel's coat. Rachel and Kennedy in the two chairs. Page in the door. The Pinkers on the dock. Me standing where I had stood. And the old man, in my father's chair, with his hands folded. And a second man, behind him, by the window where the light was not, whom I am not going to describe, because I could not then and I cannot now ... I have been told *a partner*, in the voice that does not take a second question" (`p2/24:17-30`; CANON?-flagged `p2/24:32`; Q193; Q13.3 (a); rulings 10, 39). Clay learns Hark has a partner and nothing else. The telling is "eight lines", "in the order I have them and not the order he said them" (`p2/24:9-15`).
- **K-1213-43** Line One, heard (reopen #40, ruling 76). "I am sorry about the girl ... That is all I am going to say about her tonight, and you are going to hate me for it, and you are allowed." "I hated him for it. I am recording that. I hated an old man in my father's chair for the length of the fire, and then I stopped, and I do not know when." (`p2/24:34-42`). Clay learns nothing of Lamar from Hark beyond the apology; "the girl" is Lamar here (and *the girl* of the box is Sophie: both are in the room).
- **K-1213-44** Line Two: "Your parents were Godricks", heard (CANON?-flagged `p2/24:59`; Q194; 13-B (A)). "He said it as if I would know the word. I did not ... 'The box in your father's room says Royal. That is one hand. The other hand is the one your parents were. Royals and Godricks. One order. Two hands. One hand is sworn to her' — he did not look at Sophie, and everyone in the room knew who *her* was — 'and the other hand kept this house. That is as much as I am going to give you of it, and it is more than your father ever had from me, and he earned more than you have.'" (`p2/24:44-58`). Flag: *Royals and Godricks.* "I have put them side by side the way he taught me, and for once I am going to let them sit." Clay learns: his parents were Godricks; Royals and Godricks are one order with two hands; one hand is sworn to Sophie; the other "kept this house" (the Hillside Manor line, FS-16). He does not learn what the Godricks guard, or that it is him (ruling 2).
- **K-1213-45** Line Three: "They call themselves the ETA", heard. "'The ones who did this tonight have a name. You have been calling them *them*, and so did she, in her letter, and so did the boy on the Lane, and you may go on calling them that if you like, but you will hear the other, so hear it from me. They call themselves the ETA.' I had the word. I had had it since a gutter on Wednesday and a letter on Thursday, with a capital letter and nothing under it, and an old man gave me three letters to put under it, and I am telling you that it did not help. A name is not a thing. I had learned that from a card on a table." (`p2/24:64-75`; Ep 11 `p2/14`; Ep 12 `p2/17:179-185`). Clay learns the ETA is the name of the *them*. "The ones who did this tonight" are the grey boat's men, not Lamar. The man on the sheet does not lead them; Hark names the ETA as other (Ep 12's second theory, that the man on the sheet is "the man that *them* answers to", is corrected by implication: Hark names the ETA as Bishop's and does not claim it).
- **K-1213-46** Line Four: Born Curious, 2,829, Bishop, the Oust, heard (CANON?-flagged `p2/24:93`; Q195; 13-B (A), rulings 2, 39). "'They were not always that. There was a company once, a long way from here, in a year I am going to give you and you are not going to believe, and I do not need you to. It was called Born Curious. It was founded in the year two thousand eight hundred and twenty-nine.' I did not say anything. Rachel made a sound. Kennedy's hair went into her mouth. 'A man named Bishop took it from the people who made it. The taking has a name too. They call it the Oust. What he made of what he took is what came onto your water in the fall, and what killed Whitney Taylor, and the Snyder boy, and what sent a girl onto this water three years ago to look for something that was not you.' He did not look at me when he said that. He looked at the fire. 'That is the Oust. I am not going to tell you tonight what they wanted. You would build a house on it.'" (`p2/24:77-93`). Clay learns, in fragments: the ETA was a company called Born Curious, founded in 2829 (a future year; he says nothing of it); Bishop took it; the taking is the Oust; the ETA killed Whitney and Arcadia and sent Lamar. He does not learn the founder (ruling 39), Melancholia, the ark, the catastrophe, the two children or what the ETA wants. "A girl ... to look for something that was not you" confirms the confession's "not sent for you" and that Lamar was an ETA agent; "three years ago" matches her arrival (ruling 36).
- **K-1213-47** Line Five: five thousand years, heard. "'I have lived about five thousand years.' He said it the way the woman at the hospital had said *through*. A fact about a body. I am going to tell you that nobody in my front room laughed, and that Kennedy, who is a sophomore and a force, took her hair out of her mouth and said, 'Okay,' the Snyder word, and that the old man looked at her for the first time and something in his face did the thing it had done when I said *Hark*. 'I am telling you so that you stop counting,' he said to me. 'You count. Your father counted. It is a good habit and it will not help you with me. Pete's legend has the number right and the reason wrong, and I am not going to give you the reason.'" (`p2/24:94-107`; `02:162-166`). Clay learns: Hark is about five thousand years old; Pete's legend has the number (Ep 1: "five thousand years ago") right. "the woman at the hospital" is Rachel in Ep 10 `p2/11:112` (Q183 item 8). The look at Kennedy is a small plant with no owner (sheet open question 9).
- **K-1213-48** Line Six: "Time is a god", heard (CANON?-flagged `p2/24:130`; Q196; `characters/hark.md:106-116`). "'I do not mean that the way your Board means *protected*. I mean it the way the lake means *water*. It is the mother nature of the universe, Clay. It is the only thing I have ever met that always wins, and I have met everything, and I have stopped minding that it wins, which took me longer than it should have. You are seventeen. You have had a week in which it won six times in your sight. You are going to want to fight it. Everyone does. The ones who last are the ones who learn to stand where it is going to be.'" "I am not going to add anything to that. I was told to let it land and I am letting it land. I have turned it over for eleven months and I have not got to the bottom of it ... It is the only thing anyone said to me in December that has got larger instead of smaller." (`p2/24:109-128`). Clay learns it as a sentence; no time machine, no ring, no Alignment's mechanism (ruling 2).
- **K-1213-49** Line Seven: *Alignment*, heard. "'There is a word for what you felt at the door.' I had not told him about the door. I had stopped being surprised by that around *two*. 'You walked up to a thing that had not opened for anyone and it opened for you, and you did not go in, and you have been asking the page since what you felt. The word is *Alignment*. I am going to give you the word and nothing else tonight, because the word is the whole of it and you will not believe that until you have felt it twice, and you have felt it once.' *Alignment.* I wrote it on the back of my hand that night so that I would have it in the morning." Flag: *Alignment.* "On a page by itself. I am not putting anything under it." (`p2/24:130-148`; Ep 11 `p2/15:102-138`). Clay learns the word; Hark knows he stood at the door and that it opened (and that he did not go in); the ring is not said (K-1213-56). The "felt it twice" is a forward hint (the sheet's "Alignment felt twice" note).
- **K-1213-50** Line Eight, heard (CANON?-flagged `p2/24:160`; Q197; reopen #40, ruling 76). "The last one. He stood up out of my father's chair to say it, and he said it to Sophie, not to me, and she looked at him, and did not look away, and did not say anything, the whole of it. 'You are going to keep her in this house. The Pinkers will be on the water around it until it is over. Her aunt knows. Her people know, and they will be angry with me, and I have been managing angry people since before their grandmothers were born. She stays here.'" (`p2/24:150-159`). Clay learns: Sophie stays in his house under the Pinkers; her aunt (Eve Laswell, `characters/sophie-laswell.md:13`) and "her people" know where; Hark has the standing to order it. The cut sentences ("Not you ... then it will stop being true", "the old women on the hill") are not on the page.
- **K-1213-51** Hark leaves, observed. "That is the eight. He went by the front door. The men in no coats had gone by it; he went by it; the path through the pine, not the water. The second man went with him and I did not see him go ... Juztin stayed. Page stayed. The Pinkers' launch sat off my dock with no light and two more came and sat with it, and that is how it has been since." (`p2/24:163-172`). Hark and the men in no coats use the same door and path (the page connects them by the door only).
- **K-1213-52** Midnight, the east room refused, observed. "Rachel and Kennedy in my room, over the canal, in my bed, because I put them there ... Neko in the kitchen with coffee. Page on the end of the dock where she lives. Sophie on my mother's couch, in the front room, by the fire, with the blanket Kennedy had folded, in a room where a girl had died at four o'clock. I offered her the east room ... 'There's a room upstairs,' and did not say whose, and Sophie Laswell looked at me from the couch the long look and said, 'No. Here,' and I understood that she knew whose" (`p2/24:176-193`). Clay holds "a girl had died": his belief on the page (ruling 4; he does not know otherwise). Sophie knows whose the east room is without being told.
- **K-1213-53** The two ways of sleeping and the third catch, Clay's own (ruling 46). "she went to sleep the way Lamar did not. Not heavy on the exhale, gone somewhere. Lightly. The way a person sleeps who has slept in rooms where things happened before and expects to again. I had the two of them side by side in my head ... and that I did not do anything with it." "I watched her for an hour, Joel, in my father's chair ... what I felt watching her is a thing I have written down twice this week already and called *wanted* and *right*, and I am not going to call it anything tonight ... it was the only warm thing in the room besides the fire." Flag: *the chair.* "Three now. I am not drawing anything between them ... a different kind of not-drawing from the other kind, and ... I do not know how." (`p2/24:195-221`; Ep 1 `04:34`; FS-27). Third catch.
- **K-1213-54** The coat, the nose beat, and the drawn line, Clay's own (CANON?-flagged `p2/24:269`; Q198; Ep 1 nose form). "My coat was on the back of my father's chair where Rachel had put it on Wednesday night, and I had worn it on Friday over everything, and at one in the morning with Sophie asleep I took it off and the shoulder of it came past my face. I let it through my nose once. Woodsmoke. Old paper. And under them the thing I did not have on Friday morning in a room full of books at the head of Panorama Cove ... the cold mineral smell the stone gives off in December, that I have never smelled anywhere but English Rock and the Step and the Cup and the door, and that was on the right shoulder of my coat where a grey man's hand had gripped it as he passed a girl across water. Woodsmoke and old paper and the stone. The old man's room. The grey man's hand. The same. ... I did not put two things side by side. I drew the line. ... between a man of no age in a grey cap who handed me Sophie Laswell across a canal in Flat Rock and said *don't stop*, and an old man in a door at the head of a cove who said *we can have a beer sometime about why*: ——— The same man." (`p2/24:225-260`). **Clay learns: Hark = Mr. Panorama = the man on the sheet = the grey man** (supporting.md:46-49). He does not have the name Van Buuren on the page; Clay's Abyss knows "Van Buuren" as a name only (Ep 4 `15:198-205`), and the page does not tie the grey man to it (Q198). The grip on the coat's shoulder is not planted in scene 22 (Q183 item 9). "I did not tell anyone."
- **K-1213-55** "She had let me draw it myself", Clay's own. "I sat back down in my father's chair with the coat across my knees and the line drawn, and I looked at the girl asleep on my mother's couch who had said *he said you would* and had not said who, and I understood that she had known the line before I drew it, and that she had let me draw it myself, and that this was going to be how it was with her." (`p2/24:262-267`). Ruling 46's one undertow in the scene (Dec-2002 Clay's *inference* that she knew; Nov 2003 does not say how).
- **K-1213-56** The ring on Dec 13, observed (a non-event). Clay wears it (Ep 12 `p2/17:299-301`; "against the ring" `p2/21:36`). Hark never says "ring", "key" or "clasp"; "what you felt at the door" (K-1213-49) and "a thing that had not opened for anyone and it opened for you" are the nearest. The ring's role is not spoken Dec 13 (ruling 85: the Abyss knows it from Dec 14). FS-03.
- **K-1213-57** The day and the sign-off, Nov 2003 audience. "A question I will not write down, answered in a door. Five Pinkers laughing on a stone. *They call him Hark.* A phone ringing out. A grey boat through the wall and a town of granite at thirty knots and a fourth man nobody counted. Her hands, and the cord on the deck. A boy running up a bank with a sentence I had already heard. The front door, which nobody uses. *Don't.* A needle that rang once. Hands under my arms. Eight things an old man said. A girl asleep on a couch in a room where a girl died. And a line, the first one, drawn in the dark with a coat in my hands. I have been writing toward the clasp and the line this whole book and I have given you both now and I did not think they would be in the same week. I am not going to say goodnight. I did not sleep ... you are on the other side of the middle now, and so am I. Turn the page." (`p2/24:273-293`). "The clasp" is the ring's (Ep 1 `04:93-132`; Ep 9 `p2/08:126-169`; the letter's "Do the clasp without thinking", `p2/17:166-170`) and "the line" is the one drawn at one a.m. (K-1213-54); the sentence says both are now on the page (FS-03).

**Sun Dec 15 (Ep 15)**

Ep 14 (Sat Dec 14) not yet folded; its fold goes before this block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/01` to `p3/04`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #53 reopen (ruling 94), the #96 cross-lane fixes (rulings 58, 72) and the #100 strip (the ECHO markers are gone; five CANON? comments remain: `p3/01:40`, `p3/01:176`, `p3/03:25`, `p3/03:85`, `p3/04:80`); the sheet is `ledgers/episodes/s3e01-dec-15.md`. "Nov 2003" marks what Clay says he knows now and did not on the day. On the page: Clay all day; Sophie (the burial, the dock, the front room at night; silent but for "Walk with me", "Okay", "Go", "Yes"); Rachel, Matt, Kennedy, Page (the dock; Matt, Kennedy and Page the tail; Rachel the house); Evan, Huron, Kango, Kongo, one Pinker and Oasii (the Brook); Votolato and the figure (seen, never speaking); Fisher, Eve, Mr. Smith (the slope, silent). Lamar is in a closed casket; Clay must not know she lives. Held (see the curve): Melancholia's meaning and the ark; who Clay is; Andrew's name; that Votolato is ETA; that Lamar lives; where Pete is.

- **K-1215-00** (prior state shown on the page; Dec 14 "recounted; Ep 14 not yet folded"). The start of the day is checked against the Week 2 spine's Dec 14 END-STATE and Ep 14's prose as far as Ep 15 recounts it; no Ep 14 sheet fold exists yet. What Ep 15 recounts of Sat Dec 14: **the twins opened the vault door "the night before"** with "a boat battery and a coil and the one cold square on the whole door" and went back down "before church to look at what they had done", "the lanterns and a wrench the size of a leg" (`p3/03:37-41`; ruling 94 (3); Ep 14 `p2/28:52-87`); **the door is open** "the way they had left it and the dark of the room beyond" (`p3/03:43-45`; ruling 85 Q4); **Clay said the three letters "once since, on Saturday, at my own table, to people who were mine, and to nobody else"** and Bishop's name was had in "The front room had it, Saturday, and nobody outside that room did" (`p3/03:151-155`, `p3/03:215-216`; ruling 94 (1); Ep 14 `p2/26:64-68`, ruling 85 Q2: the ETA, Bishop, the Oust given to the Machine); **his own two hulls have sat at the dock "since Saturday"** (`p3/02:17-18`); **the Pinkers "had been in my house a week"** and Page has stood at the dock's head "for a week" (`p3/02:20-21`, `p3/02:43-44`); **Pete's stick** untouched since the first, no one says his name at the fire "since the tenth" (`p3/02:165-170`). Ep 14 not yet folded for: the Midnight Ball, the Machine meeting's agenda, Ron's room (Ep 14 `p2/25:154-160`), the Abyss's reading of the ring (ruling 89 notes 8-9). **Seams to check at the Ep 14 fold:** (1) Ep 15 `p3/04:306-316` states Clay knew by tonight that the hand on the ARTARE tab is Hark's ("a man a legend on my dock says cannot leave this water"): Dec 13's page has "the same man" and no alias (K-1213-54; Q198); whether Ep 14 gives him Van Buuren = Hark is not known to this fold (Q209). (2) Where the Machine's "front room" meeting on Dec 14 put Clay's Dec 14 night: the page opens with Kennedy, Rachel and Sophie already in the Brun house ("You're staying at mine", `p3/04:265`). (3) The ring's Dec 14 role: Oasii never mentions it. **Match** otherwise with the Dec 13 state: Sophie in the Brun house, Pinkers on the bank, Kennedy under Clay's roof since Dec 13 (`p2/24:176-186`), Fake and Ron in hospital, Pete missing.
- **K-1215-01** The frame, Nov 2003 audience. "Sunday, December 15, 2002. / Joel. / The third week." (`p3/01:7-11`); "I read the third day again last night before I sat down to this. The dam. The hill. I am telling you that because you are going to hear it in the way I write her name this week, and I would rather you knew where the sound was coming from." (`p3/01:13-16`); "I am not going to take any of it back. I said I would not and I am holding to it. But I am not the boy who wrote it, and I am done pretending for your comfort that I can get back into his coat." (`p3/01:18-20`). Week 3's register turn (rulings 69, 94 (4)): anger at Lamar. "Her name" is how he writes "her": it does not say what the writer now knows. Nothing about "for one more night" (checked: no such line in `p3/01`-`p3/04`; ruling 89 note).
- **K-1215-02** The Sunday rule and the exception, heard/own (CANON?-flagged `p3/01:40`; rulings 42, 58, 87, 88, 94 (6)). "Sunday. The Board buries on Sundays. Or when it likes: three of that week's dead had gone in on a day it did not announce. The rule is Sunday." (`p3/01:24-26`). "I did not know that. Seventeen years inside the wall and I did not know what day of the week the Park put its dead in the ground, or what ground. I had my parents in May and I remember a boat, and a man's hand on my shoulder that I did not shake off, and the rest is a white room in my head with the furniture taken out. ... The field came on Sunday morning, seven months late, from Page Pinker at my kitchen table, who thought I knew." (`p3/01:28-35`; ruling 94 (7); Ep 8 `p2/03:117-121`). Clay learns the rule and the place **on the fifteenth**, from Page; Dec 14 stays silent (ruling 95: decides ruling 85 Q7). The earlier burials (Wittle, Lovato, Arcadia) are "the Board's exception, day unstated" (CANON? text).
- **K-1215-03** "Where they take everybody", paid, observed (FS-46; ruling 58; Q126). "I asked you on the second where they take everybody, and on the seventh, and again on the eighth. Here it is. You go up the Limerock past the school water and you keep going, past the last dock you have ever had a reason to tie at, and the willows give out, and the Park's ground comes up on the right in a long grass slope with a stone wall around it that is not *the* wall and is older than it has any right to be. I had passed it a thousand times in a boat and called it a field." "That is the whole of Nevermere, Joel. You pass the answer a thousand times and call it a field." (`p3/01:42-51`). Keeper-3's B. SMALL: the asks are Dec 2, Dec 7, Dec 13 (not "the eighth"; Ep 13 `p2/23:243`, "the third time"), ruling 100 (4): "the second, the seventh, the thirteenth" (prose fix pending on the week3-fixer branch; Q208). Nobody on the page was told before Dec 15 (ruling 58: nobody knows where Nevermere's dead go, until Clay is shown).
- **K-1215-04** The three, in order, observed. "Three boxes. Three holes at the end of a row that already had new stones in it, cut Saturday by men I did not see, with the earth beside each one under a square of green cloth so that nobody would have to look at what the earth was. Three names, in the order the Board said them, which was the order they died in. Mrs. Smith. Whitney Taylor. And last." (`p3/01:60-67`). "The whole Park came ... the Board stood a thousand people on a cold slope in December and said three names and nobody left before the third. Mr. Fisher read. Mr. Votolato stood at his shoulder with his hat in his hands. Eve Laswell stood apart from both of them with her hands in her coat and did not read anything and did not need to." (`p3/01:69-73`). Ruling 42: three funerals (Lamar, Whitney, Mrs. Smith); the order is Dec 10, Dec 11, Dec 13. "I am going to give you the arithmetic, because the arithmetic is the chain and the rest is not." (`p3/01:57-58`).
- **K-1215-05** The Smiths, Ron, Rachel and Pete, observed. "Mr. Smith buried his wife with Matt beside him, and Matt did not look at me once, or at Kennedy, and stood in a dark suit with his bald head bare to the cold and was the only man on the slope not shivering." (`p3/01:75-78`). "Ron was in a bed in a hospital with a hole in him, and Whitney Taylor went into the ground without him ... He had loved her from a corner for four years" (`p3/01:80-83`); Ron "had told me a thing on Wednesday, flat on the stone in English Lane with his hand on my wrist, that I am not going to write twice" (`p3/01:83-87`; ruling 94 (2); Ep 11 `p2/13:318-340`): Clay stood "with it in me and watched them lower the reason he had told it". "Rachel stood on the slope without Pete. Her brother was already in the ground a row over, and she stood for Whitney and for Mrs. Smith with her arms crossed and nobody's arm around her. Pete was somewhere. I have told you that and I am going to keep telling you that until it is not true, and I am not going to tell you tonight how long it took" (`p3/01:89-95`; ruling 42: Pete has no funeral, back Dec 16).
- **K-1215-06** Nobody at the front for Lamar; Clay refuses to carry, own. "Nobody stood for her ... the front was *empty*, Joel. A square of trampled grass with nobody on it. No mother. No father. No aunt from away who had come in on the train. She had been on this water three and a half years and in my bed for three of them and there was not one grown person on that slope who had the right to stand at the front of her grave, and I had known that for three years and had called it *independence*." (`p3/01:99-112`). "The Machine carried her. Six boys from the table, because somebody had to, and I had been asked that morning, by Evan, carefully, and I had said no. I am not going to defend that. I stood in the front where nobody else was standing and let six boys I command carry the girl I had loved for three years to a hole in the ground, and I did not help." (`p3/01:114-121`). Clay's Nov-2003 voice: "the girl I had loved" (past); "in my bed for three of them" is Clay's own claim of the three years.
- **K-1215-07** The closed casket; nobody says why; he does not ask, own and observed (Q15.1b (a); rulings 4, 33, 42; FS-46). "The box was closed. I saw her fall on Friday. I have written that. I was pulled out of the room with her on the floor and I have not seen her face since, and on Sunday a box went by me at the height of six boys' shoulders with her in it, and the lid was down, and nobody said why, and I did not ask. It was not grief, the not asking. I stood there with the lid going past and I thought, in words, *I am not going to ask*, the way you decide not to open a door you have been told is unlocked. I had opened every door in my parents' house since June. I did not open that one. I am recording the decision. I am not reading it." (`p3/01:122-134`). **Clay does not know she lives, on the page or in Nov 2003**; he says "with her in it" (his belief that she is in the box). "I am not reading it" is a plant, not a wink (FS-81). "I had opened every door in my parents' house since June" (`p3/01:132-133`) and "been through every drawer in their house" (`p3/01:295`) sit against Ep 12's office he had not entered since May 9 for seven months (`p2/19:9-16`): small, Q209.
- **K-1215-08** Sophie a step behind, observed. "Sophie stood behind me. Not beside me. Behind. A step back and a half step to my left, where I could not see her without turning and could feel her without trying, and she did not move for the whole of the third, and she did not move when the Park broke up and went down the slope to the boats ... She stayed where she was. So I did." (`p3/01:138-146`). "Twice during the two hours I lost her ... my eye went *past* her, a small girl in a dark coat in a thousand dark coats, and found her on the way back, the way you find a word on a page you have already read. She had not moved. She had done something I do not have the mechanism to describe, and then undone it." (`p3/01:148-154`; the flag at `p3/01:156`; ruling 46: oddness, not foreknowledge). "'Walk with me,' and I flinched. Rachel had said it to me a week before in a dead boy's kitchen and it had meant the Bricks. Sophie said it on a slope of graves and it meant the graves, and I knew the difference by the second word, and I flinched anyway, and she saw it, and did not ask." (`p3/01:158-164`; Ep 8 `p2/01:296-350`). "We walked the row." Sophie's only words on the slope are "Walk with me" and "Okay".
- **K-1215-09** The stone, observed (CANON?-flagged `p3/01:176`; ruling 94 C accepted as drafted: the headstone standing is part of the staging). "Her stone was already up. I had not known that either. The Board does not wait for stone. Somebody had cut it Saturday, grey granite, our granite, the grey with the black fleck, the same stone as my dock and the dam, so that the last thing on this water with her name on it is made of the same rock as the first thing I ever sat on with her." "LAMAR ARTARE. Two dates under it. I am not going to write the second one. You know it. I am not going to write the first one either, and the why is the whole of this week. A week ago I would have put it down and underlined it, the way I underline dates, and started a column. On Sunday I stood in front of it and read it four times and did not believe it. I do not *know* that it is a lie. I know that I do not know that it is true. On the first of December those were the same sentence to me. On the fifteenth they were not, and the distance between them is what she did. Whatever the stone says, I am not carving it into this notebook too." (`p3/01:168-193`). **Reading:** the dates are her "no before" (the first) and the death (the second); "did not believe it" is disbelief that the stone's biography is hers (Vance, Dec 2: "no before"; Dec 13: "sent here"), not a doubt that she died; he names no belief that she lives. The "I do not know that it is a lie" line sits on the edge of a wink (Q209; "never a wink", spine).
- **K-1215-10** The address to Lamar, own (the one cuss, ruling 69/94; rulings 4, 5). "So here is the thing I came to the page to do, and I am going to do it once, to her, and then I am going to turn around. You knew. You stood at my window on the third of December with the whole canal in the room and you let me think *I am going to remember this one*. You sat on the dam with your hand flat on the granite and told me it had told you you would sit there with me, and I wrote that down like it was a gift. You held my face on the hill with both your hands, which you had never done, and said *yes* to a question I had been afraid of for three years, and I went home and lay in the dark and counted what I had. You let me write the dam, Lamar. You fucking let me. I know what you were. You told me yourself, on the floor, with the thing falling out of your hand. I know what you did to a boy in his sister's coat who warmed his fingers at my fire. I do not know why you held my face." (`p3/01:197-217`). "You were lying to me for three years with your whole body, and on the Red Hills with the sun going you took my face in both your cold hands and said *it changes what you are*, and I have read that page twenty times since Friday looking for the lie in it, and it is the one place in three years I cannot find one." (`p3/01:219-224`). "I stood in front of your stone and said none of it out loud, because the girl behind me had buried enough people for one morning." (`p3/01:226-229`). The one cuss of the day, for Lamar (rulings 69, 94). "I know what you did to a boy" is Arcadia (the confession, K-1213-33, -36; ruling 62: no where, when or how). The Dec 3 pages (the window, the dam, the hill) are Ep 3 `09`-`11`.
- **K-1215-11** The row: Whitney, Sophie's hand, observed (ruling 52: Sophie's hand on Whitney's stone is an accepted plant; FS-81). "Whitney's stone was next to hers, which is the order they died in and nobody's cruelty ... She had asked me where Lamar was on a Wednesday at a door, the back-room door at Five Points, on the fourth, with her hand on the frame beside my head. *Junior Board,* I told her. I had told her the lie I had been told." "Sophie put her hand on the top of Whitney's stone. Flat. The way you put your hand on a thing to feel whether it is warm. She did not say anything and I did not ask her why that stone and not the others." (`p3/01:237-247`; Ep 4 `14:250-261`; ruling 94 (8)). Whitney's stone beside Lamar's; Lamar's beside the new cut.
- **K-1215-12** The row: the rest, observed. "Mrs. Smith, with the green cloth already off the earth beside her and the earth going back in, two men with shovels working slow because the Park was still on the slope and shovels are a sound. Then the ones from earlier in the week, put in on a day the Board chose and nobody announced, with the clay already settling on them. Mr. Wittle, who had told me across a mahogany table that the Board had done this before, and whose son was in a bed with a hole in him and had not seen the stone. Sam Lovato, whom I had never met. Arcadia, at the end of the new row, nearest the gate, with the hands that had warmed themselves at my fire a week and a day before under the clay." (`p3/01:249-258`). "And behind the new row the old one, with a name on it I knew from the second day of this notebook [McWaters, found Dec 2; this keeper's reading], and behind that one four more I did not stop at. I did not know their names in November. I know them now. I am not giving them to you. They have people." (`p3/01:260-263`). "(Flag: *the row.* Three, and three, and one, and four. I had the number for every week since October and I had never once seen them in a line.)" (`p3/01:265-267`). Counts: **three** buried today; **three** earlier-in-the-week stones (Wittle, Lovato, Arcadia; Arcadia's only fire is Dec 1, fourteen days before; keeper-3 B. SMALL: "a week and a day before" is wrong; ruling 100 (4): "two weeks before", prose fix pending); **one** old row (McWaters); **four** more (the four November dead). Clay's October count (the dead by the week "since October") is his own; "I knew their names" in Nov 2003 is a vantage line.
- **K-1215-13** The open cut and the nose beat, observed (Ep 1 nose form). "The ground was open at the end where the new row stopped, a fourth cut, for nobody yet, with its cloth on. The smell of it came up off the raw clay as we passed, cold and sweet and mineral, with the iron under it that is under everything here, and I took the whole of it in once and held it and let it go." (`p3/01:271-276`). "A fourth cut, for nobody yet" is a plant (FS-82: who is next; Ron's burial is Sun Dec 22, ruling 87).
- **K-1215-14** The wall, and Sophie's half-beat, observed (FS-04; FS-82). "The wall was over us the whole time. You can see it from the ground. You can see it from everywhere. I did not look at it; I have looked at it enough for one notebook. She did. Once. A half-beat, going past Arcadia's stone, her head turning toward it and stopping and coming back, the way a boat checks on a line. Then she had her eyes on the grass again. (Flag: nothing. I am leaving the space again. I have left three spaces for her now and I am going to need a page for them.)" (`p3/01:277-285`). Clay saw it and reads nothing; "three spaces for her" are Dec 13's, Dec 3's flags (his own count).
- **K-1215-15** The Brun stones, observed. "My parents are at the far end, where the ground levels out and the old stones stop and there is room. Two stones. Our granite. BRUN on both, and their names, and the one date under each that is the same date. Seven months old on Sunday. I had not been to them since the day they went in. I had been through every drawer in their house and I had not known, until a Pinker said *up the Limerock* to me over coffee that morning, which field they were in." (`p3/01:289-297`; ruling 40; ruling 94 (7)). The date is never written (May 9, 2002, `notes/inconsistencies.md`, ruling 15). "I stood at my parents' graves with the ring they handed me on a chain against my chest, the first time I had ever stood there wearing it, and I did not say one word to them, out loud or in my head. Not *I found the room*. Not the thing I have most wanted to say to them since Friday, which is *what did you know, and when were you going to tell me*. I was empty of all of it. There was nothing on the shelf. The shelf was gone." (`p3/01:313-319`). Hark's "Your parents were Godricks" (Dec 13, K-1213-44) is the "what did you know"; "I found the room" is Dec 12.
- **K-1215-16** "I wanted her hand", and the quiet air, own and observed (rulings 33, 94; register-arc Week 3). "Sophie stopped a step behind me and a half step to my left ... and the air did the thing it does when it is the two of us and nobody else. Quieter. Not silent ... but *quieter*, the way a room is quieter when somebody has turned off a thing you did not know was running. I have never had that with anyone. I had it with her at my parents' feet, and I knew it, and I did not know what it was." (`p3/01:301-310`). "I wanted her hand. At my parents' graves, with Lamar's stone a hundred yards behind me not two hours in the ground, with the whole of this week in my chest like a swallowed stone, I wanted Sophie Laswell to come the step forward and put her hand in mine. I did not turn around. I did not ask. She did not do it ... and I wanted it the way you want water. I do not know what that is, Joel. I am seventeen and I buried a girl on Sunday and I wanted another girl's hand before the earth was in. I am not going to make it better than it was or worse. I am writing it down because it was there and because you asked for all of it." "'Okay,' she said behind me, after a long time. Not a question. 'Okay,' I said. We went down to the boats." (`p3/01:324-343`). The first time he writes "Sophie Laswell" with a wish; no theory (spine: "functional before romantic" yields to "romantic and admitted"; the sheet).
- **K-1215-17** The close of the cold open, Nov 2003. "That is the ground, brother. The dock is next, and a boat coming in too fast, and I am going to need my hands steady for the room after that, so I am going to stop here and let them. Goodnight." (`p3/01:347-351`). Forward hints: "a boat coming in too fast" (Evan), "the room after that" (the Brook; "hands steady").
- **K-1215-18** The dock and the fire, observed. "Sunday is the dock. Nobody decided it. On the fifteenth I came down the Limerock from a field with three new stones in it, in the Pinkers' launch with Page at the wheel, because Page had said one boat and I had not argued, and my own two hulls were at the dock where they had sat since Saturday, and the fire was already going on my dock, and I had not laid it. The Pinkers had. They had been in my house a week and had learned that Sunday is the fire, and one of the brothers had gone down at noon and done it, badly, the way everyone but Pete does it, and that is Nevermere, brother. The ritual goes on without the priest." (`p3/02:15-23`; ruling 94 (5)). "(Flag: *the fire laid by a Pinker.* I think I am flagging that the thing is older than any of us and does not care who tends it.)" (`p3/02:25-26`). "I have given you two Sundays at that fire. This is the third, and it is short, because it was short, and because what mattered on it was who was not." (`p3/02:9-11`; Dec 1, Dec 8). Ep 16 `p3/05:64-68` has the Fon Brun "at my dock since Saturday ... the whole of Sunday" (Q210: "Evan's hull and Matt's hull and the Brook's" should add the launch; sheet).
- **K-1215-19** The count, own. "The first Sunday, seven. Lamar, Pete, Rachel, Matt, Kennedy, me, and Arcadia with his hands over the coals. The fifteenth: Rachel, Matt, Kennedy, me. Four of the seven. Three I will never count again. One I was counting until he came back, in the present tense, and I am going to go on doing it on this page. And two who were not at the first fire. Sophie, on the bench with her coat buttoned to the chin, smaller than the bench. And Page Pinker, who does not sit, at the top of the dock with her back to the house and her eyes on the mouth of our water, where she had been standing for a week. Her brothers along the bank above us, three of them, coats open in the cold with the shapes under the coats that are the reason the Board keeps Pinkers. Six on the dock. Nine on the property. The most people who have ever been on my water on a Sunday, and the emptiest it has ever been." (`p3/02:30-49`). "Three ... One" = four missing of seven present four: the arithmetic is keeper-3's B. SMALL (ruling 100 (4): "Two I will never count again": Lamar, Arcadia; Pete the third, the one "until he came back"; prose fix pending). The Pinkers "keep" a Board-assigned guard: "the reason the Board keeps Pinkers" (the Board's habit, Pinkerton Law, ruling 85 Q11).
- **K-1215-20** The dock's mood, observed and own. "Nobody told the legend. Nobody has told it since the first." (`p3/02:53`). Rachel "walked ... round the bench and round again with her arms crossed ... looking at the water the way you look at a road somebody has gone down. She had buried nobody that morning and stood for two, without the boy who should have been holding her up ... she has never once said *I told you*. Not on the Bricks. Not on the fifteenth, with me at the fire and the girl she had been right about in the ground." (`p3/02:55-64`). Matt "had gone home from the slope and come back in shorts ... the only one of us it was not touching, and I have begun to think that is not a thing about his skin." (`p3/02:66-70`; Matt's tolerance, `characters/matt-smith.md:13-15`). Kennedy "sat with the front of her hair in her mouth and did not chew it. Held it." (`p3/02:72-75`). "Buried nobody that morning and stood for two": Rachel stood for Whitney and Mrs. Smith; Arcadia was already in the ground (ruling 42; K-1215-05).
- **K-1215-21** Kennedy's father, heard (FS-06; FS-63; Q177). "She had come to me on Thursday. You know what with, or you will. 'He goes out Sundays,' she said, to the fire, around the hair. 'Four o'clock. He says it's the Board.' Matt did not look at her. 'Does the Board meet Sundays,' I said. 'Nobody knows what the Board does. That's what I keep telling you.' She took the hair out of her mouth. 'Huron's boy says he hasn't gone yet. He always goes at four.' A quarter past one by my watch. 'We'll be there,' I said. That is all that was decided about Mr. Votolato on my dock. Four o'clock, and *we'll be there*. I want you to have how small it was." (`p3/02:77-95`; Ep 12 `p2/20:9-123`, K-1212-44 to -49). Huron's boy on the Votolato dock "since noon by my order" (`p3/04:56-58`); the Ep 12 scout's Neko/Billy/Dash are not placed Dec 15. Matt's refusal to look: his habit when Kennedy speaks of her father (`p3/02:82`).
- **K-1215-22** The golf balls, observed (FS-34; ruling 27, ruling 72; Ep 6 `22:160-262`). "Pete's father's seven-iron had been in my boathouse since the sixth, laid across the green range bucket from the Fairway the way he leaves it, because he had carried it to my dock on game night the way he has every game night since we were fourteen, and had not come back for it. You know the rule; I have given it to you. You stand at the seaward end. You take a dead man's club. You hit a ball down the last hundred yards of our canal and out across a mile and a quarter of black water at the school on its hill, and nobody has ever hit the school, and the ball goes into the canal two hundred yards out on a good night, and everyone watches the ring it makes if there is light enough to see it and listens if there is not, and the next one goes. It was not a game night. There was no rule that said we had to. Pete was not there to say *who's up*. Nobody has ever come near the school. That is the ritual." (`p3/02:100-116`). Matt first, "like a man holding somebody else's child", forty yards; Rachel "like she meant to kill something. Far enough that the ring was small"; Kennedy would not, "Rachel did not ask twice"; "I hit two. I am not going to tell you where they went." (`p3/02:118-128`). Carried from Ep 6: bucket, seven-iron, "every game night since we were fourteen", seaward end, "mile and a quarter", the ring. Not carried: "Water. Next.", "That one's in the end zone", "Still here ... Load up", Clay last and unwatched (Sophie is last); the splash Clay has never heard is not mentioned (open for Dec 22). Keeper-3 verified ruling 72 held (the sheet's pre-fix text, "Clay's father's irons", is gone).
- **K-1215-23** Sophie hits, observed (FS-34; FS-81; the water-healing chain). "And then Sophie stood up off the bench and came to the end of the dock in her buttoned coat and held her hand out for the club, and I had never seen her hold anything like that. She held it the way she holds a cup, carefully, with the whole of her attention on the end of it. She put a ball down. She looked up the Limerock a long time, at the bend and the willows and the grey of the wall past them, and she was humming, Joel. Very low. Something I did not know. She did not know she was doing it. Then she stopped, and she hit it. It went where the others went. A hundred yards. The ring. She watched the ring go all the way out until the water was glass again, and then she handed the club back and sat down and buttoned the top button of her coat that had come undone, and that was all. (Flag: *she watched the ring all the way out.* Nobody watches the ring. You watch the splash. She watched the water heal.) I am setting that beside the water on the second of December from my balcony, healing behind the boats, and leaving the two of them next to each other on the page." (`p3/02:130-150`; Ep 2 `05:66-70`, the healing water, FS-09 orphan). The hum "Something I did not know" (a plant: what she hums); "the grey of the wall past them" (she looks at the wall again).
- **K-1215-24** The coats at the shoulder, own. "I sat on the bench beside her after and our coats touched at the shoulder, and that was all, and it was the warmest I had been since Friday. I had buried Lamar three hours before. I am telling you a coat touched mine and I felt it in my chest like a hand, and I do not know what that is, and I have decided to stop pretending on this page that I do not notice it." (`p3/02:154-159`). Paired with K-1215-16; "buried Lamar three hours before" places the bench at about 2 p.m. if the burial ended near 11 (the page gives neither).
- **K-1215-25** Pete's stick, observed (FS-35; FS-09 orphan family). "Nobody said his name at the fire. We have not since the tenth. But the stick he used to throw in the coals and pull out and throw back in was still on the bench where he left it on the first — nobody has moved it; nobody will — and Rachel touched it going past, every circuit, with two fingers, without looking, the way you touch a doorframe in a house you grew up in. I had him back before the next sunset. I did not know that on the fifteenth, and the boy on the bench watching his best friend's girl touch a stick is the one you have." (`p3/02:163-174`). **The forward hint states Pete's return as fact: "before the next sunset", Dec 16** (permitted under the Forward-hint ruling; ruling 42). "His best friend's girl" is Rachel (Pete ↔ Rachel). "Not since the tenth": Pete's absence was noticed Dec 10 (Ep 10).
- **K-1215-26** Evan's boat, observed (ruling 52, FS-82). "An engine. Not the one I had learned to listen for. That one is in the ground. This was bigger, and open, and coming down the Limerock far too fast for the Limerock, and the Pinker brothers on the bank stood up together the way the seven had turned together on the Step, and their coats came open. Page did not move. She said, not loud, with her hand inside her coat, 'Walk boat. One man. Stone.' She knew it by the engine. Of course she did." (`p3/02:178-189`). "The one I had learned to listen for. That one is in the ground" is, this keeper reads, Lamar's boat (the page does not say); a Nov-2003 line. Evan "had his hands on my gunwale ... 'We've got one.'" (`p3/02:191-206`); "Evan does not come in fast. Evan looks at his watch and then does not look at it." (`p3/02:197-199`).
- **K-1215-27** Evan's report on the dock, heard. "'Where.' 'The Brook. The twins had him this morning. At the *door*, Clay. He had his hands on it.' He looked past me at the fire, at the girls on the bench, at Page with her hand in her coat, and lowered his voice, which is the most Evan thing he did all day. 'He put his hands up. Two farm boys with a lantern and he put his hands up and said *take me to your president*. He's asking for you by name.'" (`p3/02:210-217`). Sophie: the long look, "and under it something I had not seen on her before and am not going to guess at here" (`p3/02:221-225`); "'Go,' she said. 'Page —' 'I have them. Go.'" Clay says "Four o'clock" to Kennedy, who nods "without looking at me" (`p3/02:227-233`). "The second hull that day not my own, and the first in this notebook I have gone anywhere in by my own choice; the morning was Page's call. I am noting it because the rule is the rule and I broke it" (`p3/02:234-238`; ruling 94 (5)). "The Brook is next. The man in the chair. Goodnight." (`p3/02:242-244`).
- **K-1215-28** The Brook, withheld on purpose (CANON?-flagged `p3/03:25`; Q15.2 (a); ruling 33; ruling 97 (f) restored the comment). "I am not going to tell you where the Brook is. I have kept things from you before and told you I would come back to them, and this is not that. This one I am keeping. This notebook is for you, and I believe you are who I think you are, and I also believe a book can be read by someone it was not written for, and the Brook is still used. So: forty minutes in Evan's boat at a speed Evan had never run a boat at in his life, and the cold off the open lake so hard my face stopped being mine, and a shore, and a door. That is all the chart you get." (`p3/03:14-23`). "What it is, I will tell you. The Machine has had it longer than the Captive Mind has had names for its rooms. It is where the Machine puts what cannot be put in Flat Rock. For a hundred and seven years that has mostly meant paper. On the fifteenth it meant a man." (`p3/03:27-30`; 1895 + 107 = 2002: the Machine's 107 years, FS-09 orphan; the Brook "a shore, and a door"). The Nov-2003 Clay's "the Brook is still used" is in the present: the place exists in Nov 2003.
- **K-1215-29** Evan's account on the boat, heard. "Evan talked on the way, because Evan talks when he is frightened, in short sentences, like a man reading a list. The twins had gone down at seven that morning. Kango and Kongo, from the Hill, the two loud boys who had got the door open the night before with a boat battery and a coil and the one cold square on the whole door, gone back down before church to look at what they had done, with the lanterns and a wrench the size of a leg. And at the end of the corridor, at the door, with the door open the way they had left it and the dark of the room beyond, a man. Not in the room. At the threshold. Standing in the warm place at the bottom of the mountain with both his hands flat on the metal, the way I had put mine on it on the second of the month. 'He didn't run,' Evan said. 'Kongo said he looked round at them like they were late. And he took his hands off it and put them up and said, *Take me to your president.*' ... 'He walked. The whole way up, Clay, a quarter mile of corridor and two boys with a wrench, and he walked in front of them and didn't look back once.'" (`p3/03:34-58`; ruling 94 (3); ruling 85 Q3, Q4). "I did not understand it then. I am leaving it there." (`p3/03:66`): Nov-2003 Clay holds a second read he withholds; Oasii's Godrick side (writer-side, FS-83). "In the warm place at the bottom of the mountain": the corridor's warm point (Ep 2 `08`).
- **K-1215-30** The room and the people, observed (CANON?-flagged `p3/03:85`; ruling 94 C accepted). "The room has a chair. ... it is a room built around a chair, and you cannot stand in it without being on one side of the chair or the other. I have told you I say things well. In a room like that, saying things well is the whole weapon, and I know what I am when I pick it up." (`p3/03:70-78`; the Captive Mind's Interrogation Room "four times in three years", `p3/03:73-74`; `bible/captive-mind.md:62-67`). "Huron was there. Of course he was. Evan. The twins against the wall, Kango with the wrench still, Kongo with his arms folded and a look on him I had not seen on a farm boy before, which was *shame*. And one of the Pinker brothers by the door, the one who does not talk, with his coat open." (`p3/03:80-83`). "Roytoy Pinker" is the sheet's name for the silent brother; the prose names none (CANON? text).
- **K-1215-31** Oasii, observed. "Fifty, or near it. A good coat, dark, the kind the Board wears, with the collar turned down neat as though he had dressed for the chair. Grey in his hair at the sides and none on top. A face that had been out of doors. His hands were tied to the arms of the chair with dock line, which is what we had, and he sat with them open on the wood, palms up, the way you show a man you have nothing in them. Somebody had hit him. Before I got there. His mouth was cut at the corner and there was blood on his collar that had dried and he had not asked anyone to wipe it. He looked at me when I came in the way you look at a boat you have been waiting on. 'Mr. Brun,' he said." (`p3/03:94-106`). "Nobody calls me that. My father was Mr. Brun. Vance had said it on my dock on the second and I had corrected him. I did not correct this man. I understood from the way he said it that he had known there was a Mr. Brun before me, and that he was not going to tell me how." (`p3/03:108-112`; Ep 2 `05`). "'Oasii,' he said, when I asked. '*Mister*, if you were raised that way. I hear you were.'" (`p3/03:129-130`). Writer-side: a Godrick who knew the Bruns (FS-83); the page reads it as a man who knew Clay's father.
- **K-1215-32** "That stops", own and observed. "'Who hit him.' The Pinker did not move. Kango looked at the floor. Kongo said, 'It was before you —' 'That stops,' I said. 'Now. Whoever he is, that stops.' The Pinker looked at me a long time and then lifted his chin a quarter inch, which from a Pinker is a treaty. Nobody touched him again. I want that on the page before anything he said is on it. I have hated that room since, and I did not let anyone hit him. It is not much. It is what I have." (`p3/03:114-125`). Clay's order; the Pinker (by implication the one who hit him) concedes.
- **K-1215-33** The method, Nov 2003. "I am going to do with him what I did with the old man in the house on Friday, and with my own mouth on the Step. Not the transcript. I had him in that chair the better part of an hour, and most of it was a boy asking the same question four ways and a man declining it four ways with the same patience. You need the lines that have come back to me since, in the order they have begun to recur, and what I did with each one, which was mostly nothing." (`p3/03:132-138`; the Jump-speech discipline, `bible/jump-speech.md:88-104`; ruling 94 (4): "better part of an hour"). Seven lines: K-1215-34 to -40.
- **K-1215-34** Line one: the letters, heard. "I asked him what he was. He looked at me for a while, at my face and not my eyes, the way you read a chart. 'You know what we're called,' he said. 'I can see it on you. Somebody's said the letters to you, and not long ago. You've still got the shape of them in your mouth.' I had. A man in a house had said three letters to me on Friday, among a great many other things I am not giving you in this entry, and I had said them once since, on Saturday, at my own table, to people who were mine, and to nobody else, and this man in a chair read them off my face like a date off a stone. 'Then we can skip the part where I spell it,' he said. (Flag: *he read it off my face.* Who else has been reading my face, Joel. I have been so proud of it.)" (`p3/03:142-160`; ruling 94 (1)). Oasii reads the ETA letters; Clay does not say the word "ETA" to him; it is "three letters", never spelled on the page here. The Machine knows (ruling 85 Q2; K-1215-00).
- **K-1215-35** Line two: scale and time, heard (15-A CHOSEN; Q15.2). "I asked how many. 'How many do you think?' ... 'More than your Board has coats. More than you've got boys to put on docks. We're not a *boat*, son. You keep thinking a boat came up the lake in the fall with the wrong people in it. Nothing came up the lake. We've been on this water longer than your friend's legend has been telling it wrong at fires.'" (`p3/03:164-173`). Clay: "I want to stop there, because I did. He knew about the fires. He knew about Pete. He knew that a boy on my dock stood up to tell a legend the way other men lay tile, and he knew the legend had the facts wrong, and there was exactly one person at that fire on the first of December who could have carried it to a man like this one. I did not say her name in that room. You know whose fire it was and who was in a hood beside me, and you can do the arithmetic I did with my hands flat on the back of a chair." (`p3/03:175-185`). **Clay reaches, by arithmetic, that Lamar carried Pete's legend to the ETA** (she is "in a hood beside me" at the Dec 1 fire); he names no one. Oasii: the ETA "has been on this water" longer than the legend, which Oasii himself calls "a hundred years" (K-1215-38). Clay's reading is his own; Oasii says nothing of Lamar here.
- **K-1215-36** Line three: "Where is she?", heard (FS-84). "He asked *me* a question, and it was the only one he asked. 'Where is she?' Not *the girl*. Not a name. *She*, as if there were only one on the whole water and we both knew it, and I stood there and did the thing I have been good at too long, which is nothing with my face, and he watched me do it, and nodded, slowly, as though I had answered. 'No,' he said. 'I didn't think so. Good.' *Good.* I have turned that word over for a week. A man tied to a chair asks me where the girl is that his people have been killing a city to find, and I do not tell him, and he says *good*, the way my father said it when I tied a knot right. (Flag: *good.* Boxed. I do not know what box it goes in.)" (`p3/03:189-207`). Clay does not say whom "she" is on the page; "the girl ... his people have been killing a city to find" is Sophie (Hark's Dec 13 line, K-1213-17). Clay reads that the ETA does not have her location. "Good" is boxed.
- **K-1215-37** Line four: Bishop, heard. "I asked him about Bishop. I had the name since Friday, with the three letters. The front room had it, Saturday, and nobody outside that room did. I said it to him, and the room changed. Not the man. The *room*. The twins came off the wall half an inch. The Pinker by the door turned his head. 'You've heard the name,' Oasii said. 'Then hear this with it. He's not a story. He's not an old man in a house that nobody sees. He is closer to you than you'd like and he has been close for longer than you've been alive, and he does not need to find the girl himself, because he has people for that, and I am one of them, and I am the one who sits nearest.' 'Then why are you in a chair.' He smiled with the cut side of his mouth. 'You tell me, Mr. Brun. You're the president.'" (`p3/03:211-230`; ruling 94 (1); ruling 75). Clay learns: Bishop is real and near; he has "people" to find "the girl"; Oasii is "the one who sits nearest" (the right hand; spine 15-A). "Close for longer than you've been alive" is not explained. "You're the president" keeps the Machine's title, with the Dec 14 gift of the Oust to the Machine known.
- **K-1215-38** Line five: the list, "reading", heard (rulings 52, 33; CHOSEN edge; FS-85; Q207). "I asked him why. Why these. Why a principal and a woman who baked bread for other people's kitchens and a girl who sang. I had said it at my own table on the fourth, in the chair at the end of the oak, with twenty-five frightened boys along the wall: *they are not shopping for us*. I had said it well. I asked him why these, and he told me. 'Nobody on this water died by accident,' he said. 'Not one. Not the man at your school. Not the woman with the bread. Not the girl who sang on your boat with the sound down.' He let that sit. 'You've got the list, son. You say it at your fires. You've been saying it for a hundred years and calling it a legend. Who do you think wrote it down first?' I did not answer. He did not need me to. 'You told your table they weren't shopping for you,' he said. 'That was true. They were never shopping. They were *reading*.'" (`p3/03:234-255`). Clay: "What I had was five names from a legend on my dock, and three of them with a stone in the ground, and a man in a chair telling me the legend was a list, and I understood that I had been counting the dead by the week for six weeks and they had been counting them by *name*. I did not understand what the list was *for*. ... 'That's above the chair I'm in.'" (`p3/03:257-270`). **Clay learns: the dock legend's five families are the ETA's list, the killings are chosen ("reading", not "shopping"), "three" of the five already have a stone (Snyder, Wittle, Taylor; the five are Snyder, Stone, Zanaty, Wittle, Taylor, `bible/coherence.md:163-174`, never listed by name in Ep 15); not what it is for.** "The man at your school" (McWaters, the principal, this keeper's reading: Clay says "a principal" at `p3/03:238`), "the woman with the bread" and "the girl who sang on your boat with the sound down" (Whitney; Ron as the source, ruling 52) are the dead Oasii names (keeper-3 B. SMALL: "bread" is Mrs. Zanaty's, alive; "a woman who baked bread" at `p3/03:238`, `p3/03:246`).
- **K-1215-39** Lines six and seven, heard. The six: "I asked him what he had wanted in the room at the end of the tunnel. 'Same as you did,' he said. 'To see if it was true.' 'And was it.' 'You've been in there. You tell me.' He turned his hands over on the arms of the chair, palms down, the first time he had moved them. 'You've seen what's behind that door and you don't know what it's for, and I do, and I'm not going to tell you, because you'd do something stupid with it, and you're going to need to not do anything stupid for a while yet.' *For a while yet.* Hold that one. I am." (`p3/03:274-289`; ruling 94 C: palms down, the second time, Ep 18). Clay learns Oasii **knows what the door is for** and will not say; the ring is not mentioned (ruling 89: the Abyss knows the ring's role from Dec 14; Oasii never mentions it; checked). The seven: "'She was ours.' I did not move. 'You know that now. You've known it since Friday. She was ours for longer than she was yours, and she was good, and I'm not going to tell you she wasn't, because you'd know I was lying and I've told you nothing but the truth in this chair.' A breath. 'I'm sorry about the girl, Mr. Brun. I mean that. You won't believe it. I mean it anyway.'" (`p3/03:293-309`). "The way the old woman at Mondamin had said a name to the water" (`p3/03:297-298`).
- **K-1215-40** The second place he cannot find the lie, own. "That is the line. That is the one, Joel. Not the list. Not *reading*. Not Bishop closer than I would like. I had an enemy tied to a chair with dock line who had just told me the woman I loved had been his for longer than she had been mine, and then he said he was sorry, and he said it like a man at a graveside, and I could not find the lie in it. I have told you about the one place on the hill where I cannot find the lie. Now there were two, and the second was in the mouth of the man who had sent her." (`p3/03:313-323`). "The man who had sent her" is Clay's inference (Oasii's "ours", Lamar's "sent", K-1213-33): Oasii is the ETA side that sent her; not that Oasii personally did. "Sorry about the girl" echoes Hark's Dec 13 line One ("I am sorry about the girl", K-1213-42; Q200 item 4): two men say it. **Lamar "was ours"**: Clay's grief reading is whole; he does not read "was" as anything but past (the sheet).
- **K-1215-41** The order and the exit, own and observed. "I did not say anything to him. I stood at the wall and the twins looked at me and Evan looked at his watch and did not look at it, and I said, to the room, 'Hold him. Nobody touches him. Somebody feed him,' and went out into the cold and stood with my back against the outside of the Brook with my eyes shut until my face was mine again. Huron came out after a minute and stood beside me and did not say anything. That is Huron. 'Who was at the fire on the first,' I said, with my eyes shut. 'Sir?' 'Nothing. Get me home. Kennedy has her father at four.'" (`p3/03:325-339`). **Oasii is held at the Brook, tied, to be fed; no one is to touch him** (Clay's order; Dec 16-19 hold). "Who was at the fire on the first": Clay tests the list of the Dec 1 fire (K-1215-35); he does not say it to Huron.
- **K-1215-42** The line he cannot stop hearing, Nov 2003. "He was still saying it when I went back through the room to the boat. Not out loud. He was sitting with his hands open on the arms of the chair and his eyes on the floor and his mouth not moving, and I could hear it anyway ... *I'm sorry about the girl.* I have heard it every night since. I am hearing it now. Goodnight, Joel. Flat Rock is next, and a man walking into a shop." (`p3/03:343-353`). The scene's sign-off line (spine suggested scene 3).
- **K-1215-43** The return and the party, observed. "Huron ran me back in the Brook's own boat, which I am not describing either, and put me on my dock at a quarter to four with the light already going out of the sky the way it goes in the third week of December, early and all at once, as though somebody had decided. They were waiting. Kennedy on the end of the dock with her coat buttoned wrong and the hair in her mouth. Matt behind her in long pants, which told me more about how he had read the afternoon than anything he said. Page Pinker at the top of the dock, and when I came up the granite she said, 'Rachel and the other one are inside. My brothers have the house. I'm coming.' 'Page —' 'Four of you is a boat. Three of you is three kids. I'm coming.' She was right. She usually is." (`p3/04:16-32`). "Rachel and the other one are inside": Rachel and Sophie (Page does not name Sophie; "the other one" is Page's phrase). "I had been gone two hours with a man's voice in my head saying *where is she* and *good*, and I stood on my own dock and did not go up the bank to look at her" (`p3/04:36-41`): Clay does not go up to Sophie.
- **K-1215-44** The tail begins, observed. "Matt's boat. Not mine. The Fon Brun is the most recognizable hull in Laurel Park and the dinghy is the second, and Mr. Votolato had sat at a table with me on the fifth and nodded to me like a father, and he knew both my boats by sound. Matt's is a grey runabout that could belong to anyone and runs without a light, and I sat in the bow of it with the Pinkers' only girl behind me and Kennedy in the stern beside the boy who loved her, and went out the mouth of my water in a hull that was not mine for the third time in one day. Huron's boy had him. A kid from the Walk whose name you are not getting, in a jon boat with a rod he was not using, on the Votolato dock since noon by my order, who met us at the Flat Rock fuel dock with the rod over his shoulder and said, to me and not to Kennedy, 'He bought gas. He's in the Village. He's walking.' Kennedy took the hair out of her mouth to say, 'He always buys gas on Sundays. He never needs it.'" (`p3/04:45-63`; Q15.4 (a): Clay, Kennedy, Matt, Page). "The boy who loved her" is Matt; "the Pinkers' only girl": Page.
- **K-1215-45** Flat Rock Village, observed (CANON?-flagged `p3/04:80`; ruling 94 C accepted; Q15.2). "Flat Rock Village is neither [Melancholia Village nor Five Points]. It is the one place on this water that looks like somewhere else: a street, Joel, an actual paved street, a quarter mile of it running up from the Village landing between shops with glass fronts, as though a town from the other side of the mountains had been set down on the Flat Rock shore and told to behave. On the third Sunday of December with Christmas ten days off every window on it was lit and the street had people on it with their collars up, the only crowd I had seen on this water since the chairs went up in Five Points that was not standing on a slope. ... We tied at the bottom of it among forty other boats and walked up it the way everyone else was walking up it, four kids with their collars up, and nobody looked at us, and that was the point." (`p3/04:67-84`). "A quarter mile" with the Village's own water ("the window onto the Village water", `p3/04:99-100`); Sunday-evening open shops.
- **K-1215-46** The innocuous places, observed. "The tobacconist. Four minutes. He came out with nothing. A bench under the lamp outside the bookseller's, where he sat with a Sunday paper from somewhere else, the size of a city's paper and not ours, for eleven minutes by Matt's watch, with his hat on and his collar up, and did not turn a page. The cafe at the top of the street, the one with the window onto the Village water, where he took a table by the glass and ordered something and did not drink it, and the four of us stood in the dark of a doorway across the street and watched a man not drink coffee through a lit window while the radio inside played the one everyone's mother had bought that year, the slow one, the girl at the piano" (`p3/04:88-106`); Kennedy: "'He doesn't drink coffee.' ... 'He's never drunk coffee in his life. He says it's for people who can't sleep.' ... 'What's he doing, Clay.'" Clay: "nothing with my face, and said, 'Wait.'" (`p3/04:108-120`; the Ep 5 line "you can always tell from the small ones", flagged at `p3/04:122-124`; FS-86). "A Board member in a window holding a cup he did not want": Clay names him a Board member, not ETA.
- **K-1215-47** The figure, observed (ruling 52: Page's "I know the walk" accepted; FS-87; the flat hand, Ep 2/Ep 4/Ep 15). "A man came up the street from the landing. Long coat. Hat. Nothing else I can give you with my hand on this notebook: not his height, because the street slopes and he was below us; not his face, because the hat and the collar and the lamp behind him took it; not his age, because he walked like a man who had decided how to walk. He went past our doorway without looking at it. He went into the cafe. He did not go to the counter. He went to the table by the window and stood beside it, and did not sit down, and Mr. Votolato did not look up at him, and they spoke. Four minutes. Matt had his watch out. I could not hear a word ... and then the man in the hat put one hand flat on the table beside the cup — flat, Joel, the way the old woman put hers on the deck at Mondamin, the way I put mine on the door — and lifted it, and went out, and up the street past the top of it where the shops stop and the dark starts, and I did not send anyone after him, because I had three people and one of them was the daughter, and I would make that choice again. Page said, very low, behind me, 'I know the walk.' 'Whose.' 'I don't know whose. I know the walk.' She did not say more and I did not ask. A Pinker's eye is a Pinker's eye. (Flag: *the hand flat on the table.* Four of those now. Mondamin. The door. Sophie on Whitney's stone. A man in a hat.)" (`p3/04:128-164`). The flat hand's four: the old woman (Dec 2), Clay's own on the door (Dec 2, Dec 15 Oasii), Sophie on Whitney's stone, the figure. **Clay does not learn who the figure is; Page "knows the walk" and not whose** (writer-side: a man Page has seen walk; canon names none, `plot/part-3-forever-in-time.md:32-33`).
- **K-1215-48** Votolato passes and enters the clothier's, observed (nose beat; Ep 1 form; K-1212-48). "Then Mr. Votolato stood up, and left money on the table beside the cup he had not touched, and put his hat on, and came down the street toward us, toward the landing, and Kennedy went so still beside me that I put my hand on her arm without deciding to, and he went past our doorway close enough that I could have said his name, and he did not look at us, and he smelled — I am giving you this because it is what I have — of cold wool and the pipe tobacco he had not bought, and under it nothing. No coffee. He went four doors down. A clothier's. Men's. The kind with one good coat in the window on a form with no head and a brass rail inside and a man who measures you with his mouth full of pins. Lit. A wreath on the door. He opened the door and the bell on it went and he stepped in and the door shut behind him and the bell went again. That was six minutes past five. Matt had the watch." (`p3/04:168-183`). The clothier's is unnamed; whether it is the Dec 10 ticket's shop (K-1212-46; Q177) is not said, and neither Kennedy nor Clay mentions the ticket or the brass key (Q206).
- **K-1215-49** The wait, observed. "Four kids in a doorway across a lit street in December watching a shop ... Ten minutes. A woman went into the clothier's with a box and came out without it. Twenty. A boy went in and came out with a bag. Thirty. Nobody. 'He's being fitted,' Matt said, once, around forty minutes, and nobody answered him, and he did not say it again. At a quarter to six the lights in the other windows began to go. The bookseller. The tobacconist. The cafe, last, with the radio off first and then the lamps, so that the street went dark from the top down toward us like a thing being closed. At six the clothier's lights went off. The window first: the coat on the form going from lit to a shape. Then the inside, the brass rail, the back. Then the wreath, which had a small light in it, out. The door did not open. The bell did not go. Nobody came out, Joel. Nobody came out before the lights and nobody came out after, and we stood in the doorway and watched a dark shop with a wreath on it for ten more minutes by Matt's watch, and nobody came out." (`p3/04:187-218`). "The ring cold against my chest through the shirt and the man in the chair saying *good* in my head" (`p3/04:195-196`): the ring on its chain.
- **K-1215-50** The door and the alley, observed (nose; Ep 1 form). "Page went across the street. I did not tell her to. She put her hand on the door and it was locked. She put her face to the window with her hand over her eyes and stood there a long time, and came back, and said, 'Nothing. No light. No back I can see from the front.' There was an alley. Page and I went down it. Trash cans, a bicycle with no front wheel, a door with no handle on the outside, and I put my hand flat on it and it was cold, Joel, cold the way everything in this town is cold except the things that should not be, and I put my nose to the crack of it once and got nothing. Cold wood. Wet brick. No pipe tobacco. No wool." (`p3/04:220-232`). "Four of those now" counts Clay's own flat hand here as a fifth (the alley door); the flag's count is the four before. Clay learns: the shop is shut and locked, the back is a no-handle door; Votolato has left by a way they did not see, or is inside. He suspects nothing on the page; "cold the way everything in this town is cold except the things that should not be" echoes Dec 2's warm point.
- **K-1215-51** Kennedy at the glass, observed (FS-06; the Ep 1 line inverted). "She went across the street to the window of the clothier's, where Page had been, and she put both her hands flat on the glass, not over her eyes, flat, and her face between them, and she stood there looking into a dark shop with a headless coat in it, and she did not say anything, and she did not cry, and her breath went white on the glass and came back and went again, and she was fifteen years old, and I stood on the far side of a lit street watching Kennedy Votolato look for her father in a dark window, and I did not go to her, because Matt did, and because it was not mine to. He put his hand on her back. She did not turn around. After a long time she took her hands off the glass and the prints of them stayed there, two of them, the size of a sophomore's hands, going from white to nothing on the cold window, and she turned around and came back across the street with Matt's hand still on her back and the hair not in her mouth, and said to me, in a voice I had not heard her use before: 'I'm not going home.' 'No,' I said. 'I'm not going home before they *notice*, Clay. I don't care if they notice.' 'I know. You're staying at mine.'" (`p3/04:236-265`; ruling 94 (9); Ep 1: "home before my parents notice", inverted). "And we went down the dark street to the landing, four kids with their collars up, and nobody looked at us, and that had stopped being the point." (`p3/04:267-269`).
- **K-1215-52** The house, observed. "The house. Lit. The Pinker brothers on the bank, three shapes with their coats open. Rachel in the kitchen with the radio on the sill turned down to nothing, the way my mother kept it, and she looked at Kennedy's face when we came in and did not ask one question, and took her upstairs. Sophie in the chair by the window in the front room with a book she was not reading and the lamp off, and when I came through the door she looked up, the long look, and I said, 'He's gone,' and she said, 'Yes,' as if I had told her the time. I had wanted her hand at my parents' feet that morning and I had her face in the dark of my front room that night and I did not go to her then either, and I went up the stairs alone, and turned left." (`p3/04:273-286`). **Sophie's "Yes"**: she knows or accepts that Votolato has gone; "as if I had told her the time": ruling 46 (oddness; FS-88). "Turned left" is the way to his room (the Brun house's stair).
- **K-1215-53** The bag and why he can open it, own (ruling 97 (a); FS-23; Q198; Q209). "Eleven days on the chair by my door and on the floor under the window and back on the chair. My father's leather school bag, the back pocket, behind the chemistry book, flat, with a grey rubber band on it doubled the long way. I have told you about my thumb under that band on the fourth. On the night of the fifteenth with Lamar in the ground and Kennedy's father in a dark shop and a man in a chair saying *she was ours*, I sat on the edge of my bed and took the bag onto my knees and put my thumb under the band and this time it came off. Here is what I knew before I opened it that I had not known on the fourth, and it is the whole of why I could. The hand on the tab. The block capitals I would know anywhere and had never seen attached to a wrist. I had seen the wrist on Friday, in a house I am not going to give you. The fifth man in the thing I built, the one who asked through Huron not to be met, the one whose name a boy from the Board had said on my boat on the second with no face to put to it: I had the face now, and it was old, and it was the face of a man a legend on my dock says cannot leave this water, and he had sent me a folder about my girlfriend on the fourth, in my hand, and I had carried it unopened for eleven days. I knew whose it was. That is why I could open it." (`p3/04:290-316`). **Clay states he knows Van Buuren (Abyss's fifth man; Vance's name, Dec 2) is Hark (the old man on Friday)**: not on Dec 13's page (K-1213-54: "the same man", no alias; Q198); it may be Ep 14's (Q209). The wrist and block capitals match (Ep 4 `15:198-205`, K-1204-18).
- **K-1215-54** What the folder holds, read tonight, own (FS-23; ruling 97 (a); ruling 33 Q15.3 (a); Q15.3's "short of the confession"). "Eleven pages. I counted. ... A school record: Laurel Park, the fall of her first year, a transfer with a stamp on it from a place I will not write because I do not believe it. A boat: a little aluminum thing with a hand light clipped to the bow, registered in her name the June before, which I knew, Joel, which I had sat beside at the foot of a dam. A house, the one on the water I had run her home to a thousand times, leased that same June to a name that was not hers and was not anybody's. Money, in a Park account, opened that summer, enough and no more. The Junior Board's roll. And so on, back to the summer she tied up under my spillway, and then the last page. The last page was not a record. It was a half sheet of the paper the hand always sends, and on it, in the block capitals, three words and two initials. THERE IS NO BEFORE. — V.B." (`p3/04:320-344`). Clay learns: the Board's paper trail on Lamar begins the June before her first school year; no record earlier; her house is leased in a false name; the Van Buuren hand says "no before". "A place I will not write because I do not believe it": the transfer's origin is withheld, and Clay says he does not believe it (his reading: false). "The one on the water I had run her home to a thousand times" is Lamar's house (Ep 4 `16`, Ep 6). "Her name" on the boat is "Lamar Artare". **Clay does not learn** who she was before, where she came from (the page withholds it), or that she lives.
- **K-1215-55** The folder is not burned; "Not this week", own (Rule Number One; the Ep 1 rules). "That is what Vance had said on my boat on the second. *The Board has never been able to find the before.* I had put it on a shelf. On the fourth my own people put it in my hand and I put it in a bag. On the fifteenth I read it off a half sheet in the hand of a man who turned out to be five thousand years old, and I had carried it eleven days to find out what I had already been told twice. I did not burn it. I thought about it a long time, and I did not, because Rule Number One does not permit a man to burn the part of the study he does not like. The band went back around the folder and the folder went back in the bag. Not this week." (`p3/04:348-358`; Ep 2 `05:410-431`, Vance: "no before"; K-1202-03; K-1204-18, -19). "Five thousand years old": Hark's own claim of Dec 13 (K-1213-47). "Not this week" is a forward hint: the folder is not hers to finish yet (ruling 93 N3, ruling 97 (a): Ep 21 27's "the folder he has read and still does not understand").
- **K-1215-56** The dam's line turned over, own (FS-23; the Dec 3 dam). "She had tied up under my spillway in a boat registered in June in a name that began in June, and she had come up the stair cut in the face of the dam and sat down beside a boy she had been sent to look past, and torn a piece of bread in half, and said *it sounds like it knows something*. And it did, Joel. It knew the whole thing, and it told her, and she sat there and listened to it tell her, and then she stayed three years. I do not know what to do with that. I am seventeen and I am angry and the only person who could tell me what the water said to her is in the ground up the Limerock under a stone I would not read, and there is no before." (`p3/04:362-374`; Ep 3 `10`-`11`). "A boy she had been sent to look past": Clay's reading of "sent" (K-1213-36); the dam "knew the whole thing" is the dam as a thing that speaks (Ep 3 CANON?, Q38). **Clay says "in the ground ... under a stone"; he believes she is dead.** Nov-2003 Clay does not know she lives.
- **K-1215-57** The sign-off, Nov 2003 audience. "Goodnight, brother. Tomorrow there is a meeting across the water, and I am going to it, and I am going to tell you now, from where I sit, that I should not have gone alone. You will have it when it comes." (`p3/04:377-380`; spine Dec 16: Clay is taken). A forward hint into Dec 16 (the meeting across the water; "should not have gone alone"); the audience is told the next day is a meeting, not a taking (the page does not say "taken"). Nothing in Ep 15 states Clay is taken: the "meeting" is his word.
- **K-1215-58** The day, Nov 2003 audience (this keeper's summary of the day's flags; the prose has no closing summary). The flags drawn: *my eye went past her. Twice.* (`p3/01:156`); *the row. Three, and three, and one, and four.* (`p3/01:265-267`); the space left for Sophie (`p3/01:284-285`); *the fire laid by a Pinker* (`p3/02:25-26`); *she watched the ring all the way out* (`p3/02:145-146`); *he read it off my face* (`p3/03:159-160`); *good.* (`p3/03:207`); *he doesn't drink coffee* (`p3/04:122-124`); *the hand flat on the table* (`p3/04:163-164`). The audience holds: Lamar in a closed box and a stone; Sophie a step behind; the Brook's chair and "reading"; Votolato gone into a shop; the folder's "no before". It does not hold: who the figure is; what the list is for; where the Brook is; what the door is for; where Pete is; that Lamar lives; who Clay is.

**Mon Dec 16 (Ep 16)**

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/05` to `p3/09`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text after the #62 reopen (ruling 60), the #54 reopen (ruling 94 Ep 16), the #119 read-through (ruling 96) and ruling 98 (4) at `p3/07:159-161`; one CANON? comment remains (`p3/08:52`); the sheet is `ledgers/episodes/s3e02-dec-16.md`. "Nov 2003" marks what Clay says he knows now and did not on the day. On the page: Clay all day; the first man and the woman (the white room; no names); Simone Westgrey (the cell, the shore); Pete, Mr. Taylor, Mr. Bruce, Juztin and Tinanthony Pinker (the breakout); Page and three Pinker brothers (the dock); Rachel and Kennedy (the kitchen); Sophie (reported only). Held (see the curve): that Clay is the boy, Andrew's alternate self; where Pete went; Melancholia and the ark; that Lamar lives; that Votolato is ETA; Howl; the woman's name; where the white room is.

- **K-1216-00** (prior state; checked against the Ep 15 end-of-day state, `ledgers/episodes/s3e01-dec-15.md`, and the Dec 16 sheet's own item 9). **Match** with the Ep 15 sheet's end-of-day state (the Dec 16 sheet, item 9): Clay home, ring on its chain, no sleep (`p3/05:22-29`); the folder back in the bag "after one" (`p3/05:24`; Ep 15 `p3/04:355-358`); Sophie, Rachel and Kennedy in the Brun house, three Pinker brothers on the bank, Page with Clay (`p3/09:23-28`, `p3/09:56-60`); the dinghy at the dock "since Saturday" with three Pinkers above it (`p3/05:66-70`; Ep 15 `p3/02:15-19`); "Tomorrow there is a meeting across the water ... I should not have gone alone" (Ep 15 `p3/04:377-380`) is paid at `p3/05:11-12`; Oasii held at the Brook (not mentioned). Hull count: the Ep 15 funeral launch is now named (`p3/05:66-68`, ruling 94 (5); Q210 item 1). **Seams, for the fold:** (1) Ep 15 `p3/02:172` "I had him back before the next sunset" against Pete reaching Clay "in the dark" (`p3/08:105-107`; Q215). (2) Ep 14 is not folded: the Machine's "front room" Saturday state, the Abyss's reading of the ring (Ep 14) are not re-checked here.
- **K-1216-01** The frame, Nov 2003 audience. "Monday, December 16, 2002. / Joel. / I told you last night I should not have gone alone. Here is the going." (`p3/05:7-12`); "I am going to do this day in short pieces, because that is how it came, and because the long sentences I have been building for you since the first of the month do not survive what happened on the sixteenth. They break. I have tried. So: pieces. You will put them together faster than I did." (`p3/05:14-18`). Vantage: "eleven months" (`p3/06:185`, `p3/08:123`, `p3/08:198`, `p3/09:195-196`); "I understood it, finally, in November, writing this, and not before" (`p3/06:185-186`).
- **K-1216-02** No sleep; coffee standing up, own and observed. "The folder went back in the bag after one and I lay with the blinds up and a man's voice saying *good* and a girl's saying *yes*. Around six I stopped pretending and went down and made the coffee, plain, and drank it standing up, the way she used to. / I noticed that. I put the cup down." (`p3/05:22-29`). The voices are Oasii's "Good" (Ep 15 `p3/03:207`) and Sophie's "Yes" (Ep 15 `p3/04:282`). "The way she used to" is Lamar; he does not say so.
- **K-1216-03** The meeting moved to the Walk, and why, own and heard (Q16.1 (a); ruling 33; `bible/world.md:109-110`). "The meeting was at nine. Plantation Walk. / Not the Captive Mind. I had called it to the Walk on Sunday afternoon from the Brook's boat, through Huron" (`p3/05:33-37`; ruling 96: the afternoon, from the Brook's boat). "A man had stood at the end of our tunnel with his hands on our door ... on Sunday morning a man in a Board coat had walked down a quarter mile of our corridor and put his palms on the one thing under this water that matters, and nobody had seen him go in. So I did not trust the house ... I moved the table across the lake to the second place, the one on the Walk we keep for when the first cannot be used and have never once needed in my lifetime." (`p3/05:39-53`). **The second place exists and is on Plantation Walk**; the Machine has kept it "never once needed" in Clay's life. Nothing in the prose describes it; Clay never arrives.
- **K-1216-04** "Never breached", the house's story, own (ruling 98; the Ep 15 reopen's cross-lane addendum). "I have told you the house has never been breached by a coat not ours; a Pinker walked it on the eleventh and that is a different thing. Every boy who has ever sat at that table has been told it, the way you are told a house is dry: nobody checks, because nobody has ever been wet." (`p3/05:39-44`; Ep 11 `p2/15:102-138`). The first president "to move the table": "(Flag: *the first president to move the table.* I am not proud. I am recording.)" (`p3/05:55-56`).
- **K-1216-05** The dinghy and the rule, own and observed. "Alone, so the dinghy. The rule is the rule and it was my father's, and on the sixteenth it nearly killed me, and I would run it the same way tomorrow." (`p3/05:62-64`). "She had sat at my dock since Saturday ... three Pinkers on the bank above her for the whole of Sunday, and I went down to her at half past eight on Monday with my father's bag over my shoulder and the folder in it and the ring on its chain, and she started on the first pull the way she always does, and I put my nose down to the cowling once out of habit, hot oil and cold water and nothing else" (`p3/05:66-75`). "I am going to leave that paragraph exactly where it is. You will see why." (`p3/05:77-78`). The nose beat is rendered (the cowling, `p3/05:73-75`). The rule: "You do not carry a passenger in a boat that is only big enough for your own mistakes" (`p3/06:115-117`; the rule explained "to you twice").
- **K-1216-06** The boat at the bend, heard (rendered; the Rachel register). "The Limerock was empty. Monday, half past eight, the morning after three funerals, and nobody was going to school by boat ... The boat was behind me at the bend. ... I did not see it. I *heard* it, the way Rachel hears boats, which I had never done before Sunday and have not stopped doing since. An engine behind me at idle, matching mine. Not a school boat; there were no school boats. Not a Board launch; I know that note. Something middling." (`p3/05:82-98`); "(Flag: *matched me.* A boat that matches you is not lost.)" (`p3/05:105`). It matches at a quarter throttle (`p3/05:100-103`).
- **K-1216-07** Five Points and the count, observed (own knowledge of the stick-boat cut). "Five Points is the only place on the lake where a small boat can lose a bigger one" (`p3/05:111-115`); the route: main cut, the first bridge, "the third canal right, the narrow one, and the second left, and under the low bridge where you lie almost flat, and came out in the back basin where the stick boats tie up", the engine cut under the fish market wall; "I counted to three hundred. I am good at counting."; out "the cut behind the market that only the stick-boat men and Laurel Park boys know, into the open channel on the far side of the Points, with the Walk a mile ahead" (`p3/05:122-136`). Nobody on the decks; "the chairs still up" (`p3/05:122`).
- **K-1216-08** "The fastest thing on the water", own. "I felt *good*. I had lost a boat in Five Points at seventeen in a dinghy my parents built me, the way I had lost Board launches and Zirconia boys and once, at fifteen, Pete ... I was the fastest thing on the water and nobody knew where I was. / Thirty seconds." (`p3/05:138-146`); it returns as the cuss (K-1216-17).
- **K-1216-09** The engine dies; the sabotage reading, own (ruling 60: objects accepted). "She died under me. Not a cough ... full open and screaming across the channel and then she was *not*, all at once, like a hand had closed over her" (`p3/05:150-156`); "Not fuel; I had filled her Saturday"; "I am not a mechanic, Joel, Pete is the mechanic, but I have had my hands in that engine since I was fourteen ... A line that should have been whole was not whole. A thing that should have been tight was not tight. Somebody who knew engines had been into mine and had done to it exactly as much as would let it run hard for ten minutes and then stop." (`p3/05:161-169`). "Ten minutes. Enough to get me out of the Park. Enough to get me through the Points. Enough to get me alone in the middle of the widest water on the lake, and not one minute more." (`p3/05:171-173`).
- **K-1216-10** "Under three Pinkers", the line not drawn, own (ruling 60: left undrawn; Q213 item 2). "(Flag: *under three Pinkers, at my own dock, since Saturday.* I am not drawing the line. I am looking at where it would go, and I do not like one end of it.)" (`p3/05:175-177`). He names no saboteur; the page has none. The Dec 17 reveal (Votolato) is not on this page.
- **K-1216-11** Three boats and the folder under the floorboards, observed and own (FS-23; ruling 60; ruling 98 (1); Q213 item 1). "Not one engine. Three. From three directions, the way Vance had said the Board had the name Van Buuren" (`p3/05:181-186`; Ep 2 `05`); about nine seconds thinking about the December water, "I am not ashamed of thinking about it" (`p3/05:195-198`); "I took the folder out of the bag and I put it under the floorboards at the stern, in the place my father cut for the spare line, flat, with the band on. I put the chemistry book back. I buckled the bag. I do not know why I did that either. It is the only thing in the whole day I did that I am sure was right." (`p3/05:204-208`). He does not say the folder is lost until the night (`p3/09:263-266`): "a boat I will never see again, in the middle of the widest water on the lake".
- **K-1216-12** The ambush, observed. "They were not Board boats. Dark boats, a kind I did not know, low, three men in the first and two in each of the others [seven], in dark clothes with nothing on them, no letters, no name, which I flagged even then" (`p3/05:212-217`); "Nobody said anything. That was the thing. On this water everybody *says* something" (`p3/05:219-221`); the first steps onto his gunwale "without asking the boat's permission, which you do not do" and puts a hand on his shoulder, "Not my father's hand ... This was the other kind." (`p3/05:222-230`); "I tried to shake it off. I am recording that"; a hood "that smelled of oil and somebody else's sweat and the inside of a boat"; "I was hit, once, on the side of the head, not hard, the way you hit a thing to let it know it has been hit." (`p3/05:231-236`). "No letters" is on the boats' sides; the three letters themselves (ETA) are written nowhere in Ep 16 (checked), and "Alignment" is not written either.
- **K-1216-13** The white room, observed (Q16.2 (a); the CANON? comment is stripped; the room is unplaced). "This room defeats the method. It had no smell, and the light was *all of it*." (`p3/06:11-13`); walls white, floor "painted stone or something like it", ceiling "*panels*, Joel, flat, the whole ceiling giving light the way the sky gives light, from everywhere, so that nothing in the room had a shadow" (`p3/06:19-26`); "I have thought since about what kind of people build a room with no shadows and I have one answer and I am not writing it" (`p3/06:27-29`); no window, the door behind the pole; a plain wooden hallway chair; his arms tied behind him "to each other, around something cold and round ... A pole" from floor to ceiling (`p3/06:31-37`); "They had left me my coat. They had taken my boots" (`p3/06:38-41`); "My head hurt where it had been hit. My lap was still wet from the channel." (`p3/06:43-44`).
- **K-1216-14** The first man's two questions, heard (the knowledge row: the ETA wants the old man and the girl). "He asked two questions. He asked them for two hours. ... 'Where is the old man.' / 'Where is the girl.' / That was all. *The old man. The girl.* No names. He did not need names; we both knew which old man and which girl, and the not-naming was its own kind of blow" (`p3/06:59-70`). "The first man did not have a face ... Forty. Fifty. A jaw." (`p3/06:51-57`). **Clay learns the ETA's two wants: Hark's location and the girl's.** He does not say "ETA" (the page writes no letters in Ep 16).
- **K-1216-15** What he gives, observed and own. "I knew a house. I had sat in it on Friday with the Pinkers in a ring and an old man in his door. I am not going to give it to you and I did not give it to him ... I said nothing at all. I had decided it on the water with the hood coming down ... the furniture face. The one I had taught three boys in a projection booth to wear. / I wore it." (`p3/06:76-85`; ruling 96, Ep 13 order). "He hit me with his open hand, across the face, the way you hit a boy, and then again, and then with the other hand, and after a while not with his hand. He did not enjoy it ... the way Mr. Fisher read names on a slope" (`p3/06:87-94`). "My mouth was bleeding by the second hour the way Oasii's had been" (`p3/06:104-105`). **He keeps Hark's house and Sophie's whereabouts to himself**; he does not know where Sophie is (K-1216-52).
- **K-1216-16** Oasii's "good", understood, own. "I thought about Oasii, in his chair, with his palms up, and I understood for the first time what he had meant by *good*, and I would have given a great deal to be able to tell him so." (`p3/06:105-108`; Ep 15 `p3/03:207`, FS-84). The *good* box he opened and shut on Dec 15 gets its first reading (that an enemy is glad he does not give a name), not a second (K-1216-24: still boxed).
- **K-1216-17** The father's rule, the cuss, own (ruling 94 (4): one cuss an episode in Week 3, ruling 69 extended; the register-arc). "I thought about my father's rule ... I had been so proud of that rule. I had explained it to you twice ... I am not going to blame the rule. I am going to blame the boy who heard an enemy tell him the shape of the war and went out the next morning as if the war were somewhere else. / I was so fucking *sure* of myself, Joel. The fastest thing on the water. Thirty seconds of it. That is what it cost." (`p3/06:112-131`). "a man in a chair on Sunday having told me to my face that they were on this water in force and had been for longer than the legend" (`p3/06:121-123`; Oasii, Ep 15 `p3/03:167-179`). The cuss is at himself, once.
- **K-1216-18** The woman, observed (Q16.3 (a): never again; unnamed). "I heard her before I saw her, heels on the stone behind me ... Fifty, or past it. Grey hair worn long and pinned up hard, like a woman who has decided about her hair. A dark coat, buttoned. A face that had been handsome and had let it go without regret. And eyes that did the thing Rachel's do, that *take* the second instead of giving it." (`p3/06:148-162`). "She *wanted* to be seen, and he did not, and that tells you which of the two of them was in charge." (`p3/06:153-156`). She wipes the blood off his chin with her thumb "Like a mother", then the thumb on a handkerchief (`p3/06:173-176`). "He asks the wrong questions. He always has. He asks where things are. Things move ... I ask who. Who doesn't move." (`p3/06:172-177`). The hair is "pinned up hard" so she does not read as Eve Laswell (sheet, Reopen #62).
- **K-1216-19** "I knew her longer than you did", heard. "'You were with her three years.' / Nothing. / 'I'm not asking. I know you were. I knew her longer than you did.' ... I had had Oasii say *she was ours* on Sunday and I had thought that was the worst sentence about Lamar I would ever hear from a stranger, and here was a woman with grey hair saying *I knew her longer than you did* in a voice with nothing in it, and I understood that Sunday had been the easy one." (`p3/06:188-197`; Ep 15 `p3/03:299-309`). Past tense throughout: nothing in her lines says Lamar lives.
- **K-1216-20** Lamar reported the girl to the ETA, heard (FS-01; FS-84; the Ep 18 look from the chair is this woman's, ruling 94). "'She was looking for something. The whole time she was on this water. You know that now; you've had the week to put it together. She was sent to find a girl, and she found that the girl was here, and she told us, and that is why we are here. You know all of that.'" (`p3/06:199-203`). Clay does not answer; the page takes "you know all of that" as true of the week's pieces (Dec 13 K-1213-33, -36), not as a new fact. The line is the source for Ep 18 `p3/15:224-225`'s "you were the one who had told them she was here" (keeper-3 raw, Ep 18 item 1).
- **K-1216-21** "A boy", heard. "'What you don't know is that she was looking for something else too, and she didn't tell us, and I want to know whether she told you.' / Nothing. But I want to be honest with you, brother: it was a different nothing. The first man's questions had hit a wall. This one went *in*, because I did not know what she meant, and she saw that I did not know ... 'A boy,' she said." (`p3/06:204-213`). Clay: "Lamar had been looking for a boy, for years, under the dam and the hill and the eggs, and had not told the people who sent her" (`p3/06:224-228`): the **"for years, under the dam and the hill and the eggs"** is Clay's own gloss, not the woman's words (K-1216-24). **Clay learns that the ETA believes Lamar hunted a boy and withheld him from them.**
- **K-1216-22** The honest blank and "No. You don't.", own and heard (rulings 2, 16-A; ruling 60: the early reveal removed). "*A boy.* Joel, I did not know what she meant. I want you to have that absolutely plain, with no later me laid over it, because the later me is sitting here with the pen and is not allowed to put what he has in the mouth of the boy against the pole. The boy against the pole heard *a boy* and had nothing. Not a shelf. Not a column. Nothing." (`p3/06:217-224`); "She had told me *it changes what you are* and *ask the dam* and *wait until you're ready* and not one word about a boy ... There was no boy anywhere." (`p3/06:230-235`; Ep 3 `11`). "'I don't know what you're talking about,' I said. / The first words I had said in that room." (`p3/06:237-240`). "'No,' she said. 'You don't.'" (`p3/06:248`); "She did not sound pleased ... As if my not knowing was a problem for her and not a relief." (`p3/06:252-257`). **The page keeps "the later me ... is not allowed" as the withheld second read.**
- **K-1216-23** "Possibly Pete", heard. "'Your friend,' she said. 'The big one. The captain. The one who went missing at the island and nobody noticed for three days.' / Pete. / 'Did she ever look at him?' ... 'Pete,' I said. / 'Possibly. It fits some of it. He's the right age and he was taken, and we didn't take him, and someone did.' ... 'You don't know that either. All right.'" (`p3/06:259-276`; ruling 60: "a boy, and about Pete"). **The woman says the ETA did not take Pete** (her only line on it; "someone did"). "nobody noticed for three days": Clay's own count on Dec 10 was "Four days", Fri to Tue (Ep 10 `p2/12:50-91`; noticed, Q215).
- **K-1216-24** The box, own (the *good* box and the third). "(Flag: *a boy. Possibly Pete. You don't know that either.* I am boxing it. I am boxing it beside *good* and I am not opening either box in this entry, because I did not open them in that room, and he is the one I promised you.)" (`p3/06:283-286`). "He is the one I promised you" is Pete (the Pete scene, Ep 16 `p3/09`, or the earlier promise of Dec 15 "You will have it when it comes"). The three boxes count in the cell: "three boxes now from three mouths in two days" (K-1216-37).
- **K-1216-25** The nadir, own (rulings 2, 60: the "I mean it the way she did" sentence is cut; the reader is left to doubt). "I had stood on the Step and asked seven boys *what is it all*, as though I were a man who already knew ... I have been so sure, brother, for so many pages, of what I did not know ... on the sixteenth a woman with grey hair asked me about a boy, and about Pete, and I had *nothing*. Not the form of an answer. Not a silhouette in the fog. She knew more about what the girl I had slept beside for three years had been looking at than I did, and the thing was somewhere on this water and I could not see it, and I want you to have the bottom of that, because this notebook has been a long walk downhill and that room is where the ground was. / I did not know what was in my own life. I am writing that sentence at the bottom of the hill and I am leaving it there." (`p3/06:293-308`). "somewhere on this water" (not "in my life"): the thing Lamar looked at is outside him, to the page's eye; "in my own life" is the one ambiguous clause (keeper-3 held: "left as reader doubt").
- **K-1216-26** Moved to the cell, observed. "They came for me after that. Two men. They cut the line off the pole and put the hood back on and walked me in my socks down a corridor that went down, and down, and the air got cold and then wet, and a door opened that was iron and not white, and they put me through it and shut it, and I was in the dark for the first time since the channel, and I have never been so glad of anything." (`p3/06:310-315`). "That is the room. The cell is next. There was somebody in it." (`p3/06:317-318`).
- **K-1216-27** The cell and the comfort of rust, observed (the nose form, rendered; sheet "Nose beat"). "Dark. Wet stone under my socks. Iron at my back where the door had shut. The smell of it after the white room came at me like weather: old water, rust, cold rock, and under it, faint, the iron that is under everything here, the Step and the Cup and the door, and I want you to know that I stood in the dark with my mouth bleeding and let that smell through my nose once, slowly, and was *comforted* by it. By rust. That is what the white room does to a person." (`p3/07:17-23`; FS-12). The hood "off. They had not bothered to put it back." (`p3/07:25-26`).
- **K-1216-28** The girl's voice, heard. "'You're the president.' ... A voice. Girl's. From my left, low, through something: bars, or a gap in the stone ... 'Don't say your name. They listen. I know who you are; I've been watching you for a month.' ... 'Sit down before you fall down. There's a wall behind you. Dry, mostly.'" (`p3/07:28-38`). "I did not see her face until the end" (`p3/07:44-47`); "My age, or a year on it ... The vowels were ours and the speed was not. She talked the way the twins work a wrench" (`p3/07:49-52`); "she was *not afraid*, Joel ... a girl who had done the arithmetic on being afraid and found it did not pay" (`p3/07:54-58`).
- **K-1216-29** "Simone. Westgrey.", heard; "the old man", own. "'Simone,' she said. 'Westgrey. You can say mine; they already have it.' ... 'Since about eleven. I came in after you. That was the plan; the plan was not to get caught doing it.' ... 'I'm new at this. Don't tell him.' / 'Tell who.' / 'The old man.'" (`p3/07:60-73`). "a girl I had never met said *the old man* in the voice you use for a teacher you are fond of and frightened of, and I understood before she said another word whose she was." (`p3/07:83-86`). **Clay learns her name**; he has "no people on this water that I have ever found" for her (`p3/07:9-13`) and "I will come to the stone in its day" (forward hint to Dec 20).
- **K-1216-30** "He sent me to get you out", heard. "'He sent me to get you out. I was supposed to be on the Walk when you got there. You never got there, so I came here, and here I am. ... He's going to be very dry about this with me, if there's a later.' / 'How did you know where —' / 'Don't. I don't know where. I know *how*, and how isn't mine to give you, and you wouldn't believe the half of it anyway. Ask him. He'll tell you less and it'll make more sense.'" (`p3/07:90-99`). **Hark's side knew where and when Clay would be on the Walk** (the Machine's second place, called Sunday afternoon, `p3/05:33-37`); how is "not mine to give". Clay laughs (`p3/07:101-105`): "a girl in the dark had just said about Hark almost the exact sentence Oasii had said about him on Sunday"; Oasii's Sunday lines on page do not say it about Hark (noticed, Q215).
- **K-1216-31** Simone's first line: this is their house, heard (16-B (A); ruling 33). "'You know what they're called. I can hear it; you've got the letters in your mouth. This is theirs. Not a place they're using. *Theirs.* They've had it longer than you'd think and they'll have it after tonight whatever happens, so don't learn the corridors, it won't help you.'" (`p3/07:115-121`). **The white room and the cell are the ETA's own house** (not a hired place). Simone hears "the letters" on him; the page does not say how (Clay has said the three letters aloud since Ep 14, Ep 15 `p3/03:151-155`).
- **K-1216-32** Her second line: they do not know her face; "He said you matter", heard (16-B (A); FS-05; Q213). "'That's the whole thing, Clay. That's why he asks where. If they knew what she looked like they'd have had her a year ago off a school dock. They know there's a girl. They know she's here. They know what she is. They've never once seen her and known it was her, and that's the old man's doing, and it's the only reason she's alive. It's the only reason you are too, probably. Don't ask me why. He said you matter. That's the whole of what he said and I've stopped asking him for more.'" (`p3/07:125-132`). **Clay learns the ETA does not know Sophie's face and that Hark said "you matter"**; the ceiling of why (16-B (A)). "(Flag: *he said you matter.* I am boxing it with the others. I have three boxes now from three mouths in two days and I am not opening any of them" (`p3/07:134-137`).
- **K-1216-33** Her third line: Bishop was Hark's student and partner; the break over "the one word", heard (16-B (A), CHOSEN, ruling 33; ruling 94 Ep 16 (1): Alignment written once; ruling 98 (4)). "'Bishop wasn't always the other side. He was the old man's. His student. His partner, for a long time, longer than you'd credit, the two of them going everywhere together. And they broke. ... Over the one word. You've heard that too; I can tell. The thing your parents stood in front of, that the girl has, that this whole place is built around. The old man thought it was a *gift*. Something you protect and pass on and don't touch. Bishop thought it was a weapon. Something you take and use. That's the war. That's all the war is, under everything. Two men who loved each other once and disagreed about what to do with a miracle.'" (`p3/07:143-154`). "The word she had not said had been said to me on Friday by the old man himself ... and I had carried it since like a stone in a pocket ... who called it *the one word* and did not say it, the way I gave it to you on the thirteenth and am not going to again." (`p3/07:156-161`). "'That's a long time to be angry.' / 'You have no idea,' said Simone Westgrey, 'how long.'" (`p3/07:163-165`). **Clay learns the shape of the war (a gift against a weapon) and that Bishop was Hark's student and partner**; the word is not said. "the thing your parents stood in front of" (ruling 94 (3); `bible/factions.md:217-223`: the Bruns protect, they do not hold).
- **K-1216-34** Her fourth line: Lamar, heard. "'I knew her. A little. From the other side of it, I mean; I was watching her for him, the way I've been watching you. She was good. You should know somebody on his side thinks so. She was the best I ever saw at being two things at once.' A pause, and then, quieter, not for the people who listen: 'I'm sorry. For what it's worth from a stranger in a hole.'" (`p3/07:173-178`). "Two in two days, Joel. Oasii in his chair and Simone in the dark. An enemy and a friend, both of them sorry about the girl, both of them sure she was good, and me with a folder under the floorboards of a dead boat that said THERE IS NO BEFORE. I am not going to reconcile that." (`p3/07:180-184`). **Hark's side watched Lamar and thinks she was good**; "I was watching her for him" (Simone's tense is past; no line says Lamar lives).
- **K-1216-35** Her fifth line: what she will not say, heard. "'No, I'm not telling you that, and not because I don't know some of it. Because he said not to, and because the once I didn't do what he said I ended up in a cell next to the person I was supposed to be rescuing. I've learned. ... You'll get it. From him or from her. Not from me in a hole. It's not mine.'" (`p3/07:186-200`). Clay asked why the girl, why this water, why the old man wanted him alive "when he had never once, in seventeen years, let me see his face until Friday" (`p3/07:186-190`). **"From him or from her"**: the answer will come from Hark or Sophie (Dec 21, from Sophie, ruling 2).
- **K-1216-36** Her sixth line: "he never sends just one", heard. "'Are you scared,' I said. I do not know why I asked it. I was. / 'Of them? No. Of him being disappointed in me? Yes. Of not getting you out?' She thought about it, honestly, in the dark, the way Sophie thinks about a question ... 'I was, this morning. I'm not now. Somebody's coming. I don't know who. He wouldn't send just me; he never sends just one of anything. So somebody's coming, and when they come, you do exactly what I say and you don't look back for me. Say yes.' / 'Simone —' / 'Say yes, Mr. President. I outrank you down here.' / 'Yes.'" (`p3/07:202-218`). **Clay promises to do what she says and not to look back for her**; the promise is the one he keeps on the shore ("She hit me", K-1216-46).
- **K-1216-37** The cell's close, own and heard. "I am going to leave her there, Joel, in the dark, with the *yes*. I have the rest of her and you will have it, but not in this entry, because I want one entry in this notebook where Simone Westgrey is alive at the end of it and talking in the dark about a man who never sends just one of anything." (`p3/07:222-226`); "We sat a while longer. She hummed. Not a tune. The way you hum to tell the dark you are still in it." (`p3/07:228-229`). Then footsteps "Not heels ... careful, and several, and coming *down*" and "a big man trying to be quiet on stone and failing, the way he had failed on my dock every Sunday of my life" (`p3/07:231-236`); Simone: "There. Told you." / The lock (`p3/07:238-240`). The "big man" is Pete (Clay does not say so until `p3/08:20`).
- **K-1216-38** Pete in the door, observed. "The door opened and there was a light in it and behind the light a shape I would know in a dark room full of strangers, and it said: / 'You're late, Mr. President.' / Pete." (`p3/08:15-20`). "Pete Mart in the door of a cell under the ground with a flashlight in one hand and something in the other hand that was not a stick, bigger than I remembered him, which is not possible, thinner in the face, which is, with ten days of beard on him and his eyes doing a thing Pete's eyes had never done in the whole time I had known him, which was *check the corners*. He checked the corners. Then he looked at me. Then he said the thing he had said on my dock on the first of December with a stick in his hand, and his voice did not have the smile on the back of it. / 'Can you walk.' / 'Socks.' / 'Socks is walking. Come on.'" (`p3/08:22-37`; Ep 1 `02:96`). **Pete is back and changed** (K-1216-54). "the thing he had said ... on the first" is "You're late, Mr. President" (said first at `p3/08:18`; Ep 1 `02:96`).
- **K-1216-39** The rescuers, observed (CANON? `p3/08:52`, ruling 94 C accepted as drafted; `characters/pete-mart.md:24-26`, `supporting.md:28-29`). "Behind him, in the corridor, in the shaking light: Mr. Taylor, with a shotgun, in the coat he had worn on the slope the morning before to bury his daughter. I want that on the page and I am not going to say anything about it, because he did not. He nodded to me. That was all. Mr. Bruce, the superintendent of our schools, the man who signs the thing that says you have graduated, with a ring of keys in one hand and a pistol in the other held the way a man holds a thing he knows how to hold, and his face was the face he wears at assemblies. And two Pinkers, Juztin and the young one, Tinanthony, with their coats open and the shapes out of the coats and in their hands." (`p3/08:41-50`). Five with Clay and Simone: "I saw her ... looked at the five of them in the corridor" (`p3/08:70-71`).
- **K-1216-40** "Mr. Bruce had the key", own (ruling 60: accepted as drafted and logged; FS-90). "'Her too,' I said. 'Next cell. Simone.' / Pete did not ask who. Mr. Bruce had the key. I have thought about that. He had the key." (`p3/08:54-57`). Clay "has thought about that" and does not say what he concluded; the superintendent holds the key to the ETA's house (`characters/supporting.md:74-77`: writer-side, a traveler). The page does not pursue it.
- **K-1216-41** Simone seen, "Never just one", "They've got six", observed and heard. "Small. Dark hair cut short, shorter than Sophie's, shorter than any girl's in the Park. A long face, plain and quick, with a mouth that had been laughing at something in the dark for an hour and was still nearly doing it. A bruise on the cheekbone, older than mine. Boots: she had kept her boots." (`p3/08:61-70`; "I am going to give you her face once and then I am not going to describe it again, because of what the face did an hour later", `p3/08:62-64`). "'Told you. Never just one.' ... Then to Pete, as if she had known him for years: 'Which way out.' / 'Up and left and then the water. We've got a boat.' / 'They've got six. Go.'" (`p3/08:74-80`). "an hour later" is the page's interval between the corridor and her death.
- **K-1216-42** Up the stone throat, observed (the nose form). "The corridor went up the way the one under Flat Rock goes down, and I am not going to think about that on this page. Wet stone, then dry, then cut stone with marks in it I did not stop to read. Mr. Bruce in front with the keys. Pete with the light down on the floor. Me in my socks, with Simone's hand flat between my shoulders pushing, the way you push a boat off a dock. Mr. Taylor. The Pinkers, walking backward half the time. ... I counted the steps because I count things. I lost the count at ninety when the air changed. Cold. Wet. *Outside.* Lake water in December, which is the smell of my whole life, coming down a stone throat" (`p3/08:86-101`). "the one under Flat Rock" is the Captive Mind's corridor (Ep 2 `08:174`; Ep 3 `10:126`). "marks in it I did not stop to read" (`p3/08:88`).
- **K-1216-43** The door in a bank and the boat, observed (Q16.2 (a); the exit is an unplaced lake shore; the CANON? comment is stripped). "The mouth of it was a door in a bank. That is all I will give you. Stone, and a door, and past the door a strip of shore in the dark with the water black beyond it and a boat on the water with its engine running and nobody in it, which is a thing the Pinkers know how to leave. / Mr. Bruce went out first. Then Pete, with the light off, who turned and put his hand back for me the way Lamar used to on the passage steps, and I took it" (`p3/08:105-114`; Ep 3 `11:314-315`). "seven people on a shore in the dark forty feet from a boat. / Forty feet." (`p3/08:115-117`): Clay, Simone, Pete, Taylor, Bruce, Juztin, Tinanthony (ruling 96).
- **K-1216-44** The shooting, observed. "A light. From the left, up the shore, where the bank came down. White, hard, the kind from the ceiling of the room, in somebody's hand. / Juztin said one word that I am not going to write down. / Then the noise. I had never heard it before. You have not, I think, if you are who I think you are, and I am not going to try to give it to you. It is not like the films. It is flatter and it is faster and it does not stop when you expect it to, and it was coming from the light and from a second place to the right of the light, and the stones on the shore were jumping. / Mr. Taylor's shotgun went off beside my head and I could not hear anything after that for a while, so what I have of the next part is what I saw." (`p3/08:126-140`). "Pete, down on one knee with the thing in his hand up ... The Pinkers, apart, moving, not down, the way men move who have done this before and who were taught by the same person. Mr. Bruce at the water with the boat's line in his fist, hauling it in, not looking back ... The light to the left going out, all at once, and the second place not." (`p3/08:142-148`). **Two firing positions on the bank; the left goes out, the right does not**; "I had never heard it before" sits against Ep 10's "Two shots" (`p2/10:87`; noticed, Q215). "if you are who I think you are" is the address to Joel (`p3/08:132-133`).
- **K-1216-45** Clay standing; Simone knocks him down; she does not get up, observed (16-A; FS-09). "I was standing. I should not have been. Everyone who knew what they were doing was down or moving and I was a boy in his socks standing on a shore looking at a light, because nobody had ever taught me what to do when the noise starts, because this is Nevermere and there is nobody to teach it." (`p3/08:157-161`). "She hit me. Not pushed. *Hit*, the whole of her, from my right ... I thought *she's knocked me down to get me down*, and I was grateful, and I started to say so. / She did not get up." (`p3/08:163-172`); "heavy in a way she had not been in the corridor"; "her hand ... open on the stones beside my face and not doing anything" (`p3/08:174-178`); "The noise stopped. I did not hear it stop; I saw Pete's face change and the Pinkers come up off the shore." (`p3/08:180-181`). The wound is not placed: "There was blood. I am not going to tell you where." (`p3/08:194-195`). **Simone Westgrey is shot on the shore diving onto Clay.**
- **K-1216-46** The minute, own and observed (the one decision over a record; Q213 item 6). "I am going to give you one minute, and then I am going to stop, because the minute is all I have that I trust." (`p3/08:187-188`); "Her eyes were open. Her face was the face from the corridor, the quick plain face that had been nearly laughing, and it was still nearly laughing, and that is the thing I cannot write past, that the face did not know yet." (`p3/08:191-194`); "She said something. I have been honest with you for eleven months and I am going to be honest now: I do not know what it was ... the shape of two words, maybe three, and no sound ... I have decided what they were. I am not going to tell you. It is the one thing in this notebook I have decided instead of recorded, and I know what that makes it, and I am keeping it." (`p3/08:198-208`); "Then her hand, the one on the stones, closed on my sleeve. Once. Hard. The way you grab a gunwale when the boat moves. / And let go." (`p3/08:210-213`). **Simone dies in his arms**; the page does not use the word "dead" until the boat: "a dead girl's face" (`p3/08:236`).
- **K-1216-47** The carry and the tiller, observed. "'Clay. *Clay.* Up. Bring her, we're bringing her, but up, *now*.' ... Mr. Taylor took her shoulders and I took the rest and we carried Simone Westgrey forty feet across a shore in the dark to a boat I did not know, and Mr. Bruce had the line, and Juztin was at the water with his coat open facing the bank and not moving, and we put her in the bottom of the boat on somebody's coat and I got in beside her and sat on the boards with my wet socks against her side and my hand on her face, and Tinanthony pushed us off, and the shore went, and the door in the bank went, and the light that had gone out stayed out, and the engine came up, and Pete had the tiller." (`p3/08:217-229`). "I did not know him, Joel. I sat in the bottom of a boat with my hand on a dead girl's face and looked up at my best friend and did not know him." (`p3/08:234-237`). "'She the one who got you down?' / 'Yes.' / ... 'Then she did her job,' he said, and that is a sentence Pete Mart would not have known how to say on the first of December, and I have thought about where he learned it, and I am going to let him tell you himself." (`p3/08:239-246`).
- **K-1216-48** The way home, observed (the nose form: "Cold. Wet." above; "willow and cold mud and the woodsmoke"). "We came up my own water a little after ten with no light on the boat. I knew it was my water by the smell before I saw the house: willow and cold mud and the woodsmoke off my own chimney, which somebody had lit, which meant somebody was in my house keeping it warm for a boy who might not come back to it, and I let that through my nose once in the bottom of the boat with my hand still on her face and I was nearly undone by it, and I was not, because there was a dock coming." (`p3/09:15-21`). **The hour: "a little after ten."** The Pinker brothers "did not stand up together this time. They had known the engine" (`p3/09:23-25`); Page at the dock's end, "her hand not in her coat", looks "into [the boat], at me, at what was beside me", then at Pete at the tiller "for a long time, and said, 'Captain.' / 'Page.'" (`p3/09:25-30`). "That is all they said. I have thought about it. It was enough." (`p3/09:32`).
- **K-1216-49** Simone's body is taken; Mr. Taylor's hand, observed. "They took Simone. The Pinkers and Mr. Taylor. I am not going to give you where. Mr. Taylor put his hand on the top of her head once before they lifted her, the way you put your hand on a child's head going past, and I thought about Whitney under the clay since yesterday and could not look at him, and he did not need me to. / I will come to her stone. I have said that. I am holding to it." (`p3/09:36-42`). Her place is withheld by Clay; the stone belongs to "its day" (`p3/07:12-13`).
- **K-1216-50** Rachel and Pete; Kennedy at the cloth, observed. "Rachel in the kitchen door with her arms crossed and her face doing nothing ... and then Pete came up the dock behind me into the light. I am not going to give you that. It is theirs. She did not run. He did not say *of course you did*. They stood a yard apart for the length of a breath and then there was no yard, and I went past them into my own kitchen and left them the dark." (`p3/09:48-55`). "Kennedy at the table in Rachel's sweater with her hair out of her mouth, who looked at my face and said, 'Jesus, Clay,' and got up and got a cloth and wet it and did not hand it to me, did it herself, the way the woman had with her thumb, and I let her, and did not think about the woman. I am thinking about her now." (`p3/09:56-60`).
- **K-1216-51** "And then I looked for the one I was looking for, and she was not there." (`p3/09:62-63`). Sophie moved, heard (15-B (B), ruling 33; CANON? at `p3/09:82` stripped; ruling 94 (2): "her house, on the rock above South Cove"). "'They moved her,' Page said ... 'Noon. When you weren't on the Walk and Huron couldn't raise you. Juztin took her up the hill.' / The hill. Her house, on the rock above South Cove, with the maroon window the whole Park has been looking at for four years. / 'Whose call.' / 'Mine.' ... 'You were gone and they were asking for the girl. I wasn't keeping her in the one house on this water everybody knows she's in. She didn't argue.' A beat. 'She said to tell you she'd be where you could find her.'" (`p3/09:67-79`). **Clay learns Sophie is at her own house** (no word "fortress" in Clay's mouth; ruling 94 (2): "the wall line is Dec 21's", ruling 27). "they were asking for the girl" (Page): the ETA, "they", asked for Sophie by name of "the girl", whom? The page says "they were asking for the girl" and does not say who (noticed, Q215).
- **K-1216-52** The chair, own. "I had been in a white room all day with a man asking me where the girl was, and I had not told him, and I had come home with a dead girl in the boat, and the one I had kept my mouth shut for was not in the house, and I wanted her there so badly that I had to put my hand on the back of a chair. / I did not know what that was. I am still saying that. I am saying it less often. / 'She's right,' I said. 'You were right.' / 'I know.'" (`p3/09:81-92`). "(Flag: *where you could find her.* I am not boxing this one. I am leaving it out on the table.)" (`p3/09:94-95`). "I am saying it less often" (Ep 10 `p2/11:195-203`; Ep 13).
- **K-1216-53** Pete deciding, observed. "He came in from the dock after a while without Rachel and sat down at my mother's table across from me in the coat he had come back in, which was not a coat I knew, and Kennedy put coffee in front of him without asking, and he put both his hands around it and did not drink, and we looked at each other across my mother's table for the first time since the sixth of December." (`p3/09:99-106`). "Pete tells a story the way other men lay tile. He did not do that. He sat with the coffee and told it looking at the coffee, in pieces, with the smile left off the back of every one, and he stopped in places and did not start again until he had decided to, and I had never once seen Pete Mart decide whether to say a thing." (`p3/09:113-118`). "(Flag: *Pete deciding.* The biggest flag of the day and the smallest thing on the page.)" (`p3/09:120-121`).
- **K-1216-54** Pete's account, one: the island and the man, heard (FS-35; rulings 10, 39; ruling 96: "up the back of the beach to piss"). "'Honey and the Pot ... The island. You were down at the water with — you were down at the water. I went up the back of the beach to piss. There was a man on the path.' / 'What man.' / 'White suit.' He turned the cup. 'Bright green tie. On the island, in December, at one in the morning, a man in a white suit and a green tie standing on the path like he was waiting for a boat, and he said my name. My whole name. The way the Board says it.' He stopped. He decided. 'He said, *Pete, I need you to come with me, and I need you to not make a sound, and I'm sorry about the party.*' / 'And you went.' / 'I went.' ... 'I don't know why I went, Clay. I've had ten days to figure out why I went and I don't have it. He said my name and I went. Like the brave ones off the Step.'" (`p3/09:125-143`). **Clay learns Pete was taken by a man in a white suit and a bright green tie** (the first hearing of the description by name of his own best friend; the first time the page gives the white suit to Clay).
- **K-1216-55** "Where." / "No.", heard. "'Where.' / 'No.' / Not *I can't*. Not *later*. *No.* Pete Mart said no to me across my mother's table and I want you to have that, because he had never said it to me about anything, not a boat, not a girl, not a dare off the rock at fourteen, and he said it about this the way Simone had said it in the dark, the way Oasii had said *above the chair*. Everyone this week has had a thing they would not give me and every one of them has said so to my face." (`p3/09:147-157`). **Where Pete was is held.** "'Then what.' / 'His name is Andrew Copeland.'" (`p3/09:159-161`).
- **K-1216-56** The name, heard (rulings 10, 39: the name arrives with Pete today; the first appearance, `p3/09:161`; Andrew is never on the page). "I had never heard it. I want that plain. I had sat across from the old man on Friday in my own front room and he had talked of a company and a founder and had not once said the founder's name, and I had not asked,, and on the sixteenth my best friend said it across a table and it was only a name. Two words. A man in a white suit." (`p3/09:163-167`; Ep 13 `p2/24:17-18`, `p2/24:83-98`: the old man in Clay's father's chair; the founder not named, `p2/24:98`). "only a name" reads as no recognition: the page does not link Andrew to the founder of the company Hark spoke of (Born Curious, Ep 13) in Clay's head (FS-79; Q213). The doubled comma at `p3/09:166` ("asked,,") is a typo (noticed).
- **K-1216-57** "The ways of a traveler", heard (the telling "was mine to do when it was time"). "'He taught me things ... I'm not going to tell you what, because you'd think I'd gone off my head, and because he said the telling was mine to do when it was time and it isn't. He called it the ways of a traveler. I don't know what that means either. I know what I can do now that I couldn't do on the sixth.' He looked at his hands around the cup. 'I know how to hold a tiller with a dead girl in the boat.' / Nobody said anything. Kennedy had stopped moving by the stove." (`p3/09:169-177`). **"Traveler"** is a new word in Clay's ear (the page does not gloss it); Pete: "I don't know what that means either". What Pete "can do now" is withheld.
- **K-1216-58** Ten days, the shore last night, heard. "'He sent me back,' Pete said. 'That's the whole of it. He kept me ten days and he taught me what he taught me and he put me on a shore last night with Mr. Taylor and Mr. Bruce waiting, like they'd been told where to stand, and he said one thing, and then I was here.'" (`p3/09:179-182`). "ten days" (`p3/09:141`, `p3/09:179`, `p3/08:26-28`: ten days of beard). **Mr. Taylor and Mr. Bruce were told where to stand by Andrew** (by Pete's report), i.e. the two adults were in Andrew's confidence. "last night" is Sun Dec 15 (Q213 item 5; ruling 69: stands).
- **K-1216-59** "*Protect Clay and Sophie.*", heard (16-A). "'What thing.' / Pete looked at me. / '*Protect Clay and Sophie.*'" (`p3/09:184-188`). **Clay learns that Pete's captor's last order names him and Sophie.**
- **K-1216-60** Clay's reading: "a job", own (16-A; ruling 2; the reader is left to doubt; Q213 item 11). "I heard it as a job. / On Friday the old man had told me *protect her at all costs*, and I had taken it as an *order*. The Pinkers had it. Page had it. And here was Pete with the same order from a different man and my own name on the front of it, and I heard my name the way you hear your name on a guard roster. Protect the girl, and the boy whose house she is in. Of course my name was on it. It was my house." (`p3/09:199-206`; Ep 13 `p2/24`: Hark's "protect her"). "I am going to ask you to do what you have been doing for eleven months, which is to see what he did not." (`p3/09:194-197`).
- **K-1216-61** "*so that's the boy*", own (16-A; the written-once misreading; ruling 60: "so that's the boy" stands alone). "And the woman. I had been asked that afternoon, against a pole, by a woman with grey hair, about a boy Lamar had been looking for. I had had nothing. She had said *possibly Pete*. And twelve hours later Pete walked into my kitchen having been taken by a man in a white suit who taught him things and sent him back, and I sat across my mother's table from him and I thought, in words, *so that's the boy*. / Pete. The boy was Pete. Whatever Lamar had been looking for on this water besides the girl, it had been sitting on my bench every Sunday telling a legend, and had been taken on an island by a white suit, and had come back with a tiller in his hand, and the question was closed. / I closed it. I put it on the shelf, and I want you to notice that I had told you yesterday the shelf was gone, and here I am putting a thing on it" (`p3/09:208-226`; ruling 96: "yesterday", Ep 15 `p3/01:318`). "(Flag: *so that's the boy.* I am not boxing it. I am not underlining it. I am writing it exactly as big as the boy wrote it in his head, which was small, and closed, and certain, and I am asking you to look at it for longer than he did.)" (`p3/09:228-231`). **Clay holds, as of Dec 16, that the boy Lamar sought is Pete.** (He is wrong on the page's second read; the page does not say so.)
- **K-1216-62** The questions he does not ask, own. "I did not ask where he had been, because he had said no. I did not ask what he could do now. I did not ask what Andrew Copeland looked like under the suit, or whether he had said anything about my parents, or about an old man in a house. I did not ask whether he had seen Lamar. / I want that last one on the page by itself. / I did not ask Pete whether, wherever he had been, he had seen Lamar. / I do not know why I did not ask it. I have a guess and the guess is not flattering and I am not writing it." (`p3/09:235-248`). "he went up to bed" (`p3/09:251`). Nothing hints that she lives: the unasked question is Clay's cowardice (sheet; negative-space Unit 16).
- **K-1216-63** The Artare Suite and the fork, observed. "Pete slept in the Artare Suite. I am putting that down and I am not going to say anything about it. Rachel took him up. The door at the end of the right-hand hall closed behind the two of them, and I stood at the fork at the top of the stairs where Lamar had turned her head a quarter turn on the third of December and looked down a hall at a time, and I turned left." (`p3/09:255-261`; Ep 3 `12:94-99`; the CANON? at `p3/09:268` stripped, ruling 94 C accepted: no file assigns the rooms). Clay slept in the Suite on Dec 9 and pushed its door on Dec 12 (Ep 9 `p2/08:71`, `p2/08:206`; Ep 12 `p2/17:49`).
- **K-1216-64** The folder in the lost boat, own. "The ring on its chain. The blinds up. The canal grey. The folder under the floorboards of a boat I will never see again, in the middle of the widest water on the lake, and I did not think about it once that night, and I am thinking about it now." (`p3/09:263-266`). He does not know whether the dinghy is recovered; ruling 98 (1): never recovered. "My hands are not steady. I am going to stop." (`p3/09:268`).
- **K-1216-65** The day, the sign-off, Nov 2003 audience. "That is the sixteenth, Joel. A run, a room, a cell, a shore, a kitchen. A woman who asked me about a boy, and a boy who came back knowing something I do not, and a girl who hit me off my feet and did not get up. And the one I had kept my mouth shut for all day, up a hill, where I could find her. / Tomorrow I went and found her. I am going to tell you now, from where I sit, that I should have left her there. / Goodnight, brother." (`p3/09:270-279`; the Dec 17 hook: Sophie's fetch; "I should have left her there" binds Ep 17).
- **K-1216-66** The day's flags, Nov 2003 audience (this keeper's summary; the prose has no closing list). *the first president to move the table* (`p3/05:55-56`); *matched me* (`p3/05:105`); *under three Pinkers* (`p3/05:175-177`); *a boy. Possibly Pete.* (`p3/06:283-286`); *he said you matter* (`p3/07:134-137`); *Pete deciding* (`p3/09:120-121`); *where you could find her* (`p3/09:94-95`, left on the table, unboxed); *so that's the boy* (`p3/09:228-231`, neither boxed nor underlined). The audience holds: the white room unplaced; the woman unnamed; Hark's agent dead; Andrew's name, white suit and green tie, the ways of a traveler, "Protect Clay and Sophie". It does not hold: where Pete was; who Andrew is beyond the name; who sabotaged the dinghy; who the woman and first man are by name; what Clay is to the ETA; that Pete is not the boy; where the folder is.

**Tue Dec 17 (Ep 17)**

Paths are `manuscript/part-3-forever-in-time/`, cited `p3/NN:lines` (`p3/10` to `p3/13`); Week 2 files are cited `p2/NN:lines`; Week 1 files are cited bare `NN:lines`. Line numbers are the current text (the #55 reopen, ruling 94 Ep 17; ruling 96 rider; ruling 93 N1; the #119 read-through). Two CANON? comments remain (`p3/10:151`, `p3/11:42`); no ECHO marker remains.

- **K-1217-00** (prior state; checked against the Ep 16 end-of-day state, K-1216-65 and the Dec 17 sheet's open question 1). **Match.** Clay awake three nights, ring on its chain, cut mouth, the dinghy "at the bottom of the lake or in somebody else's boathouse with a folder under her boards" (`p3/10:22-30`; Ep 16 `p3/09:263-266`; ruling 98 (1)); Sophie at her house on the rock above South Cove since noon Dec 16 (`p3/10:36`; Ep 16 `p3/09:67-79`); Pete and Rachel in the Artare Suite, Kennedy in the Brun house, the Pinkers on the bank (`p3/11:56-67`, `p3/11:87-91`); "Tomorrow I went and found her ... I should have left her there" (Ep 16 `p3/09:276-278`) is paid at `p3/10:9-11`. **Seams, for the fold:** (1) Ep 16's boots lost in the white room are answered: "boots I had found in the boathouse, my father's, a size too big" (`p3/10:25-26`; Q213 item 7). (2) Sophie's "where I'd be" (`p3/10:93`) is Page's relay, not a new message (`p3/10:93-96`). (3) Ep 14 is not folded: the Dec 14 Machine state is not re-checked here.
- **K-1217-01** The frame, Nov 2003 audience. "Tuesday, December 17, 2002. / Joel. / I told you I should have left her there. Here is the fetching." (`p3/10:7-11`); "the day in this notebook I would most like to have back and do differently, and ... I would do every piece of it the same, and ... those two sentences are both true" (`p3/10:13-18`). Vantage: "eleven months" (`p3/12:273`); "I wrote it on the third of December" (`p3/13:52-53`); "I went back in by it two days later and you will have it then" (`p3/13:288-290`); Kennedy's hair "went back on my dock on the twentieth" (`p3/12:242`). Clay is writing from after Dec 20.
- **K-1217-02** Three nights, the boots, the rule, own and observed. "I did not sleep. That is three nights. I am not going to keep counting them for you; count them yourself." (`p3/10:22-24`); "At five I was on the dock in boots I had found in the boathouse, my father's, a size too big, with the Fon Brun warming under me, because I was going to be carrying someone and the rule is the rule" (`p3/10:25-28`). The carrying rule (Ep 16 `p3/06:115-117`) is kept: the Fon Brun, not a dinghy.
- **K-1217-03** Page: "Then I'm in the boat", heard and observed. "'You're going up the hill.' / 'Yes.' / 'Juztin took her up. Juztin can bring her down.' / 'No.'" She "has looked at me a long time more in the last week than in the four years before it, and I have come to understand that it is how she decides whether to let a thing happen" (`p3/10:30-44`). Page stays in the boat at the iron ring "with her hand in her coat" (`p3/10:61`).
- **K-1217-04** South Cove, the third crossing, own and observed (the nose beat is the wall: "cold, smelling of nothing", `p3/10:66`). "I have given you this water twice ... I looked for the top of the hill this time, Joel. I want that on the page against the other two times I did not." (`p3/10:50-56`; Dec 5, `18:142`, `18:208`; Dec 15, Ep 15). "Arcadia's cat-engine never going to tie off there again" (`p3/10:52`); the iron ring "worn to a shine by the old man's hand, whose age I now knew" (`p3/10:58-59`; Hark, ruling 2; Ep 13 `p2/24`).
- **K-1217-05** The lamp lit, two knocks, observed. "Lit. The maroon lamp, on, in the fog, at six in the morning, so that the whole face of the rock above me was the color of the inside of something." (`p3/10:71-73`); "I knocked twice. I had knocked twice on the fifth. I did not think of that until the glass went up." (`p3/10:75-76`).
- **K-1217-06** Sophie dressed and packed, observed and heard. "She was dressed. ... in a dark coat buttoned to the chin, with her hair up and her boots on and a small bag on the floor by the bed, closed" (`p3/10:80-86`). "'You came yourself.' ... 'I told Page to tell you where I'd be. I didn't tell her to tell you to come.' / 'I know what you told her.'" (`p3/10:89-96`). She was ready to leave before he came; Clay records the fact, not a reading (ruling 46).
- **K-1217-07** Her two fingers on the cut, observed. "She looked at my face a while longer, at the mouth, at the side of the head, and she did not ask. She has never once asked me about my face. She put two fingers on the cut at the corner of my mouth, very light, the way you touch a thing to see if it is still wet, and took them away." (`p3/10:98-102`).
- **K-1217-08** "You have to come with me" / "I know", heard. "'To my house. Today. Now.' / 'I know, Clay. The bag's packed.'" (`p3/10:104-110`). Sophie has agreed before he asks; he does not ask how she knew (`p3/10:146`: "you ask Sophie once").
- **K-1217-09** The chalk wall washed, observed and own (CANON? `p3/10:151`, ruling 94 C: stands, ruling 93 N2; ruling 48: the wall holds words, dates and marks). "The chalk wall was gone. Not gone. *Washed.* ... four years of it, and the water had run down and dried in long pale streaks like a thing that had been crying, and the chalk was in a bucket by the door" (`p3/10:118-127`); "the room smelled of wet slate and nothing else. No burnt sweet. No lavender. Slate." (`p3/10:126-127`); "I let it through my nose once and I knew what it was. It was the smell of a thing being put away." (`p3/10:129-130`; the nose beat, rendered). "'When.' / 'Last night. When Page said you hadn't come back from the Walk.' / 'Why.' / 'Because if they took you they'd come here next, and I wasn't going to leave them a wall to read. Most of it was about the show anyway.'" (`p3/10:132-141`). Clay: "it was not true the way it had not been true on the fifth" (`p3/10:143-146`; Dec 5, Ep 5). "(Flag: *she washed the wall.* I have no column for this. I am starting one.)" (`p3/10:148-149`). He never reads the wall's contents on this page.
- **K-1217-10** Hand flat on the rock; the lamp off, observed. "she put her hand flat on it. The way she had put her hand on Whitney's stone." (`p3/10:157-159`; Dec 15); "the one gesture this water teaches everybody and nobody" (`p3/10:160-162`). She shuts her eyes for a breath, "All right"; she turns off the maroon lamp; "'Leave it,' I said. I do not know why. / 'No. If it's lit they'll think I'm in it. ... Let them think I'm somewhere else.'" (`p3/10:166-176`). The lamp the whole Park has looked at for four years is dark.
- **K-1217-11** The descent: Lamar's hand, the stopped half-beat, own and observed. "Her hand came back for mine on the steep part the way Lamar's used to in the passage, and I took it, and ... I noticed whose hand I was thinking of while I held it and that I made myself stop, and that the stopping was not hard." (`p3/10:182-187`). "It smelled of nothing and she did not look at it once ... the half-beat I saw on Sunday ... did not give it the half-beat once, and I do not know what that means, and I am putting it beside the washed wall in the new column." (`p3/10:189-195`; Ep 15 `p3/01:280`).
- **K-1217-12** "Morning" / "Morning, Page", observed. Page, in the Fon Brun at the pine, "looked at Sophie and said, 'Morning,' and Sophie said, 'Morning, Page,' as if they were meeting on a school dock." (`p3/10:197-199`). Clay unties from the iron ring (`p3/10:201`).
- **K-1217-13** She looks back once; "I've done this before", observed and heard. In the cabin doorway "where everyone stands", bag at her feet: "she turned her head and looked back up the cove at the hill, at where the window was, at the dark place in the rock ... Not a long look. The length of a breath. The half-beat she gives the wall, given to her own house." (`p3/10:215-222`); "'I've done this before.'" said "to the open cove and not to me" (`p3/10:224-228`). "I did not ask. I have told you. You ask once." (`p3/10:230`). The plan-sentence caught: "I have *written* that she would, in the plan I made for this entry ... I am leaving the sentence so you can see what I do when I am tired." (`p3/10:207-210`). **What it means he does not say**; "done this before" goes in the column.
- **K-1217-14** "I was *glad*", own. "I felt that I had her. That she was in my boat and in my keeping and nobody was going to take her out of either ... I was glad in a way I had not been since the Limerock on the first of December under the willows with somebody else in that doorway, and I knew exactly which night I was thinking of while I was glad, and I did not make myself stop that time." (`p3/10:233-241`; Dec 1, Lamar). The admission is on the page; it is the only time he does not stop.
- **K-1217-15** "I had her for twelve hours.", own, Nov 2003 audience. (`p3/10:243`; the #119 read-through and #126; `p3/13:263`, `p3/13:305`, `p3/13:307` agree.) A forward hint in the cold open's last line; "the day in this notebook I would most like to have back".
- **K-1217-16** The Brun dock as a landing, observed. "We came up my water a little after seven and the dock was not a dock. It was a landing. Boats tied three deep off the stone the way they had been at the Snyder house on the eighth ... Two Pinker hulls, low and dark. Mr. Taylor's. A Board launch, grey, canopy down, that I had never once seen tied at a private dock in my life. Three I did not know." (`p3/11:15-22`; Dec 8, Ep 8 `p2/01:115`). Page: "They've started." / "Started what." / "Being here." (`p3/11:24-28`).
- **K-1217-17** All four Pinkers; Willason seen again, observed (ruling 94 Ep 17 (1); ruling 26; CANON? `p3/11:42`, unruled for the look). "The Pinkers first, because they were on the bank before the boat touched. All four brothers. I had had three on my bank since Saturday and had seen the fourth once, on the slab at Panorama Cove on the thirteenth, one of three men I knew by shape until Page gave me their names afterward, and there he was again, Willason, the one between Juztin and the young ones, the one who looks the most like their father, with his coat open and the shape under it and a face like a man checking the weather. He nodded to me. I had never spoken to him." (`p3/11:32-40`; Ep 13 `p2/21:98-106`). Clay knows the name from Page after Dec 13.
- **K-1217-18** "Hold Willason on the bank", own, Nov 2003 audience. "I want you to hold Willason on the bank, Joel. With the weather face. I am going to need you to have him there." (`p3/11:44-45`); repeated at the scene's end (`p3/11:306`) and paid at `p3/12:153` ("That is where he went"). The page tells the audience before Willason dies.
- **K-1217-19** The Pinkers do not look at her, observed. "Sophie came off the Fon Brun with her bag and went up the dock between the Pinkers without looking at any of them and without any of them looking at her, and I understood ... that the Pinkers had been told who she was before I had. ... You do not look at the thing you are guarding. You look at everything else." (`p3/11:49-54`). Clay infers the Pinkers' orders came before his.
- **K-1217-20** Rachel's "east room. With me", heard (the room assignment is accepted, ruling 94 C; the Q212 item 5 precedent). "Rachel met her at the top of the dock. Rachel, who does not stand still, stood still. She took the bag off Sophie's shoulder without asking ... and said, 'You're in the east room. With me,' and Sophie said, 'All right'" (`p3/11:56-60`); "the room with Lamar's name painted on the door ... the Artare Suite. I have given you the story of the sign." (`p3/11:60-65`; Ep 3 `12:66`). On the stairs: "I thought, in words, *of course*, and I did not know whether I meant it the way Pete says it or the other way" (`p3/11:68-70`).
- **K-1217-21** The house as a list, observed. "The dock and the bank": the four Pinkers, Mr. Taylor "in the same coat", **Huron**, "who had come up the Limerock at some hour in the night ... He is sixteen, Joel. I am recording that he is sixteen." (`p3/11:81-85`; CANON? stripped, ruling 94 C accepts `p3/11:88`). The kitchen: Kennedy "in Rachel's sweater still, making coffee for people who had not asked, which was Whitney's job"; Matt beside her "not touching her, with his bald head bare" (`p3/11:87-91`). The front room: Pete "had moved the furniture", a table on its side across the cove door with a blanket, "Your mother'd kill me." / "Yes." / "Good. Means she'd've been here." (`p3/11:93-102`).
- **K-1217-22** The word Royal, given "half", own (the ECHO is settled; ruling 94 Ep 17 (3): the Park-joke clause and "boy-king" cut, rulings 2, 60). "On the twelfth I found a room in my parents' house that I had not known was there. In it there were papers. Some of the papers used a word about my family that I had not heard before that night, and in my parents' hand it was a *name*. The name of a thing you could belong to. And on the thirteenth the old man had used it in his house, with the Pinkers in a ring, and had used another word beside it that was my parents', and had not said much more." (`p3/11:110-121`; Ep 12 `p2/19:331`, Ep 13 `p2/24:54-64`). "I have used it twice in this notebook and I have not told you what it is" (`p3/11:110-112`). Clay does not say "Royal" aloud to them: "I stood in the door and said it in my head and did not say it to them" (`p3/11:126-128`). **He does not say what the word is on the page** (the word is "the Royals", the page's term; "the other word beside it that was my parents'" is Alignment, unwritten here).
- **K-1217-23** Five grown people at his mother's table, observed (the sheet's "six" is corrected to five; keeper-3 B). "five grown people sitting at my mother's table ... who had come to my house because a girl was coming to it, and who had not been asked by me" (`p3/11:123-128`). **Mr. Fisher**, "the Board's president since the twelfth, who breathes through his mouth, who had read three names on a slope on Sunday. He stood up when I came in." (`p3/11:130-132`; Q169 closed, ruling 96; Ep 12 `p2/18:57-59`). **Mr. Bruce**, "with the assembly face, who had had the key" (`p3/11:134`; Ep 16 `p3/08:56-57`). **Two I did not know**: a woman his mother's age in a coat from the slope; a Flat Rock man "who did not meet my eye" (`p3/11:136-138`). **Eve Laswell** in his mother's chair, hands folded, glasses pushed up into her hair, "amused in the way a person is amused who has read the last page" (`p3/11:140-146`); "Lavender. I had it before I had her face." (`p3/11:148`).
- **K-1217-24** Eve's first words, heard (Q17.2 (a)). "'Mr. Brun,' she said. Dry. 'You've brought my niece into a war. I assume you had a reason.' / 'The old man said to.' / 'Then you have a reason.' She took the glasses out of her hair and folded them. 'Sit down. You look like a boy who hasn't slept in three days and is about to make a speech.'" (`p3/11:150-157`). Eve calls Sophie "my niece" aloud; Clay "had a word for her too and did not use it" (`p3/11:162-166`). "I have stopped being surprised when the Laswell women are right." (`p3/11:159-160`).
- **K-1217-25** The aunt, unexplained, own (Q17.2 (a); 21-D (B): she stays an aunt to Clay until Dec 21). "(Flag: *the aunt at my mother's table, unexplained.* I am recording that I did not ask what Sophie's aunt was doing in my dining room with five people I had a word for ... I am boxing nothing. I am just putting her at the end of the table where she sat.)" (`p3/11:162-166`). Clay does not connect Eve to Sophie as her future self.
- **K-1217-26** The Captive Mind's Bunker, heard and own (17-B, ruling 27; the CANON? at `p3/11:197` is stripped). Mr. Bruce: "The Captive Mind. Your younger members. The ones who can't be here. They should be below, at the house, from today. The room under the bunks." Clay: "The Bunker. We have one. Every Machine boy knows we have one the way you know your grandmother has a cellar" (`p3/11:170-180`); "It had not been opened in my presidency or my father's." "'Open it,' I said. 'Shin has the key. Everyone under sixteen. Huron sends the word.'" (`p3/11:181-183`). "I am not proud. I am recording. It was right." (`p3/11:188-189`; "the one decision of the day I do not regret", `p3/11:170-171`). Clay learns the Bunker's under-sixteen cutoff from his own order; he does not see it done.
- **K-1217-27** The vow, own and observed (ruling 68: the parents' line cut). Noon, the front room, "everyone who was in the house" (`p3/11:201-212`). "I am not going to give you the speech ... there were only three" lines: "You know why she's here." / "They've been killing this water for six weeks to find her. They have taken one of us already and given him back changed, and they have a man in a chair across the lake who told me to my face they are not a boat. They are here. They will come here. And when they come, nobody in this house gives her up. Not for me. Not for any of you. Not for the house. She stays with us until there is not one of them left on this water" (`p3/11:218-229`; Ep 15 `p3/03:171`, "We're not a *boat*"; "one of us ... given him back changed" is Pete, this keeper's reading, Ep 16 `p3/09`).
- **K-1217-28** "At all costs", to her, and "she was *checking*", observed. "Then the third, and I said it to her, Joel, not to the room ... 'At all costs.'" (`p3/11:231-235`). "She looked back at me. The long look. And she nodded, once, the way you nod at a thing you have heard before and were waiting to hear again ... not that she agreed. That she was *checking*." (`p3/11:237-240`); "(Flag: *she was checking.* Beside the washed wall. The column has three things in it now and I have not named it.)" (`p3/11:242-243`). The phrase is Hark's of Dec 13 ("protect her at all costs", Ep 13) now Clay's own.
- **K-1217-29** "Hear him", Eve proud, the Pinkers' oath, observed. "Nobody said *we swear*. This is not that kind of water. Pete said, 'Hear him,' low, the way he had said it at the table in Five Points on the fourth, and the Pinkers along the wall did not move, which from Pinkers is the oath" (`p3/11:247-250`; Ep 4 `14:216`); Eve "said nothing at all, and her face did a thing I am going to describe once and not read: it was *proud*. Not of me. I do not know of whom. I have put it in the column." (`p3/11:250-254`).
- **K-1217-30** Pete gives everyone a place, own. "Then we went to our places, because Pete had given everyone a place, and I understood that my best friend had come back from ten days somewhere knowing how to give a house full of people places, and I did not ask him where he had learned it, because he had said no." (`p3/11:256-259`; Ep 16 `p3/09:149-153`). Clay does not give the places on the page beyond the afternoon list.
- **K-1217-31** The afternoon, observed. "Grey. The fog gone and the sky come down to take its place." (`p3/11:268`); the Pinkers in pairs, two on the bank and two walking the perimeter; "Mr. Taylor on my balcony with the shotgun across his knees in my father's chair, which I let him have"; Kennedy's coffee nobody drank; "Rachel upstairs with Sophie in the room with the name on the door, and I did not go up" (`p3/11:268-275`).
- **K-1217-32** "The other one", heard (the dinghy). "Sophie came down once. Three o'clock. ... 'Clay. Where's your boat,' and I said the Fon Brun was at the dock, and she said, 'The other one,' and I told her, the open channel, dead, Monday, and she nodded, and went back up, and I did not understand the question, and I understand it now, and I am not telling you." (`p3/11:277-282`). Clay tells Sophie the dinghy's place; **he does not say the folder**; the page's "I understand it now" is Nov 2003. The folder is not mentioned on the page after `p3/10:29`.
- **K-1217-33** The engine at 4:15, heard (matching, Ep 16). "A quarter past four ... Huron, at the boathouse door, said one word up the bank, not loud, and Willason Pinker turned his weather face toward the mouth of our water ... An engine. On the Limerock. Coming down." (`p3/11:286-292`); "Something middling. Something that could have been anyone's. I had heard that engine before. Behind me. At the bend. Matching." (`p3/11:297-300`; Ep 16 `p3/05:91-120`). Page: "That one shouldn't be on the water." (`p3/11:302`); "the last quiet sentence anyone said in my house" (`p3/11:303-304`).
- **K-1217-34** The boats in a line from both ways, observed (the flag "Somebody drew the house"). "One engine on the Limerock. Then three ... six of them, and more behind on the cove side where the Snyder water opens, so that they came at the house from both the ways a boat can come at it, and I understood standing on my own dock that somebody had drawn my house on a piece of paper and that this was the drawing." (`p3/12:16-23`). "(Flag: *both ways at once. Somebody drew the house.* I am not drawing the line to who. Nobody has told me and I am not going to guess at it on this page.)" (`p3/12:25-27`). **He names no one.**
- **K-1217-35** The first wave held, observed. Page: "Inside." (`p3/12:31`); Willason and Juztin "on the end of my dock" (`p3/12:34-38`); the white light from the lead boat; the noise "I will not give you"; "Juztin and Willason going down flat on the granite ... *answering*"; Mr. Taylor's gun shaking plaster down; "It *held*" (`p3/12:42-73`). "I saw a man go over the side of the third into my canal and not come up, and I did not feel anything about that, and I am recording that I did not." (`p3/12:62-64`). Pete at the cove door with the blanket off the table; Roytoy and Tinanthony at the kitchen corner; Matt "on one knee in my kitchen with a thing Pete had given him ... bald head bare and no coat ... not shivering" (`p3/12:66-73`; "Matt Smith who had buried his mother on Sunday", `p3/12:69`).
- **K-1217-36** The letters, seen written, own (rulings 2, 33: ETA never written on the page; the three letters are "the letters"). "Dark clothes. The same dark as Monday's boats. But across the chest of this one ... three letters. White. Stitched, not painted. The size of a hand." (`p3/12:94-96`); "I had been told them by an old man in a house. I had had them read off my face by a man in a chair and a girl in a cell. I had never once seen them *written*" (`p3/12:98-100`; Hark Ep 13; Oasii Ep 15; Simone Ep 16). "I am not going to write them here either. You know them." (`p3/12:106`). "(Flag: *three letters on a chest.* Plain. The war has a uniform and I had been counting it as weather.)" (`p3/12:114-115`). Monday's boats had no letters (Ep 16 `p3/05:212-217`); the letters are on the coats from today.
- **K-1217-37** The dead attacker, observed. Juztin drags him "up the bank to the boathouse door and left him on the gravel face down, and Huron turned him over with his boot"; Clay goes down two steps; "he was nobody. Thirty. A jaw. The face you are built not to remember, the way the man in the white room had been nobody ... *they are all nobody, that is how they do it*" (`p3/12:87-112`; Ep 16 `p3/06:51-57`). Huron: "Sir."
- **K-1217-38** Willason's death, heard and observed (ruling 90: first; ruling 26). Clay is inside: "I heard Juztin say his brother's name once, not loud, the way Rachel had said her brother's name across a fire on the first of December when she already knew the answer. / *Willason.*" (`p3/12:123-128`; Dec 1, `02:276-283`). He goes out after Page: "Juztin had him by the coat ... Willason's weather face turned up to the sky with the weather gone out of it" (`p3/12:135-142`). Page "took her brother's legs"; they lay him "on the floor of the slip where the dinghy should have been"; "Juztin closed his eyes with his thumb" (`p3/12:144-148`). **Clay does not see him shot**; he sees him dead. **Willason is Page's brother** (Clay says so on the page: "her brother's legs").
- **K-1217-39** Page's silence, observed. "Page stood up, and went back out to the bank, and her hand went into her coat, and she did not say one word, and she has not said his name to me since, and I have not asked her to." (`p3/12:148-151`). "I had held him on the bank for you, Joel. With the weather face. That is where he went." (`p3/12:153-154`).
- **K-1217-40** Mr. Fisher's death, told and observed (ruling 90: second; ruling 25). "I did not see that either. I am giving you what Mr. Bruce told me, standing in the door of my mother's dining room with the assembly face gone off him at last" (`p3/12:160-162`). "Mr. Fisher ... had been at that window with a pistol I did not know he owned, doing what the Pinkers were doing, badly ... He was on the floor under the window with the glass over him and the Flat Rock man I had not been introduced to kneeling beside him" (`p3/12:164-171`). Eve, standing, glasses folded: "'He read the names on Sunday,' which was not a sentence that meant anything and was the only sentence that did." (`p3/12:173-177`). "Two. In the house I brought her to. I want the number on the page." (`p3/12:179`).
- **K-1217-41** Mr. Votolato in the bow, seen, own (Q17.1 (a); 17-A; FS-06; the knowledge row "Votolato is ETA"). The pause after the second wave; Kennedy at the cove-side window, "Still" (`p3/12:190-208`). "The lead boat on the cove side had come in closer. Into the edge of its own light. A man standing in the bow ... legs apart, a man who had done this before, in the dark coat with the three white letters on it that I could read from my kitchen, and no hat." (`p3/12:210-214`). "No hat. I had seen him on a slope on Sunday with his hat in his hands at Mr. Fisher's shoulder. I had seen him through a cafe window on Sunday at a table by the glass. I had watched him go through a door with a bell on it and not come out." (`p3/12:216-221`; Ep 15 `p3/01:69-70`, `p3/04:140-216`). "he stood in the bow of a boat at the mouth of my water with his head bare and three letters on his chest and his hand up, flat, palm out, the way you hold a boat off a dock, holding the boats behind him *off*, waiting, and I knew the stance before I knew the face, because I had watched his daughter put her hands flat on a shop window in Flat Rock on Sunday and hold something off the same way." (`p3/12:221-227`; Ep 15 `p3/04:242-254`). "Mr. Votolato. / (Flag: nothing. There is no flag. There was never going to be a flag for this one.)" (`p3/12:229-232`). **Clay learns Votolato is ETA by sight, by the letters on his chest and his place in the lead boat; he is not heard speaking; no one says "ETA" on the page.** The VOTOLATO box is not mentioned (K-1217-47).
- **K-1217-42** Kennedy's hair, "Okay", "Give me one", observed. "She took the front piece of her hair out of her mouth with two fingers, slowly, the way you take a thing out that you have finished with, and she did not put it back, and she did not put it back for two days, not once, and when it went back on my dock on the twentieth I was glad of it, and I did not know until I wrote that sentence that it was true." (`p3/12:236-243`; ruling 93 N1). "She did not make a sound. Matt was beside her and he did not touch her" (`p3/12:245-246`). "Not *Daddy*. I had thought, in the door, God help me, that she would say that, because I am seventeen and I have read the wrong books. She said, flat, to the glass, in the voice she had used on the Flat Rock street when she said she was not going home: 'Okay.'" (`p3/12:252-258`; Ep 15 `p3/04:260-263`). "The word everyone on this water says when the thing is decided. Rachel on the Bricks. Sophie at my parents' feet." (`p3/12:260-262`; Dec 8; Ep 8). "'Give me one,' and held out her hand, and Matt looked at Pete ... and Pete ... did not say no. He gave her one." (`p3/12:265-271`).
- **K-1217-43** What Clay withholds about the arming, own. "I am not going to tell you what I think of that. I have had eleven months. I think several things and they are not the same thing and she is on the dock at the end of this with the rest of us and I am leaving the kitchen exactly as it was." (`p3/12:273-276`). "she is on the dock at the end of this" is the Dec 22 dock (a hard-rule survivor, spine; not a Dec 17 fact for Clay).
- **K-1217-44** The third wave: the Snyder bank, "they knew the bank", observed and own. "Full dark. A little after six. They did not come at the dock the third time ... they stopped wanting to be there" (`p3/13:16-24`); "They came up the bank ... From the *cove side* ... because nobody comes at Hillside Manor from the Snyder side ... They put men ashore in the dark in the pines a hundred yards up the cove ... and walked them along the bank under the willows, and the first we knew of it was Roytoy at the kitchen corner saying a word up the side of the house" (`p3/13:26-37`). "(Flag: *they knew the bank.* Nobody on the water comes at the house from the Snyder side. Somebody told them you could. I am not going to say the name I am not thinking.)" (`p3/13:39-41`). **He thinks of a name and will not write it**; the page does not say whose.
- **K-1217-45** "Cellar." and the cellar given, own (CANON? at `p3/13:65` stripped, ruling 27). "Pete said, 'Cellar.' One word, to the house, in the voice the Step pulls out of me" (`p3/13:45-47`). "you have had it twice in this notebook without knowing it ... Ten years of my father on his knees in it with a trowel. I have written that. I wrote it on the third of December about a man I thought loved old things." (`p3/13:49-54`; Ep 3 `09:206-207`; "twice", Ep 1-3). "The Brun cellar is cut stone, our granite, the oldest work in the oldest house in the Park ... a decade of Saturdays restoring joints in it that did not need restoring, with my mother in the archive with cotton gloves, and I used to think it was love, and I have begun to think it was *maintenance*." (`p3/13:54-59`). "At the back of the cellar, behind the racks my mother kept the preserves on, there is a wall. There has always been a wall. I had run my hand over it a hundred times as a boy and it was a wall." (`p3/13:61-63`). Clay's reading is "maintenance"; he does not say of what.
- **K-1217-46** The house falling, as a list, observed. The cove side (Roytoy and Tinanthony back through the house "firing behind them", Matt with Kennedy by the arm, Kennedy with "the thing Pete had given her in her other hand ... and the hair out of her mouth"); the dining room (Mr. Bruce with the Flat Rock man and the woman toward the cellar stair; Eve last, "who stopped in the hall as she passed me and looked up the stairs toward the right-hand hall and said one thing, quiet, to nobody: 'Not yet.'"); the front room (Pete "giving ground the way he gave it on a field, a yard at a time"); the balcony (`p3/13:71-102`). "I have put that in the column. The column has a name now and I am not writing it." (`p3/13:86-87`).
- **K-1217-47** The 1908 balcony as the way in, own (ruling 30). "the balcony is a stone shelf hung off the second floor with an iron rail and a door into my room, and my great-grandfather built it in 1908 for no purpose but to stand on and look at his own canal, and on the seventeenth of December men came up the bank under it and up the rail of it and through my bedroom door into the top of my house while we held the bottom, and the only vain thing the old man ever built was the way in." (`p3/13:94-102`). Mr. Taylor's gun "over our heads, still, and then not, and then boots on the stairs that were not ours" (`p3/13:94-95`). "I had been sleeping under that door for seventeen years." (`p3/13:104`).
- **K-1217-48** The plan and the refusal, own and observed. "The girls were upstairs. Rachel had taken Sophie up at noon and Page had gone up after Willason, when there was nothing left for her on the bank, because Page plays guard ... and the plan — Pete's plan, which was a good plan, which I would have made myself if I knew how to make plans like that — was that the girls came down the stairs on Pete's word and went through the cellar first." (`p3/13:112-118`; ruling 94 Ep 17 (2)). "I went up. ... Three steps, four, with nothing in my hands, because I had refused the thing Pete had tried to give me that morning, because I had never held one and did not want to begin in my mother's house, and I would like you to hold that decision up beside Kennedy's with her hand out" (`p3/13:129-133`). The refusal is told here for the first time (S2 shows no weapon scene).
- **K-1217-49** The landing, observed (given "once"). Pete's word "*down, now*"; the right-hand door opens, Page "*go*", Rachel's boots; "the other boots, from the left, from my room, from the balcony door, on the landing, between the right-hand hall and the stairs. They were on the landing before the girls were." (`p3/13:120-127`). Pete's hand "came down on the back of my coat from below and *held*, and I could not go further, and from the fourth step I saw the landing." (`p3/13:134-136`). "Men in the left-hand hall, coming out of my room. Three. Four. Dark, with the letters." (`p3/13:147-148`).
- **K-1217-50** Page fights and is downed, observed. "Page in the right-hand hall door with her back to the room and her hand out of her coat at last, and I saw what came out of the hand and I saw her use it, and I saw it not be enough, because there were four, and she went down under two of them the way a dock goes under a boat, fighting, with no sound at all." (`p3/13:150-154`). "a man's boot on Page's hand where it had gone open on the floor of the right-hand hall, the way Simone's had gone open on the shore" (`p3/13:203-204`; Ep 16 `p3/08:210-213`). **What is in her hand, he does not say.**
- **K-1217-51** Rachel carried, observed. "Rachel behind her, coming out of the door at a run the way Rachel comes down a stair, *through* it, and a man's arm, and her feet off the floor, and Rachel Snyder who will not be talked over making a sound I am not going to write." (`p3/13:156-159`).
- **K-1217-52** Sophie does not fight; "She did not call my name.", observed and own. "In the door of the Artare Suite. Under the name my mother painted green. With her coat still buttoned to the chin, as it had been all day ... and her bag on the floor of the room behind her, and her hands at her sides. She did not fight. I want that exactly. Page fought and Rachel fought and Sophie Laswell stood in the door of a dead girl's room with her hands at her sides and let a man in a dark coat take her by the arm, and she did not look at him. She looked down the landing, past the fork, down four steps, at me." (`p3/13:161-173`). "The long look. From the sill. From the bench on Sunday. From the bottom step at noon when I said *at all costs* and she checked. / She did not call my name." (`p3/13:175-178`). "her face did a thing I am going to describe once and not read, and the thing was *not surprise*. It was the face of a girl watching a boy see a thing she had already seen." (`p3/13:183-185`; the one Sophie reading kept, #64 reopen). "She had one breath to spend before the hood and she did not spend it on my name" (`p3/13:181-183`).
- **K-1217-53** Why all three, own (Simone's intel). "Then the hood. Then they had the three of them ... and they did not stop to look at which was which. They took all three. ... they did not know her face. Simone had said so in the dark. They had come into my house for one girl and found three and could not tell, and so they took the room." (`p3/13:187-193`; Ep 16 `p3/07:123-132`, K-1216-32). **Clay infers the reason and says it as fact.** (The page's "I have never needed anyone to explain it to me since", `p3/13:190-191`.)
- **K-1217-54** Pete pulls him down, observed. "Pete said, '*Clay.*' / I did not move. / Pete said my name again and this time the hand in my coat was not holding, it was *pulling*, and I went down four steps backward with my eyes on the landing, and the last I saw of it was three hoods going left, toward my room, toward the balcony, toward the way in" (`p3/13:195-202`). **That is all he saw of where the girls went** (ruling 68).
- **K-1217-55** "Ring. ... He said you'd have the ring.", heard (ruling 68: the line stands, "he" unnamed; CANON? `p3/13:242` stripped). "'Ring,' Pete said. / I did not understand him. / 'Clay. The *ring*. Your father's wall. He said you'd have the ring.'" (`p3/13:214-218`). "*He said.* I did not ask who. ... my best friend ... knew that the wall my father spent a decade on his knees in front of would open, and knew what to, and knew I would have it on me, and I had never told him I wore it. Nobody had. I had done the clasp in the Suite eight days before with one person watching, and she was in the ground." (`p3/13:220-228`; Dec 9, Ep 9 `p2/08`; ruling 3). **Clay learns that Pete knew the wall opens to the ring and that he wore it**; he does not ask how or who "he" is (Andrew is unnamed here; ruling 10). He writes "she was in the ground", Lamar's death as he knows it (Dec 15 funeral, closed casket).
- **K-1217-56** The wall opens to the ring, observed. "I got it out from under my shirt on its chain. I put it to the wall. I am not going to tell you where. I am not going to tell you how it knew. ... the wall my father restored for ten years was not a wall, and ... it went in, the way the door at the bottom of Flat Rock had not gone in on the second of December for six boys pushing, and ... there was cold behind it and a smell I knew, stone and iron and the dark" (`p3/13:230-238`; Dec 2, `08:247`, `08:314`). **The ring is the key to the cellar wall** (K-1215 "ring is the key" secret: now shown on the page for the first time; Clay says "how it knew" he will not say).
- **K-1217-57** Thirteen through the wall, observed. "Roytoy and Tinanthony first ... Mr. Bruce with the two I did not know. Eve Laswell, walking, who looked at the opened wall as she went into it the way you look at a door in your own house, and did not look at me. Huron ... white in the face, sixteen. Matt, with Kennedy by the arm, and Kennedy going without being pulled ... Mr. Taylor, last of the grown men ... coat torn and nothing on his face ... who had come down through them, and I have not asked him how. Juztin, who came down the stair and stopped and looked back up it, toward the boathouse, toward the slip where his brother was on the floor, and Pete said his name, once, and Juztin came. Then Pete. Then me." (`p3/13:240-255`). The count of thirteen is the sheet's and this fold's: Roytoy, Tinanthony, Mr. Bruce, two unknown Royals, Eve, Huron, Matt, Kennedy, Mr. Taylor, Juztin, Pete, Clay. Clay says "twelve people behind him" and "out my cellar wall with twelve" (`p3/13:224`, `p3/13:264`), which counts Pete or himself.
- **K-1217-58** He stops in the wall, own and heard. "I stopped in the wall. I want to tell you why, and it is not courage. I had brought a girl into my house that morning to keep her and I had said *at all costs* to her face in my mother's front room, and it was twelve hours later and she was going out my bedroom door in a hood with two others and I was going out my cellar wall with twelve, and the costs were two dead men and a house, and she was the cost I had said *all* about, and I had not paid it." (`p3/13:259-269`). Pete, "very low, so the others would not hear it": "You can't get her from the stairs, Clay. You get her from the other side. That's what this is for." (`p3/13:271-275`). "*That's what this is for.* I have put it beside *he said you'd have the ring*, and I have not opened either." (`p3/13:277-278`). **Clay learns that Pete thinks there is "another side" from which she can be got**; he does not say what he thinks it means. Both lines shelved unopened.
- **K-1217-59** The wall shuts, observed. "I went through. The wall came to behind me with no sound, and the cold took us, and I put my hand flat on the inside of it the way everyone has been putting their hands on things, and it was my father's stone, and it was shut." (`p3/13:280-283`).
- **K-1217-60** What is withheld, own, Nov 2003 audience. "I have the passage and the night and where it came out and I am not going to give you any of it, because I went back in by it two days later and you will have it then" (`p3/13:287-290`). The passage's route and mouth are withheld; "two days later" is Dec 19 (Ep 19). **Clay does not say on Dec 17 where the passage goes.**
- **K-1217-61** "*Taken.*", own and observed (ruling 68). "*Taken.* / Sophie. Rachel. Page. Out of the room with Lamar's name on it, down the left-hand hall, toward my room and the balcony my great-grandfather built to look at his canal from. That is as far as I saw them go, and I am going to leave it there, because it is as far as the boy knew." (`p3/13:294-300`). He does not say the girls went out of the house, onto a boat, or where.
- **K-1217-62** The count and the cuss, own. "Two men dead in the house I brought her to. One of them read the names on Sunday. One of them stood on my dock with his brother like the men in the legend." (`p3/13:301-303`). "I had her for twelve hours. I brought her down a mountain and across a cove and up my own dock and gave a speech, and I was so fucking *proud* of the speech, Joel, and twelve hours later I was standing in a hole in my cellar with the ring my parents handed me warm in my fist and nothing else of theirs left standing." (`p3/13:305-309`; the day's one cuss, on himself, ruling 69). "the ring my parents handed me" (`p3/13:308`; Ep 1 `04:94-98`).
- **K-1217-63** "She did not call my name", own. "She did not call my name. I keep coming back to that. She looked at me, and she did not call my name. / I have not decided what that means. I have put it with the others, and I am not telling you which others." (`p3/13:311-315`). The Sophie reading he does not make: the column (washed wall, the missing half-beat, "I've done this before", *checking*, Eve proud, "Not yet", the long look).
- **K-1217-64** The close, Nov 2003 audience. "Goodnight, brother. I am going to find out tomorrow where a passage goes when you walk it in the dark with twelve people and nothing to say." (`p3/13:317-319`). "tomorrow" is Dec 18's walking; the passage's mouth stays withheld to Dec 19 (K-1217-60).
- **K-1217-65** What Clay does not see, own (the held list). He does not see: the dinghy or the Brook; Lamar's name said; Oasii; Fake or Ron; the Captive Mind's Bunker opened; the ETA's faces beyond the dead man's ("Thirty. A jaw"); Mr. Votolato speak; Willason shot; Fisher shot; the girls leave the house; the passage's mouth. He does not ask Mr. Taylor how he came down through the men, or Pete who "he" is, or Eve what "Not yet" means.
- **K-1217-66** The day's flags, Nov 2003 audience (this keeper's summary; the prose has no closing list). *she washed the wall* (`p3/10:148-149`); the new column (`p3/10:194-195`, `p3/11:242-243`, `p3/11:253-254`, `p3/13:86-87`); *the aunt at my mother's table, unexplained* (`p3/11:162-166`); *she was checking* (`p3/11:242`); *both ways at once. Somebody drew the house.* (`p3/12:25-27`); *three letters on a chest* (`p3/12:114-115`); (Flag: nothing.) for Votolato (`p3/12:231-232`); *they knew the bank* (`p3/13:39-41`); *he said you'd have the ring* and *that's what this is for* (`p3/13:277-278`).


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
| Clay (Ep 2) | no | — | — | Dec 2: the Board's list names her (K-1202-03); he shelves it, neither believing nor disbelieving. Not a half-knowing: no line is drawn (`05:410-431`). |
| Vance / the Board (Ep 2) | suspect | before Dec 2, Board sources unstated | — | On the list for her hours, three November departures, an off-calendar meeting, no "before" (`05:383-391`). Vance: "I don't believe it" (`05:398`). |
| Audience (Ep 2) | suspects (flagged) | Ep 2, Fon Brun | — | "I am less sure now" of her watching the boats "the way you watch rain" (`05:99-100`). |
| Clay (Ep 3) | no | — | A girl who loves him; the day is "the whole case for the defense" (`09:28-30`) | Dec 3: he is given four stopped sentences, three long looks at houses, "pointed one way ... pointed another" (K-1203-01, -04, -07, -11, -13, -16) and reads none as a line: "I did not extrapolate" (`11:307`); "I am not drawing the line" (`12:167`). The Board's list is not mentioned on the page today. No half-knowing on the page. |
| Lamar (Ep 3) | yes | before the story | — | On the page, only residue: she tells him she is "a different thing than I was when I tied up at your dam" (`11:285-290`). She is not shown acting on anything. The spine's off-page reading ("saying goodbye without saying it") is writer-side. |
| Audience (Ep 3) | suspects (flagged) | Ep 3, all four scenes | — | Nov-2003 Clay tells the audience he thinks he knows what she was doing (`10:34`) and refuses to write it, and lays the stops and the head turn side by side (`12:165-167`). Third plant of this weight in Week 1: see foreshadow FS-01. |
| Clay (Ep 4) | no | — | A girl who is "late" for Junior Board; he holds a folder about her, unopened | Dec 4: a Van Buuren folder tabbed *ARTARE* is put "in his hand" and he does not open it (K-1204-18, -19); he sees her twice at a distance, once at a trophy case, and thinks nothing of it (K-1204-04); three people have asked where she is (K-1204-10, -25) and he names the count and draws nothing from it ("I am not going to say what three is", `16:200-202`). The Board's list is recalled, still on the shelf (`15:313-314`). Nothing is read; no line drawn on the Dec 4 page. |
| Lamar (Ep 4) | yes | before the story | — | On the page only the kitchen and the door (K-1204-01, -02): she knows his Wednesday, says she will be "late", goes down the bank one step at a time. Not shown after about 7:30 a.m. except at a distance at school (K-1204-04). |
| Whitney, Rachel (and Vance, Dec 2) | not shown | — | — | Each asks where she is (K-1204-10, -25; K-1202-03). Nothing on the page says what any of them suspects. The seven at the pickups "had agreed on something" (K-1204-22): Nov-2003 guess, not shown. |
| Van Buuren (the folder's author) | not shown | — | — | Someone in the Abyss has put together a folder under her family name and sent it up (K-1204-18); who ordered it is not on the page (`15:297-301`). Canon: Van Buuren is Hark (`bible/factions.md:140-143`); Clay does not link them. |
| Audience (Ep 4) | suspects (flagged) | Ep 4, scenes 1, 3, 4 | — | The folder (`15:239-332`), the trophy case (`13:128-138`), the dark house and "she said late" (`16:37-42`, `16:259`). The spine asks the reader to "notice" (`plot/part-1-week-spine.md:268-270`). The folder is the plot-mandated heavy plant; weight accounting in foreshadow FS-01. |
| Clay (Ep 5) | no | — | A girl who is away all day; he washes her mug and sleeps in his clothes | Dec 5: Lamar is not on the page at all. Clay wakes alone and washes her mug (K-1205-01), checks "the window" twice for a light at his own house (K-1205-22), and comes home to a made bed (K-1205-32). He carries the *ARTARE* folder to Vestavia and up the mountain and does not open it (K-1205-04, -13, -32). The Board's meeting does not mention her; Mrs. Taylor, who wanted Park Walk first (K-1204-02), does not raise it. No line drawn; he does not name the absence (spine: `plot/part-1-week-spine.md:308-310`, `317-319`, and its drafting note). |
| Lamar (Ep 5) | yes | before the story | — | Not on the page. Her mug on the drainboard is the only trace (`17:17-18`); the bed is made (`20:336`). |
| Sophie (Ep 5) | not shown | — | — | Clay says nothing of Lamar to her and she does not ask (K-1205-22). Canon: Sophie is the girl ETA hunts and Lamar is ETA; neither is stated on the page. |
| Mr. Votolato / the Board (Ep 5) | not shown | — | — | Votolato, on the Board's Monday list (K-1202-03), sits at the Board's table (K-1205-04); the Board does not mention Lamar. No link drawn by Clay (`17:163-168`). Canon: Votolato is ETA (`bible/factions.md:186`); not on the page. |
| Audience (Ep 5) | suspects (flagged) | Ep 5, scenes 1, 3, 4 | — | The mug (`17:16-20`), the made bed (`20:336`), the window checked twice (`19:228-236`), and "nobody in my bed" (`20:350`). Medium and subtle weight only; no heavy plant added (foreshadow FS-01). |
| Clay (Ep 6) | no | — | A girlfriend who came back down the dock and said "Here and there"; "You're good, Clay. You were always good." | Dec 6: Lamar is on the page from about four. He does not ask where she was (K-1206-15), steps between her and Rachel's question (K-1206-22), sits one minute with her on the rock (K-1206-33) and has her hand flat on his chest twice (K-1206-29, -34). Nov 2003 keeps the minute ("I have it. I keep it where I keep the channel", `24:159`) and does not say what it was. The hood is flagged "beside the Sunday flag" and not read (`22:48-53`). No half-knowing drawn. |
| Lamar (Ep 6) | yes | before the story | — | On the page: the hood, "Where else", "Here and there", "Water" in Clay's father's stance (`22:233-238`), her hand in his pocket and still at the Pinker light (`22:311`; `23:44-45`), the minute, "Go to bed, Mr. President". Her side is not shown. The spine reads the minute as a goodbye (`plot/part-1-week-spine.md:390-393`); writer-side only. |
| Rachel (Ep 6) | not shown (she asks) | — | — | "Where were you yesterday?" / "Here and there." / "Your here or your there?" (`22:281-285`). What she suspects is not on the page. |
| Arcadia, Dev (Ep 6) | not shown | — | — | Arcadia at the house end, watching, Lamar's back to him (`22:106-120`); Clay reads it as aimed at himself. Canon: he suspects her (`characters/supporting.md:8-12`). Ep 8 gives Rachel words of his from Friday that are not on this page (Q92). |
| Sophie (Ep 6) | not shown | — | — | "Hm" at Lamar's name, "the whole of her opinion on Lamar Artare, then and for a long time after" (`21:280-281`). Canon: Sophie is the girl ETA hunts; neither on the page. |
| Pete, Matt, Kennedy, Whitney, Fake, Ron (Ep 6) | not shown | — | — | With her on the dock, the pontoon and the island; no on-page sign. |
| Audience (Ep 6) | suspects (flagged) | Ep 6, scenes 2-4 | — | The hood (`22:48-53`), her back to Arcadia (`22:118-120`), "Where else" and "Here and there" (`22:283-285`, `22:283`), "Water" first (`22:233-238`), the fitting (`23:259-260`), the minute (`24:143-159`), "Go to bed" (`24:167`). The minute is the spine's peak; FS-01 count check. |
| Clay (Ep 7) | no | — | A girlfriend who sat still on his bed before the walk and whose glass stopped at a name | Dec 7: Lamar on his bed at five, "the stillest I ever saw her", read as nerves (K-1207-06); "Zip me" and the thumb on the hem (K-1207-07, -08); "Alright" at the top of the dock (K-1207-10); "nothing arranged" in her face (K-1207-14); alone on the walk, "I did not know what stood behind Lamar, or did not" (K-1207-19; `27:79-80`); her glass stops at "Laswell" and "I did not put the two together" (K-1207-26; `27:261-264`); gone in the dark (K-1207-29). He finds Arcadia cold for hours and draws no line to her (K-1207-32). No half-knowing drawn; the closest line is Nov-2003's "or did not". |
| Lamar (Ep 7) | yes | before the story | — | On the page: the bed, "Zip me", the thumb, "Alright", the glass, "Dance with me", then gone. Her side is not shown. Writer-side only: she killed Arcadia in the day (canon `characters/lamar-artare.md:87-91`; spine `plot/part-1-week-spine.md:424-427`); ruling 1: Clay learns Dec 13. |
| Eve Laswell (Ep 7) | not shown | — | — | Looks at Lamar on the walk "a half second longer than the sentence needed" (`27:82-85`); canon has no Eve-Lamar contact (sheet Q6; Q116). |
| Rachel, Whitney, Ron, Fake, Matt, Kennedy, Pete, Sophie (Ep 7) | not shown | — | — | With her at the back of the room or on the walk (`27:145-169`); no on-page sign. Whether Lamar knows Sophie is the girl ETA hunts is not on the page; her glass stops at Sophie's name (K-1207-26). |
| Audience (Ep 7) | suspects (flagged) | Ep 7, scenes 1, 3, 4 | — | The bed (`25:121-160`), "Zip me" (`25:181-187`), "Alright" (`26:100-107`), the glass (`27:256-266`), "I did not have her" (`28:60-68`), and Arcadia dead for hours (`28:126-139`). The page does not say they connect. FS-01 plant weight: see foreshadow. |
| Clay (Ep 8) | no | — | A girlfriend who is "calm", kind, "a beat too long" at each face; Rachel's case heard and refused | Dec 8: Rachel gives him a case on the Bricks (K-1208-13 to -18): the engine out at three, the Monday "project meetings" the Junior Board does not hold, Arcadia's "something"; she stops before the word. He says nothing at the last brick (K-1208-19), tells Lamar only "She walked" (K-1208-30) and does not do the arithmetic (K-1208-32). Her boat gone at dawn, a thermos filled in his house, her arrival by water (K-1208-02, -25, -27). No half-knowing drawn: "I did not read her" (`p2/03:261`); "it does not go on the shelf" (`p2/04:147`). No ETA, no needle. |
| Lamar (Ep 8) | yes | before the story | — | On the page: the engine, the thermos, three or four unheard words to Rachel and "Thank you" back, "You're cold", "Come in. It's cold", "How is she", "Good" (K-1208-25 to -31). Her side is not shown. Writer-side only: the needle and the deal (`plot/part-2-week-spine.md:256`); she killed Arcadia (FS-01). |
| Rachel (Ep 8) | suspects (not ETA; does not say *killed*) | the fall, by Arcadia's looking and by her own ear (K-1208-13, -14, -17) | A girl who is "hiding something" | Says it to Clay and stops before the word (K-1208-18); stands Lamar's hands and says "Thank you" in a voice Clay has never heard (K-1208-26). Canon: Rachel "knows" (`characters/rachel-snyder.md:19-20`); the page has her suspect, not know. |
| Arcadia (Ep 8, dead) | had "something" (per Rachel) | before Dec 6 | — | Told Rachel on Friday he would tell Clay himself "Saturday, after the ball" (K-1208-17); dead before he did. What he had is not on the page; Q101. |
| Dev, Matt, Kennedy (Ep 8) | not shown | — | — | Dev was with Arcadia and found Rachel at four, silent in his coat (K-1208-05, -06); Matt and Kennedy are at the fire when Lamar arrives and "the dock rearranged itself" (K-1208-26). Canon: Dev tells Clay on Wed Dec 11 (`characters/supporting.md:13`). |
| Audience (Ep 8) | suspects (flagged), now with a character's case | Ep 8, scenes 2-4 | — | Rachel's case (`p2/02:232-267`, `p2/02:304-323`), the engine (`p2/03:163-185`), the thermos (`p2/03:240-245`), "calm" (`p2/03:249`; `p2/04:104`), "Thank you" (`p2/03:238`). Clay tells the audience he will not draw the line. FS-01 count: Rachel's case is the spine-mandated heavy plant (seventh). |
| Clay (Ep 9) | no | — | A girlfriend who has planned "the last good day" and says "There" | Dec 9: Lamar proposes the skip, lays the day out as nine places, lays the breakfast before four and "timed us to miss" the school boats, says "When you come here without me, sit on this side", pays "He's been here a long time", says "Don't sell the house ... Stay in it", stops once ("Before —") and says "There." as he puts the ring on (K-1209-02, -03, -10, -15, -16, -23, -27, -31). He reads each as love or as nothing ("a girl having the best day of her life", K-1209-24) and draws no line. Nov 2003 only: the day was "the last of" something; "she put it where I could not reach it" (K-1209-01, -24). No half-knowing on the page. |
| Lamar (Ep 9) | yes | before the story | — | On the page: the plan, the nine, the balcony before four, the Rock's "Miss Artare", "sit on this side", the bill, the sand, "I was waiting for it", "Before —", the Suite, "There." Her side is not shown. Writer-side only: she is saying goodbye (spine; `bible/macro.md:430-434`), cataloguing the city (`characters/lamar-artare.md:97-99`), and wrote the letter in the Suite on Dec 7 (ruling 31). |
| Rachel, Whitney, Matt, Kennedy, Ron, Fake, Pete, Sophie (Ep 9) | not on the page | — | — | Not present. Lamar names Rachel only as "not going to be at school" (K-1209-02); Pete only as "Pete's legend" in Clay's narration (`p2/07:68`). |
| Audience (Ep 9) | suspects (flagged) | Ep 9, scenes 1-4 | — | The 4:30 wake, "timed us", "sit on this side", the bill, "Stay in it", "Before —", "There.", "I know what the next entry has in it" (K-1209-02, -10, -15, -16, -23, -27, -31, -33). No heavy plant added to FS-01 (count stays at seven); the first read, a beautiful day taken after a death, is the one the page gives Clay. |
| Clay (Ep 10) | no | — | A girlfriend who is, on the worst day, the one who knows what to do | Dec 10: she is at the window at "It's Matt"; she ties off, cuts the engine, takes Matt's hands; drives the Fon Brun; the field care on the dock; the sink; the nod; three hours at his side (K-1210-03, -05, -13, -17, -19, -23). He asks "where did she learn it" twice, counts eleven things, files it as one flag with *eleven*, and refuses to answer: "I am not reading any of them. I am telling you I had them" (K-1210-05, -13, -17, -35). No line drawn. Nov 2003 only: "It is the last day I can say that about" (K-1210-23). |
| Lamar (Ep 10) | yes | before the story | — | On the page all day, seven a.m. to midnight, every hour accounted (Q10.4 a). Does and says K-1210-03, -05, -13, -17, -19, -23, -33, -34. Her side is not shown. Writer-side only: what she knows of the shooter and of Mrs. Smith's death is not stated (negative-space Unit 10). Mr. Wittle's short look at her is the one other person on the page who looks at her as something (ruling 51; FS-52). |
| Mr. Wittle (Ep 10) | not shown | — | — | Looks at Lamar "a short look" in the corridor when Clay says "Lamar told me where to put it" (K-1210-21). Ruling 51: a Sacred Society man seeing her for what she is, the night before he dies (ruling 43). Whether he knows she is ETA is not stated and is not to be read from the page. |
| Rachel (Ep 10) | suspects (not stated) | Dec 8 (K-1208-13 to -19) | — | Does not look at Lamar at the Smith house (`p2/09:263-264`); asks "Where's Pete?" (not Lamar) in the corridor; does not repeat her case. Not shown speaking to Lamar all day. |
| Whitney, Ron, Matt, Kennedy, Fake (Ep 10) | not shown | — | — | All five are in the room with Lamar for ten hours; Kennedy watches her bind her arm and stops saying *he stepped* (`p2/10:171-177`); none says anything of her. |
| Audience (Ep 10) | suspects (flagged) | Ep 10, scenes 1-4 | — | "It's Matt", the eleven things, "Lamar told me where to put it" with Wittle's look, the nod, "the last day I can say that about", "as though she had already known what engine it was" (K-1210-03, -17, -19, -21, -23, -35). No heavy plant added to FS-01 (count stays at seven); the first read, a woman who is steady in a catastrophe, is the one the page gives Clay. FS-52; FS-53. |
| Clay (Ep 11) | no (heard, not accepted) | — | A girlfriend who is gone, and, per a Pinker, "murdered Arcadia" | Dec 11: she is gone before he wakes (K-1211-02); he counts her in his socks and "did not like it" (K-1211-03); is glad nobody asks (K-1211-06); notices "she never asked" what the tunnels go down to and says "I am not drawing the line" (K-1211-27); hears Juztin's sentence in front of the Machine and "sets it down" with Ron's *them* (K-1211-32 to -34); asks "Where is she" (K-1211-35); does not ask if it is true (K-1211-37); does the flags on her for the first time, hates it, does not finish (K-1211-43); sleeps (K-1211-44). "Not believed. Not refused. Kept." (11-A (A), ruling 1.) Dec 13's confession is the first time he knows. Nov 2003 only: "I have stopped being sure they are two different boys" (K-1211-44). |
| Lamar (Ep 11) | yes | before the story | — | Not on the page. Gone before first light; a small boat with no light leaves by the mouth of the Limerock at 4:45 a.m., "He didn't know whose. I do." (K-1211-35). Writer-side only: with Hark arranging the exit (ruling 1; never shown); nothing on the page puts her with anyone. |
| Juztin Pinker (Ep 11) | says it (that she murdered Arcadia) | before Dec 11; the Pinkers' own watch on Sat Dec 7 and Arcadia's order (K-1211-33) | — | "I don't know what Arcadia saw. But Lamar came after him because of it." Says it "in front of eleven boys and a girl at the open door, on purpose" (`p2/15:238-240`). Whether he knows she is ETA is not stated; the Pinkers-and-Hark tie is not on the page (the two plant lines are cut, ruling 59). |
| Page Pinker (Ep 11) | knows what Juztin will say | before he went down (K-1211-40) | — | Told Rachel at six (K-1211-39). The page does not say how Page came to know. |
| Rachel (Ep 11) | knows the sentence; suspects (not stated) | Dec 11, from Page, before six (K-1211-40) | — | "I don't care what she did or didn't do. I don't care what you believe." Her Dec 8 case is not repeated (K-1208-13 to -19); her "news that Arcadia has been murdered" is cut (ruling 1). |
| Dev, Evan, Shin, Graham, the freshmen (Ep 11) | hear the sentence | Dec 11, at the open door, from Juztin (K-1211-32, -33) | — | The Machine now carries the accusation against its President's girl; nobody reacts on the page but Dev ("You didn't ask him if it was true", K-1211-37). Evan, Shin and two freshmen stay at the door. Q166. |
| Ron (Ep 11) | not shown | — | — | Says "them" and never Lamar (K-1211-13); nothing on the page ties her to him. Do not link. |
| Audience (Ep 11) | suspects (flagged) | Ep 11, scenes 1, 3, 4 | — | The empty room, the count, "glad", "she never asked", "I am not drawing the line", the Pinker's sentence in full, "Where is she", the column, the sleep (K-1211-02, -03, -06, -27, -32, -33, -35, -43, -44). The spine's heavy canon plant (the Pinker's lines, `plot/part-2-death-of-the-first-crusade.md:132-143`) is met as a heard sentence, not a reveal. FS-01; FS-57. |
| Clay (Ep 15) | yes, what she was and that she lied; not that she lives | Dec 13 (K-1213-33, -36); Dec 15, `p3/01:197-231`, `p3/03:293-323` | A girl "sent" who was "ours" and who is in the ground | Angry at her on the page (K-1215-10); "I know what you were. You told me yourself, on the floor"; Oasii: "She was ours ... longer than she was yours, and she was good" (K-1215-39); the second place he cannot find the lie (K-1215-40). Does not know she lives. Does not say she was among his parents' killers (ruling 76). |
| Oasii (Ep 15) | yes (writer-side) | before the story | — | Says "She was ours" in the past tense; the page does not say whether he knows she lives. |
| Audience (Ep 15) | yes, as Clay | Ep 15, scenes 1, 3, 4 | — | FS-01; FS-81; FS-85. The folder's "no before" (K-1215-54) is the Board's paper, not her origin. |
| Clay (Ep 16) | yes, that the ETA says she reported the girl to them and withheld a boy; not that she lives | Dec 16, the woman, `p3/06:188-213` (K-1216-19 to -21) | A girl "sent" who was "looking for something" for "the people who sent her" and who is in the ground | "She was sent to find a girl, and she found that the girl was here, and she told us, and that is why we are here. You know all of that." Clay does not answer; he reads "you know all of that" as the week's pieces, and his own gloss on the boy is "for years, under the dam and the hill and the eggs" (`p3/06:224-228`). The woman's and Simone's Lamar lines are past tense ("I knew her longer", "She was good"); no Ep 16 line says she lives. |
| The woman, the first man (the ETA, Ep 16) | yes (their side: Lamar reported the girl) | before the story | — | "I knew her longer than you did" (`p3/06:192`). Whether the woman knows she lives is not on the page. |
| Simone, Hark's side (Ep 16) | yes (watched her "for him") | before the story | — | "She was good ... the best I ever saw at being two things at once ... I'm sorry" (`p3/07:173-178`); past tense; the page does not say Simone knows the staging (Hark "never sends just one", but she is not shown to know). |
| Audience (Ep 16) | yes, as Clay | Ep 16, scenes 2, 3 | — | FS-01; FS-09 ("two things at once"). The ETA's own statement that she told them is the first from that side; Ep 18 `p3/15:224-225` leans on it. |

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
| Clay (Ep 2) | no | — | The name exists outside the legend (K-1202-10) | "Not a suspect… not a legend… not a man. A sound" (`07:215-218`). Says it once aloud, alone (`07:225-228`). |
| The old woman at Mondamin | not shown | — | — | Says it at the water until it is all that is left of her (`07:108-167`). What she knows is not on the page. |
| Audience (Ep 2) | name only | Ep 2, Mondamin | — | Episode title *Oh Hark!*; still nothing explained. |
| Clay (Ep 3) | no | — | The old woman and "a word" he keeps from Lamar (`10:55-58`) | The word is not spoken on Dec 3; he does not look at the Mondamin deck (`10:52-54`). |
| Lamar (Ep 3) | not shown | — | — | Not told about the old woman. Shown nothing about Hark. |
| Audience (Ep 3) | name only | — | — | Not repeated; "an old woman and a word". |
| Clay (Ep 4) | no | — | — | The word does not appear on Dec 4. Van Buuren, who sent the folder, is not linked to Hark or to anyone (K-1204-17, -18). |
| Audience (Ep 4) | name only | — | — | Nothing new on Hark. |
| Clay (Ep 5) | no | — | Mr. Panorama is a card, a place and a family, "a man, or there isn't" | Dec 5: Panorama has a chairless place at the Board's table (K-1205-11); Sophie confirms the card "has always been" there and "nobody sees him", and "a man, or there isn't"; she does not answer "Do you?" (K-1205-26). Clay does not link Mr. Panorama to Hark, to the legend, to the old woman's word or to anyone. Hark is not named on Dec 5. |
| Sophie (Ep 5) | not shown (what she knows is withheld on the page) | — | — | She asks "Where did you hear that name *today*?", stops a stick in the air, says "Ask me something else" (`20:107-150`). Someone she trusts "more than the Board" asked her to stay out of school (K-1205-25). The page does not say who; canon: Hark's request (`characters/sophie-laswell.md:190`). |
| Eve Laswell (Ep 5) | not shown | — | — | On the Board whose table has the card; the card has been argued about "in the sixties" by her account (`20:117-120`). Not shown reacting to Panorama. |
| Audience (Ep 5) | name only, now with a card | Ep 5, scenes 1 and 4 | — | Hark is not named on Dec 5. Mr. Panorama is planted as an unseen old family (K-1205-11, -26); FS-25. |
| Clay (Ep 6) | no | — | Sophie argues with "him" on Thursdays; "the person she trusts more than the Board is a person she can argue with" | Dec 6: the person is a "him" and unnamed (`21:229-231`; K-1206-10). Hark is not named on Dec 6. Clay does not link him to Mr. Panorama, the legend or Van Buuren. |
| Sophie (Ep 6) | not shown (what she knows is withheld on the page) | — | — | "I was asked not to [come Monday]. By the same person I told you about ... I argued with him on a Thursday" (`21:229-231`). Canon: Hark's request (`characters/sophie-laswell.md:190`); not on the page. |
| The old people at Mondamin (Ep 6) | not shown | — | — | Six, who know Sophie by first name (K-1206-07); the Ep 2 old woman's word (K-1202-10) is not recalled. |
| Audience (Ep 6) | name only | Ep 6 | — | Hark is not named; "him" and "the same person" are the only trace. FS-31. |
| Clay, Audience (Ep 7) | no; name not on the page | — | — | Hark, "him", Mr. Panorama and Van Buuren are not mentioned on Dec 7. The old women who "knew to the inch where she was" (K-1207-12) are the only trace of Sophie's circle; the page draws no link to "the person she trusts more than the Board". |
| Clay, Audience (Ep 8) | no; name not on the page | — | — | Hark is not named, not on the page. Nothing about "him" or the Thursday argument; Sophie is held only as "a name" Clay will not write (K-1208-33). |
| Clay, Audience (Ep 9) | no; name not on the page | — | — | Hark, "him", Mr. Panorama, Van Buuren are not named. The only trace is "a hand I know and have never seen attached to a wrist", the folder's author (K-1209-29), whom Clay does not link to anyone. Sophie is not on the page. |
| Clay, Audience (Ep 10) | no; name not on the page | — | — | Hark, Mr. Panorama and Van Buuren are not on the page. Clay telephones Huron at eleven at night with four words about Pete (K-1210-30): the go-between to the Abyss, whose fifth member is Van Buuren (Hark, writer-side). Not on the page: any link between Pete, the Abyss and Hark. |
| Clay (Ep 16) | yes (Dec 13); now that his people watched Lamar and that he sent an agent | Dec 16, the cell (K-1216-29, -30, -32, -34) | — | "He sent me to get you out ... He'll tell you less and it'll make more sense"; "He said you matter." Clay writes "Hark" once (`p3/07:102`) and "the old man" elsewhere; the white room's first man says "the old man" and means him (`p3/06:63`). Hark is not on the page Dec 16. |
| Simone Westgrey (Ep 16) | yes (his agent) | before the story | — | Dies Dec 16. "Of him being disappointed in me? Yes." |
| The first man, the woman (Ep 16) | yes, that there is an old man and where he might be (they ask where) | before the story | — | "Where is the old man." Not where. |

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
| Clay (Ep 2) | no | — | — | Sees the door (K-1202-13); the ring is not mentioned on Dec 2 and the door is not connected to it. "Nobody builds a wall and calls it a door" (`08:261-262`). |
| Audience (Ep 2) | no | — | — | Iron at the Step, the Cup and the door, laid side by side, no line drawn (`08:236-239`). |
| Clay (Ep 3) | no | — | — | The ring is not in the Dec 3 scenes. Nov 2003 only: her hand flat on the dam stone is set beside "the way she had put it over the ring in the dark two nights before ... I did not think of that on Tuesday; I am thinking of it now" (`10:260-262`), and "the hand over the ring" is listed again in the coda (`12:109-111`). No inference drawn. |
| Audience (Ep 3) | no | — | — | Two backward cross-references to the Ep 1 hand beat (FS-03). |
| Clay (Ep 4) | no | — | — | The ring does not appear on Dec 4. The word occurs only as iron rings beside Five Points doors (`14:25`) and as Lamar's "boat key" (`13:79`). |
| Clay (Ep 5) | no | — | — | The word occurs only as the iron mooring ring under the pine (`18:97-109`) and the wall's shape "like a ring" (`20:37-38`, `20:244`). Sophie wears a thin gold chain under her sweater with a pendant Clay cannot see; he does not connect it to anything (`19:44-45`, `20:291`; K-1205-18). Canon: a ring matching Clay's (`characters/sophie-laswell.md:178`); not stated on the page. FS-28. |
| Audience (Ep 5) | no | — | — | A chain with a hidden pendant is set beside Clay's own chain only in this ledger; the prose does not set them side by side. |
| Clay (Ep 6) | no | — | — | The word occurs only as the Mondamin mooring ring "worn to a bright on its underside" (`21:113-117`), "the iron ring that fits my hand" (`21:171`; the Ep 5 pine ring is "worn smooth", `18:100-104`; Q94), and the golf club's iron. Sophie's chain is seen again, "going down into the sweater" (`21:137-139`), her coat "buttoned to the throat" (`21:307`); he does not connect it to anything. FS-28. |
| Audience (Ep 6) | no | — | — | Nothing new; the hand-over-hand on the rock (`24:154-155`) is not a ring beat. |
| Clay (Ep 7) | no | — | A keepsake on the mirror | Dec 7: the ring appears once, as a comparison: "the way the ring on my mirror is cold" (`28:128`); it is on the mirror on the day and, by the present tense, in Nov 2003 (Q124; ruling 3 has him wear it from Dec 9). Lamar's thumb on his father's sleeve hem (`25:199-201`) is not a ring beat. Not worn at the Ball on the page. FS-03. |
| Lamar (Ep 7) | not shown | — | — | Does not see the ring on the page; she is in his room at five and the ring's place on the mirror is not mentioned in that scene (`25:121-190`). |
| Clay (Ep 8) | no | — | A keepsake on the mirror, "seven months" | Dec 8: the ring hangs on the mirror in the dark with no moon, "nothing to say to me", untouched (`p2/04:43-51`; K-1208-29). He wears it from Dec 9 (ruling 3); the page does not say so. Ep 1 `04:50-51` reads "seven months" (the earlier "a year and a half" is fixed; Q22 note). FS-03. |
| Lamar (Ep 8) | not shown | — | — | In the room with it; she does not look at it on the page. |
| Audience (Ep 8) | no | — | — | Nothing new. |
| Clay (Ep 9) | no | — | His parents' ring, now on his neck | Dec 9, "eleven at night": he takes it from the mirror, puts the chain round his neck and does the clasp "without thinking", does not cry, and calls it "close enough" to Lamar's "that's the morning" (K-1209-29, -30; `04:127-132`). He does not smell it, look at it or link it to the door (K-1209-30); "cold, and then it was not". **He wears it from here** (ruling 3, R-a). He still does not know it opens the Captive Mind door or the machine; the door is recalled the same day as "a door under Flat Rock ... the temperature of a hand" (`p2/06:119-121`) and the two are not joined. FS-03. |
| Lamar (Ep 9) | not shown (on the page: she watches and says "There.") | — | — | Sits on the bed's edge, hands in her lap, "her face did not do anything", and says "There." (K-1209-31). Her hand stopped over the ring on Dec 1 (K-1201-06); the page does not set the two beats side by side. Her reading of "There." is not on the page. |
| Audience (Ep 9) | no (flagged) | Ep 9, scene 4 | — | The ring chosen over the folder in a dark room; "There" as "a word for a thing done, said by the person who has been waiting for it to be done" (`p2/08:171-175`). The Dec 1 hand over the ring (K-1201-06) and the door the audience has seen (K-1202-13) are not joined on the page. FS-03. |
| Clay (Ep 10) | no | — | His parents' ring, worn since Monday night | Dec 10: forgotten for "the length of a breath", then "my hand flat on it through my shirt" (`p2/09:32-38`); "the ring cold on my chest" on the dock (`p2/09:127-128`); "the ring under my shirt" in the Fon Brun (`p2/12:206`); her face "over the ring" at night (`p2/12:230`, `p2/12:247`). He does not put it to his nose and does not look at it (K-1209-30 holds). He still does not know it opens the Captive Mind door or the machine; ruling 3 puts the vault door on Dec 11. |
| Audience (Ep 10) | no (flagged) | Ep 10, scenes 1, 4 | — | The ring as weight, as the thing he forgets and remembers, and as what her face rests on; FS-03. |
| Clay (Ep 11) | suspects (unspoken, unconfirmed) | Dec 11, the door (K-1211-28, -30) | His parents' ring, worn two days | "The ring ... moved. Once. Against me." and the door "had not opened for six boys with their shoulders in it and opened for one boy with his hands in his pockets": "I am putting those two things side by side the way I put the eighth beside the eleventh, and looking at where they are." Nobody says *the ring* (Clay, Evan, Dev); Juztin's ring and way-down lines are cut (ruling 59). 11-B (A): suspected, never confirmed to him. |
| Evan, Shin, Graham, the freshmen, Dev (Ep 11) | not shown | — | — | They see the door open for Clay; nobody says why. Evan: "What did you do." |
| Lamar (Ep 11) | not shown | — | — | Not on the page; her hand over the ring (K-1201-06) and "There." (K-1209-31) are not set beside the door by Clay. |
| Audience (Ep 11) | suspects (flagged) | Ep 11, scenes 2-3 | — | The ring warm "all day" (`p2/14:290-291`), the compass-needle move, the Step line recalled in Clay's own words (`p2/15:199-201`; ECHO `p2/15:209`). FS-03 payoff reached in part: the door answers; no one names the ring. |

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
| Clay (Ep 3) | yes | Dec 3 morning, recalled | — | "A principal had been dead for a day and a half and the Board had not changed the furniture" (`09:53-56`); "on Monday a man I knew was dead and I told three boys to pretend they were furniture" (`11:147-149`). Nothing new on the cause. "Day and a half" from the Sunday-night killing fits (Q19 unchanged). |
| Clay (Ep 4) | yes | recalled | — | "A dead man is news for one day and furniture by the third"; the hall's word is now *train* (`13:115-118`; K-1204-03). The Board's launches patrol Flat Rock "every night since Sunday" (K-1204-14). Pete: "Nobody's dead since Sunday" (`14:146`); Rachel: "the last one was a Sunday" (`14:158`), consistent with Q19. The Pinkertons have not yet "gotten off that train" (`15:132-134`). |
| Clay (Ep 5) | yes, plus the Board's version | Dec 5, Vestavia (K-1205-05, -06) | — | The Board confirms the Pinkertons: "martial law" in Laurel Park from tonight, the same "arrangement" in Flat Rock and Plantation Walk, Zirconia/Valley Hill/Five Points "standing up what they have"; the train comes into Tuxedo "Soon. Days."; its men are "ours" (`17:186-201`). Sophie predicts the Board's conduct in advance (K-1205-28). No Pinker seen on the water Dec 5 (`20:331-333`). Chain: FS-07. |
| The Machine, the reps (Ep 5) | not told | — | — | Wittle's three asks are for Clay to carry (K-1205-06); he has not yet (`17:322-324`). Shin (Flat Rock) will want to know of the Board's launches (K-1204-14). |
| Audience (Ep 5) | yes | Ep 5, scene 1 | — | The Board owns the Pinkers' arrival (`17:198-201`); the Pinkers are "the Board's hands, lengthened". Not yet arrived. |
| Clay (Ep 6) | yes, plus what the Pinkers do | Dec 6, the water, the senior dock, the gates, the island (K-1206-02, -24, -26, -35) | — | The Board's Pinkers are on the water from the morning: two grey launches in the Limerock, four on foot at the senior dock beside the monitors, a launch lighting each boat bow to stern for a count of three, eight at the stadium gates reading faces, a launch twice round the island. They check nothing; "they are counting" (`23:47`). The curfew (K-1201-02) and Wittle's "no Machine boy on the water after dark" (K-1205-06) are not mentioned: the whole Park and Clay are on the water from six to past one (Q93). The train is not mentioned (FS-07). |
| The reps (Ep 6) | told | Dec 6, by telephone (K-1206-05) | — | Evan Stone, Shin and Ben Lee have the Board's three sentences from Clay; Matt Aurthur does not; Graham "delivered" by two fingers to the temple at the game (`23:185-187`). |
| Audience (Ep 6) | yes | Ep 6, scenes 1, 3, 4 | — | FS-07, FS-26, FS-36. |
| Clay (Ep 8) | yes (and the Board's quiet) | recalled | — | The Board is on the Snyder dock before nine in a grey launch with a folder (K-1208-04); nobody in the kitchen says Arcadia's name (K-1208-08); "Neither do we. We go quiet for all of them." Rachel: Lamar's engine goes out "In a curfew" (`p2/02:239`). No Pinker on the water; Page Pinker is on a dock. The train and the Pinkers' count are not mentioned (FS-07). |
| Clay (Ep 9) | yes; runs the water in the dark and does not say he is breaking the Board's ask | recalled | — | Dec 9: "The curfew had been on for eight days" (`p2/05:126-127`); the Fon Brun runs "low and dark" before light "under a curfew" and home after the drive-in "with nobody on it" (`p2/05:110-133`; `p2/08:33`); nine boats are at the drive-in (`p2/08:26`). The Board's "no Machine boy on the water after dark" (`17:208`) is not mentioned; ruling 55 makes only Fri Dec 6 an exception. Board launches "somewhere", men in grey on docks, the train "if a Zirconia boy was to be believed": a rumour on Dec 9 (`p2/05:127-130`, `p2/05:151-153`; ECHO `p2/05:134`; FS-07; Q140). |
| Clay (Ep 10) | yes; the Board's ask is restated to his face and broken on purpose | Dec 10 (K-1210-21, -33) | — | The Pinkers are at both dead houses and "had not been able to keep a woman alive in her own kitchen" (K-1210-07); Wittle: "The water after dark is not the Machine's this week. I said that to you at a table and I am saying it to you here." Clay runs the Fon Brun home at midnight, "men on the Park's docks. None of them stopped us." No Pinkerton train on the page (owed by Ep 12). The Board "will be saying so tonight" (K-1210-21). FS-07; FS-36; Q140. |

### Secret: Van Buuren

**What it is:** Van Buuren is the operational alias inside Clay's Abyss;
Van Buuren is Hark.
**Source / canonical location:** `characters/supporting.md:46-49`;
`bible/factions.md:140-143`; `characters/hark.md:9`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | partly | before the story; "a thing I built" (K-1202-00) | — | Knows the name as his own; does not know Van Buuren is Hark (canon reveal Dec 13). The Abyss is not named on the page. Tells Vance "Never heard of him" (`05:324`). |
| Vance / the Board | name only | before Dec 2, "from three directions" | A suspect, "no face", Flat Rock (`05:326-328`) | How the Board has it is unexplained (sheet s1e02 open question 3). |
| Audience | name only | Ep 2, Fon Brun | — | Told Clay knows the name and that he is withholding how (`05:309-314`). |
| Clay (Ep 4) | partly (more) | before the story; now told to the audience (K-1204-17) | — | Van Buuren is the fifth member of Clay's Abyss, in Flat Rock, never met, asked through Huron "not to be met", plans on paper in block capitals "in a hand I would know anywhere now" (`15:198-205`). Today Van Buuren sends a folder tabbed *ARTARE* by a runner and asks that it go "in your hand" (K-1204-18). Clay does not link Van Buuren to anyone; Monday's Board boy saying the name is remembered, told to no one (`15:207-211`). CANON?-flagged (`15:213`). |
| Vance / the Board (Ep 4) | name only | — | — | Not on the page Dec 4. How the Board has the name remains unexplained (Q32). |
| Huron (Ep 4) | yes (the go-between) | before the story | — | Named only as the one through whom Van Buuren asked "not to be met" (`15:203`) and as the person Clay "did not ask" (`15:298`). Not on the page. |
| Audience (Ep 4) | yes (the Abyss's shape) | Ep 4, scene 3 | — | Told the Abyss exists, has five, and Clay has never seen the fifth (`15:179-211`). No link to Hark. |
| Clay (Ep 5) | partly | unchanged | — | Not on the page by name. Clay carries the Van Buuren folder tabbed *ARTARE* to Vestavia and to the mountain, unopened (`17:159-161`, `18:20-29`, `20:338`). |
| Clay (Ep 6) | partly | unchanged | — | Not on the page. The bag with the Van Buuren folder goes to school, stays unopened, "a folder in a bag on a chair at home" (`21:29-32`; `24:119-121`). |
| Clay (Ep 8) | partly | unchanged | — | Not on the page by name. The bag with the folder is on the chair, then on the floor under the window, unopened (`p2/03:19-22`; `p2/04:33-36`; K-1208-21, -29). |
| Clay (Ep 9) | partly | unchanged | — | Not on the page by name. "One from a hand I know and have never seen attached to a wrist" is the folder's author (`p2/08:118-119`; `15:198-205`); the folder is in the bag behind the chemistry book, *ARTARE* on the tab, "unopened since Wednesday" (`p2/08:109-111`; K-1209-29). He chooses the ring over it. |
| Clay (Ep 10) | partly | unchanged | — | Not on the page by name. The bag and the folder are on his own bedroom floor, "with her name on it, that I had not opened on the worst day of the month any more than on the best one" (`p2/12:223-225`; K-1210-34). He telephones Huron (K-1210-30). |
| Clay (Ep 15) | **yes, as stated on the page**: the hand on the ARTARE tab is the old man's (Hark's) | stated as known at `p3/04:303-316` ("I had seen the wrist on Friday ... I had the face now ... the face of a man a legend on my dock says cannot leave this water"); not on Dec 13's page (K-1213-54: "the same man", no alias; Q198) | — | Ep 14 not yet folded: it may give the link (Q209). The half sheet is signed *V.B.* (`p3/04:344`); "five thousand years old" is Hark's Dec 13 claim (K-1213-47). The fifth Abyss man and Hark are one (his own statement, Nov 2003 vantage). |
| Audience (Ep 15) | yes, Van Buuren = Hark, as Clay says | Ep 15, scene 4 | — | FS-10; FS-23. |

### Secret: the Captive Mind door

**What it is:** a giant metal door at the end of the vault corridor under
the Captive Mind; the ring opens it.
**Source / canonical location:** `bible/captive-mind.md`;
`notes/inconsistencies.md § The ring` (Closed);
`plot/part-1-whos-the-girl.md:150-163`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The lantern freshman + four of Sunday's seven | the door exists | Dec 2, found it | — | Under Clay's silence order (`08:272-276`). |
| Clay, Evan, Shin, Ben, Matt Aurthur, Graham | the door exists | Dec 2 (K-1202-13) | "There's a mechanism" (Clay) / "no mechanism" (Evan) (`08:255-262`) | Same silence order. No one connects it to the ring. |
| Audience | the door exists | Ep 2 | — | "You are going to be in them a great deal later" (`08:169-171`). |
| Clay (Ep 3) | the door exists; the corridor's tool marks | Dec 3, at the dam (K-1203-06) | — | He links the corridor's tool marks to the dam's, and the door to the iron count ("the Step and the Cup and the door and now the dam", `10:153`), and tells no one. The ring is not in the link. |
| Clay (Ep 4) | the door exists | Dec 2 (K-1202-13) | — | Not mentioned on Dec 4. The Machine's Radio Room static (K-1204-13) is not connected on the page to the vault. |
| Clay (Ep 5) | the door exists | Dec 2 (K-1202-13) | — | Recalled once, as the first of two warm things: "the door under Flat Rock was the temperature of a hand" beside the warm glass on the hill (`18:202-204`). Not linked to the ring. |
| Clay (Ep 6) | the door exists | Dec 2 (K-1202-13) | — | Not on the page. "The Captive Mind" appears only as where he decided on Wednesday not to ask Lamar things (`22:41-46`). |
| Clay (Ep 8) | the door exists | Dec 2 (K-1202-13) | — | Recalled once as the thing the wall's stone is not: "Not iron; not the Step, not the Cup, not the door under Flat Rock that was the temperature of a hand" (`p2/02:168-169`). Not linked to the ring. |
| Clay (Ep 9) | the door exists | Dec 2 (K-1202-13) | — | Recalled twice: "I had put my palm flat on a door under Flat Rock eight days before and it had been the same temperature" (`p2/06:119-121`; Dec 2 is seven days: Q139) and "the corridor under Flat Rock" in the one-builder claim (`p2/06:218`; K-1209-17; Q135). Not linked to the ring, which he puts on that night (`p2/08:126-142`). |
| Clay (Ep 11) | yes: the door opens and the first room is seen | Dec 11 (K-1211-28, -29) | — | Dec 2 had no seam; Dec 11 has seams and "a sound that came back"; the face goes in and parts into man-sized pieces; a church-sized room with one dark hand-warm metal thing, pipes, a round vent with moving air (CANON?-flagged `p2/15:138`; Q158). Nothing named, nothing entered. Ruling 3: this is the first door, the time-machine vault. |
| Evan, Shin, Graham, four freshmen, two more freshmen (Ep 11) | yes: the door opens | Dec 11 (K-1211-28) | — | Eleven-person party by the page's first count (`p2/15:17-18`; Q162). Evan, Shin and two freshmen stay at the open door (K-1211-36; ruling 59). The freshmen's nine nights of chalk and stethoscope are the Machine's own record of it (K-1211-24, -25). "It hums" some nights. Graham "took his hand off it like a stove" an hour before. |
| Dev Lavoie (Ep 11) | yes | Dec 11, at the door (K-1211-25, -31) | — | "The only person not Machine who has ever walked it, that I know of" (`p2/15:24`); "He'd have wanted to see this." Ruling 59 accepted her taken down. |
| Juztin Pinker (Ep 11) | yes, that the room is there | Dec 11, looks in (K-1211-32) | — | "His face did not do anything"; a Pinker has walked the Machine's corridor unheard. What he knows of the room is not stated. |
| Lamar (Ep 11) | not shown | — | — | Not told; never asked (K-1211-27). |
| Audience (Ep 11) | yes (the first room) | Ep 11, scene 3 | — | FS-27; FS-58. |
| Oasii, Kango, Kongo, Evan (Ep 15) | yes: the door is open | Sun Dec 15, seven a.m., at the corridor's end (K-1215-29) | — | Oasii at the threshold, hands flat on the metal, "the way I had put mine on it on the second"; "the dark of the room beyond"; he knows what it is for and will not say (K-1215-39). Not on the page: how the twins opened it beyond "a boat battery and a coil and the one cold square on the whole door" (ruling 85 Q3; `p3/03:37-41`). |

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
| Clay | suspects | Dec 3, at the dam (`10:112-133`); since June in the drawers (`09:217-220`) | — | Tells no one. "I am building a column" (`09:222-223`). Under *why this house* he now also files "the east room in five weeks" (`12:85-86`). |
| Lamar | not shown | — | — | Clay says nothing of the dam to her (`10:145-149`). She says "Ask the dam" (`11:243`) and "It sounds like it knows something" (`10:213, 256`); the page does not show she means the stone. |
| Audience | suspects | Ep 3 | — | The tool-mark link is the day's Benchmark 1 passage. |
| Clay (Ep 5) | suspects (adds the wall) | Dec 5, the climb and the porch (K-1205-16, -24) | — | The wall "was not the mountain. It was cut", met from inside; it smells of nothing at South Cove against iron at the Step and the Cup: "the iron is something the stone is *near*" (`18:133-154`). From the porch the wall's whole perimeter is seen, "It is not a circle" (`20:36-49`). The drawing is promised and not made (Q70). Not tied to the dam. |
| Clay (Ep 6) | suspects (unchanged) | — | — | The dam appears once, in passing: Lamar under the lanterns is "exactly the girl I had tied up at the dam for" (`23:106-107`; `10:165-223`). Nothing about the stone or the wall. |
| Clay (Ep 8) | suspects (adds the hole) | Dec 8, the Bricks (K-1208-12) | — | "I am now telling you there is one hole in it": the one passage, a hundred feet, no name; the wall inside it "told me nothing. It is the one stone in Nevermere that has decided not to" (`p2/02:124-172`; consistent with `18:133-154`). He lists the wall with the dock's granite, "Grey with the black fleck in it" (`p2/02:22-30`), which Ep 3 says it is not (`10:118-121`): Q106. The dam appears once, "the dam my girl tied up at when we were fourteen" (`p2/02:27`). CANON?, Q100. |
| Clay (Ep 9) | suspects (adds the Rock Cafe and Bridgewater) | Dec 9 (K-1209-12, -13, -17, -20, -23) | — | The warm-water column (Cup, door, dam, Rock) is "under the whole Park" and he puts the pen down on it (`p2/06:135-138`); the Rock's tool marks "are the dam's" and one hand cut dam, Rock and corridor (`p2/06:213-221`; CANON?, Q135); "English Rock is the only place in the Park that admits what it was built *against*" (`p2/06:78-80`); Bridgewater is "the edge nobody built" (`p2/07:78`; CANON?, Q136). Under *why this house*: "Don't sell the house ... Stay in it" and "a wardrobe with nothing of hers in it" (K-1209-23, -28). Tells no one. FS-16; FS-17; FS-47. |
| Lamar (Ep 9) | not shown | — | — | "Everything else in this town, somebody put there. The dock. The wall. Your house ... This was here first. They came and sat down next to it" (`p2/06:165-168`): the page does not show she means the stone or knows who built it. Clay does not tell her the tool marks (`p2/06:219-221`). |

### Secret: Arcadia's death (who, when, where, how)

**What it is:** Arcadia Snyder is killed on Sat Dec 7, in the day; by canon Lamar kills him when he confronts her about her comings and goings and threatens to tell Clay. Clay finds the body cold at the Ball's after-party.
**Source / canonical location:** `characters/lamar-artare.md:87-91`; `plot/part-1-week-spine.md:398-449`; ruling 1 (`files/R1-rulings.md`: Clay first knows on Dec 13)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes (canon) | Dec 7, in the day | — | Not on the page. The page shows her still on his bed at five and gone from his side a few minutes past midnight. |
| Clay (Ep 7) | he is dead; "dead for hours"; "died in the day" | Dec 7 a few minutes past midnight, boathouse floor (K-1207-31, -32) | — | Not who, not when, not where, not how: "nothing under my fingers", no wound described (ruling 62: never stated in Book 1). He blames himself ("I had put him off until Sunday for a tank of fuel"; "I danced on him"). The body lay "under the floor I was dancing on" is his reading (K-1207-32; Q123). |
| Rachel (Ep 7) | he is dead | Dec 7, the lights up (K-1207-34) | — | "Understood at sixty feet" from the way two boys knelt. What she knows or suspects of how is not on the page (Dec 8 gives it). |
| Ron, Fake (Ep 7) | he is dead | Dec 7, Ron first (K-1207-30, -31) | — | Ron saw the body first "because he looks down when the rest of us look at each other"; nothing else of what he saw is on the page. |
| Dev (Ep 7) | he is dead | Dec 7, the lights up (K-1207-35) | — | He "had not come to her dock at six"; she says nothing on the page. Canon: Dev tells Clay on Dec 11. |
| The Pinkers, the Board's men, Mr. Fisher (Ep 7) | he is dead; a grey launch was "already there" | before the lights, on Clay's later reading (K-1207-38) | — | "That had been there, I think now, since before anyone turned on the lights" (`28:258-259`): Nov-2003 inference, not a fact on the page. Fisher says "unprecedented" "in the voice a man uses when he has been handed a sentence and told to say it" (`28:232-235`). Whether the Board knew before the lights is not shown. |
| The room (about four hundred) | he is dead | Dec 7, the lights up (K-1207-33) | — | "Nobody in that room knew [where he was taken], and nobody in that room asked again." |
| Audience (Ep 7) | he is dead; killer not named | Ep 7, scene 4 | — | The page withholds who and where; the Ep 6 plants (the hood, "Here and there", her back to Arcadia) and the Ep 7 plants (the bed, the minute) sit beside it unjoined. FS-01; FS-02 payoff drafted. |
| Clay (Ep 8) | dead; the Board has the body, nobody knows where | Dec 8 (K-1208-00, -08, -23) | — | Rachel gives Arcadia's Friday words; "he was there and you were there" (Q104). Still not who. |
| Clay (Ep 9) | dead; "a day and a half" | recalled | — | "A boy was dead a day and a half" (`p2/05:98`); Rachel's line on the Bricks recalled and answered "I looked" (`p2/07:191-198`). Nothing new on who, when, where or how. |
| Clay (Ep 10) | dead; "a boy in a white shirt on a boathouse floor three nights before" | recalled | — | Left out of his own "adults with chairs" count on Tue morning, "so the theory would hold"; he does not say why (K-1210-06; ruling 53). Rachel carries "her brother still wherever they take everybody" to the Smith house (`p2/09:268-269`). Nothing new on who, when, where or how. The prose has him "seventeen" (Q150). |
| Clay (Ep 11) | dead; "a Pinker says Lamar murdered him"; heard, not accepted | Dec 11 (K-1211-32, -33) | — | "Her following him, and him going down, and her going away"; "the same place on Saturday"; "to the water. Then we lost her." Where, how, and what "going down" is, are not given. The Pinkers followed both on Arcadia's order and were "told not to intervene". Nothing else on who, when, where or how. |
| Dev (Ep 11) | he is dead; he told her to trust only Clay | October (K-1211-23); Dec 7 (K-1207-35); Dec 11, hears Juztin (K-1211-33) | — | "If anything happens to me, Dev ... Only Clay." She hears Juztin's account at the door and asks Clay "You didn't ask him if it was true." |
| Juztin Pinker, the Pinkers (Ep 11) | yes, what they saw (their account) | Dec 7 (K-1211-33) | — | "I don't know what Arcadia saw." Followed Arcadia and Lamar "to the same place on Saturday"; told by Arcadia, "the boy who asked", not to intervene. Page: knew what Juztin would say. |
| Rachel (Ep 11) | he is dead; knows what the Pinker will say | Dec 11, from Page (K-1211-40) | — | "Arcadia's dead" (`p2/16:112`); her stale "news" is cut (ruling 1). |
| Audience (Ep 11) | the Pinker's account (not confirmed) | Ep 11, scene 3 | — | FS-02 payoff approaches; FS-60. |

### Secret: Sophie Laswell is the girl (the name Clay catches, and who else caught it)

**What it is:** Sophie is the girl ETA hunts and the Howl of the Poinsettias; the old of the Park place her. On Dec 7 Clay hears her name in a drunk's story and catches the shape of his own theory.
**Source / canonical location:** `characters/sophie-laswell.md`; `bible/factions.md:76-100`; ruling 37; `plot/part-1-week-spine.md:410-411`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Sophie | yes | before the story | — | At the top table at Eve's right hand, walks last from the top table, leaves with Eve before the story (K-1207-12, -20, -25). Whether she heard it: not shown. |
| Clay (Ep 7) | has her name and the shape; not what she is | Dec 7, the back of the Ball (K-1207-24) | A girl Clay likes who sits at the back of rooms; "who else in that room caught it" | He knew her name already (Ep 2 `07:81`); what he catches is that a drunk boy told as a love story "the exact thing I had been telling five reps and a mahogany table for a week as a theory" (`27:214-218`). Ruling 37: on Dec 8 he has the name and does not yet know what she is. |
| The old women at the top table, Eve | place her (not shown why) | before the story | — | "knew to the inch where she was" (`26:164-166`); Eve and Sophie leave before the story (`27:246-251`). |
| Lamar (Ep 7) | not shown | — | — | Her glass stops at "Laswell" (K-1207-26); the spine has her "catch it differently". Whether she knows Sophie is the girl is not on the page. |
| Ron, Whitney, Fake, Matt, Kennedy, Rachel (Ep 7) | not shown | — | — | At the back of the room; "Nobody at the back of the room had heard anything but a drunk boy in love" (`27:253-254`): no on-page sign anyone else caught it. |
| The drunk boy and two others | know her as a middle-school classmate | their own memory | — | He does not know what he said (`27:172-174`). |
| Audience (Ep 7) | suspects (flagged) | Ep 7, scenes 2-3 | — | Sophie placed (`26:152-184`), walks last the wrong way (`27:92-102`), the empty chairs (`27:244-251`), the drunk (`27:171-240`); Clay flags "who else in that room caught it". FS-14; FS-26; FS-32; FS-39. |
| Clay (Ep 8) | holds the name unwritten | Dec 8 (K-1208-33) | — | See the Ep 7 check on K-1208-33. |
| Clay (Ep 9) | holds the name unwritten | unchanged | — | Sophie is not on the page, not named, not mentioned. |
| Clay (Ep 10) | holds the name unwritten; Sophie is named once, as a wish | Dec 10 (K-1210-22) | — | In the corridor, hearing Wittle say *unprecedented* in her word, "I wanted her there. Sophie ... I do not know why I have written *wanted* ... and I am leaving it" (`p2/11:195-203`). He calls her "the girl from the porch" and "Sophie"; the name is written once, as his own. He does not know what she is or that she is hunted. Her prediction runs through Dec 10 (the train still owed). FS-26; FS-32. |
| Clay, Page, Juztin (Ep 16) | yes: the "girl" is Sophie; she is moved to her own house at noon | Dec 16, `p3/09:67-79` (K-1216-51) | — | Page: "they were asking for the girl. I wasn't keeping her in the one house on this water everybody knows she's in." Who "they" are is not said. |
| The ETA (the first man, the woman; Ep 16) | no, not her face | — | They ask "Where is the girl" and do not know her face (Simone) | "They've never once seen her and known it was her, and that's the old man's doing, and it's the only reason she's alive" (`p3/07:125-130`). |
| Sophie (Ep 16) | yes | before the story | — | Not on the page Dec 16; the message "she'd be where you could find her" (`p3/09:78-79`). |

### Secret: Pete Mart is missing, and was taken

**What it is:** Pete Mart was taken at Honey and the Pot on Fri Dec 6 by Andrew Copeland ("a man in a white suit and bright green tie"); the Ball, Arcadia and the Sunday aftermath masked it for four days; the gang realizes Tue Dec 10. Pete returns Mon Dec 16 and the name Andrew arrives with him.
**Source / canonical location:** `characters/pete-mart.md:21-23`, `:43-48`; `notes/inconsistencies.md § Pete Mart's kidnapping`; rulings 10, 39, 42 (`files/R1-rulings.md`); FS-35

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Pete, Andrew Copeland | yes (canon) | Fri Dec 6 | — | Never on the page this day (ruling 10). Where Pete is held is not stated. |
| Clay (Ep 6 to Ep 9) | no | — | Pete "goes where he goes and comes back with a reason"; "he'll be at the dock tonight with grease to the elbow" | Dec 6: the last on-page sight (`24:62-91`); Dec 7 "He's always at the dark" (`27:160-164`); Dec 8 (`p2/01:281-290`; `p2/02:276-283`); Dec 9 named once (`p2/07:68-69`). |
| Rachel (Ep 8) | no | — | Pete is "giving me room. He does that" | Dec 8 on the Bricks (`p2/02:276-277`). |
| Rachel (Ep 10) | **yes, that he is missing**; not who | Dec 10, the corridor, about ten p.m., by counting (K-1210-24, -28) | "I thought he was giving me room"; "after Friday, I thought he was —" with somebody | "Where's Pete? ... Where is Pete." Her own earlier belief was the cover; she names it herself ("I *told* Clay he was giving me room"). |
| Clay (Ep 10) | **yes, that he is missing since Friday**; not who or that anyone took him | Dec 10, Rachel's question; Ron's "since Friday"; the count; the Mart house (K-1210-24 to -29) | "I had decided where he was and a thing you have decided you do not count" (`p2/12:79-80`) | Clay does the count (Q10.2 both). Sends Whitney and Ron, tells Page, telephones Huron (K-1210-29 to -31). "Missing" is the whole of it. |
| Matt, Whitney, Ron (Ep 10) | yes, missing | Dec 10, the corridor (K-1210-25) | Each assumed he was with someone else; Matt: "isn't he with —" (you) | Ron: "I haven't seen Pete since Friday." Whitney and Ron go to the Mart house (K-1210-29). |
| Lamar, Kennedy, Fake (Ep 10) | not shown | — | — | Lamar is in the corridor and says nothing on the page when Rachel asks; Kennedy and Fake are behind doors or gone home. |
| Page Pinker, a brother (Ep 10) | yes, missing | Dec 10, night | — | A brother goes to the Mart house; Page "told the Board, I suppose" (K-1210-31). |
| Huron (Ep 10) | yes: "Pete Mart. Since Friday." | Dec 10, eleven p.m., by telephone (K-1210-30) | — | "Yes sir"; his action is off the page. |
| The Board (Ep 10) | told by Page (Clay's supposition) | Dec 10, night | — | Nothing on the page says what it does. |
| Audience (Ep 10) | yes, missing | Ep 10, scenes 3-4 | — | FS-35 payoff drafted: the realization lands in the corridor; "he was taken" is still writer-side only. Q10.2. |
| Clay, the table, Kennedy (Ep 11) | missing since Friday | Dec 10 (K-1210-24 to -29); Dec 11 agenda (K-1211-21) | — | "Pete Mart, since Friday; Huron out since eleven the night before with three of the Abyss and nothing" (`p2/14:126-127`). "Pete was not anywhere" (`p2/13:104`); Rachel: "Pete's gone" (`p2/16:112-113`). Nobody finds him; Andrew is not named. |
| Audience (Ep 11) | yes, missing | Ep 11, scenes 1, 2, 4 | — | FS-35: held, no new plant. |
| Clay, Rachel, the dock (Ep 15) | missing, "somewhere" | Dec 10 (K-1210-24 to -29); Dec 15 (K-1215-05, -25) | — | No funeral for Pete (ruling 42); his stick on the bench, Rachel's two fingers on it each circuit; Nov-2003 Clay: "I had him back before the next sunset. I did not know that on the fifteenth" (`p3/02:172-173`). He is back Dec 16 (ruling 42). Nobody says his name at the fire "since the tenth" (`p3/02:165`). |
| Clay (Ep 16) | **yes: back, taken by "a man in a white suit and a bright green tie", the man's name is Andrew Copeland; where and what: no** | Dec 16: the cell door, `p3/08:15-37`; the kitchen table, `p3/09:99-188` (K-1216-38, -53 to -59) | That the boy the woman sought is Pete (K-1216-61) | Pete's told version (16-A; rulings 10, 39): the island, the path, "one in the morning", "*Pete, I need you to come with me ... I'm sorry about the party*", "Where." / "No.", "His name is Andrew Copeland", "the ways of a traveler", ten days, a shore "last night" with Taylor and Bruce waiting, "*Protect Clay and Sophie.*" Andrew is never on the page. |
| Pete (Ep 16) | yes (his own ten days) | Dec 6 to Dec 15 | — | Refuses "where"; "I know what I can do now that I couldn't do on the sixth"; "checks the corners"; "decides" before speaking. |
| Kennedy (Ep 16) | yes, what Pete said at the table | Dec 16, the kitchen, `p3/09:99-177` | — | At the stove, "had stopped moving" at "a dead girl in the boat" (`p3/09:177`); coffee for Pete without asking. |
| Rachel, Page, the Pinker brothers (Ep 16) | yes, that he is back; what he told: Rachel not shown, Page not shown | Dec 16, the dock, `p3/09:23-55` | — | Page: "Captain." / "Page." Rachel and Pete: "theirs" (`p3/09:50-55`). Pete told Clay "without Rachel" (`p3/09:99-101`). |
| Mr. Taylor, Mr. Bruce (Ep 16) | yes (writer-side: they met him on a shore by Andrew's arrangement) | Dec 15 night, by Pete's report (`p3/09:179-182`) | — | "waiting, like they'd been told where to stand". Neither speaks of it on the page. |
| The ETA (the woman; Ep 16) | no, did not take him | — | — | "We didn't take him, and someone did" (`p3/06:274-276`). |
| Audience (Ep 16) | yes, the description and the name | Ep 16, scene 5 | — | FS-35 payoff drafted; FS-79 (Hark's partner); Andrew never on the page. |

### Secret: Ron Zanaty was "with them" and turns (Wed Dec 11)

**What it is:** Ron has listened to the group for the people hunting it, "since the summer", with earphones that carry no music; Whitney's death turns him. Rulings 13 and 38: Dec 11, Ron tells Clay himself, wounded, after Whitney dies; nobody else carries it. On the page he says *them* and never ETA.
**Source / canonical location:** `characters/ron-zanaty.md:14-15, 20-28, 40`; rulings 13, 38 (`files/R1-rulings.md`); `plot/part-2-week-spine.md` Dec 11 Q11.5; CANON? `p2/13:345` (Q155)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Ron | yes | since the summer (his own words, K-1211-13) | — | "I told them things. Where we were. Who was where. Not this. Not her." "I'm done. Tell them I'm done." His earphones: "I had them in the whole time. I heard everything anybody said. All of you. For years." The page never says he led the three men to the Lane. |
| Clay | yes, that Ron was "with them"; not who they are | Dec 11, from Ron, hand inside the wound (K-1211-13) | Ron, a friend with dead earphones (since the eighth grade, ruling 73) | "I am not reading it for you." Set down beside Juztin's sentence (K-1211-14, -34). Nov 2003: "he had been a thing I did not have a word for". He does not say ETA, does not tell the table, does not tell Kennedy. |
| Kennedy | within reach of the words; not shown | Dec 11 (her hand on Clay's on Ron's wound, K-1211-13) | — | "Kennedy's on mine" while Ron speaks; the page does not say what she heard or whether she says anything after (the launch, K-1211-15). |
| Matt | not shown | — | — | Beside Whitney's body, "making a sound I will not write down" (K-1211-11). |
| Whitney | not shown (dead) | — | — | Ron: "Not her." Nov 2003: "a girl he had loved since before he could say so". |
| Lamar, Rachel, Fake, Evan, the Machine | not shown | — | — | Nobody at the table is told (the agenda says only "Ron Zanaty at the hospital, through the side, alive at six", `p2/14:124`). |
| Audience | yes | Ep 11, scene 1 | — | FS-56 payoff drafted. The Dec 14 end state includes Ron (ruling 38). |

### Public fact: Whitney Taylor is dead (Wed Dec 11)

**What it is:** Whitney is killed on English Lane at about a quarter past four by one of three men "not Park"; Ron is wounded; the Park names it *the Night of the Red Hills* by Thursday morning. Writer-side: she was Hark's Godrick (not on the page; the audience learns after, spine).
**Source / canonical location:** `characters/whitney-taylor.md:13-34`; `plot/part-2-death-of-the-first-crusade.md:116-124`; FS-04

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay, Kennedy, Matt, Ron | yes | Dec 11, witnessed (K-1211-10, -11) | — | Matt holds her; Kennedy and Clay are with Ron; Ron "read it" from Clay's face (`p2/13:318-321`). |
| The table (Evan, Graham, Ben Lee, Shin, Matt Aurthur; the forty) | yes | Dec 11, evening, from Clay's agenda and before ("they had heard", `p2/14:36-40`) (K-1211-18, -21) | — | "Nobody ... said *Whitney* to me as I came down the stairs." |
| Rachel | yes | Dec 11, from Page, "At six" (K-1211-39) | — | Her coffee on Sunday is "the whole thing I've got about Wednesday". |
| Dev | yes | Dec 11, by the evening ("Because Whitney's dead", K-1211-23) | — | |
| The Pinkers, Page | yes | Dec 11 | — | Page told Rachel; the Pinkers are on the docks. |
| Fake | not shown | — | — | Asleep at the hospital; not told of Whitney or of his father by nine (K-1211-20). |
| Lamar | not shown | — | — | Absent. |
| The Park | yes, as a name | Thursday morning ("*Night of the Red Hills*", `p2/13:272-274`) | — | Nov-2003 Clay's report. |
| Audience | yes | Ep 11, scene 1 | — | FS-04 payoff drafted; FS-43. |

### Public fact: Mr. Wittle and Sam Lovato are dead (Wed Dec 11)

**What it is:** Stephen Wittle (Fake's father, Board president, former Machine president, Seat Member) and Sam Lovato are found dead "at four" by the Board's men on Dec 11. Canon: killed Dec 11 (`characters/supporting.md:82-83, 112-114`). Ruling 43: Fake learns on Dec 11, when his father dies, that Mr. Wittle was Sacred Society.
**Source / canonical location:** `characters/supporting.md:82-83, 112-114, 124-125`; rulings 43, 51, 59; CANON? `p2/14:76` (Q156, decided ruling 59)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The Board's men, Page Pinker | yes | Dec 11, four p.m. (the finding); Page to the Flat Rock boathouse "at six" | — | Page "didn't say" where. |
| Evan | yes | Dec 11, at six, from Page, at the boathouse (K-1211-18) | — | "I thought it should be you." |
| Clay | yes | Dec 11, at the table, from Evan (K-1211-18) | — | Where and how unsaid; "and Sam Lovato" unplaced. His own account of seeing Wittle alive the night before. |
| The table (five at the oak; forty at the wall) | yes (Mr. Wittle); "nobody at this table knows" Sam Lovato | Dec 11, evening | — | The Seat Member's chair empty; Evan looks at it first. |
| Fake | no (by nine p.m.); learns that night, off the page | Dec 11, night, by someone Clay did not see (ruling 43; ruling 59) | Asleep; "not knowing, I thought then" (`p2/16:222-224`) | Clay did not go. Dec 12 finds him knowing. |
| Rachel, Dev | not shown | — | — | Rachel's list at the table is Whitney, Arcadia, Pete (`p2/16:111-113`): Mr. Wittle is not in it. |
| Audience | yes | Ep 11, scene 2 | — | FS-04 payoff; FS-52 closed. |

### Secret: Lamar is gone and cannot be found (from before first light, Wed Dec 11)

**What it is:** Lamar leaves the east room before Clay wakes and is not found; a small unlit boat leaves by the mouth of the Limerock at 4:45 a.m. Writer-side: with Hark arranging the exit; absent Dec 11-12, never shown (ruling 1; spine END-STATE).
**Source / canonical location:** ruling 1; `plot/part-2-week-spine.md` Dec 11 END-STATE; `bible/macro.md:430-434`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes | her own act | — | Writer-side: Hark. Not on the page. |
| Clay | yes, that she is gone; not where, not why | Dec 11, the east room (K-1211-02); the 4:45 sighting from Juztin (K-1211-35) | "She'll come back to the house. She always comes back to the house" (said "and I believed that when I said it") | "I did not have a where" (K-1211-41). He counts her and does not like it. |
| Rachel | yes | Dec 11, "Page's brother told Page" (K-1211-40) | — | "She left here ... in the dark, with no light." |
| Juztin Pinker, Page | yes: the sighting; "I do [know whose]" | Dec 11, from a Board man (K-1211-35) | — | The Pinkers did not follow ("the last time one of us followed her a boy died"). |
| A Board man (unnamed) | saw a small unlit boat leave at 4:45; "didn't know whose" | Dec 11, 4:45 a.m. | — | On the docks since the night of Dec 10 (K-1210-33). |
| Evan, Shin, Graham, the freshmen, Dev | not told where; they hear Clay ask | Dec 11, at the door (K-1211-35) | — | Dev: "You didn't ask him if it was true." |
| Kennedy, Matt, Ron, the forty at the Bend | not shown | — | — | "Nobody asked." (K-1211-06). |
| Audience | yes | Ep 11, scenes 1, 3, 4 | — | FS-57; FS-01. |

### Secret: Lamar's letter (written Sat Dec 7, found Thu Dec 12)

**What it is:** Lamar wrote Clay a farewell on the night of Sat Dec 7 and pinned it inside the left door of the Suite wardrobe; Clay and Rachel find it at about six on Thu Dec 12 when Rachel, sleepwalking, opens the door. It reads as goodbye, not confession (ruling 1; 12-A (A)); it carries an account of May 9 that reads two ways (Q12.5 (a)) and ends "Fight back ... Kill them all. Avenge them." Writer-side (spine): planted as part of Hark's exit cover, the planting never shown.
**Source / canonical location:** ruling 31 (`files/R1-rulings.md`); `notes/inconsistencies.md § Lamar's letter timing`; `bible/objects.md:228-237`; `plot/part-2-week-spine.md` Dec 12 beat 1; CANON? `p2/17:90`, `p2/17:191` (Q167)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes | wrote it Sat night Dec 7 (dated *Saturday*) | — | Never shown writing, pinning or leaving it. Writer-side: with Hark's cover. She stayed Sun, Mon, Tue nights and left Wed Dec 11 before first light. |
| Clay | yes, as a farewell | Thu Dec 12, about six, the east room, Rachel opening the wardrobe (K-1212-04, -05) | That she was saying goodbye on Saturday and gave him Monday anyway; felt "held" and knew it "was wrong" (K-1212-16) | He does not catch the second reading of May 9 (K-1212-09). He does not read it as confession; he does not know she is ETA. He keeps it in his shirt against the ring "every day since" (K-1212-18). |
| Rachel | yes | Thu Dec 12, with Clay; she reads it twice (once over his shoulder, once standing) and again "in my head" at home | "She wrote you goodbye on Saturday" (K-1212-14) | Does not know what *them* is; "Not her. *Them.*" (K-1212-17). She does not remember opening the wardrobe (K-1212-03). |
| Fake, Matt, Kennedy, Page, the Pinkers, Dev, Evan | not shown | — | — | Clay shows it to nobody on the page. |
| Mr. Wittle (dead), Hark, the ETA | not on the page | — | — | The planting is off-page and unshown. |
| Audience | yes | Ep 12, scene 1 (the whole text) | — | FS-18; FS-50; FS-01; FS-03; FS-49. Q167. |

### Secret: the room behind the wall (the Bruns' files; found Thu Dec 12)

**What it is:** A two-foot room behind the mother's desk in the father's office, shut since May 9 and found from the plan: thirteen Board boxes by family, twenty ledgers of the lake, a ROYAL box ("Sworn to the girl ..."), and a loose sheet on a man with no record. Canon: the Bruns were Godricks, Hark's placed guardians; the room is their working file.
**Source / canonical location:** `bible/objects.md:215-220`; `bible/factions.md:232-238`; `plot/part-2-week-spine.md` Dec 12 beats 2-4; CANON? `p2/19:42`, `p2/19:94`, `p2/19:128`, `p2/19:151`, `p2/19:231`, `p2/19:300` (Q172-Q176)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | yes: the room, the boxes, the ledgers, ROYAL, the sheet | Thu Dec 12, two to four p.m., from his father's plan (K-1212-30 to -43) | "Royal" is an order sworn to a girl on the water; the man on the sheet is Hark and leads *them* (K-1212-40, -42) | Half right on the first, wrong on the second (writer-side). He does not know his parents were Godricks. He does not write the girl's name (K-1212-41). He withholds SNYDER from Joel (K-1212-35). |
| Rachel | no | — | — | "Go through your parents' things" is her instruction (K-1212-29); Clay tells her nothing on the page. The SNYDER file has her sleepwalking and her parents (K-1212-35). |
| Kennedy | no | — | — | He does not tell her; the VOTOLATO box is unopened (K-1212-50). |
| Lamar | yes (writer-side) | — | — | The letter says "You will find things in this house" (K-1212-11); she is not shown knowing the room. |
| Hark | yes (writer-side) | — | — | The sheet's man (K-1212-42): "he knew I had seen him, and he let me." |
| Clay's parents | made it | before May 9 | — | Dead; their hands only: the father's capitals, the mother's later entries. The mother's last ledger entry is the first week of May (K-1212-39). |
| The Board, the Machine, Fake, Ron, Matt | no | — | — | Nobody else on the page has seen it. |
| Audience | yes | Ep 12, scene 3 | — | FS-16; FS-05; FS-26; FS-43. |

### Secret: the ARTARE folder, where it is (Thu Dec 12)

**What it is:** The manila folder with ARTARE on the tab, handed to Clay by a fifteen-year-old Machine boy on Wed Dec 4 and put by Clay in the back pocket of his father's school bag. It is the only copy Clay knows of; the family's own boxes have no ARTARE.
**Source / canonical location:** Ep 4 `15:239-330`; Q60; FS-23; ruling 60 (Dec 16 "under the dead dinghy's floorboards" is later, not this day)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | yes, where it is; not what is in it | Dec 4, in his hand (Ep 4); Thu Dec 12 he places it at the foot of the room (K-1212-38) | That the house should have had an ARTARE box and does not; his copy "had come to me from somebody else's hand" | In the bag "on the floor of my bedroom over the canal", unopened since Dec 4; he does not fetch it. The reopen cut his father-carried-it inference. |
| The Machine boy, Van Buuren (Hark) | the boy yes; the hand on the tab is Van Buuren's block capitals (Ep 4 `15:198-205`; Q60) | Dec 4 | — | Not on the page Dec 12. |
| Lamar | not shown | — | — | The letter does not mention the folder. |
| Audience | yes | Ep 12, scene 3 | — | FS-23; FS-10. The folder stays shut. |
| Clay (Ep 15) | yes, where it is and now what is in it | Sun Dec 15, night: opened (K-1215-53 to -55) | — | The band comes off "this time"; eleven pages and a half sheet; back in the bag, "Not this week". See **Secret: the ARTARE folder, opened (Dec 15)** below. |
| Clay (Ep 16) | yes, where it is now: under the stern floorboards of the dinghy, in the open channel | Dec 16, `p3/05:204-208`; `p3/09:263-266` | That the boat is lost ("a boat I will never see again") | "in the place my father cut for the spare line, flat, with the band on"; the bag with the chemistry book is buckled and goes with him under the hood and is not accounted for. Ruling 60: accepted; ruling 98 (1): never recovered (Ep 21 `27:358-361`). |
| The ambushers (Ep 16) | not shown | — | — | They do not open the hull on the page. |
| Audience (Ep 16) | yes | Ep 16, scene 1 | — | FS-23. |

### Public fact: the Pinkertons are in (the train, Thu Dec 12, 3 a.m.) and the Board's Day of Mourning

**What it is:** The Pinkerton train came in at Tuxedo at three in the morning of Dec 12: forty or sixty men, uncounted, onto Board launches, one at the foot of every Board family's dock on the Limerock; the Board closes school and the societies for the day and reads the names at noon at the school dock to about three hundred boats; Fisher is president as of six; "Go home before dark."
**Source / canonical location:** `bible/world.md:189-192`; Ep 5 `17:186-201`, `20:218-239`; FS-07; CANON? `p2/18:46`, `p2/18:78`, `p2/18:162` (Q168-Q170)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Page Pinker, the Pinkers | yes | Dec 12, before dawn (Page on the water) | — | "Nobody counted." Page brings it to Clay at the dock after eight (K-1212-19). |
| Clay | yes | Thu Dec 12, from Page; sees the man at the Snyder dock | Sophie's prediction is "complete" (K-1212-20) | Does not see the arrival. |
| Rachel | yes | Dec 12, hears Page | — | Her dock has a man at it (K-1212-29). |
| The Park (three hundred boats) | yes | Dec 12 noon: lights on, names read | — | The Board "tell[s] a frightened town what to do with its hands" (K-1212-23). |
| The Board | yes | Called it | — | Fisher president as of six (Page). Pinkertons "answer to no one here" (K-1212-28). |
| Fake, Ron | not shown | — | — | In beds; Fake told of his father by Fisher at eight (Page). |
| Audience | yes | Ep 12, scene 2 | — | FS-07 payoff drafted; ECHO `p2/05:134` closed. |

### Public fact: Fake is told his father is dead (Thu Dec 12, 8 a.m., by Fisher)

**What it is:** Per Page, Fisher "went to the hospital at eight and told Fake himself ... sat an hour"; Fake "asked him where his keys were." Ruling 43 has Fake learn on Dec 11, when his father dies, that Mr. Wittle was Sacred Society; ruling 59 accepted that the telling is off the page and gave it the night of Dec 11. Ep 12 puts the telling of the death on the morning of Dec 12 and says nothing of what Fake learns of his father.
**Source / canonical location:** `characters/fake-wittle.md:14`; rulings 43, 51, 59; CANON? `p2/18:78` (Q169, Q171)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Fake | yes, that his father is dead | Thu Dec 12, 8 a.m., from Fisher, bedside | — | The page does not say he learned anything else. "Where his keys were" is his quirk (loses things). Ep 11 had him untold at nine p.m. Dec 11 and Clay thinking "not knowing" at midnight (`p2/16:222-224`). |
| Fisher | yes (he tells him) | Dec 12 | — | "He had done it right, Page said." |
| Clay | yes, from Page | Dec 12, after eight (K-1212-21) | That Fisher "had done it for me"; he did not go (second day) | |
| What Fake is told of Mr. Wittle (Sacred Society) | not on the page | — | — | Ruling 43 writer-side; Q171 asks which morning. |
| Audience | yes | Ep 12, scene 2 | — | FS-52 closed; FS-55. |

### Secret: Lamar is still gone (Thu Dec 12, second full day)

Appended to the Dec 11 section above (**Secret: Lamar is gone and cannot be found**): Ep 12 adds no sighting. The only trace is the letter (K-1212-04 to -12), dated Saturday. Clay holds that she left "by water, before light" (her words, K-1212-06; the page's 4:45 sighting is Dec 11, K-1211-35) and that she wrote it three days before; he does not look, per the letter (sheet open question 2), and the column gains *Saturday* (K-1212-15). The room behind the wall has no ARTARE box (K-1212-38). Rachel: "Not her. *Them.*" (K-1212-17). Page and the Pinkers hold the docks; nothing is reported of her. Writer-side: with Hark, never shown (ruling 1).

### Secret: Mr. Votolato's night and the Board room (Thu Dec 12; Kennedy's suspicion)

**What it is:** Kennedy believes her father lied about Tuesday night (Dec 10) and holds a Flat Rock Village clothier's ticket (11:15 p.m., the tenth) and a brass key for a boat the family does not own; Clay has Neko put on her and scouts Votolato to Vestavia, where he spends two hours with Fisher and "the others". Canon: Votolato is ETA, revealed Dec 17 (`characters/supporting.md:38`); he must not be confirmed (spine).
**Source / canonical location:** `characters/kennedy-votolato.md:39-40`; `plot/part-3-forever-in-time.md:31-34, 69-71`; FS-06; CANON? `p2/20:83` (Q177)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Mr. Votolato | yes (his own acts) | — | — | Out Dec 10 night four hours; Dec 12 6:45-8:45 p.m. at Vestavia; looks "at the boat, not at her" (K-1212-49). Writer-side: ETA. |
| Kennedy | yes, that he lied; suspects | Dec 11-12 (the morning of Wed: the lie; Thu six a.m.: his coat) | Either "he went to the Board" or something else: "probably the true one" (K-1212-49) | Told Clay Thursday at dusk (K-1212-45, -46). Does not know what he is. |
| Clay | yes, her evidence; the scout shows nothing | Thu Dec 12, dusk and evening (K-1212-45 to -49) | "That doesn't mean anything"; he does not conclude; keeps the VOTOLATO box unopened | He has the box in the room and has not read it (K-1212-37, -50). |
| Neko, Page | yes, that Neko is on Kennedy; Page followed the scout unasked | Dec 12 | — | |
| Mrs. Votolato | not shown | — | — | In the boat at the Mourning with her husband and daughter (`p2/18:117-119`). |
| The Board (Fisher "and the others") | yes (they were in the room) | Dec 12 | — | The room's business is not on the page. |
| Audience | yes, that the scout found the Board | Ep 12, scene 4 | — | FS-06 plant, not payoff. Nothing confirmed. |
| Clay, Kennedy, Matt, Page (Ep 15) | yes, what they saw | Sun Dec 15, Flat Rock Village (K-1215-44 to -51) | Kennedy: he is hiding something; Clay: a Board man meeting someone outside the Board and gone into a shop | Neither the Dec 10 ticket nor the brass key is mentioned; the clothier's is unnamed (Q177; Q206). See **Secret: Mr. Votolato in Flat Rock Village (Dec 15)** below. |
| Mr. Votolato (Ep 15) | yes (his own acts) | — | — | Out four o'clock Sunday; gas; bench; cafe; the figure; the clothier's at 5:06; not out by 6:10 (`p3/04:168-218`). |


### Secret: Lamar killed Arcadia and is "what they are" (Fri Dec 13, the confession; ruling 1, 13-A (A))

**What it is:** Lamar Artare is ETA and killed Arcadia Snyder on Sat Dec 7. Clay learns it on the page on Dec 13, first from Huron's report of the Pinkers' public word (ruling 74), then from Lamar's own mouth in his front room (`p2/23:121-138`). The confession is **Arcadia only**: no where, no when, no cause (ruling 62); nothing of the Bruns (FS-01; ruling 76 cut "The ETA killed your parents"). Appended to **Secret: Lamar is ETA** and **Secret: Arcadia's death** above.
**Source / canonical location:** rulings 1, 62, 74, 76; `characters/lamar-artare.md:28-33, 87-91`; `plot/part-2-death-of-the-first-crusade.md:196-198`; CANON? `p2/23:74`, `p2/23:160` (Q190, Q191)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes | her own act | — | Says it at about four p.m., front room, flat, "the way she had said *there*" (`p2/23:130-133`); "I can't live with it. I can't live with you knowing it, and now you know it, and so" (`p2/23:137-138`). |
| Clay | yes | Dec 13: Huron, then Lamar (K-1213-33, -36) | — | The first time he knows (13-A (A)). He says "Lamar —" and nothing else. Before it: heard (Juztin, Dec 11, K-1211-33), "kept", not believed. He does not say what he believes the "house" was. Not known: where, when, how; why Lamar was sent; that she is among the Bruns' killers. |
| Huron | yes (reports it) | Dec 13 morning, the school dock, the Pinkers saying it (K-1213-33) | — | "They say they saw it." No eyewitness of his own (ruling 74). Stands over them "having been right" (`p2/23:172`). |
| Rachel | yes (hears it in the room) | Dec 13, `p2/23:121-138` | — | Her reaction to the killer of her brother is not written (`p2/23:170`: she says "*Clay*"; she holds his wrist, `p2/23:214`); Ep 14's opening carries it (ruling 76). |
| Kennedy, Page | yes (hear it) | Dec 13, in the room | — | Kennedy: both hands over her mouth (`p2/23:214-215`). Page's hand "went inside her coat and stayed there" (`p2/23:106-107`). |
| Sophie | yes (hears it; knew before, not on the page) | Dec 13 at the latest | — | "her face did nothing" (`p2/23:110-113`); Lamar "looked at her once"; "I know now that something did" (Nov 2003). |
| Juztin, the Pinkers | yes (said it first, Dec 11; announce it Dec 13) | Dec 7-13 (their own watch, K-1211-33) | — | Juztin: "Let them. Come away." (`p2/23:189-191`). Whether they know she is ETA or only that she killed him is not on the page. |
| Hark | yes (his arrangements; "I am sorry about the girl") | — | — | Says nothing of Arcadia's death except that the ETA killed "the Snyder boy" (`p2/24:89-90`). |
| Matt, Pete, Ron, Fake, Dev | not on the page | — | — | Nothing on Dec 13. |
| Audience | yes | Ep 13, scene 3 | — | FS-01 payoff drafted; FS-02 payoff drafted. |

### Secret: Lamar after the fall (Dec 13; what the page holds and what canon holds)

**What it is:** Lamar falls in Clay's front room at about four p.m. and is carried out by four men in no coats. The page never says she is dead; Clay says "That is the last time I saw Lamar Artare" (`p2/23:206`) and "a room where a girl had died" (`p2/24:185-186`). Writer-side (rulings 4, 13-C (A)): the death is staged by Hark; she lives; Clay does not know and, in Nov 2003, still does not. The page must not contradict his belief.
**Source / canonical location:** rulings 1, 4, 77; `plot/part-2-week-spine.md` Dec 13 END-STATE; `bible/macro.md:430-434`; CANON? `p2/23:207` (Q192)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes, that she lives (writer-side) | — | — | Never shown on the page after `p2/23:198` (her open hand on the boards). |
| Clay | no | Dec 13, `p2/23:162-206` | That she died on his floor: "her eyes were open and looking at a place over my shoulder where there was nothing"; "the last time I saw Lamar Artare" | He does not call it death in the narration of the fall; the midnight line says "a girl had died at four o'clock" (`p2/24:185-186`) and the summary "a room where a girl died" (`p2/24:282`). He "did not ask where they had taken her. I have asked since. I have not been told." (`p2/23:232-233`). Nov-2003 Clay does not say she lives. |
| Rachel, Kennedy, Huron, Page | not on the page what they believe | — | — | Rachel holds his wrist; Kennedy's hands over her mouth; Huron "standing over us with his mouth open" (`p2/23:170-172`). Whether any of them thinks she is dead is not stated. |
| Juztin Pinker, Page | not on the page what they know | — | — | Juztin lifts Clay away: "Let them. Come away." Page lets the four men in. Whether they know it is staged is not on the page (tentative: they are Hark's, canon). |
| The four men in no coats | yes (writer-side) | — | — | Unnamed; in and out in minutes (`p2/23:180-230`). |
| Hark | yes (writer-side: the arrangement) | — | — | "I am sorry about the girl ... That is all I am going to say about her tonight" (`p2/24:36-38`). |
| Sophie | not on the page | — | — | Stands in the door "with her back to the room" (`p2/23:219-221`). |
| Audience | yes, as Clay: she fell; her eyes were open; the needle; the body taken | Ep 13, scene 3 | — | FS-46 (third time, "my floor"); FS-01. The sheet's "dead to Clay" is Clay's page, not canon. |
| Clay (Ep 15) | no | Dec 15, `p3/01:122-134`, `p3/01:168-193` | That she is in the closed box and the ground | The funeral: lid down, nobody says why, he does not ask; the stone cut Saturday; "with her in it". See **Secret: Lamar's burial and the closed casket (Dec 15)** below. |
| Sophie, Rachel, Page, Kennedy (Ep 15) | not on the page what they believe | — | — | All attend the burial or the dock; Page tells Clay the field; nobody says why the lid is down. |

### Secret: Mr. Panorama is Hark; Hark is the man on the sheet; the grey man is Hark (Dec 13)

**What it is:** Mr. Panorama (the Board's card, Ep 5) is Hark (Pete's legend, Ep 1) and the man on Clay's father's sheet (Ep 12). The grey man in Flat Rock is Hark in his Abyss alias, Van Buuren (canon); Clay draws the line from the grey man to the old man by his nose at one a.m. and does not have the alias Van Buuren on the page. Appended to **Secret: Hark is real and still on the water** and **Secret: Van Buuren** above.
**Source / canonical location:** `characters/hark.md:85-92`; `characters/supporting.md:44-50`; `bible/factions.md:140-144`; FS-05, FS-10, FS-25, FS-67; CANON? `p2/21:70`, `p2/21:95`, `p2/22:173`, `p2/24:269` (Q185, Q186, Q189, Q198)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Hark | yes | — | — | The old man in the door; the card; the sheet; the grey man (writer-side). Says "I am the card on the table" and "Yes" to the sheet (`p2/21:198-202`). |
| Clay | yes, that Mr. Panorama = Hark = the man on the sheet = the grey man | Dec 13 (K-1213-14, -15, -54) | — | The first three from Hark's mouth in the morning; the fourth by his nose at one a.m. He does not have the name Van Buuren on the page, or that Hark has an Abyss alias; he does not tell anyone. Ep 12's second theory (Hark leads *them*) is corrected by implication (K-1213-45). |
| Rachel | partly: Mr. Panorama = the old man in the door | Dec 13, `p2/21:178`, `p2/21:196-202` | — | Stands in the door with her arms crossed; hears "I am the card on the table"; hears "Hark" only if she is within hearing (`p2/21:210-222`); Clay tells her nothing of the line. She sees the grey man at the Fairway and sits two feet from Hark at the telling. |
| The Pinkers | yes | before the story | — | "They have known since before you were born" (`p2/21:165-166`); they laugh at the answer; Juztin does not look for the grey man (`p2/22:186-189`). |
| Sophie | yes (writer-side; "He said you would") | — | — | Clay infers "she had known the line before I drew it" (`p2/24:262-267`); not on the page as fact. |
| Kennedy | partly | Dec 13, at the telling | — | Hears "five thousand years" and says "Okay". Does not see the grey man or the cove house. |
| Page | yes (the house; the slab) | — | — | Arrives at the slab "in a boat I had not heard" (`p2/21:104-106`). |
| Pete, Eve Laswell, Vance, the Board | not on the page | — | — | Pete: Hark's legend (Ep 1); Eve: the card (Ep 5); Hark says "her aunt knows" (`p2/24:156-157`). |
| Huron, Neko (the Abyss) | no | — | — | Huron is in the room at the confession, not at the telling. The Abyss's "Van Buuren" is not connected on the page (Q198). |
| Audience | yes | Ep 13, scenes 1, 2, 4 | — | FS-05 payoff drafted; FS-10 payoff drafted (the face, once); FS-25; FS-67. |

### Secret: Sophie is the girl: named by Hark, taken, recovered (Dec 13)

**What it is:** Hark tells Clay "The girl is Sophie Laswell ... the thing *they* are here for" (`p2/21:238-245`); that afternoon a grey boat takes her from the step under the leaning pine and Clay and the Pinkers take her back at the Fairway (`p2/22:33-247`); she is kept at Clay's house under the Pinkers from tonight (`p2/24:156-159`). Appended to **Secret: Sophie Laswell is the girl** above.
**Source / canonical location:** ruling 2; ruling 37; ruling 44; `characters/sophie-laswell.md:190, 200-204`; `plot/part-2-week-spine.md` Dec 13; CANON? `p2/21:247` (Q188)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Sophie | yes (writer-side: what she is) | — | — | On the page she says only "You came." / "He said you would." / "Ask me something else." / "No. Here." (`p2/22:222-234`; `p2/24:191`). Hark: "she has known it every day of her life" (`p2/21:242`). |
| Clay | partly: that she is "the girl" the ROYAL box is sworn to; that she is "the thing they are here for"; that every one of the dead "died near" her; that she has always known | Dec 13, Hark (K-1213-17, -44, -50) | A girl who has "let me talk" for four years; he catches her weight as *right* (K-1213-30) and the chair as the third catch (K-1213-53) | He does not learn what she is, where she is from, or why. "She will. Not today." (`p2/21:262`). Dec 21 is hers (ruling 2). |
| Hark | yes | — | — | "You are going to find out this afternoon" (`p2/21:244-245`); "She stays here." (`p2/24:159`). Whether he foresaw the taking is not on the page (Q199 item 6). |
| Rachel, Kennedy, Page, Juztin | partly: Sophie is the one taken and recovered; the Pinkers guard her | Dec 13 | — | Rachel puts her coat on her; Kennedy and Page see her come up the bank; Page's face "did a thing" (`p2/23:20-23`). None is told what she is. |
| The grey man | yes (writer-side) | — | — | Hands her across; "Take her. Go home. Don't stop." |
| The three men in the grey boat | not on the page | — | — | Writer-side: the ETA's; one killed by the fourth man; two taken or left with Juztin. |
| Eve Laswell | yes ("her aunt knows") | Hark's line, `p2/24:156-157` | — | Not on the page. |
| Audience | yes | Ep 13, scenes 1, 2, 4 | — | FS-26; FS-31 payoff drafted ("someone I trust more than the Board" = Hark, told directly); FS-66. |

### Secret: the Godricks, the Royals, and the safe question (Dec 13)

**What it is:** Clay's parents were Godricks; the ROYAL box is the other hand of the same order; one hand is sworn to Sophie, the other "kept this house" (`p2/24:52-58`). The safe question is the thing his parents taught him and Hark says first (`p2/21:131-155`). Appended to nothing earlier; the Dec 12 room (K-1212-40) and FS-66 are the plants.
**Source / canonical location:** `bible/factions.md:232-238`; `characters/supporting.md:85-89`; rulings 2, 13-B; CANON? `p2/21:155`, `p2/24:59` (Q187, Q194)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Hark | yes | before the story | — | "it is more than your father ever had from me" (`p2/24:57-58`). |
| Clay | partly: his parents were Godricks; Royals and Godricks are one order with two hands; one is sworn to Sophie, one kept the house; the safe question is real and Hark has half | Dec 13, Hark (K-1213-10, -11, -44) | That his parents were "restorers" with a filing system (Ep 12) | Not known: what the Godricks guard; that it is him; why the house; who wrote the old papers in ROYAL; what Whitney's one sheet means (Ep 12). Hark keeps the order's name for the telling and says "Royal" only as the box's. |
| The Pinkers | yes (the question; "since before you were born") | before the story | — | They laugh (`p2/21:159-164`). |
| Rachel, Kennedy | partly | Dec 13 | — | Rachel hears "Your parents were Godricks" at the telling (she makes a sound at line Four, `p2/24:84`); she is not shown reacting to the word. |
| Sophie | yes (writer-side) | — | — | Hark does not look at her at line Two; "everyone in the room knew who *her* was" (`p2/24:54-56`). |
| The Bruns (dead) | yes | — | — | The father's and mother's sheets and box are the Dec 12 room. |
| Audience | yes | Ep 13, scenes 1, 4 | — | FS-66; FS-16; FS-04. |

### Public fact / Secret: Hark's fragments: time, Alignment, the Oust, Born Curious, the ETA's name, five thousand years (Dec 13)

**What it is:** Eight pulled lines, in Clay's order, not Hark's (`p2/24:9-15`): (1) "I am sorry about the girl"; (2) Godricks; (3) "They call themselves the ETA"; (4) Born Curious, 2,829, Bishop, the Oust; (5) "about five thousand years"; (6) "Time is a god"; (7) *Alignment*; (8) Sophie stays. Hark stops short of Melancholia, the ark, the catastrophe, Clay's identity, the founder's name (ruling 39), what the ETA wants, and Sophie's origin (13-B (A)).
**Source / canonical location:** ruling 2; ruling 13-B; ruling 39; `characters/hark.md:106-116`; `bible/jump-speech.md:86-104`; CANON? `p2/24:93`, `p2/24:130`, `p2/24:160` (Q195, Q196, Q197)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Hark | yes | — | — | The speaker; "I am not going to tell you tonight what they wanted. You would build a house on it" (`p2/24:91-92`). |
| Clay | partly, as pulled lines | Dec 13, `p2/24:34-160` (K-1213-43 to -50) | Ep 12's second theory (corrected by implication, K-1213-45) | Written on the back of his hand: *Alignment* (`p2/24:144`). No rebuttal to line Six (`p2/24:124-128`). Not known: the founder; Melancholia; the ark; the catastrophe; the two children; who the ETA's Bishop is to him; what *the ETA* wants; that the year 2,829 is in the future (he says nothing of it). |
| Rachel | hears all eight | Dec 13 | — | "Rachel made a sound" at the year (`p2/24:84`). She is not shown reacting to "the Snyder boy" (`p2/24:89-90`). |
| Kennedy | hears all eight | Dec 13 | — | "Okay" (`p2/24:100-101`). |
| Sophie | hears all eight (and knows more, writer-side) | Dec 13 | — | Does not speak (`p2/24:154`). |
| Page | hears all eight | Dec 13 | — | In the door. |
| The partner | yes (silent) | — | — | By the window "where the light was not". |
| Machine, Abyss, the Board | not yet | — | — | Ruling 85: Clay gives the Machine the ETA, Bishop in the Oust and "Mr. Panorama is a man I have met" on Dec 14. |
| Audience | yes | Ep 13, scene 4 | — | FS-05 and FS-25 payoff drafted; the ETA's name is first said here (FS-01 note: "ETA" has been a capital letter since Ep 11-12). |

### Secret: the ring is the key (Dec 13: not said)

Appended to **Secret: the ring is the key** above. On Dec 13 Clay wears the ring (the letter "against the ring", `p2/21:35-36`); Hark says nothing of the ring, the key or the clasp; "what you felt at the door" and the door "opened for you, and you did not go in" (`p2/24:132-142`) are the nearest: Hark knows the Dec 11 event and calls it *Alignment*. Clay does not connect the door to the ring on the page. Not known to Clay: that the ring opens the door; what the door is. FS-03.

### Secret: Lamar's burial and the closed casket (Sun Dec 15; rulings 4, 42, 94 C)

**What it is:** Lamar is buried Dec 15 in a closed casket, a stone already standing (LAMAR ARTARE, two dates), with nobody at the front. Writer-side (rulings 4, 13-C (A)): the death was staged by Hark; she lives, with Andrew; the box and the stone are the staging. Clay saw her fall on Dec 13 and "never saw the body again"; he does not know she lives and, in Nov 2003, still does not. The page must not wink.
**Source / canonical location:** rulings 4, 33 (Q15.1b (a)), 42, 94 C; `plot/part-3-week-spine.md:263-268`; `characters/lamar-artare.md:93-103`; CANON? `p3/01:176` (accepted as drafted, ruling 94 C)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Lamar | yes, that she lives (writer-side) | — | — | Never on the page; with Andrew (canon only; negative-space Unit 15). |
| Clay | no | Dec 15, `p3/01:122-134`, `p3/01:168-193`; Dec 13 `p2/23:162-237` | That she is in the box and the ground: "with her in it", "in the ground up the Limerock under a stone I would not read" (`p3/01:126-128`, `p3/04:373-374`) | "I did not ask ... I am recording the decision. I am not reading it" (`p3/01:130-134`): the second read sees the staging; the first sees grief. The stone's dates are refused ("I do not *know* that it is a lie. I know that I do not know that it is true", `p3/01:187-189`): read as her false biography, not as a doubt that she died (Q209). He knows the stone was cut Saturday and that "the Board does not wait for stone" (`p3/01:170-171`). |
| Hark, Andrew, the four men | yes (writer-side) | — | — | The men who took her Dec 13 (`p2/23:180-230`) and whoever filled the box are not on the page. Hark's "hand" in the day is second-read only. |
| Sophie | not on the page | — | — | Stands behind Clay the whole time; half-beat at the wall; hand flat on Whitney's stone; "Yes" (`p3/01:138-282`, `p3/04:282`). What she knows of the staging is not on the page (ruling 52: Sophie's hand on Whitney's stone, accepted; ruling 46: oddness, not foreknowledge). |
| Rachel, Matt, Kennedy, Page, Evan, the Board | not on the page what they believe | — | — | Rachel stands for Whitney and Mrs. Smith; Evan asked Clay to carry; the Machine's six carried her; Fisher reads three names. No one says why the lid is down (Q15.1b (a)). |
| Oasii | not on the page | — | — | "She was ours ... I'm sorry about the girl" (`p3/03:300-309`): grief or knowledge, and Clay reads it as grief. The page does not say whether Oasii knows she lives (writer-side: not canon-stated; the ETA's "ours" is the Godrick Oasii's). |
| Audience | yes, as Clay: closed box, stone, "I do not know that it is a lie" | Ep 15, scene 1 | — | FS-46; FS-81; FS-01; FS-72. No Nov-2003 line says she lives. |
| Clay (Ep 16) | no (still: the ground) | Dec 16, `p3/06:188-197`, `p3/07:173-178`, `p3/09:235-248` | That she is in the ground | The woman and Simone speak of her in the past; Clay does not ask Pete if he saw her ("I do not know why I did not ask it", `p3/09:245-248`): the unasked question is cowardice, not a hint. The coffee "the way she used to" (`p3/05:26-27`). |

### Secret: Oasii caught at the vault door; what he gave (Sun Dec 15; 15-A CHOSEN; rulings 33, 52, 75, 85 Q4, 89)

**What it is:** Oasii is found at the open vault door at seven on the morning of Dec 15 by the twins, hands flat on the metal; he surrenders, asks for "your president", and is held in a chair at the Brook. Canon (`characters/supporting.md:41-45`): a long-tenured Godrick, once "Spittin Jeffery", doubling as Bishop's right-hand man in the ETA; "captured" is Bishop's read. His seven lines are the war's shape, not its history (15-A). He stops short of Melancholia and the ark, the boy, Votolato's name, his own Godrick side.
**Source / canonical location:** `plot/part-3-week-spine.md:233-252`; rulings 33, 52, 75, 85, 89; CANON? `p3/03:25` (the Brook unplaced; ruling 97 (f)), `p3/03:85` (Roytoy, accepted)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Oasii | yes (his own side, writer-side: a Godrick; what the door is for; why the list) | — | — | Gave: the letters read off Clay's face; "nothing came up the lake"; the legend and Pete; "Where is she?"; Bishop near; the list and "reading"; "above the chair I'm in"; the door "for a while yet"; "She was ours ... I'm sorry about the girl". Did not give: why the list; what the machine is for; Votolato; himself; Melancholia; the ark; the boy; Andrew; the ring (ruling 89: never mentioned). |
| Clay | partly, as pulled lines | Dec 15, `p3/03:142-309` (K-1215-34 to -40) | That Oasii is Bishop's man and the ETA's near right hand, an enemy tied to a chair | Reads "good" as unreadable (boxed); finds a second place he cannot find the lie; does not know Oasii is a Godrick; "I did not understand it then. I am leaving it there" (`p3/03:66`). |
| Evan, Huron, the twins, one Pinker | yes, that he was found, surrendered, asked for "your president" and Clay; they hear the room's change at "Bishop" (`p3/03:215-218`) | Dec 15 | — | The twins at the door at seven; Huron and Evan in the room; the Pinker who hit him. They hear all the seven lines. |
| The Machine at large | not on the page | — | — | Evan fetched Clay; the Brook is the Machine's (`p3/03:27-30`). |
| Sophie, Rachel, Matt, Kennedy, Page | Evan's "We've got one ... asking for you by name" at the dock (`p3/02:205-217`); not what he said | Dec 15, the dock | — | Clay tells nobody of the seven lines on the page tonight. |
| Hark / Van Buuren | not on the page | — | — | Writer-side: the capture "going easily" is his hand (spine; second read only). |
| Bishop, the ETA | not on the page (Oasii's chair is Bishop's read, writer-side) | — | — | Whether Bishop sent him to be caught is canon-side (`characters/supporting.md:41-43`). |
| Audience | yes, as Clay | Ep 15, scene 3 | — | FS-83; FS-84; FS-85; FS-58 (the open door). |

### Secret: the ETA's list and "reading" (Sun Dec 15; ruling 52, Q207)

**What it is:** The dock legend's five families (Snyder, Stone, Zanaty, Wittle, Taylor; `bible/coherence.md:163-174`) are the ETA's list of nodes; the killings are chosen, not random. Oasii says it at the Brook; Clay hears "They were never shopping. They were *reading*." and says it back and does not know what the list is for.
**Source / canonical location:** `bible/coherence.md:163-174`; ruling 52 (the legend's five said aloud as "the list"); 15-A CHOSEN; CANON? none (accepted plant)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Oasii, Bishop, the ETA | yes | before the story | — | "Who do you think wrote it down first?" (`p3/03:249-250`). |
| Clay | yes, that the legend is a list; no, what it is for | Dec 15, `p3/03:243-270` | That the ETA kills by name, not by season; "counting the dead by the week ... they had been counting them by *name*" (`p3/03:260-263`) | Three of the five have a stone; the other two (Stone, Zanaty) are not named on the page; "That's above the chair I'm in" (`p3/03:270`). Evan Stone is in the room; Ron Zanaty is in a bed. |
| Pete | the legend's teller; not that it is a list | — | — | Pete told it Dec 1, "telling it wrong". |
| Lamar | writer-side yes | before the story | — | Clay's arithmetic: "exactly one person at that fire ... who could have carried it" (`p3/03:179-185`): her, unnamed. |
| Evan, Huron, the twins | heard it | Dec 15 | — | The room hears "list" and "reading". |
| Audience | yes | Ep 15, scene 3 | — | FS-85; FS-53; FS-62 (the "them"). |

### Secret: the ARTARE folder, opened (Sun Dec 15; ruling 97 (a); FS-23)

**What it is:** The manila folder with ARTARE on the tab, handed to Clay Dec 4 and unopened for eleven days, is opened on the night of Dec 15: eleven pages and a half sheet. Her record on this water begins the June before her first school year; there is "no before"; the half sheet is in Van Buuren's block capitals. Clay now knows the hand is Hark's. Ruling 97 (a): ruling 93 N3 was wrong; Ep 21 27's "not-asked" line is "the folder he has read and still does not understand".
**Source / canonical location:** `p3/04:290-358`; Ep 4 `15:239-331`; rulings 33 (Q15.3 (a)), 93 N3, 97 (a); the sheet's CANON? flag 8 (`p3/04:307`, stripped at #100; Q15.3 (a) accepted by ruling 33)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | yes, what it holds | Dec 15 night, his own reading (`p3/04:298-358`) | That her paper begins in June and "there is no before"; that the transfer's origin is false | School record (fall of her first year, a transfer from "a place I will not write because I do not believe it"); the aluminum boat with a hand light on the bow, registered in her name the June before; the house on the water leased that June "to a name that was not hers and was not anybody's"; a Park bank account "enough and no more"; the Junior Board's roll; "and so on, back to the summer she tied up under my spillway"; the half sheet THERE IS NO BEFORE. — V.B. He does not read where she came from, her people, the ETA, the Bruns, the ring, or that she lives. Not burned; back in the bag, "Not this week". |
| Van Buuren (Hark) | yes (author) | Dec 4, the folder; the hand | — | Writer-side: Hark. The page says the hand is Hark's (K-1215-53) and that Hark is "five thousand years old". |
| Lamar | writer-side yes (her own file) | — | — | The page has her house and boat "registered" to her and the lease "to a name that was not hers" (cover work). |
| The Machine boy (fifteen) | handed it | Dec 4 | — | Not on the page Dec 15. |
| Audience | yes | Ep 15, scene 4 | — | FS-23 paid; FS-01; FS-10; Q60 (whose hand wrote the tab): Clay now says it is Hark's (K-1215-53; Q209). |

### Secret: Mr. Votolato in Flat Rock Village (Sun Dec 15; Q15.4 (a); FS-06, FS-63, FS-80)

**What it is:** Votolato goes out at about four on Sundays "for the Board"; he buys gas he does not need; sits on a bench with a city paper, unturned; takes a window table in a cafe and does not drink; a figure in a long coat and hat stands beside him for four minutes, lays one hand flat on the table, and leaves; Votolato then goes into a men's clothier's at 5:06 and does not come out by 6:10. Canon (`characters/supporting.md:38`): ETA; the reveal is Tue Dec 17; Clay must not know.
**Source / canonical location:** `plot/part-3-week-spine.md:224-227`; `characters/kennedy-votolato.md:41-42`; rulings 33, 52 (Page "I know the walk"), 94 C (CANON? `p3/04:80` accepted)

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Mr. Votolato | yes (his own acts) | — | — | On the page only as a man seen: the funeral at Fisher's shoulder; the bench; the cafe; the figure; the clothier's; "cold wool and the pipe tobacco he had not bought, and under it nothing. No coffee" (`p3/04:173-175`). |
| Clay | suspects, does not know | Dec 15, `p3/04:88-232` | That a Board man is meeting someone outside the Board and has vanished into a shop | "I did the thing I do, which was nothing with my face, and said, 'Wait'" (`p3/04:119-120`); he names no side. The Dec 12 scout (Vestavia, Fisher; K-1212-48) and the VOTOLATO box (shelf, never handled) are not mentioned. |
| Kennedy | suspects more; does not know | Dec 15 | Her father is doing something he must hide: "He doesn't drink coffee ... What's he doing, Clay" (`p3/04:108-114`) | The glass: she looks for him; "I don't care if they notice" (`p3/04:262-263`). |
| Matt, Page | saw it | Dec 15 | — | Matt: "He's being fitted" (`p3/04:202`); Page: "I know the walk" (`p3/04:156`). |
| The figure | yes (writer-side) | — | — | Unseen face; "walked like a man who had decided how to walk"; not followed. |
| Huron's boy | saw him on his dock and at the fuel dock | Dec 15 | — | "He bought gas. He's in the Village. He's walking." |
| Sophie | not on the page (her "Yes") | — | — | "As if I had told her the time" (`p3/04:282`). |
| Audience | yes, suspects (flagged) | Ep 15, scene 4 | — | FS-06; FS-86; FS-80 (the VOTOLATO box not mentioned: Clay does not think of it). |

### Secret: the ring is the key (Dec 15: not said)

Appended to **Secret: the ring is the key** above. On Dec 15 Clay wears the ring on its chain and says so at his parents' graves ("the first time I had ever stood there wearing it", `p3/01:313-315`) and at the doorway ("the ring cold against my chest through the shirt", `p3/04:195-196`). Oasii never says "ring", "key" or "clasp": his only door line is "you've seen what's behind that door and you don't know what it's for, and I do" (`p3/03:283-287`; K-1215-39). Ruling 89 notes 8 and 9: the Abyss knows the ring's role from Dec 14; the opening of Ep 15 does not pay "for one more night" as a promise about the dark. Checked: no line in `p3/01`-`p3/04` says either. Clay does not connect the door to the ring on the page.

### Secret: the ETA wants Hark and the girl; the white room is their house (Mon Dec 16; 16-B (A), ruling 33; Q16.2 (a))

**What it is:** The first man asks for two hours "Where is the old man. / Where is the girl."; Simone says the white room and the cell are the ETA's own house ("Not a place they're using. *Theirs.*") and that they do not know the girl's face. Where the white room is stays unplaced (Q16.2 (a)). The page writes no "ETA" in Ep 16 (checked); Clay's word is "the letters" and Simone's is "what they're called".
**Source / canonical location:** `plot/part-3-week-spine.md:386-558` (Dec 16, 16-B (A)); rulings 33, 94; `p3/06:51-70`, `p3/07:115-132`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | yes: they want the old man and the girl; this is their house; they do not know her face | Dec 16: the first man (`p3/06:59-70`), Simone (`p3/07:115-132`) (K-1216-14, -31, -32) | — | He gives the house (Dec 13) and the girl's whereabouts to neither; he does not know where Sophie is until Page tells him (K-1216-51). |
| The first man, the woman | yes (they are the ETA's) | before the story | — | "We are past the part where anyone pretends" (Clay's gloss on the no-names). The woman asks "who", not "where". |
| Simone | yes (Hark's knowledge) | before the story | — | "Don't learn the corridors, it won't help you." |
| Hark | yes (writer-side) | — | — | Not on the page Dec 16. |
| Sophie, Pete, Page | Pete, Page: not shown; Sophie: not on the page | — | — | Page moved Sophie at noon because "they were asking for the girl" (`p3/09:76-77`). |
| Audience | yes, as Clay | Ep 16, scenes 2, 3 | — | FS-05; FS-09; FS-26. The white room's place is not given and "I have one answer and I am not writing it" (`p3/06:27-29`). |

### Secret: Bishop was Hark's student and partner; the break was a gift against a weapon (Mon Dec 16; 16-B (A), ruling 33)

**What it is:** As Simone tells it from Hark: Bishop "wasn't always the other side. He was the old man's. His student. His partner ... And they broke ... Over the one word ... The old man thought it was a *gift*. Something you protect and pass on and don't touch. Bishop thought it was a weapon. Something you take and use. That's the war." Simone stops short of Howl, the boy, Melancholia, and why Hark wants Clay alive. The "one word" is not said (Alignment, written once, Ep 13 `p2/24:144-148`; ruling 94 Ep 16 (1), ruling 98 (4)).
**Source / canonical location:** `characters/hark.md:182-184`; `characters/bishop.md:9-27`; rulings 2, 33, 94, 98; `p3/07:139-165`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Hark, Bishop | yes (their own history) | before the story | — | Not on the page Dec 16. |
| Simone | yes, as told to her ("it's his, not mine, so it's probably true and probably half of it") | before Dec 16 | — | "That's a long time to be angry." / "You have no idea," said Simone Westgrey, "how long." (`p3/07:163-165`). |
| Clay | yes, as told | Dec 16, the cell (K-1216-33) | — | Has Bishop's name from Dec 13 and "the front room had it, Saturday" (Ep 14; Ep 15 `p3/03:215-216`); now has that Bishop was Hark's. The word "the one word" he already holds (Dec 13) and carries "like a stone in a pocket" (`p3/07:156-159`). |
| Oasii | not on the page | — | — | Dec 15: Bishop "closer to you than you'd like" (Ep 15 `p3/03:221-225`). Whether Oasii knows the break: not on the page. |
| Audience | yes, as Clay | Ep 16, scene 3 | — | FS-05; FS-10; FS-73 (*Alignment*); FS-79 (Hark's partner). "Bishop arrives on Dec 19 with a history Clay has heard once, from a girl who died for him" (spine, 16-B (A)). |

### Secret: the boy Lamar was looking for (Mon Dec 16; rulings 2, 60; 16-A)

**What it is:** The woman says Lamar "was looking for something else too, and she didn't tell us ... A boy." Writer-side (ruling 2): the boy is Clay, Andrew's alternate self; Clay does not know who he is until Dec 21, from Sophie. On the page of Dec 16 Clay answers honestly that he does not know, and that night closes it as Pete ("*so that's the boy*"). The reader is left to doubt (ruling 60: the early reveal removed at `06:300`, `06:306-308`, `09:278`).
**Source / canonical location:** rulings 2, 16-A, 33, 60; `plot/part-3-week-spine.md:386-558`; `characters/lamar-artare.md:77-82`; `p3/06:199-308`, `p3/09:208-231`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The woman (the ETA) | believes Lamar hunted a boy and did not report him | before Dec 16 | Possibly Pete (her guess) | "Possibly. It fits some of it ... we didn't take him, and someone did." |
| Lamar | yes (writer-side) | — | — | Learned it from Hark, "freaked out" (`characters/lamar-artare.md:77-82`). Never on the page. |
| Hark, Andrew, Sophie | yes (writer-side) | — | — | Not on the page Dec 16; Sophie's Dec 21 telling is the payoff. |
| Clay | **no** | — | **That the boy is Pete** (`p3/09:208-226`) | At the pole: "The boy against the pole heard *a boy* and had nothing" (`p3/06:222-224`); at night: "*so that's the boy*", "closed", on the shelf. "In my own life" stays as reader doubt (`p3/06:307`). |
| Pete | not on the page that he knows | — | — | He is not told the woman's guess (Clay does not say it). |
| Simone | stops short | — | — | "He said you matter" is the ceiling (`p3/07:131-132`). |
| Audience | the doubt, not the answer | Ep 16, scenes 2, 5 | — | FS-92. The page invites the second read ("look at it for longer than he did"). |

### Secret: Simone Westgrey, Hark's agent, dies saving Clay (Mon Dec 16; 16-B (A); FS-89)

**What it is:** Simone, caught in the ETA's cell after Clay, is freed in the breakout and shot on the shore diving onto him; she dies in his arms in about a minute; her last words are unheard and Clay has "decided" them and will not write them.
**Source / canonical location:** `characters/supporting.md:32-34`; the Dec 16 spine (16-B (A)); `p3/07`, `p3/08:61-213`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Clay | yes: her name, her sender, her death | Dec 16: the cell (`p3/07:60-73`), the shore (`p3/08:163-213`) | — | "I want one entry in this notebook where Simone Westgrey is alive at the end of it" (`p3/07:222-226`). He has no people for her on the water ("She has no people on this water that I have ever found", `p3/07:11-12`). |
| Pete, Mr. Taylor, Mr. Bruce, Juztin, Tinanthony | yes, her death; her name: Clay says "Next cell. Simone." (`p3/08:54`) | Dec 16, the shore | — | Pete: "Then she did her job." Mr. Taylor's hand on her head (`p3/09:36-38`). |
| Page, the Pinker brothers | yes, a body in the boat | Dec 16, the dock (`p3/09:25-28`) | — | Page "did not say anything". They take her with Mr. Taylor. |
| Hark | not on the page | — | — | "He's going to be very dry about this with me, if there's a later" (`p3/07:92-93`). Hark is on the page at her burial, Fri Dec 20 (ruling 27, 20-C). |
| The ETA (the two firing positions) | yes, that someone was hit (writer-side) | — | — | Not on the page after the shore. |
| Audience | yes | Ep 16, scenes 3, 4 | — | FS-89 payoff (a death for Clay); "a stone ... in its day" (`p3/07:12-13`). |

### Secret: Andrew Copeland's name arrives (Mon Dec 16; 16-A, rulings 10, 39)

**What it is:** The man in the white suit and bright green tie who took Pete is named, once, by Pete: "His name is Andrew Copeland." Andrew is never on the page in Book 1 (ruling 10). Hark does not name him on Dec 13 (ruling 39). Clay hears only the name and the description; he does not link it to the founder Hark spoke of ("it was only a name", `p3/09:166-167`).
**Source / canonical location:** `characters/andrew-copeland.md:39-67`; `characters/pete-mart.md:20-26`; rulings 10, 39; `p3/09:125-188`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Andrew Copeland | yes | — | — | Never on the page. |
| Pete | yes | Dec 6 to Dec 15 | — | Says the name "across a table" (`p3/09:161`); will not say where or what he saw. |
| Clay | **yes: the name**, the suit and tie, the order, "the ways of a traveler"; not who he is | Dec 16, the kitchen (K-1216-54 to -59) | That "Protect Clay and Sophie" is a guard roster (K-1216-60) | "I had never heard it ... only a name. Two words. A man in a white suit." (`p3/09:163-167`). Dec 13's "a company and a founder" is not linked. |
| Kennedy | yes, what Pete said | Dec 16 (`p3/09:99-177`) | — | At the stove, silent. |
| Rachel, Page, the Pinker brothers | not shown | — | — | Rachel is not at the telling. |
| Mr. Taylor, Mr. Bruce | writer-side yes; on the page: they were told where to stand by Andrew (Pete) | Dec 15 night | — | Not shown speaking of him. |
| Hark | yes (writer-side) | — | — | Silent on the name Dec 13 (ruling 39). |
| Sophie | not on the page | — | — | "Protect Clay and Sophie" names her; she is at her house Dec 16. |
| Audience | yes, the name | Ep 16, scene 5 | — | FS-35 payoff; FS-79; ruling 10: never seen. |

### Secret: Sophie is moved to her house at noon (Mon Dec 16; 15-B (B), ruling 33)

**What it is:** While Clay is taken, Page Pinker moves Sophie at noon to her own house on the rock above South Cove, with Juztin escorting, because "they were asking for the girl" and the Brun house is "the one house on this water everybody knows she's in". She leaves a message for Clay.
**Source / canonical location:** `plot/part-3-week-spine.md:200-384, 386-558` (15-B (B)); ruling 33; ruling 94 Ep 16 (2); `p3/09:67-79`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Page | yes (her call) | Dec 16, noon | — | "Mine. ... She didn't argue." |
| Juztin | yes (the escort) | Dec 16, noon | — | Then at the shore at night. |
| Sophie | yes (the move) | Dec 16, noon | — | Message: "she'd be where you could find her." |
| Clay | yes | Dec 16, night, from Page (K-1216-51) | — | "She's right," I said. "You were right." / "I know." |
| Rachel, Kennedy | not shown | — | — | Rachel and Kennedy are in the house when he comes in. |
| Pete | not shown | — | — | |
| Audience | yes | Ep 16, scene 5 | — | FS-26; the Dec 17 fetch (Ep 17). |

### Secret: who sabotaged the dinghy (Mon Dec 16; ruling 60: left undrawn)

**What it is:** The dinghy started on the first pull and ran about ten minutes; a line "that should have been whole was not whole" and "a thing that should have been tight was not tight": done by "somebody who knew engines" to run hard "for ten minutes and then stop". The boat sat at the Brun dock since Saturday under three Pinkers. Clay does not draw the line.
**Source / canonical location:** ruling 60; `p3/05:150-177`; the Dec 16 sheet, Open question 2

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The saboteur | yes | — | — | Not on the page. Writer-side: not stated in any file; the spine's Dec 17 has Votolato reveal himself at Clay's house (a reader may connect; no page does). |
| Clay | yes, that it was done; not by whom | Dec 16, the open channel (K-1216-09, -10) | That someone who knew engines did it, and the line "under three Pinkers" has "one end" he "does not like" | "I am looking at where it would go, and I do not like one end of it." (`p3/05:175-177`). He does not name Pinkers or Votolato. |
| The Pinkers (three on the bank) | not shown | — | — | "since Saturday". |
| Pete | not asked | — | — | "Pete is the mechanic" (`p3/05:163-164`); Clay does not ask him about the engine that night. |
| Audience | yes, that it was sabotage | Ep 16, scene 1 | — | FS-93. |

### Secret: Mr. Bruce had the key (Mon Dec 16; ruling 60)

**What it is:** The superintendent of Clay's schools opens the ETA's cell doors and carries a pistol "the way a man holds a thing he knows how to hold". Clay notices "He had the key" and does not pursue. Writer-side: Mr. Bruce is Brandon Lavoie, a traveler of 1980 BC (`characters/supporting.md:74-77`).
**Source / canonical location:** `p3/08:45-57`; ruling 60; `characters/supporting.md:28-29, 74-77`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Mr. Bruce | yes (writer-side) | — | — | Dev Lavoie's father (canon). Nothing of Dev on the page Dec 16. |
| Clay | yes, that he had the key; not what it means | Dec 16, the corridor (K-1216-40) | — | "I have thought about that. He had the key." |
| Pete | yes, who has the key | Dec 16 | — | Does not ask. |
| Audience | yes | Ep 16, scene 4 | — | FS-90. |

### Secret: Mr. Votolato is ETA (revealed Tue Dec 17; Q17.1 (a); 17-A; FS-06, FS-63, FS-80)

**What it is:** Kennedy's father, the Board's Mr. Votolato, is ETA. On Dec 17 he stands bareheaded in the bow of the lead cove-side boat in the dark coat with three white letters on its chest, his hand up flat, holding the boats behind him off. Canon (`characters/supporting.md:38`; spine 17-A, Q17.1 (a): by sight, no speech). Clay sees him and Kennedy sees him; nobody says the three letters aloud.
**Source / canonical location:** `plot/part-3-week-spine.md:560-703` (Q17.1 (a) CHOSEN); `characters/kennedy-votolato.md:43-44`; rulings 26, 27, 77, 85 Q14, 93 N3; `p3/12:190-232`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Mr. Votolato | yes (his own side) | — | — | On the page only as a man in a boat: "a man who had done this before ... no hat" (`p3/12:210-216`); "his hand up, flat, palm out ... holding the boats behind him *off*, waiting" (`p3/12:221-225`). He does not speak, is not named by anyone aloud on the page but by Clay's own "Mr. Votolato." (`p3/12:229`). |
| Clay | yes, by sight | Dec 17, the kitchen door, the cove-side window (K-1217-41) | — | "I knew the stance before I knew the face" (`p3/12:225-226`); he recognises the man from the slope, the cafe window and the bell door of Dec 15 (`p3/12:216-221`). He does **not** think of the VOTOLATO box on the page (grep, `p3/10`-`p3/13`: "box" appears only at `p3/11:165` "I am boxing nothing"). |
| Kennedy | yes, by sight | Dec 17, the kitchen window (K-1217-42) | — | Took the hair out of her mouth; "Okay." to the glass; "Give me one" (`p3/12:236-271`). She does not say "Daddy" and does not speak to him. |
| Matt | yes (beside her) | Dec 17 | — | "he did not touch her, because he had learned what I had learned about the one thing" (`p3/12:245-247`); looked at Pete before giving her the weapon. |
| Pete | saw her reaction | Dec 17 | — | "who had come up behind me in the door and had seen the whole of it" (`p3/12:266-268`); did not say no. The page does not say he saw the boat. |
| Mr. Fisher (dead), Mr. Bruce, Eve, the Royals | not shown | — | — | Fisher sat at the Board's table with Votolato (Ep 5 `17:147-168`; Ep 12 `p2/18:114`); Mr. Bruce told Clay of Fisher's death only; no Royal is shown reacting to Votolato. |
| The ETA | yes | — | — | The letters on his chest; he leads a boat. |
| Sophie, Rachel, Page | not shown | — | — | Upstairs through the pause; not on the page at the window. |
| Audience | yes | Ep 17, scene 3 | — | FS-06 (payoff drafted); FS-86; FS-87; FS-80 (the VOTOLATO box is not paid: Clay does not mention it, `p3/10`-`p3/13`). |

### Secret: Sophie, Rachel and Page are taken (Tue Dec 17; 17-A, ruling 26; ruling 68)

**What it is:** In the assault's last wave the ETA men come up the 1908 balcony and through Clay's bedroom door onto the landing before the girls can get down the stairs; they take Page, Rachel and Sophie, hooded, because they cannot tell which is the girl. Clay sees the landing from the fourth step and the three hoods going left toward his room and the balcony; he sees nothing past that.
**Source / canonical location:** spine 17-A (`plot/part-3-week-spine.md:595-601`); rulings 26, 68, 94 Ep 17 (2); `p3/13:108-204`; `p3/13:294-300`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| The ETA | yes | — | — | Dark coats, letters; four men on the landing (`p3/13:147-154`). They "did not stop to look at which was which. They took all three." |
| Sophie | yes (taken) | Dec 17, the Suite door | — | Coat buttoned, hands at her sides, no fight, no word; the long look at Clay; "not surprise" (`p3/13:161-185`). Her bag is left on the floor of the Suite (`p3/13:166-167`). |
| Rachel | yes (taken) | Dec 17 | — | Out of the door at a run, her feet off the floor (`p3/13:156-159`). |
| Page | yes (taken) | Dec 17 | — | Down under two, fighting, boot on her open hand (`p3/13:150-154`, `p3/13:203-204`). |
| Clay | yes, as far as the left-hand hall | Dec 17, the fourth step (K-1217-49 to -54, -61) | That they could not tell which was she (K-1217-53) | "as far as the boy knew" (`p3/13:299-300`). He does not know where they are taken. |
| Pete | yes (the taking, by Clay's own gloss) | Dec 17 | — | "You can't get her from the stairs ... You get her from the other side." (`p3/13:274-275`). The page does not say what Pete saw. |
| Matt, Kennedy, Juztin, Roytoy, Tinanthony, Eve, Mr. Bruce, Mr. Taylor, Huron, the two unknown Royals | not shown | — | — | They are through the wall or going; the page does not say who knew. Eve's "Not yet" is said earlier, in the hall, looking up the stairs (`p3/13:80-84`). |
| Audience | yes (they are taken) | Ep 17, scene 4 | — | FS-26; FS-94 (the fetch paid); Q18.1 (where they are held: Dec 18; the girls are the bait, the reader's Dec 19 discovery, ruling 27). |

### Public fact: Mr. Fisher and Willason Pinker are dead (Tue Dec 17; rulings 25, 26, 90)

**What it is:** Two dead in the Brun house on Dec 17: Willason Pinker on the dock (second wave; carried by Juztin and Page to the boathouse slip floor, eyes closed) and Mr. Fisher, the Board's president "since the twelfth" (Ep 12 `p2/18:57-59`), at the dining-room cove window with a pistol. Ruling 90: Willason first, then Fisher.
**Source / canonical location:** `characters/supporting.md:55-56, 84`; spine 17-A; rulings 25, 26, 90, 94 Ep 17; `p3/12:119-179`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Juztin, Page | yes (Willason) | Dec 17, the second wave | — | "*Willason.*" once; Page "has not said his name to me since" (`p3/12:123-128`, `p3/12:148-151`). |
| Clay | yes (Willason: saw him dead; Fisher: told by Mr. Bruce, then saw him) | Dec 17 (K-1217-38, -40) | — | "Two. In the house I brought her to. I want the number on the page." (`p3/12:179`). Willason's shooting: not seen; Fisher's: not seen. |
| Mr. Bruce, Eve, the Flat Rock man | yes (Fisher) | Dec 17 | — | Eve: "He read the names on Sunday." The Flat Rock man knelt beside him. |
| Pete, Huron, Mr. Taylor, Matt, Kennedy | not shown | — | — | Pete's reaction not on the page. |
| Audience | yes | Ep 17, scene 3 | — | FS-04 does not move (Fisher is not a founding-family name, ruling 34). Ep 18 reports the count; the burial is Dec 20. |

### Secret: the Captive Mind's Bunker opens (Tue Dec 17; 17-B, ruling 27)

**What it is:** At the breakfast table Mr. Bruce proposes it and Clay orders it: "Open it ... Shin has the key. Everyone under sixteen. Huron sends the word." It "had not been opened in my presidency or my father's." The younger members go below (not shown done).
**Source / canonical location:** `bible/captive-mind.md:97-102`; spine 17-B (ruling 27); `p3/11:170-189`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Mr. Bruce | yes (proposed) | Dec 17 | — | "The room under the bunks." Writer-side: a traveler (`characters/supporting.md:74-77`). |
| Clay | yes (ordered) | Dec 17 (K-1217-26) | — | "I am not proud. I am recording. It was right." |
| Fisher, the two unknown Royals, Eve | heard it said | Dec 17 | — | At the table; no reaction on the page. |
| Huron, Shin Fisher | told (by Clay's order) | Dec 17 | — | Not shown receiving. Shin addressed as Shin (ruling 25). |
| The Machine's under-sixteens | not shown | — | — | Not on the page. |
| Audience | yes | Ep 17, scene 2 | — | The Ep 19-21 echoes (`p3/17:50`, `p3/26:36` per keeper-3) are not folded here. |

### Secret: the Brun cellar wall opens to the ring (Tue Dec 17; ruling 27, 17-B; ruling 68)

**What it is:** The back wall of the Brun cellar, restored by Clay's father over ten years, opens when Clay puts the ring to it, onto a cold passage ("stone and iron and the dark") the thirteen walk. Pete knew it would ("He said you'd have the ring") and knew Clay wore the ring.
**Source / canonical location:** `bible/objects.md:7-8` (the ring opens secret passages); `bible/alignment.md:73-74`; ruling 27; ruling 68; ruling 30; `p3/13:49-63`, `p3/13:208-283`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Pete | yes | Before Dec 17; source "he" (unnamed, ruling 10; writer-side Andrew Copeland, not on the page) | — | "Your father's wall. He said you'd have the ring." (`p3/13:218`). Pete gave "everyone a place" that morning (`p3/11:256-259`). |
| Clay | yes, now | Dec 17, the cellar (K-1217-55, -56) | That the wall "was a wall" all his life (`p3/13:62-63`) | He did not know the ring opened it or that Pete knew he wore it. "I am not going to tell you how it knew." |
| Clay's parents | yes (writer-side) | — | — | "my father spent a decade ... restoring joints" (`p3/13:54-59`); "maintenance". Not stated on the page. |
| The twelve | go through; see the wall opened | Dec 17 | — | Eve "looked at the opened wall ... the way you look at a door in your own house" (`p3/13:241-243`); Mr. Taylor, Mr. Bruce, Juztin, Roytoy, Tinanthony and Huron show no surprise on the page. |
| The ETA | no (not shown) | — | — | The wall shuts "with no sound" (`p3/13:280-283`); the page does not say whether they find it. |
| Audience | yes | Ep 17, scene 4 | — | FS-03 (the ring as key, now shown opening); the passage's mouth withheld to Dec 19. |

### Secret: the new column: what Sophie did on Dec 17 that Clay will not read (Tue Dec 17; ruling 46)

**What it is:** From the washed wall to "She did not call my name", Clay records without interpreting: the washed wall, the missing half-beat on the path, "I've done this before", the *checking* nod, Eve proud "of whom I do not know", Eve's "Not yet", Sophie's look from the Suite door. Ruling 46: Dec-2002 Clay records oddness as oddness; the Nov-2003 undertow may touch it once a scene.
**Source / canonical location:** `characters/sophie-laswell.md:186-189`; ruling 46; `p3/10:148-149`, `p3/10:194-195`, `p3/10:228`, `p3/11:240-243`, `p3/11:250-254`, `p3/13:84-87`, `p3/13:175-185`, `p3/13:311-315`

| Character | Knows? | Learned (when, how) | Believes (if false version) | Notes |
|-----------|--------|---------------------|------------------------------|-------|
| Sophie | yes (writer-side: she has "seen how things end", FS-26) | — | — | The page gives only what she does. |
| Clay | records, does not read | Dec 17 (K-1217-09 to -13, -28, -52, -63) | — | "I do not know what that means"; "I have not decided what that means. I have put it with the others." |
| Eve | yes (writer-side) | — | — | Dec 21's telling (21-D (B)). |
| Audience | yes, a pattern | Ep 17 | — | FS-26; FS-88; FS-09 "Ep 17 additions". |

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
  (`15:310-316`). The Abyss and Van Buuren are told to the audience; Van
  Buuren is linked to no one (K-1204-17).
- From Nov-2003 Clay only (not known on the day): the seven at the pickups
  "had agreed on something" (K-1204-22); "one at a time, going down" as a
  flag (K-1204-02); "I am going to go and look" at the trophy case
  (K-1204-04); "Where did I get the word" (K-1204-17); the Thursday forward
  hint, "I did not take it out Thursday, when she was gone all day"
  (`15:302-304`), which states Dec 5 ahead of Ep 5.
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

### End of Thu Dec 5 (Ep 5): drafted

- Knows: K-1205-00 to K-1205-33. The Board has put the Pinkers in Laurel Park
  "as of tonight" under the word "martial law", with the same arrangement in
  Flat Rock and Plantation Walk and a train of men "ours" due in Tuxedo "Soon.
  Days." (K-1205-05); three asks of the Machine, which he has not yet carried
  (K-1205-06); "1913 ... one death" and his own arithmetic, held open
  (K-1205-07, -08); Eve Laswell is the Board's Treasurer, the Laswell aunt, and
  asks the one real question (K-1205-04, -09); Votolato sits at the Board's
  table (K-1205-04); the Board keeps a chairless place carded *Panorama*
  (K-1205-11). He has found the pine, the ring, the path, the wall from inside,
  the window and its warm glass (K-1205-15 to -17); been inside Sophie's room,
  the chalk wall, *Enemies* and the cup (K-1205-18 to -22); the rock porch and
  the wall's shape, "not a circle" (K-1205-24). From Sophie: she was asked not
  to attend school by "someone I trust more than the Board"; "I'm just the one
  who was told" (K-1205-25); Mr. Panorama is "nobody sees him", a family, land,
  a card, "a man, or there isn't"; she does not say whether she sees him
  (K-1205-26); the Poinsettias "think it's been handled before"; her aunt told
  her his table answer (K-1205-27); her prediction of the Board (K-1205-28);
  Mondamin tomorrow by day (K-1205-30). No word from Lamar and no Lamar on the
  page; a made bed at the end (K-1205-32).
- Held, on the page: Clay does not read Sophie. He asks the second question
  inwardly and gets "the form of one", the same as on the Step (K-1205-29). He
  does not open the folder (K-1205-13, -32) and does not connect the chain at
  Sophie's throat to anything (K-1205-18). Mr. Panorama is a name, a card, a
  family and "a man, or there isn't"; never a face, and no link to Hark, to the
  legend or to Van Buuren. No ring, no ETA, no Hark, no Melancholia as a lost
  place, no Howl. Lamar's absence is not narrated; his attention is
  (K-1205-22). He has not told Rachel, Pete or anyone of the Board's asks or
  of the hill.
- From Nov-2003 Clay only (not known on the day): "I know that now because I
  know it later that morning" (the lavender, `17:128-129`); "I have thought
  about that nod more than I would like" (Votolato, `17:328-329`); "I would
  know in ten minutes" (the black wall, `18:178-180`); "the kind I have since
  learned she keeps for about three people" (`19:49-50`); "every word of it
  was true by the following Thursday ... I have decided twice and changed my
  mind both times" (`20:223-226`); "I am going to try to let it" (Friday's game,
  `20:352`). The "Friday's understanding" aside (`17:117-118`) is Nov-2003 too.
- Must not know (unchanged): that Sophie is the girl or that Mr. Panorama is
  Hark; that Lamar is ETA or killed his parents; that Votolato is ETA; that the
  ring opens the door; that Van Buuren is Hark; that Eve is Sophie's adult self;
  Melancholia, the ark; who Clay is. Sophie holds back (spine
  `part-1-week-spine.md:330-332`).
- Replaces the spine entry for Dec 5. Differences from the spine: (1) The
  spine has the Pinkers take over martial law for "Laurel Park, Flat Rock and
  the major three" (`plot/part-1-whos-the-girl.md:224-229`); the page has
  Laurel Park by the Pinkers directly, Flat Rock and Plantation Walk by the
  same arrangement "with their own people", and Zirconia, Valley Hill and Five
  Points "standing up what they have" (`17:186-193`; Q77). (2) The spine's
  "a train full of soldiers will be arriving soon" is drafted as men "the Board
  called", not named soldiers, and "Soon. Days." (`17:197-201`). (3) The
  roster is closed: ruling 6 (Q6 decided) with a chairless *Panorama* card the
  spine does not have (`17:339-352`; Q64). (4) "Clay first feeling who Sophie
  actually is" (`part-1-week-spine.md:324`) is drafted as a second question
  asked inwardly and unanswered (`20:272-284`). (5) The spine's "No word from
  Lamar all day" (`part-1-week-spine.md:308-309`) is drafted as no Lamar on the
  page at all; the phone is checked in the mind only (`19:231-236`). (6) The
  spine's "hides the boat at the bottom of South Cove edge" is a dinghy tied
  to an iron ring under a leaning pine (`18:92-111`).

### End of Fri Dec 6 (Ep 6): drafted

- Knows: K-1206-00 to K-1206-39. The Pinkers are on the water and at the doors,
  checking nothing, then lighting every boat and reading every face (K-1206-02,
  -24, -26, -35); the schools are open (K-1206-04); he carried the Board's three
  sentences to three reps unchanged and noticed (K-1206-05); the old people of
  Melancholia Village know Sophie by her first name and the waitress knows her
  order (K-1206-07). From Sophie: she asked him Monday to learn whether he would
  come, was asked not to by "the same person", "argued with him on a Thursday" and
  "You came up the hill. That answered it" (K-1206-10, Q35 answered); she will be
  at the Ball and not the island; "Go win it anyway" (K-1206-13). Lamar came back
  down the dock without explanation and he did not ask (K-1206-15); Arcadia and
  Dev watched from the house end and he took it as aimed at himself (K-1206-17);
  Pete's golf-ball rule and his father's seven-iron (K-1206-19); Rachel asked Lamar
  where she was Thursday and he stepped between them (K-1206-22); Graham's two
  fingers (K-1206-27); the win and the bowl's early rise (K-1206-28); Lamar's fitting
  and "Save me the rock" (K-1206-29); the island (K-1206-30); Pete at the fire, the
  cup (K-1206-31); the minute on the rock (K-1206-33); "Go to bed, Mr. President"
  (K-1206-34); Rachel left with Arcadia (K-1206-36); home at twenty past one, the
  coals warm (K-1206-38).
- Held, on the page: **Clay does not miss Pete.** He believes him on the island with
  the fire (K-1206-36), saw him last at `24:91` and does not say so, makes no count
  home (`23:279`; `24:210-221`) and finds the banked coals warm (K-1206-38). The man
  in the white suit is not on the page; Andrew is not named (ruling 10). He reads
  neither the hood, Lamar's "Water" nor the minute (K-1206-15, -20, -33); he does
  not link "counting" to anything (K-1206-24); he does not name who the "him" is that
  Sophie argues with (K-1206-10); he does not connect the chalk to anything
  (K-1206-11). The folder stays shut in the bag (K-1206-01, -32). No ring, no ETA, no
  Hark, no Melancholia as a lost place, no Howl. Lamar's whereabouts Thursday and
  Friday are not known to him and he chose not to ask.
- From Nov-2003 Clay only (not known on the day): "the honest answer through the
  following Thursday is all of them" (`21:74-77`); "the shape of every hour I ever
  spent with her" (`21:183-185`); "then and for a long time after" (`21:280-281`);
  "I am leaving it as I took it" (`22:122-128`; `23:141-143`); "I did not know Friday
  that I was taking it" (`23:240-240`); "I have it. I keep it where I keep the channel"
  (`24:159`); "I am leaving the day where it fell" (`24:250`); "a boy at the end of my dock
  I had not gone back to" (`24:121-122`). None states a solution.
- Must not know (unchanged): that Pete is gone; that Sophie is the girl or that Mr.
  Panorama is Hark; that Lamar is ETA or killed his parents; that Votolato is ETA;
  that the ring opens the door; that Van Buuren is Hark; that Eve is Sophie's adult
  self; Melancholia, the ark; who Clay is; who the white suit is; what the minute was.
  Sophie holds back (spine `part-1-week-spine.md:330-332`; ruling 46).
- Replaces the spine entry for Dec 6. Differences from the spine: (1) The spine's
  "Pete is gone (taken by Andrew). Chaos starts" is drafted with the chaos as the
  island coming apart at midnight (`24:176-193`) and Pete not shown gone: the page
  has nobody notice and nobody wait (`24:200-206`); the taking is off-page. (2) The
  spine's "one quiet minute" is four spoken lines and a hand (`24:143-159`), within its
  "two lines, three at most" in effect; Clay writes "That is all of it" and "I have
  it". (3) The plot title's "Melancholia Cafe with Sophie" is Cafe Mondamin in
  Melancholia Village (ruling 5); the journal's header drops the last two title parts
  (Q85). (4) The game is Bridgewater on Dec 6 (ruling 45); `bible/world.md:131-134`
  says Zirconia. (5) The plot says "Travel in a pontoon"; the page gives the Smiths'
  pontoon, Matt driving, with Pete and Rachel from South Cove (`22:130-139`; Q83).
  (6) The spine's "Sophie ... Lamar is somewhere else" is met: Lamar is not at the cafe
  and is at the dock from about four. (7) The spine puts the Pinkers' arrival on the
  train for Dec 4-6 (FS-07): the Pinkers are seen, the train is not (`17:197`; Q93).

### End of Sat Dec 7 (Ep 7): drafted

- Knows: K-1207-00 to K-1207-40. Arcadia is dead, found a few minutes past midnight on his side at the back-left slip of the Club
  boathouse, "cold for hours", "He died in the day", and the Pinkers and the Board took him to a grey launch and somewhere nobody was told
  (K-1207-31, -32, -36, -38). He put Arcadia off until Sunday "for a tank of fuel" and carries it (K-1207-04, -32). A drunk's middle-school story names "Sophie Laswell, the one
  up the hill" and he catches "a *shape*", the shape of his own "not from here" theory, and asks "who else in that room caught it" (K-1207-23, -24).
  Sophie is placed at Eve's right hand at the top table, walks last from the top table, and leaves with Eve before the story (K-1207-12, -20, -25).
  Whitney is inducted, the second of four names, and looks at Ron (K-1207-21). Rachel and Lamar walked alone (K-1207-18, -19). Fisher, the Board's Vice President,
  says "This is unprecedented" and Sophie's Thursday sentences are all said (K-1207-36, -37). Lamar's glass stopped at the name (K-1207-26); she was gone
  from his side in the dark and he cannot find the minute (K-1207-29). Dev has worn Arcadia's coat since Friday and Arcadia did not come to her dock at six (K-1207-35).
  The Board's "fourth sentence": slips counted, the Captive Mind house dark on Ball night (K-1207-05).
- Held, on the page: **Clay does not miss Pete.** Pete is "at the dark" and nowhere else (K-1207-22); nobody names him in the boathouse
  crowd or after the lights (`28:157-216`). Clay does not connect the cold body to Lamar, the bed at five, the glass, or the minute (K-1207-06, -26, -29, -32): "I did
  not put the two together" (`27:261-264`). He reads the five o'clock bed as nerves (K-1207-06) and the zip as nothing (K-1207-07). He does not know what Sophie is or why the old women place her; he "put them in the same drawer" (K-1207-12, -20). He does not name
  the star as a pentagram or draw the floor (K-1207-14, -15). He does not know what the red thing is or what the Poinsettias do (K-1207-21). He does not know where Arcadia was taken (K-1207-38). He does not open the folder (K-1207-02).
  No ETA, no Hark, no Melancholia as a lost place, no ring-as-key, no Howl, no needle, no letter, no Andrew.
- From Nov-2003 Clay only (not known on the day): "the last entry I am going to be able to write the way I have written the six before it" (`25:11-13`); "the last list" (`25:65`);
  "I am not going to say the rest of that sentence" (`25:97-100`); "the last flag I get to leave alone" (`25:156-160`); "the last canal" (`25:213`); "I was not wrong about that"
  (`26:109-112`); "that had been there, I think now, since before anyone turned on the lights" (`28:258-259`); "I have asked since and I have not been told" (`28:263-264`); "It went somewhere I had not built yet,
  and I have been building it since" (`27:233-234`); "a different kind of entry, written by a different kind of boy" (`28:283-285`). None states a solution.
- Must not know (unchanged): who killed Arcadia or when (ruling 1: Dec 13); that Lamar is ETA or killed the Bruns; that Pete is gone (earliest Tue Dec 10); Lamar's letter, the Suite, Hark or the needle; what Sophie is, who the Howl is, that the Poinsettias are hers; the ring opens the door; Van Buuren, Mr. Panorama or the old woman's
  word is Hark; Votolato is ETA; Melancholia as the ark; who Clay is; who the white suit is; that Lamar lives.
- Replaces the spine entry for Dec 7. Differences from the spine: (1) The spine's "Lamar catches [the name] differently" is a stopped glass and "Dance with me", nothing more (K-1207-26). (2) The spine has "Lamar is away from Clay during the discovery"; the prose has her against his neck until "I did not have her",
  no minute, then Ron's voice (K-1207-29). (3) The spine's "gang discovers him": Ron first, Fake's lighter, Clay on his knees; Matt, Kennedy and Whitney are not shown at the body (K-1207-30, -31). (4) The spine's "morning: brief, distracted. They barely cross paths": Lamar is on his bed at five and the
  morning is Clay alone (K-1207-01, -06). (5) The spine's "Lamar rebuilding her face" is the opposite register on the page: "nothing arranged" in her face (K-1207-14). (6) New on the page, not in the spine: Clay's confession that he did not go to Arcadia (K-1207-04); the Board's fourth sentence (K-1207-05); Eve's half-second look at Lamar (K-1207-19);
  Sophie walking last from the top table (K-1207-20); Fisher as the one who says "unprecedented" (K-1207-36; ruling 61); the grey launch already waiting (K-1207-38); Dev's coat and the missing six o'clock (K-1207-35). (7) The spine puts Clay's catch as a name; the page has it as a shape plus a name he already had (Q118).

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

### End of Sun Dec 8 (Ep 8): drafted

Ep 7 (Sat Dec 7) not yet drafted; the Sat Dec 7 spine entry above stands until it is folded, and the
start of this entry is checked against it and against the end of Fri Dec 6. (Ep 7 folded 2026-12-10, above; the check against Ep 7's end is in the Ep 7 check notes on K-1208-00, -01 and -33.)

- Knows: K-1208-00 to K-1208-34. Arcadia is dead, the Board has the body, and nobody at the fire knows
  where it is (K-1208-00, -08, -23). Rachel believes Lamar is hiding something, that Arcadia was looking
  at her at Rachel's asking since the fall, and that he said Friday he had "something" and would tell
  Clay "Saturday, after the ball"; she hears Lamar's small outboard go out the Limerock at three and not
  come back, knows the Junior Board has no Monday meeting, and does not say *killed* (K-1208-13 to -18). He
  hears all of it and does not answer (K-1208-19), says "She walked" to Lamar (K-1208-30), and does not do
  the arithmetic (K-1208-32). Lamar's boat was gone at dawn and after noon, she was in his house at some hour
  (the thermos), and she arrived by water after a quarter past six (K-1208-02, -25, -27). The name from the
  drunk's story is held and not written (K-1208-33; ruling 37). The Bricks, the four rules and the one hole in
  the wall (K-1208-11, -12). The Dec 4 papers are unread, the bag on the floor (K-1208-21, -29). The ring is on
  the mirror, seven months, untouched (K-1208-29). The Park went quiet about Arcadia, and the Board came
  with a folder (K-1208-04, -08).
- Held, on the page: **Clay does not miss Pete.** He thinks Pete has been and gone to a boat and "would be back
  by noon" (K-1208-09), nods at "Pete's giving me room" (K-1208-16), thinks "he'll be at the dock tonight with
  grease to the elbow" (`p2/02:282`), and at the fire there is no Pete and no count (`p2/03:97-109`). He does
  not link "hours" (Vance) to "hours" (Rachel) beyond the rhyme (K-1208-15). He does not test Lamar's engine
  (K-1208-25), does not ask where she was Saturday night or Sunday morning (K-1208-32), does not look at the
  mouth of the canal (K-1208-24), does not tell Lamar the Bricks (K-1208-30), and does not open the folder.
  He does not say what the name's girl is, or whether Lamar caught it. No ETA, no Hark, no Melancholia as a
  lost place, no ring-as-key, no Howl, no needle, no letter; Sophie is not named.
- From Nov-2003 Clay only (not known on the day): "I have since found out" where the Board takes the dead
  (`p2/03:123`); "the path does not make you honest. It only makes you walk" (`p2/02:391-393`); "I have tried other
  words for it in eleven months and they are all worse" (`p2/03:251-253`); "calm" with nothing after it (`p2/04:104-107`);
  "either a fool or in love ... I have not decided which" (`p2/04:150-154`); "the shape of ... any room in this house but
  one" (`p2/04:139-141`); "He is drinking coffee" (`p2/03:269`); "I am not going to tell you what I think of that now"
  (`p2/02:372`). None states a solution.
- Must not know (unchanged): that Lamar is ETA or killed Arcadia or the Bruns; that Pete is gone (earliest Tue Dec 10);
  Lamar's needle or deal; Sophie is the girl ETA hunts, or what she is; Mr. Panorama or Van Buuren is Hark; the ring opens the
  door; Votolato is ETA; Melancholia as the ark; who Clay is; that Lamar lives.
- Replaces the spine entry for Dec 8. Differences from the spine: (1) **Q8.1 (a) taken**, as the spine leaned: Rachel's case is
  suspicion without proof and she stops before the word; the alternative (b) (Rachel accuses outright) is not drafted, and if
  the writer wants it the sentence she does not finish is at `p2/02:304-323`. (2) The spine's "suspects the girl everything links
  to is Sophie, does not understand how" is replaced, per ruling 37, by "has the name and does not yet know what she is": the page
  holds a name, not Sophie's, and "who else in that room caught it" (`p2/04:139-148`). (3) Q8.2 (a) taken: no funeral Dec 8; the Snyder
  house receives people, the Board has the body. (4) Q-W3 (a) taken: Pete is mis-explained twice (Clay, `p2/01:287-292`; Rachel,
  `p2/02:276`) and never covered. (5) The spine has the Bricks as "the cobblestone path" (`plot/part-2-week-spine.md:178-179`) and
  `bible/world.md:156` as a "red-brick cobble stone path": the page has hand-sized brick laid edge-up in herringbone. (6) New canon on the page, not in the spine: Arcadia's Friday words (Q101), the four rules (Q98), the
  passage through the wall (Q100), the Board's folder (Q97), the Park Walk committee on Thursdays (Q112). (7) Rachel gives more than the spine's
  "missing hours and project meetings": the engine, "since the fall", "I asked him". (8) Lamar sleeps over, calm (met); the ring on the mirror (met).
  (9) The spine places Lamar "carrying Hark's needle"; the page shows nothing of it.

### End of Mon Dec 9 (Ep 9): drafted

Ep 8 (Sun Dec 8) is folded above. The start of this entry is checked against the end of Ep 8 (Clay's bed, Lamar beside him, the bag on the floor under the window, the ring on the mirror, Clay awake): **match** (`p2/05:33`; `p2/08:109`, `p2/08:113`).

- Knows: K-1209-00 to K-1209-33. Nothing new on the mysteries (spine: "unchanged from Dec 8", `plot/part-2-week-spine.md:349`). Clay adds only his own observations and nothing told him: the Rock Cafe's back wall is the living rock and its water comes out warm; the Rock's tool marks "are the dam's"; Bridgewater is the one sand shore, "the edge nobody built"; Lamar is known by name at the Rock Cafe
  (K-1209-12 to -14, -17, -20). Lamar's lines of the day, taken as small: "sit on this side", "He's been here a long time", "Don't sell the house ... Stay in it", "Before —", "There." (K-1209-15, -16, -23, -27, -31). The state change: **Clay wears the ring from about eleven on the night of Dec 9**, put on in the Artare Suite with Lamar watching (K-1209-30; ruling 3, R-a). He chooses it over the folder in a dark room "without weighing" (K-1209-29). The folder is still
  unopened in the bag on his bedroom floor (K-1209-29).
- Held, on the page: **Clay does not miss Pete.** Pete is named once, as "Pete's legend" (`p2/07:68`); nobody asks for him at Rabbit Island, the Rock, the Gardens, Five Points or the beach. Clay does not link the day's small things to anything: "timed us to miss them. I did not think about that" (K-1209-10); "I took it as a small thing" (K-1209-15); "There is nothing to flag" (K-1209-24). He does not tell Lamar the tool marks (K-1209-17), does
  not smell the warm water or the ring (K-1209-13, -30), does not draw the column's line (K-1209-13), does not do "the arithmetic" or "the flags" in the Suite (K-1209-32), and does not open the folder. He does not say what Lamar was looking at (the Nov-2003 "wrong reason", K-1209-25). No ETA, no Hark, no Melancholia as a lost place, no ring-as-key, no Howl, no needle, no letter, no Andrew; Sophie is not named or mentioned. The Suite is described with the wardrobe empty and the lamp
  moved and nothing more (K-1209-28).
- From Nov-2003 Clay only (not known on the day): "It was the last good day" (`p2/05:27`); "the way you look at a room before you turn off the light in it" (`p2/05:225-226`); "I hear it now, on the page, like a clock that has stopped ticking" (`p2/05:268-269`); "I have had eleven months with that sentence, Joel. It has not gotten smaller" (`p2/06:181-182`); "nothing to me, which I have thought about" (the proprietor, `p2/06:148-150`);
  "If it was there, she put it where I could not reach it ... It has taken most of a year" (`p2/07:216-219`); "right ... for the wrong reason" (`p2/07:244-246`); "I thought it was love, and I am not telling you it was not" (`p2/08:173-175`); "I know what the next entry has in it. You do not" (`p2/08:205`). None states a solution.
- Must not know (unchanged): that Lamar is ETA or killed Arcadia or the Bruns; that Pete is gone (earliest Tue Dec 10); Lamar's needle, deal or letter (the letter is written in the Suite Dec 7 and found Dec 12, ruling 31); Sophie is the girl ETA hunts, or what she is; Mr. Panorama or Van Buuren is Hark; **the ring opens the door**; Votolato is ETA; Melancholia as the ark; who Clay is; that Lamar lives. This is also the last night he and Lamar sleep in
  the same bed (`plot/part-2-week-spine.md:365-366`); the page marks it only as "the last good day for as long as it would hold" (`p2/08:200-201`).
- Replaces the spine entry for Dec 9. Differences from the spine: (1) **Q9.1 (a) taken**, as the spine leaned: Lamar proposes at 4:30 a.m. in Clay's bed ("We're not going ... Nine places"); (b) (Clay proposes) is not drafted. (2) **Q9.2 (a) taken**: Rabbit Island is coffee only ("We did not eat", `p2/05:192`); the balcony breakfast is the meal (`p2/06:22-30`). (3) **Q9.3**: the film is *Signs* by description only, CANON?-flagged (`p2/08:32`; Q138);
  the spine's rule 4 (a film a drive-in could show in December 2002) is met by a second-run August 2002 picture. (4) The spine's stop four, the shower together, is kept off the page by Clay's choice ("Four is hers", `p2/06:32-35`). (5) The ring: the spine's "if the writer places it here (Q-W1, R-a)" is taken; it goes on in the Suite at about eleven, not in the morning (Ep 1's "that's the morning" is answered in-text as "close enough", `p2/08:146-150`); if a literal morning is wanted
  the beat moves to first light Dec 10 (sheet open question 1; Q141). (6) The spine's sign-off for the Rock Cafe ("something she says over the coffee that reads as small now and will not later") is "When you come here without me, sit on this side" (K-1209-15); for Bridgewater, "the sun gone and her still looking where it went" is met (K-1209-25). (7) New on the page, not in the spine: the Rock Cafe's living-rock back wall and warm pipe (Q132, Q133), Lamar known at the Rock (Q134), the one-builder claim (Q135), Bridgewater as the only natural shore (Q136), the float-in drive-in (Q137),
  "Don't sell the house ... Stay in it" (K-1209-23), the wardrobe and the lamp (K-1209-28), the bill (K-1209-16).

### End of Tue Dec 10 (Ep 10): drafted

Ep 9 (Mon Dec 9) is folded above. The start of this entry is checked against the end of Ep 9 (the east room of the Artare Suite, Lamar beside him, the ring on his neck, the folder unopened on his bedroom floor, the Fon Brun at the dock): **match** (`p2/09:26-44`; `p2/09:175`; `p2/12:223-227`). Options taken where the spine left them open: **Q10.1 (a)** (Fake steps in front of Kennedy; Clay present; the page never says whom the shot was meant for, only what Clay saw, `p2/10:69-96`); **Q10.2 both** (Rachel asks, `p2/11:242-258`; Clay counts, `p2/12:50-91`); **Q10.3 (a)** (Mrs. Smith found at home at five, news only, no witness, `p2/09:81-83`); **Q10.4 (a)** (Lamar on the page from seven a.m. to midnight; gone by morning is Dec 11's).

- Learns (drafted): K-1210-00 to K-1210-35. Mrs. Smith is dead, found at five in her kitchen by her husband (Matt, K-1210-04); Clay does not look at the sheet and is not told how. Fake and Kennedy were shot on the Smith dock at about a quarter to five and will live (observed; the nurse at 6:20; Rachel at 6:45, K-1210-11, -12, -18, -20); Clay saw Fake step between Kennedy and the water, and the page does not say whom the shot was meant for or conclude he was a target (the Week 3 gate holds). Pete has not been seen since Friday night at Honey and the Pot (K-1210-24 to -29); "missing" is the whole of it. Mr. Wittle says *unprecedented* to his face, the second Board man to say it (K-1210-21, -22; rulings 51, 61). Lamar's competence has a shape he cannot source: eleven things counted, "where did she learn it" asked twice, "the last day I can say that about" (K-1210-05, -13, -17, -23). The folder is unopened.
- Held, on the page: **Clay does not conclude** whom the bullet was for, who shot, or that Pete was taken. He does not read Lamar's nod, Wittle's short look at her, Votolato's not asking, or her "It's Matt" ("I am not reading any of them. I am telling you I had them"). He does not look at the sheet; he does not let the smell through his nose (twice). His "adults with chairs" theory fits every death on his own list and he hates that it does; Arcadia is left out of the count and he says so once (ruling 53). The ring is on him all day and he does not look at it (K-1210-02).
- From Nov-2003 Clay only (not known on the day): "the first entry where I have felt the old language go out from under me" (`p2/09:99-102`); "a boy in a white shirt ... I left him out so the theory would hold" (`p2/09:165-171`); "I have gone back to this second more than any other second of the month" (`p2/10:71-73`); "I have not stopped asking since" (`p2/09:130-131`); "Fisher had been handed the sentence. Wittle said it to me on purpose" (`p2/11:193-194`); "It is the last day I can say that about" (`p2/11:235`); "That is the fucking arithmetic" (`p2/12:116`); "Everything below the line, I could not" (`p2/12:266`).
- Must not know (held): who took Pete (Andrew, off-page; never named on the page this day); who shot, and at whom; that Mr. Wittle and Mrs. Smith are of the Sacred Society (ruling 43: Fake learns it Dec 11); Fake's family's side; Votolato's side; Lamar is ETA; Lamar's knowledge of the shooter or of Mrs. Smith's death; the needle; the letter (found Dec 12, ruling 31); Sophie is the girl ETA hunts; Hark; Melancholia; the ring opens the door. None is on the page.
- Differences from the spine: (1) the spine's "the bullet was meant for Kennedy, Fake stepped in" is canon-side (ruling 12) and is not stated on the page; Kennedy is seen to at the hospital and home within three hours (ruling 12), not hospitalized. (2) Q10.2 both rather than either. (3) The spine's "Fake and Kennedy hospitalized" becomes Fake alone. (4) Mrs. Smith: no cause, no witness. (5) New on the page, not in the spine: the Smith house and the hospital as places (Q146, Q147), Pete alone in the Mart house (Q148), the register failing on the page, "eight of us", the act-break line, Wittle's *unprecedented* and look.

### End of Wed Dec 11 (Ep 11): drafted

Ep 10 (Tue Dec 10) is folded above. The start of this entry is checked against the end of Ep 10 (the east room of the Artare Suite, the ring on his chest, the folder unopened on his bedroom floor, the Fon Brun at the dock, Lamar's own boat last placed inside the dinghy Dec 8 night): **match** (`p2/13:16-40`; `p2/16:205-208`), with one seam: Ep 10 ends "I did not sleep" (`p2/12:232-235`) and Ep 11 opens "She was gone when I woke" (`p2/13:16`); reconcilable (he slept after the page), one clause would close it (Q165). Options taken: **11-A (A)** (the Pinker's accusation heard and set aside; he does not hunt her, `p2/15:280-308`, `p2/16:203-208`); **11-B (A)** (today's door is the time-machine vault, the ring worn since Dec 9; nobody says *the ring*, `p2/15:102-208`); **Q11.1 a** (Mr. Wittle and Sam Lovato as news at the table, `p2/14:64-76`); **Q11.2 a** (the title names the ambush; they were walking to the Hills, `p2/13:136-174`, `p2/13:272-274`); **Q11.3 a** (Cherokee Bend as mourners for Mrs. Smith, `p2/13:70-101`); **Q11.4 a** (Rachel afraid, his keeper, `p2/16:107-125`); **Q11.5** per ruling 38 (Ron tells Clay himself, `p2/13:308-343`); **Q11.6 a** (Juztin, `p2/15:218-243`); **Q-W4 a** (Kennedy out and pushing through, `p2/13:91-95`, `p2/13:294-304`).

- Learns (drafted): K-1211-00 to K-1211-45. **Whitney is dead and Ron is alive and gravely wounded**: Clay was there (K-1211-10 to -12). **Ron was "with them" since the summer, passed on "where we were, who was where", and is done**: from Ron, hand inside the wound; Clay has no name for *them*, does not say ETA, does not read it, sets it down (K-1211-13, -14, -34). **Mr. Wittle and Sam Lovato are dead**, found at four by the Board's men, where and how unsaid; Sam Lovato placed by nobody at the table (Evan, from Page, K-1211-18). **Arcadia told Dev, in October, to trust only Clay** and not the Board, his sister or her father (Dev, K-1211-23). **The door opens when he walks up to it with his hands in his pockets**: the vault; a church-sized room, one dark hand-warm metal thing, pipes, a vent; nothing entered or named; the ring "moved", unspoken (K-1211-28 to -30). **A Pinker says Lamar murdered Arcadia**, and that the Pinkers followed both on Arcadia's order and stood down (Juztin, K-1211-32, -33); heard, set aside, "kept" with the papers (K-1211-34, -43). **Lamar left at 4:45 a.m. by the mouth of the Limerock, unlit** (Juztin, from a Board man; Rachel, from Page, K-1211-35, -40). **Lamar never asked what the tunnels go down to, and he never told her about the door** (his own noticing, K-1211-27). The Board's men are on every dock; nobody stops him (K-1211-38). He has no "where" for her (K-1211-41).
- Held, on the page: **Clay does not conclude** that Lamar killed Arcadia, that Ron's *them* are the people who killed his parents, who the three men were, or what the ring has to do with the door. He does not tell the table, Kennedy or Rachel what Ron said. He does not go to Fake; does not go looking for Lamar; does not open the folder. His "adults with chairs" theory is struck (K-1211-19). The nose beat is used twice, in the Ep 1 form (`p2/13:184-190`, `p2/15:71-82`).
- From Nov-2003 Clay only (not known on the day): "I have not stopped [counting her]" (`p2/13:52-53`); "in two of them it was mine" (`p2/13:136-137`); "I did not understand it on English Lane, and I understood it by the time I got to the door" (`p2/13:308-310`); "he had been a thing I did not have a word for" (`p2/13:345-351`); "I have never thanked him for it. Graham, if you ever hold this book" (`p2/14:137-140`); "I smelled a machine before I saw one. I did not know it then." (`p2/15:78-79`); "Every boy in the corridor has told it since with my hand out" (`p2/15:88-90`); "It is one of the things on this page I regret" (`p2/15:262-263`); "I have asked myself for eleven months what kind of boy does that" (`p2/16:238`); "I have stopped being sure they are two different boys" (`p2/16:245`); "Thursday has the dead in it" (`p2/16:258`).
- Must not know (held): that Lamar is ETA, or that the accusation is true; where she is (with Hark, writer-side); that Whitney was Hark's Godrick; that the ring opens the door (suspected, unconfirmed, unspoken); that Ron's *them* is ETA; who the three men were; the deeper threshold and the library (nothing beyond the first room); who took Pete (Andrew, off-page; Dec 16); that Mr. Wittle was Sacred Society (Fake learns, ruling 43); Votolato's side; the letter (found Dec 12, written Dec 7, ruling 31); that Sophie is the girl ETA hunts; who Clay is (Dec 21, ruling 2); Hark's identity.
- Differences from the spine (`plot/part-2-week-spine.md:539-751`): (1) The spine's "A Pinker bursts in" is Juztin arriving unheard, speaking after Clay says "Say it"; the canon lines are used as written, with the extra lines flagged (CANON?, ruling 59 cut the ring and way-down lines). (2) The spine's Mr. Wittle and Sam Lovato: Q11.1 (a), news at the table, under 300 words (`p2/14:64-76`); Sam Lovato stays a name; Mr. Wittle's chair is "the Seat Member's" but the page never names him in it (Q161). (3) The spine's Ron beat renders without the ETA name and without a claim that he brought the men to the Lane (rulings 13, 38; CANON? Q155). (4) The spine has no Dev in the corridor; ruling 59 accepts Clay taking her down (Q161). (5) The spine has "Clay decides to confront Lamar. Takes Pinkers; heads to his house"; the page has him take the Pinkers home and not hunt (11-A (A)). (6) New on the page, not in the spine: the 4:45 sighting (ruling 59); the chalk grid and the freshmen's nine nights; the oil under the iron; "she never asked"; Evan staying at the open door (ruling 59); the standing order (boats with lights, two to a boat); the column on Lamar; Ron's earphones kept in Clay's coat and desk; the Cherokee Bend place (CANON?, Q154); Dev's October words (CANON?, Q157). (7) Rachel's sleepwalk is not shown; held to Dec 12 (ruling 59). (8) The spine's "Fake — his father dead; who tells him is open": the page leaves him untold at nine; the telling is off the page on the night of Dec 11 (ruling 43; ruling 59). (9) Kennedy: Q-W4 (a) as the spine suggests: sling, one arm, hand on Ron's wound (`p2/13:294-304`).

### End of Thu Dec 12 (Ep 12): drafted

Ep 11 (Wed Dec 11) is folded above. The start of this entry is checked against the end of Ep 11 (Clay in his own bed over the canal with Rachel's hand on his wrist till light, the ring on, Lamar gone a second morning, the folder unopened in the bag on his floor, Page on the dock, Fake untold at nine, Whitney dead, Ron wounded, the train not in): **match** (`p2/17:11-28`; `p2/18:9-12`; `p2/19:166-170`), with one seam: Ep 11 ends on grey light with Rachel asleep and her hand "still closed on" his wrist (`p2/16:229-230`) and Ep 12 opens "I woke at six with a hand not on my wrist", Rachel gone (`p2/17:11-26`); a second waking, unmarked (Q180 item 9). Rachel's sleepwalk, "held to Dec 12" by ruling 59, is paid, but Ep 8 already has it told with her eyes open and answering (`p2/01:152-163`); Ep 12 has her eyes open and deaf (Q180 item 1). Options taken: **12-A (A)** (farewell, not confession; Lamar's letter dated *Saturday*, ruling 31, `p2/17:116-189`); **12-B (A)** as rendered (Clay obeys "look, and then stop" and sends nobody; the Pinkers' standing watch is the nearest to a search, `p2/17:121-124`; sheet open question 2; ruling 74 puts Huron's Dec 13 source at the Pinkers' public word at the school dock, which Ep 12 does not use: the page has Huron once, on the Pete work, `p2/20:114`); **Q12.3 (a)** (public, Board-called, with the roll-call, `p2/18:50-199`); **Q12.4 (a)** (the Artare Suite, pinned inside the empty wardrobe, `p2/17:71-90`); **Q12.5 (a)** (Dec-2002 reading only, no narration hint, `p2/17:148-164`); **Q12.6 (b)** (Clay's own leap, `p2/20:230-276`); **Q12.7 (a)** (Whitney's file unlike the others: one sheet, her name, nothing under it, `p2/19:128-151`).

- Learns (drafted): K-1212-00 to K-1212-52. **Lamar wrote him a farewell on Saturday Dec 7 and stayed four days**, pinned in the Suite wardrobe; read as goodbye, not confession; the letter says look then stop, no why, not on the water after dark, keep Rachel close, do not sell the house, wear the ring, read what his parents kept, and **fight back, kill them all, avenge them** (K-1212-06 to -12, -13 to -18). **Lamar's account of May 9** (at the dock at six, hall light on, the chair, the coat) read as a girl remembering his worst morning (K-1212-09). **"Them" is a name he has twice and cannot place** (Ron, then the letter; "Not her. *Them.*", K-1212-17). **The train is in** (Page; K-1212-19); the Board has closed the day and read **Thomas McWaters, Margaret Smith, Whitney Taylor, Stephen Wittle, Samuel Lovato** (K-1212-25); **Fisher is president and told Fake at eight** (Page; K-1212-21); Sophie's Dec 5 prediction is "complete" (K-1212-20). **His parents kept a room behind the wall**: thirteen family boxes, twenty ledgers of the lake, a ROYAL box with *Sworn to the girl*, and a sheet on a man with no record (K-1212-30 to -43). **Whitney's file is one sheet with her name** (K-1212-36). **There is no ARTARE box; the folder is upstairs and unopened** (K-1212-38). **Kennedy suspects her father**: the lie, the clothier's ticket at 11:15 p.m. on the tenth, a brass key for a boat they do not have (K-1212-45, -46); he has Neko put on her and scouts Votolato to Vestavia and back (K-1212-47 to -49). Nothing is confirmed.
- Held, on the page: **Clay does not conclude** that Lamar is ETA, that the letter is cover, that Lamar was in the room on May 9, who the girl is (no name written), that Votolato is anything but a man who went to the Board, or what *them* is. He does not tell Rachel what Ron said; does not tell Kennedy about the room; does not open VOTOLATO, SNYDER (past a page), ROYAL again, or the ARTARE folder; does not visit Fake or Ron (second day). The line is not drawn (K-1212-16). The letter is on his chest against the ring.
- From Nov-2003 Clay only (not known on the day): "I have asked her since whether she remembers any of it" (`p2/17:56`); "It is where it has been every day since" (`p2/17:301`); "I wrote that sentence in the Thursday entry a week ago and I did not know what I was writing" (`p2/18:39-42`); "I have stopped believing in good reasons" (`p2/18:76-77`); "I did not know then what I was looking at in either of them, and I am not going to tell you I did" (`p2/18:156-158`); "I am not going to tell you what I think that was" (`p2/18:217-219`); "I have read it back for two nights" (`p2/19:138`); "I am going to tell you tonight why I wish I had" (`p2/19:156-157`); "believed on the twelfth and for some days after ... You will see" (`p2/19:292-303`); "I will tell you the day" (`p2/19:257-258`); "I have had two nights to find a better one" (`p2/20:212-213`); "I have thought since that this was the only honest state to go up there in" (`p2/20:272-273`).
- Must not know (held): that the letter was planted as exit cover (never shown); where Lamar is (with Hark, writer-side); that Lamar was in the room on May 9; that Lamar is ETA or killed Arcadia (Dec 13 is the first knowing); that his parents were Godricks and the Royals' full name (Dec 13, ruling 2); that Votolato is ETA (Dec 17); the ETA by name ("them" only); "Melancholia" (nowhere in the room); Sophie as the girl (the shape, no name written; the click is Dec 13); that Hark is Mr. Panorama (Dec 13); why his father started a page on Whitney; Whitney's Godrick role; who took Pete (Dec 16); who Clay is (Dec 21); what Mr. Panorama or the ROYAL names mean.
- Differences from the spine (`plot/part-2-week-spine.md:752-929`): (1) **12-B (A) as the spine leans** has Clay send the Abyss and the Pinkers after Lamar and they return empty; the page has Clay send nobody for her and the Pinkers already on every dock, Huron and two Abyss on Pete (sheet open question 2; one line would give the explicit order). (2) The spine's "Rachel woke in his bed, or walked in her sleep (option)": taken; Rachel opens the wardrobe asleep (Q12.4 (a)). (3) The spine's letter "planted as part of Hark's exit cover": the page shows only the letter, dated Saturday; the planting is never shown (ruling 1). (4) The spine's scene 3 has "Clay puts a file to his nose"; the page refuses the nose beat in the office on purpose and says so (`p2/19:39`) and uses it once on the clothier's ticket (`p2/20:77-81`). (5) The spine's "the page with nothing on it" is Whitney's, rendered as one undated sheet (ruling 83). (6) The spine's "the Day of Mourning" is Q12.3 (a) with the roll-call of Mrs. Smith, Whitney, Mr. Wittle and Sam Lovato **plus Thomas McWaters** (new; the first names are the drafter's, Q170). (7) New on the page, not in the spine: the Pinkertons' arrival at 3 a.m. (lead, #37 reopen); Fisher president as of six and the one who tells Fake (Q169, Q171); the ledgers (the lake, twenty volumes); the no-ARTARE box; the ROYAL line *Sworn to the girl ...*; the mother's note "he knew I had seen him, and he let me"; Kennedy's evidence (ticket, key); Neko (Q178); Votolato at Vestavia with Fisher. (8) The spine's "Kennedy: Clay has not confirmed it" holds; the spine's sign-off "the name he can't stop turning over: Mr. Panorama" is the card turned face up (Q12.6 (b)). (9) The spine's "Hark leads the ETA" theory: the page has Clay's second theory as "the man that *them* answers to", believed "for some days after" (`p2/19:292-298`).

### End of Fri Dec 13 (Ep 13): drafted

Ep 12 (Thu Dec 12) is folded above. The start of this entry is checked against the end of Ep 12 (Clay in his own bed over the canal with the letter and the ring on his chest, Lamar gone a third morning, the folder unopened in the bag, Page on the dock, the Pinkertons on every dock, Kennedy at her dock with Neko on her, the ROYAL box on the drafting table, the card "turned face up", Rachel to return in the morning): **match** (`p2/21:25-43`; `p2/21:71-74`; `p2/23:27-32`), with the seams named at K-1213-00: the coat Clay left on Kennedy at her dock reappears on him without a return (Q183 item 1); the VOTOLATO box's "tomorrow" is not spoken (Q183 item 2); the sheet "written on at midnight at a drafting table" against Ep 12 (Q183 item 3); "four times ... eleven years" against the sheet's three and one (Q184). Options taken: **13-A (A)** (the first time Clay knows: Huron's sentence a fourth time, then Lamar behind it, `p2/23:54-138`); **13-B (A)** (fragments: eight pulled lines, `p2/24:34-160`; nothing of Melancholia, the ark, the catastrophe, who Clay is, Sophie's origin, the library or the staging); **13-C (A)** (he sees her fall, is lifted out by Juztin, never sees the body again, `p2/23:162-237`); **Q13.1 (b)** (the safe question is not written, `p2/21:141-153`); **Q13.2 (b)** (Tuxedo not placed; the house at the head of Panorama Cove, `p2/21:59-93`); **Q13.3 (a)** (the partner present, undescribed, `p2/24:25-30`); **Q13.4 (a)** (her last word is "Don't —", `p2/23:149`, not the letter's line); **Q13.5 per ruling 39** (Andrew is not named, the founder is not named, `p2/24:77-93`); **Q12.7 (a)** carried (Whitney is not in the telling). Boat rule held: the Fon Brun with Juztin and Rachel aboard, `p2/22:16-17`; the dinghy is not used.

- Learns (drafted): K-1213-00 to K-1213-57. **Mr. Panorama is Hark, is the man on his father's sheet, and the Pinkers have long known him** (Hark, K-1213-14, -15; the Pinkers' laugh, K-1213-11). **The safe question is real and Hark has it** (K-1213-10). **The girl is Sophie Laswell, "the thing they are here for", "Protect her. At all costs."** (K-1213-17). **Sophie is taken and recovered** (seen at the step, run down in Flat Rock, handed across by a grey man; K-1213-20 to -29). **Lamar killed Arcadia and is "what they are", sent, "not sent for you"** (Huron, then Lamar herself; the first time he knows, K-1213-33, -36). He sees her fall, the needle, the men in no coats, her open hand; **he never sees her again** (K-1213-37 to -41). **"Them" is the ETA; it was Born Curious, founded 2,829, taken by Bishop in the Oust** (Hark, K-1213-45, -46); **Hark has lived about five thousand years; time is a god; Alignment is the word for the door** (K-1213-47 to -49). **His parents were Godricks; Royals and Godricks are one order with two hands; one is sworn to Sophie, the other kept this house** (K-1213-44). **Sophie stays in his house under the Pinkers** (K-1213-50). **The grey man and the old man are the same man** (his nose, one a.m., K-1213-54). He tells nobody. Sophie "had known the line before I drew it" (his inference; K-1213-55).
- Held, on the page (ruling 2, 13-B (A); ruling 4; ruling 39; ruling 46): Clay does **not** learn that he is the boy or Andrew's alternate self; Melancholia; the ark; the catastrophe or the two children; Sophie's origin beyond "the girl"; the library or the deeper threshold; that Lamar lives or that her death was staged; that she was among his parents' killers (ruling 76 cut "The ETA killed your parents", the confession is Arcadia only, ruling 62); that Pete was taken by Andrew; Andrew's name; that Votolato is ETA (the VOTOLATO box is not opened or mentioned); who the partner is; who took Lamar's body or where; the name Van Buuren or any Abyss link between the grey man and the old man; that the ring opens the door (Hark says *Alignment*, not the ring). He does not tell Rachel or Kennedy what he drew; he does not open the ARTARE folder or the VOTOLATO box or the ROYAL box; he does not visit Fake or Ron (third day, ruling 77, named once in Ep 14); Pete is not found. Sophie's foreknowledge is oddness only (ruling 46): "I could not read what was there instead" (`p2/22:219-220`), the one undertow at `p2/24:262-267`.
- Differences from the spine (`plot/part-2-week-spine.md:930-1148`; the sheet's flags 1-14): (1) The spine's Hark is reached at "Mr. Panorama's" without a named place; the page puts the house at the head of Panorama Cove and does not place Tuxedo (Q13.2 (b); Q185). (2) The spine's "Clay learns the name Van Buuren" is the page's "the same man" with no alias; Van Buuren is not named on the page (Q198; `characters/supporting.md:46-49`). (3) The spine's "Hark tells him who the girl is" is a longer speech on the page than the beat-out (Q188). (4) The spine's Huron beat has a "man who saw it" and a Tuxedo house; the page has the Pinkers' public word at the school dock and no place (ruling 74; Q190). (5) The spine's confession has a where and when; the page does not (ruling 62; ruling 76; Q191). (6) The spine's "pulled from the room in the chaos" is a deliberate lift by Juztin and four men in no coats: the page names Hark's arrangement nowhere (Q192). (7) The spine's Hark line "The ETA killed your parents" and "She came to me on Saturday night, after" are cut (ruling 76). (8) The spine's "old women on the hill" is "Her people" (ruling 76; Q197). (9) The sheet's scene-21 table says six Pinkers; the prose has five (the mother cut). (10) The spine's Andrew Copeland name-drop at `p2:990-992` and `p3:430-431` is superseded (ruling 39).
- Must not know (carried to Dec 14 and on): that Lamar lives or that the death was staged; that he is Andrew's alternate self (Dec 21, from Sophie, ruling 2); Melancholia as the ark; Pete's captor and Andrew's name (Dec 16, ruling 39); that Votolato is ETA (Dec 17); the library (Dec 21); that the grey man is Van Buuren, and any Abyss reading of him (Ep 14, "the brains, who nobody sees", sheet Q4: the lead's call).
- Alternatives decided at this fold: none open; Q13.1, Q13.2, Q13.3, Q13.4, Q13.5 and Q12.7 are the options taken above.

### End of Sat Dec 14 (Ep 14): spine

- Learns: all of Dec 13, plus that the Abyss opened the vault door
  without him, by their own means: the first door, relocked to anyone
  without the ring (ruling 3, option 14-B (A); `p2:1197-1208`,
  `p2:1230-1231`). A Midnight Ball is held, a real society ball with
  the old families closing ranks (ruling 7, option 14-A (A);
  `p2:1181-1190`). The Machine meets in his living room; the assignment
  is to find the ETA (`p2:1242-1244`). The end state includes Ron's
  turn, from Ron himself on Dec 11 (ruling 38; `p2:1233-1235` omits
  it).
- Must not know: as Dec 13; the deeper threshold, which answers only to
  Sophie and him, stays shut and unnamed (`p2:1206-1208`); who Clay is
  waits for Dec 21 (`p2:1227`); Lamar is "dead", casket closed Dec 15
  (`p2:1224`, `p2:1263`).
- Alternatives (unruled): Q14.1 who goes to the ball: (a) Clay alone,
  (b) Clay with Rachel (`p2:1274-1280`); Q14.2 whether Sophie goes down
  the tunnel: (a) no (spine lean), (b) yes (`p2:1281-1287`).

### End of Sun Dec 15 (Ep 15): drafted

Ep 14 (Sat Dec 14) not yet folded; its fold goes before this block. The start of this entry is checked against the Week 2 spine's Dec 14 END-STATE and Ep 14's prose as far as Ep 15 recounts it (K-1215-00): **match**, with the seams named there: Van Buuren = Hark stated as known at `p3/04:306-316` (Dec 13's page has "the same man" only, K-1213-54; Q198; Ep 14 may carry it); "every door in my parents' house since June" against the office he had not entered since May (`p2/19:9-16`); the funeral boat against Ep 16 `p3/05:64-68`. Options taken: **15-A (CHOSEN)** (the war's shape, not its history: seven pulled lines, `p3/03:142-309`); **15-B (B)** (Sophie to the fortress "tomorrow, when Clay is taken": not on the page; she is at Clay's house tonight, `p3/04:279-282`); **Q15.1b (a)** (nobody says why the casket is closed, `p3/01:122-134`); **Q15.2 (a)** (the Brook unplaced, `p3/03:14-25`; CANON? restored by ruling 97 (f)); **Q15.3 (a)** (the folder opened tonight, eleven pages, `p3/04:290-358`; ruling 97 (a)); **Q15.4 (a)** (the tail is Clay, Kennedy, Matt and Page, `p3/04:45-60`); rulings 4, 42, 52, 58, 72, 89, 94, 97.

- Learns (drafted): K-1215-00 to K-1215-58. **The Board buries on Sundays, in one walled ground up the Limerock, and Nevermere's dead go there** (Page, K-1215-02, -03). **Three funerals: Mrs. Smith, Whitney Taylor, Lamar; closed casket, nobody says why; the stone is already up** (K-1215-04, -07, -09). He **refuses to carry her**, and **is angry at Lamar on the page** ("You fucking let me", K-1215-06, -10). **Sophie stands a step behind; her hand is flat on Whitney's stone; she glances at the wall; "Yes" to "He's gone"** (K-1215-08, -11, -14, -52). At his parents' stones, ring on, **he wants Sophie's hand and says so** (K-1215-15, -16, -24). The dock, the fire laid by a Pinker, the golf balls, Sophie's hum, **Pete's stick** (K-1215-18 to -25). **Evan fetches him: the twins found a man at the open door; he asked for "your president"** (K-1215-26, -27, -29). **Oasii, Bishop's near right hand, in a chair at the Brook: the ETA is on the water "longer than your friend's legend"; "Where is she?" / "Good"; Bishop is real and close; the dock legend is a list and the killings are "reading", not "shopping"; Oasii knows what the door is for and will not say; "She was ours ... I'm sorry about the girl"** (K-1215-31 to -40). **Clay reaches by arithmetic that one person at the Dec 1 fire carried Pete's legend to the ETA** (K-1215-35). **Votolato goes out at four, buys gas, sits with a paper, meets a figure in a long coat and hat who lays a hand flat on the table, goes into a clothier's at 5:06 and does not come out by 6:10; Page "knows the walk"** (K-1215-44 to -50). **Kennedy puts her hands on the glass and will not go home** (K-1215-51). **He opens the ARTARE folder: eleven pages, her paper begins the June she arrived, a half sheet THERE IS NO BEFORE. — V.B.** (K-1215-54, -55). He states **the hand is Hark's** (K-1215-53).
- Held, on the page (rulings 2, 4, 5, 33, 39, 46, 52; ruling 97 (a)): Clay does **not** learn that Lamar lives or that her death was staged ("with her in it", "in the ground ... under a stone", K-1215-07, -56); that he is the boy, Andrew's alternate self; Melancholia as the ark or the meaning of the word; the ark; Andrew's name or that Andrew took Pete; where Pete is; that Votolato is ETA (he suspects a Board man in trouble; the word is never put on him, K-1215-46, -48); who the figure is (Page "knows the walk"); what the list is for (K-1215-38); what the door is for (K-1215-39); where the Brook is (withheld, K-1215-28); Oasii's Godrick side ("I did not understand it then", K-1215-29); where she came from before the June (the folder's "no before"); what the ring opens. He does not tell Sophie, Rachel or Kennedy what Oasii said ("I did not say anything to him ... Goodnight, Joel", K-1215-41, -42; the page does not show him telling anyone). He does not open the VOTOLATO box or the ROYAL box (not mentioned). He does not visit Ron or Fake. He does not see Hark.
- Differences from the spine (`plot/part-3-week-spine.md:200-384`; the sheet's flags 1-8): (1) The spine's walk "ending at his parents" (`:218-221`) is met; Mr. Wittle, Sam Lovato and Arcadia are already stoned, not buried today (ruling 42; ruling 94 (6)). (2) The spine's "Sophie beside" is a step behind (the spine: "behind him, not beside him", met). (3) The spine's suggested Oasii register ("Clay does not enjoy this") is met; the interview is "the better part of an hour". (4) The spine's tail of "a few others" is Matt and Page (Q15.4 (a)). (5) The spine's Q15.3 "the papers read as an epitaph" is "Not this week" (K-1215-55): he reads and cannot use it. (6) The spine's 15-B (B) is not on the page (Sophie's location tomorrow). (7) The spine's golf-ball "half-hearted" reprise is met; the spine says "everyone ... the empty places counted" and the page counts (K-1215-19). (8) The spine's sign-off for scene 3 ("the line of Oasii's that Clay could not stop hearing") is *I'm sorry about the girl* (K-1215-42).
- Must not know (carried to Dec 16 and on): that Lamar lives or that the death was staged; that he is Andrew's alternate self (Dec 21, from Sophie, ruling 2); Melancholia as the ark (Dec 21); Pete's captor and Andrew's name (Dec 16, from Pete, ruling 39); that Votolato is ETA (Dec 17); the library (Dec 21); that Oasii is a Godrick (Dec 19-21); who the figure is; what the list is for; what the door is for (Dec 21).
- Alternatives decided at this fold: none open; Q15.1b (a), Q15.2 (a), Q15.3 (a), Q15.4 (a) are the options taken.

### End of Mon Dec 16 (Ep 16): drafted

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. The start of this entry is checked against the Ep 15 end-of-day state (K-1215 curve above; the Dec 16 sheet's item 9): **match** (K-1216-00), with the seams named there: Ep 15's "back before the next sunset" against Pete reaching Clay after dark (Q215); the hull count (Ep 15 `p3/02:15-19`, `p3/04:53-54`) now agrees with `p3/05:66-68` (ruling 94 (5)). Options taken: **16-A (RULED, ruling 10)** (Andrew never on the page; Pete tells it, `p3/09:125-188`; ruling 39: the name arrives today, `p3/09:161`); **16-B (A) (CHOSEN, ruling 33)** (Bishop and Hark, the ETA's house, "They don't know her face", "He said you matter" as the ceiling, `p3/07:115-216`); **Q16.1 (a)** (the meeting moved because Oasii reached the door, `p3/05:39-53`); **Q16.2 (a)** (the white room and the underground unplaced, `p3/06:9-47`, `p3/08:105-117`); **Q16.3 (a)** (the woman never again, `p3/06:278-281`); **15-B (B)** (Sophie to her house at noon, `p3/09:67-79`); rulings 2, 10, 26, 27, 33, 39, 42, 60, 69, 94, 96, 98.

- Learns (drafted): K-1216-00 to K-1216-66. **From the first man: the ETA wants the old man and the girl** (K-1216-14). **From the woman: the ETA says Lamar reported the girl and withheld "a boy"; it did not take Pete ("possibly")** (K-1216-19 to -23). **From Simone: she is Hark's agent, sent to get him out; the white room is the ETA's own house; they do not know the girl's face; "He said you matter"; Bishop was Hark's student and partner and they broke over "the one word", a gift against a weapon; Lamar was "the best I ever saw at being two things at once"; "he never sends just one"** (K-1216-28 to -37). **Simone dies in his arms on the shore, diving onto him; he has "decided" her last words** (K-1216-45, -46). **Pete is back, changed; from Pete: a man in a white suit and a bright green tie took him at Honey and the Pot, "His name is Andrew Copeland", the ways of a traveler, ten days, a shore last night with Taylor and Bruce waiting, "*Protect Clay and Sophie.*"; "Where." / "No."** (K-1216-38, -54 to -59). **Sophie is at her house on the rock above South Cove since noon; "where you could find her"** (Page, K-1216-51). **The Machine's second place is on Plantation Walk and was never needed** (K-1216-03). **The dinghy was sabotaged to die after ten minutes; the folder is under its floorboards and he believes the boat lost** (K-1216-09 to -11, -64).
- Held, on the page (rulings 2, 10, 16-A, 39, 60): Clay does **not** learn that he is the boy or Andrew's alternate self: he closes "the boy" as Pete, once, and the page asks the reader to doubt it (K-1216-22, -25, -61); where Pete was (Pete: "No") or when (not said); what Pete can do now; Melancholia, the ark, Howl (none raised); that Lamar lives (the woman's and Simone's Lamar lines are past tense; the unasked question is his cowardice, K-1216-62); that Votolato is ETA (not mentioned); the woman's name or side beyond "theirs"; who sabotaged the dinghy; where the white room is; why Hark wants him alive ("he said you matter"); what Andrew looks like beneath the suit. He does not say "ETA" anywhere; the three letters are "the letters". "Alignment" is "the one word" (written once, Ep 13 `p2/24:144-148`).
- Differences from the spine (`plot/part-3-week-spine.md:386-558`; the sheet's flags 1-6): (1) The spine's "fortress" is Clay's "her house, on the rock above South Cove" (ruling 94 (2)). (2) The spine's Q13.5 note ("if the writer ruled Q13.5 (a), Clay has heard the name as BC's founder and the connection lands") is not taken: ruling 39 has Hark not name Andrew Dec 13, and the page calls it "only a name" (`p3/09:166-167`). (3) The spine's Mr. Taylor, Mr. Bruce and the Pinkers "with Clay's group": Mr. Taylor and the Pinkers at the dock; Mr. Bruce last at the water line (`p3/08:224`) and not placed at the house. (4) The spine's "Somewhere safe" is the Brun kitchen. (5) The spine's Bishop-and-Hark lines are met; "Howl" (16-B (B)) is not taken. (6) The woman closes on "possibly Pete" exactly as the spine has it; the "I mean it the way she did" sentence is cut (ruling 60). (7) The nadir's last clause is "I did not know what was in my own life" (`p3/06:307`); the spine's "completely clueless about who he himself is" is the reader's, not Clay's. (8) Length: 10,950 prose, over the spine's 9,500-10,800 and under the 11,000 ceiling (ruling 50; the sheet).
- Must not know (carried to Dec 17 and on): that Lamar lives or that the death was staged; that he is the boy, Andrew's alternate self (Dec 21, from Sophie, ruling 2); Melancholia as the ark (Dec 21); where Pete went in time or place (Pete's volume; Book 2); that Votolato is ETA (Dec 17); the library (Dec 21); that Oasii is a Godrick (Dec 19-21); who the woman and the first man are; where the white room is (never, Q16.2 (a)); Bishop's face and doctrine (Dec 19); Howl; why Hark wants him alive beyond "he said you matter".
- Alternatives decided at this fold: none open; 16-A, 16-B (A), Q16.1 (a), Q16.2 (a), Q16.3 (a) and 15-B (B) are the options taken.

### End of Tue Dec 17 (Ep 17): drafted

Ep 14 (Sat Dec 14) not yet folded; its fold goes before the Ep 15 block. The start of this entry is checked against the Ep 16 end-of-day state (K-1216 curve above; the Dec 17 sheet's open question 1): **match** (K-1217-00), with the seam closed: Ep 16's lost boots are answered by his father's boots from the boathouse (`p3/10:25-26`; Q213 item 7). Options taken: **17-A (RULED, ruling 26)** (Rachel and Page Pinker taken; Mr. Fisher and Willason Pinker dead, in the order of ruling 90), **17-B (RULED, ruling 27)** (the Captive Mind's Bunker opened; the Brun cellar's own passage behind the wall), **Q17.1 (a)** (Votolato revealed by sight, no speech, `p3/12:210-232`), **Q17.2 (a)** (Eve at the table, unexplained, `p3/11:140-166`); rulings 2, 3, 25, 26, 27, 30, 33, 46, 48, 60, 68, 69, 90, 93 (N1, N2), 94, 96, 98 (1), 101.

- Learns (drafted): K-1217-00 to K-1217-66. **Sophie's room is washed: the chalk wall is wet slate, the chalk in a bucket; she leaves with a small bag, turns the lamp off and puts her hand flat on the living rock** (K-1217-09, -10). **She does not give the wall the half-beat on the way down; she gives it to her own house from the boat; "I've done this before"** (K-1217-11, -13). **The Pinkers had been told who she was before he was; Rachel puts her in the Artare Suite "with me"** (K-1217-19, -20). **Eve Laswell sits in his mother's chair among five at the table: "You've brought my niece into a war"** (K-1217-23, -24). **He orders the Captive Mind's Bunker opened for everyone under sixteen** (K-1217-26). **The vow: three lines, "At all costs" to her; she nods and he thinks she was *checking*** (K-1217-27, -28). **Eve proud "of whom I do not know"** (K-1217-29). **Sophie asks where "the other" boat is** (K-1217-32). **The ETA come from both ways at once; "somebody drew the house"** (K-1217-34). **The three white letters are written on a dead attacker's chest and on the men's coats** (K-1217-36). **Willason Pinker dies and is laid in the slip; Page does not say his name again; Mr. Fisher dies at the dining-room window; "Two"** (K-1217-38 to -40). **Mr. Votolato is ETA: bareheaded in the bow of the lead boat, the letters on his chest, hand flat holding the boats off** (K-1217-41). **Kennedy takes the hair out of her mouth, says "Okay", asks for a weapon and is given one by Pete** (K-1217-42). **The ETA land up the Snyder bank in the dark and come in by the 1908 balcony and Clay's bedroom door** (K-1217-44, -47). **The cellar wall opens to the ring on its chain; Pete knew it would ("He said you'd have the ring")** (K-1217-45, -55, -56). **Sophie, Rachel and Page are taken, hooded, left down the hall toward his room and the balcony; the ETA took all three because they could not tell which was she; Sophie did not fight and did not call his name** (K-1217-49 to -54, -61, -63). **Thirteen go through the wall; "You get her from the other side. That's what this is for."** (K-1217-57, -58).
- Held, on the page (rulings 2, 4, 5, 10, 33, 39, 46, 68): Clay does **not** learn that Lamar lives or that the death was staged (he writes "she was in the ground", K-1217-55); that he is the boy, Andrew's alternate self; Melancholia as the ark or the meaning of the word; the ark; Andrew's name tied to the ring or to Pete's "he" (K-1217-55); where the girls are taken or held (K-1217-61; ruling 68; Dec 18's plan is the spine's Q18.1); where the passage goes (withheld to Dec 19, K-1217-60); who told the ETA the Snyder bank, or who drew the house (K-1217-34, -44); what "Not yet" means (K-1217-46); what Sophie's look meant (K-1217-63); what Pete means by "the other side" (K-1217-58); what Eve is to Sophie beyond "my niece" (K-1217-25); the three letters never written (K-1217-36); "Alignment" only as the unwritten "other word beside it that was my parents'" (K-1217-22); the VOTOLATO box (not mentioned; FS-80); Hark, Bishop and Oasii (not on the page).
- Differences from the spine (`plot/part-3-week-spine.md:560-703`; the sheet's flags 1-11): (1) The spine's scene 1 sign-off "her looking back once at the house" is met as her looking back once at *her own* house on the hill, not at Clay's (`p3/10:215-222`). (2) The spine's beat 3 "Bunker in. One goal: protect Sophie at all costs" is the vow in the front room and the Captive Mind's Bunker opened for the young; the Brun house's own "bunker" (17-B) is not a room the defenders shelter in but the cellar wall and the passage behind it, used as the escape, so "his people bunker in at the house" is not on the page (the sheet's flag 3; `p3/13:49-63`, `p3/13:230-238`). (3) The spine's "A group of Royals" is five (Fisher, Bruce, two unknown, Eve), "a coat from the slope" and "a Flat Rock look", unexplained (`p3/11:123-148`). (4) The spine's "the defenders hold; then Kennedy's father where he can't be" is met in the pause after the second wave, by sight, and "Kennedy's one word, or her silence" is "Okay." (5) The spine's END-STATE "Sophie, Rachel, Page ... held by the ETA in Clay's house" is **not on the page**: Clay sees the three hoods go left toward his room and the balcony; ruling 68 and `p3/13:294-300` keep it there. (6) The spine's "the dead ... left, or carried" are both left (the sheet's open question 4). (7) The spine's "Kennedy chewing her hair" is the stairs at noon (`p3/11:205-206`) and the kitchen window before she takes it out (`p3/12:194`). (8) The spine's "a night on the way, reaching Valley Hill Dec 18" is not on the page: the passage is withheld. (9) Length: 9,909 prose, inside the spine's 8,500-10,000 band (the sheet).
- Must not know (carried to Dec 18 and on): that Lamar lives or that the death was staged (Dec 19-21); that he is the boy, Andrew's alternate self (Dec 21, from Sophie, ruling 2); Melancholia as the ark (Dec 21); the ark; who "he" is in Pete's "He said you'd have the ring" (Andrew, never on the page, ruling 10); where the girls are held (Dec 18 plan, Q18.1); the girls are the bait (Dec 19, the reader's discovery, ruling 27); Oasii's side (Dec 19-21); the library (Dec 21); Bishop's face and doctrine (Dec 19); who gave the house away; that Eve is Sophie's future self (Dec 21).
- Alternatives decided at this fold: none open; 17-A, 17-B, Q17.1 (a) and Q17.2 (a) are the options taken. The sheet's open questions 5-8 (Clay unarmed told not shown; Pete arming Kennedy; "He said you'd have the ring"; Eve's "Not yet") stand as drafted (Q220).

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
