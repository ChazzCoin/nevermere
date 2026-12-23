# The Nevermere website

Double-click **Nevermere Studio.command** to change anything. It opens in your browser and only this computer can reach it.

## Adding a picture

Name it with a number, as you do now, and save it in the pictures folder:

- `28 Zirconia - The Market.png` goes on Zirconia's page.
- `28 The Market.png` inside the `Zirconia` folder does the same. The folder wins if the two disagree.
- `28 The Market.png` with no suburb goes on "Around the lake".

Then press "Look for new pictures and rebuild" in the studio, or run `python3 site/nevermere.py build`. You can move or rename a numbered picture later; pages that use it still find it by its number. Pictures without a number, or in any other folder (Melancholia, Under Nevermere), stay off the site until a page names them.

To make a picture somewhere visitors can stand, click it in the studio under "Not in the walk yet". It starts as a draft.

## What stops a build

- Words marked as Clay's that are not in the manuscript.
- A word from `content/keep-off.json`, the list of names that give the story away.
- A picture that is gone, or a link that goes nowhere.

The last good site stays in place until everything is fixed.

## Where things are

| | |
|---|---|
| `content/settings.json` | where the pictures and the manuscript are on this computer |
| `content/home.json`, `suburbs.json`, `people.json`, `book.json` | the words on each page |
| `content/walk/` | one file for each place you can stand |
| `content/walk.json` | their order along the bottom |
| `theme/` | how it looks and moves |
| `out/site` | the finished site, ready to put on any web host |
| `out/Nevermere.html` | the whole site in one file (`python3 site/nevermere.py preview`) |

Needs Python 3 and Pillow.
