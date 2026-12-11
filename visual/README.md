# visual/ — the look of Nevermere

Chazz, 2026-12-10: *"Everything should feel very 1880-1890s Gilded Age with a mix of Roaring Twenties."* Then: *"Yes,
let's add a visual structure."* This folder is that structure. It is a visual bible alongside `bible/` (facts) and
`voice/` (prose): what things look like, where the look comes from, and what is still unruled.

- `register.md` — the visual register as canon: the two eras and how they layer; architecture by building type;
  materials and palette; light and weather across the 22 days; boats; costume by group; signage and lettering;
  interiors. Summarised in `bible/world.md § Visual register`.
- `places/` — one sheet per place: **Canon** (facts with `file:line`), **Look** (the register applied), **Choices**
  (what the sheet decides that no page says, each reversible), **Open** (what only Chazz can rule). `_index.md` lists
  every named place and whether its sheet exists.
- `characters/_index.md` — every canon fact about how a person looks, with cites, and the gaps.
- `boats.md`, `costume.md` — cross-cutting sheets.
- `prompts/` — image-AI prompts. Every prompt starts with `prompts/STYLE.md` and is built from its place sheet.

Rules: a sheet never invents a fact that `bible/` or `characters/` could hold without marking it a Choice; a Choice
that Chazz confirms moves into `bible/` and becomes Canon; the register is canon now and governs every description of
a place in any book from here on.
