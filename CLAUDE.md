# Nevermere — Project Instructions

This is a fiction project, not a codebase. You are helping write a novel set in
a fictional Southern American canal city in December 2002.

## What this repo is

- `bible/` — the world's facts. Setting, factions, mythology, objects.
- `characters/` — one file per character. The personality, voice, and quirks
  here are canon. Don't change established traits without asking.
- `plot/` — the story structure, broken into three parts and dated chapters.
  Use these as the authoritative outline when drafting scenes.
- `manuscript/` — the actual prose of the book, organized by part. New scene
  files go here.
- `notes/` — style guide, open questions, known inconsistencies to resolve.

## Naming convention (IMPORTANT)

The project is called **Nevermere**. The place inside the story is called
**Laymeer**. These are different — Nevermere is the working title of the book;
Laymeer is the city the characters live in. Earlier draft material sometimes
used "Nevermeer" interchangeably with "Laymeer" — that was a slip. In the
manuscript, use **Laymeer** for the city and the river. Use **Nevermere** only
when referring to the book itself or in metadata.

## Point of view

The story is told as **Clay Brun's journal entries**. His journal is named
"Brother Joel." First-person, past tense, intimate, observational. Clay is
seventeen, intellectual but rebellious, often lost and searching. He has a
habit of sniffing things — small, in-character beat to keep alive in prose.

## Tone and setting baseline

- **Time:** December 2002. No smartphones. Period-appropriate music, clothes,
  references.
- **Place:** Laymeer is built on lakes and canals — no cars, only boats, often
  highly advanced ones. Set high in the mountains, ending at a waterfall.
- **Vibe:** A picturesque idyllic surface with deep secrecy underneath. Old
  southern wealth, ancient families, secret societies. Police-less by design.
  High-school football, parties, romances on top; murder spree, time travel,
  prophecy underneath.
- The mundane and the mythic share scenes. A character can smoke on a dock
  and discuss a five-thousand-year-old conspiracy in the same paragraph.

## Hard rules when drafting

1. **Don't invent canon.** If you need a fact about a character, place, or
   faction, check `bible/` and `characters/` first. If it isn't there, ask
   — don't make it up.
2. **Preserve voice quirks.** Clay sniffs. Ron wears earphones with no music.
   Kennedy chews her hair when daydreaming. Rachel sleepwalks. Fake loses
   things and stands too close. These should appear naturally, not as
   checkboxes.
3. **No anachronisms.** It's 2002. No iPhones, no TikTok, no post-2002 slang.
4. **Don't soften the southern-gothic edge** with generic YA voice. The world
   has menace under the prettiness. Murders happen.
5. **Keep names consistent.** Spell-check against `characters/` before
   committing.

## Workflow expectations

- When asked to draft a chapter, read the relevant `plot/part-N-*.md` file
  first, then the character files for anyone in the scene, then write.
- New scenes go in `manuscript/part-N-*/` with filenames like
  `01-dec-01-initiation.md`. Keep them in chronological order via the prefix.
- When the user makes a canon decision in conversation (e.g., "Lamar's eyes
  are green"), update the relevant `characters/` or `bible/` file so it
  sticks for future sessions.
- Open questions and unresolved inconsistencies live in `notes/`. If you
  spot a new contradiction, add it there rather than silently picking one.

## What NOT to do

- Don't restructure the project layout without being asked.
- Don't rewrite passages the user has already approved unless asked.
- Don't add modern political commentary or contemporary references.
- Don't use em dashes if the user later sets that as a style rule (see
  `notes/style-guide.md` — currently a template for the user to fill in).
