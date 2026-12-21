# Nevermere — Project Instructions

This is a fiction project, not a codebase. You are helping develop a TV
show set in a fictional Southern American canal city in December 2002.

The show is intended as 3 seasons × 7 episodes = 21 episodes total.
Each episode covers one day of the story (Sun Dec 1 → Sun Dec 22,
2002). The final episode of Season 3 covers two days (Sat Dec 21 + Sun
Dec 22) — the closing dock scene caps the finale.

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

- **Series title:** **Nevermere**. The whole work — three books / three
  seasons.
- **Season 1 / Book 1 title:** **Stone of Melancholia**. Subtitle / Part I
  framing: *Who's the Girl?* The "Stone of Melancholia" is the megalithic
  stone that forms the giant wall around Laurel Park — a stone whose
  origin is itself a mystery, said to come from a place called
  Melancholia. The Season 1 title points at the wall, the village
  (Melancholia Village), and Sophie's hidden fortress.
- **Books 2, 3, 4 titles (Chazz, 2026-12-21):** **Stone of Entropy**, **Stone
  of Silence**, **Stone of the Eternal**. Every volume of the main story
  (Clay and the 2002 events) is "Stone of"; earlier material said *The
  Book of Entropy / Silence / the Eternal*. **The Fairway** keeps its name.
  Whether the in-world names of the written accounts (the shelf in
  p3/31) follow the published titles is open: see `notes/inconsistencies.md`.
- **City inside the story:** **Nevermere**. Used for both the city and the
  river. Earlier draft material used "Nevermeer" — slip; drop it.
- **Format:** **TV show.** 3 seasons. **7 episodes per season.** Each
  episode covers one in-story day. Total: **21 episodes.** The full
  story runs Sun Dec 1 → Sun Dec 22, 2002 (22 days). The final episode
  (Season 3, Episode 7) covers **both Sat Dec 21 (Park Walk) and Sun
  Dec 22 (the closing dock scene)** — the closing dock is the final
  act of the season finale.

## Point of view

The story is told **literally as Clay Brun's journal**. The reader /
viewer is reading *Brother Joel* — Clay's actual journal — front to
back. Every episode/chapter is a journal entry. Clay writes the
entries **retroactively from November 2003**, looking back at
December 2002.

### Brother Joel is the audience

Clay addresses the journal directly. **"Brother Joel" is us — the
reader, the viewer — and at the same time something larger.** Almost
like he's speaking to God. Confessional / prayer-adjacent register,
not aggressive second-person.

This means Clay says **"you"** in the prose, and the "you" is
Brother Joel = the audience = a near-divine listener. Examples:

- *"You wouldn't believe what Lamar did, Joel."*
- *"I have to tell you about the night we jumped."*
- *"You know how it gets out here in December."*

The audience should feel **acknowledged** by the prose. Like he's
writing to his closest brother who somehow already knows. Reverent
without being precious. Intimate without performing.

### What this means for drafting

- First-person, past tense. **Direct address to "you" / "Joel"
  encouraged** — sparingly, naturally, never as a tic.
- He has time to reconstruct scenes with detail.
- He can hint forward ("I should have seen it then," "the last time
  I'd ever see her smile that way") because he's writing after the
  fact.
- He cannot show what he didn't see. Lamar / Hark / Sophie negative
  space is the asset (see `bible/macro.md`).
- The "Joel = us = God" register lets him be honest in a way he
  wouldn't be with another character — he confesses on the page.

Clay is seventeen, intellectual but rebellious, often lost and
searching. He has a habit of sniffing things — small, in-character
beat to keep alive in prose.

## Tone and setting baseline

- **Time:** December 2002. No smartphones. Period-appropriate music, clothes,
  references.
- **Place:** Nevermere is built on lakes and canals — no cars, only boats, often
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

## Locked voice and book plan (2026-12-10)

- **Clay's narration rules are locked:** `voice/narration-rules.md`. Every
  Book 1 revision pass applies them. Benchmarks: Ep 1 scene 1 and Ep 2 as
  revised. Changing the rules is a canon change: ask.
- **Book 1 rough draft is frozen** at git tag `rough-draft-v1` (all 21
  episodes). Revisions from here are voice passes, not restructures.
- **Book order:** Book 1 Clay (*Stone of Melancholia*, *The Book of
  Coherence*); **Book 2 Lamar** (*The Book of Entropy*): same Dec 1–22
  timeline from Lamar's side, a love letter to Clay (who thinks she is
  dead) turned confession, skipping around, not a day-by-day journal; the
  other side of Clay's view, with the ETA's inner workings; she calls
  herself Mar or Marmar because Clay did; from the staged death on she
  is Hark's right hand. **Book 3 Sophie** (*The Book of Silence*): the
  deeper backstory of Nevermere, a girl's search for the boy who would
  protect her; voice `voice/sophie-voice.md`; structure `plot/book-3-silence/`;
  chapters in `manuscript/book-3-silence/`; the five reveal-cadence rules of
  `bible/melancholia.md` bind it. Hark's volume later, possibly. Book 2 structure: `plot/book-2-entropy/`.
  Lamar's voice: `voice/lamar-voice.md`. Book 2 chapters go in
  `manuscript/book-2-entropy/`. Book 2 may not contradict a Book 1 page.
- **Audiobook narrator (Clay):** OpenAI `gpt-audio-1.5`, voice `ash`, read
  verbatim. Pipeline in the crew folder's `files/render-audio.py`.

## What NOT to do

- Don't restructure the project layout without being asked.
- Don't rewrite passages the user has already approved unless asked.
- Don't add modern political commentary or contemporary references.
- Don't use em dashes if the user later sets that as a style rule (see
  `notes/style-guide.md` — currently a template for the user to fill in).
