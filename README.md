# Nevermere

A novel project. Working title: *Nevermere*. In-world setting: **Nevermere**.

## Quick orientation

- Clay Brun, 17, royal, recently orphaned, narrates this in his journal —
  *Brother Joel*.
- December 2002. A canal city in the American South. Seven suburbs.
  No cars. No police. A lot of secrets.
- A murder spree, a 14,000-year-old conspiracy, a girl named Sophie that
  everyone is hunting, and a hidden time machine under the lake.

## Layout

```
nevermere/
├── CLAUDE.md           ← read this if you're Claude Code
├── README.md           ← you are here
├── bible/              ← world facts (premise, setting, factions, lore)
├── characters/         ← one file per character
├── plot/               ← three-act outline, dated chapter beats
├── manuscript/         ← the actual prose, by part
└── notes/              ← style guide, open questions, inconsistencies
```

## Working on this

This repo is set up for use with Claude Code, but it's just markdown — any
editor works. To start a session:

```bash
cd nevermere
claude
```

`CLAUDE.md` will be loaded automatically and Claude will know the conventions.

For typical asks, try things like:

- "Read the plot file for Part I and draft the December 1st dock scene."
- "Check chapter 3 against the character files — is anyone acting off?"
- "What inconsistencies are still open in the notes?"
- "Lamar just got a new trait: she always carries a switchblade.
  Update her character file."

## Status

Foundation laid. No prose written yet. Several inconsistencies in the source
material flagged in `notes/inconsistencies.md` — worth resolving before
drafting begins.
