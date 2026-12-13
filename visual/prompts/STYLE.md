# Shared style block for every Nevermere image prompt (bible/world.md § Visual register)

Visual register: American Gilded Age, 1880s to 1890s, layered with the Roaring Twenties. Architecture of the founding
decades: Richardsonian Romanesque granite and brownstone, Queen Anne and Shingle-style lake houses with turrets, deep
porches and copper gutters gone green, cast-iron railings, carriage lamps converted to electric, mahogany and brass
everywhere. Over it, the 1920s: Art Deco bronze doors and lettering, a jazz-age boathouse or two, long varnished
mahogany runabouts and launches with chrome and burgundy leather, dinner-jacket formality. No glass towers, no
mid-century, no 1970s to 1990s construction anywhere; the only modern things are the few people and what they carry,
period-correct to 2002. Old money that has not rebuilt anything since 1929.

Avoid (all prompts): cars, roads, parking, power lines, neon, modern glass or concrete, anything built after 1929
except boats, palm trees, bright sun, tourists, phones.

## Learned from the first renders (gpt-image-2.6, 2026-12-13)
- **Lettering:** the model invents names on any sign it is allowed to draw ("Lakeview High School", "Walden Boathouse",
  "Sloughside Cafe"). Every prompt now either gives the exact text (LAUREL PARK HIGH SCHOOL 1914; CAFE MONDAMIN) or
  says *no legible lettering anywhere*.
- **The wall:** asked for "an enormous ancient stone wall" the model draws a castle: towers, battlements, a gate. Add to
  every prompt that shows it: *a plain unbroken wall of grey ashlar, flat-topped, no towers, no battlements, no gate,
  no windows, no ornament of any kind; it simply rises and runs out of frame into fog.*
- **Boats:** the mahogany-and-brass styling lands well; the dinghy comes out right when called "a plain, worn, flat
  wooden rowboat with a small outboard".
- Pipeline: `files/render-image.py <prompt.md> <out.png>` in the crew folder (model gpt-image-2.6-sunburst, 1536x1024,
  quality high, ~1,400 image tokens a picture); key from `galt vault env OPENAI_API_KEY`.

