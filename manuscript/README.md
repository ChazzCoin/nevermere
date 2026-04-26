# manuscript/

The actual prose lives here. Empty for now.

## How to add a chapter

Pick the part folder (`part-1-whos-the-girl/`, `part-2-…/`, `part-3-…/`)
and add a markdown file. Use this filename pattern:

```
NN-mon-DD-short-title.md
```

Where `NN` is a zero-padded sequence number within the part. Example:

```
manuscript/part-1-whos-the-girl/01-dec-01-initiation.md
manuscript/part-1-whos-the-girl/02-dec-02-oh-hark.md
manuscript/part-1-whos-the-girl/03-dec-03-deep-and-intimate.md
```

That keeps chapters in order alphabetically and tells you the in-world
date at a glance.

## What goes inside

Whatever the style guide says. As a rough default until that's pinned
down:

```markdown
# Sunday, December 1, 2002

[Prose here. First-person Clay. Journal voice.]
```

## How to ask Claude Code to draft one

```
Draft chapter 01-dec-01-initiation.md based on plot/part-1-whos-the-girl.md
section "Sunday, December 1, 2002." Use the character files for everyone
on screen. ~3000 words.
```

Or shorter once you've done it a few times:

```
Draft Sunday Dec 1.
```

Claude will read `CLAUDE.md`, the relevant plot file, and any character
files for people in the scene before writing.
