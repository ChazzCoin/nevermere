# Shared style block for every Nevermere image prompt (bible/world.md § Visual register)

Visual register: American Gilded Age, the 1880s, gaslit. Every structure is old stone: rough-cut granite, brownstone,
ashlar and fieldstone, slate roofs, stone quays and stone docks on granite pilings, iron mooring rings; Richardsonian
Romanesque arches and towers; no wood siding, no shingle, no brick walls, no glass, no concrete, nothing that looks
built after 1890. All light is fire: gas street lamps and carriage lamps with a visible live flame, oil lanterns on
docks and at the bows of boats, candle and gaslight glowing in windows, braziers and open fire pits. No electric
light anywhere, no bulbs, no running lights, no neon. Every boat is classic wood: rustic brown varnished or weathered
timber, lapstrake skiffs and rowboats, long covered wooden launches with a lantern at the bow, or Venetian craft,
gondola-like sandoli and covered water taxis; no chrome, no fibreglass, no white hulls, no visible modern motors. The boats are where the city hides its technology: they settle into the water with lit cabins below the surface, run silent, leave the water flat; below the waterline the hull is black glass; a thin brass seam runs the gunwale; nothing modern ever shows. The
people are December 2002, muted: wool coats, scarves, boots, a letter jacket, nothing bright. Palette: grey stone,
dark wood, snow, fog, black water, and the warm orange of flame as the only colour. Photorealistic, medium-format
film, natural and fire light only, slight haze, overcast or dusk or night.

Avoid (all prompts): electric light, light bulbs, neon, chrome, fibreglass, white boats, modern outboards, wood
siding, shingle, brick walls, glass, concrete, cars, roads, parking, power lines, palm trees, bright sun, tourists,
phones, legible lettering unless the prompt gives the exact words. The great wall, where it shows, is a plain
unbroken wall of grey ashlar, flat-topped, with no towers, battlements, gates, windows or ornament; it rises and runs
out of frame into fog.

## Learned from the first renders (gpt-image-2.6, 2026-12-13)
- **Lettering:** the model invents names on any sign it is allowed to draw ("Lakeview High School", "Walden Boathouse",
  "Sloughside Cafe"). Every prompt now either gives the exact text (LAUREL PARK HIGH SCHOOL 1914; CAFE MONDAMIN) or
  says *no legible lettering anywhere*.
- **The wall:** asked for "an enormous ancient stone wall" the model draws a castle: towers, battlements, a gate. Add to
  every prompt that shows it: *a plain unbroken wall of grey ashlar, flat-topped, no towers, no battlements, no gate,
  no windows, no ornament of any kind; it simply rises and runs out of frame into fog.*
- **Boats (superseded 2026-12-13):** mahogany-and-chrome runabouts read as 1920s; Chazz ruled rustic brown wood or Venetian. The old note: the dinghy comes out right when called "a plain, worn, flat
  wooden rowboat with a small outboard".
- Pipeline: `files/render-image.py <prompt.md> <out.png>` in the crew folder (model gpt-image-2.6-sunburst, 1536x1024,
  quality high, ~1,400 image tokens a picture); key from `galt vault env OPENAI_API_KEY`.

- **Second ruling (2026-12-13), after the first four:** Chazz: more 1880s, all light gas and fire, all structures old
  stone, all boats rustic wood or Venetian. The first renders had electric-looking lamps, a shingle house, chrome
  runabouts. The style block above is the corrected one; the four prompts were rebuilt on it.

- **Prompt file format (2026-12-19):** `tools/media/render-image.py` reads the text after the first blank line that follows `## Main prompt`. A prompt file with no blank line under that heading sends only the next paragraph (the Avoid list). Always leave a blank line under `## Main prompt`.
