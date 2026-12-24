# The Nevermere website

Double-click **Nevermere Studio.command** to change anything. It opens in your browser and only this computer can reach it.

## Adding a picture

Start its name with a number or a letter and number (`28`, `A4`), as you do now, and save it in the pictures folder:

- `28 Zirconia - The Market.png` goes on Zirconia's page.
- `28 The Market.png` inside the `Zirconia` folder does the same. The folder wins if the two disagree.
- `D4 Melancholia Village - The Bell.png` goes on Laurel Park's page, because `content/pictures.json` says which suburb that place is in. Add a place there once and the rest follow.
- `28 The Market.png` with no suburb goes on "Around the lake".
- `E4 The Hidden Porch - Dawn.png` stays off. Any picture with a word from `content/keep-off.json` in its name is held back, and the build tells you.

Then press "Look for new pictures and rebuild" in the studio, or run `python3 site/nevermere.py build`. You can move or rename a numbered picture later; pages that use it still find it by its number. Pictures without a number, or in any other folder (Melancholia, Under Nevermere), stay off the site until a page names them.

To make a picture somewhere visitors can stand, click it in the studio under "Not in the walk yet". It starts as a draft.

## Voyages and "Before you come"

`content/voyages.json` holds the voyages, and `content/visit.json` holds the page about getting here, seasons, boats, coffee and manners. Both are in the studio, where you can add, reorder or remove a voyage or a stop. A new voyage needs a picture before the site will build.

- A stop can have words of the guide's, a line of Clay's, or both. Clay's are checked against the manuscript. With no picture, the words are set large.
- "Goes to" is a place on the walk (`limerock`) or a suburb (`suburbs/tuxedo`). The stop's lamp lights once the visitor has been there on the site.
- The home page offers each voyage by how long it takes.

Nothing on the site is for sale, and the last line of the home page says so.

## Members

The page and the form are built, and no sign-in service is connected. Until one is, the form is switched off: nobody can type into it, and nothing is stored or sent.

To open it, put the service in `MEMBERS` at the top of `theme/members.js`. The five things it has to do are listed there. The "not open yet" line then stops showing by itself.

**The form does not protect anything.** Whatever is built into the site can be read by anyone who has the page. Anything meant only for members has to be kept off the site and sent by the service after it has checked who is asking.

What a visitor keeps (voyages, lamps, their place in the journal) is saved in their own browser, and they can clear it on the members page.

## The journal

All of Book One is on the site, one page for each day. The words come from the manuscript every time the site is built, so an edit there reaches the site at the next build. Nothing here holds a copy of them.

What stands beside a day is in `content/journal/01.json` to `22.json`, or under "Beside the journal" in the studio:

- **Notes** sit next to the words they are about. One can hold a sentence or two, a picture, a link to a place, a suburb or a person, and a line from an earlier day that it leads back to.
- **Pictures** go after the paragraph that says something.
- **Sounds** change at a paragraph: water, a fire, wind, the waterfall, underwater, a quiet room.

Each one is placed by words copied from the journal. If you rewrite those words in the manuscript, the build stops and says which note has lost its place.

A note may use a name from `content/keep-off.json` only after the journal has said it.

`out/site` holds the whole text of the book. Putting it on a web host publishes the book.

## What stops a build

- A note, picture or sound whose words are not in the journal that day.

- Words marked as Clay's that are not in the manuscript.
- A word from `content/keep-off.json`, the list of names that give the story away.
- A picture that is gone, or a link that goes nowhere.

The last good site stays in place until everything is fixed.

## Where things are

| | |
|---|---|
| `content/settings.json` | where the pictures and the manuscript are on this computer |
| `content/home.json`, `voyages.json`, `visit.json`, `suburbs.json`, `people.json`, `book.json`, `members.json` | the words on each page |
| `colors` in `suburbs.json` | the color the page turns for each suburb: the page, its words, its small words |
| `views` in `suburbs.json` | the pictures at the top of a suburb's page. With none, it says nobody has painted it yet |
| `content/walk/` | one file for each place you can stand |
| `content/walk.json` | their order along the bottom |
| `content/journal/` | what stands beside each day of the journal |
| `reader.py` | turns the manuscript into the journal pages |
| `theme/` | how it looks and moves |
| `out/site` | the finished site, ready to put on any web host |
| `out/Nevermere.html` | the whole site in one file (`python3 site/nevermere.py preview`) |

Needs Python 3 and Pillow.
