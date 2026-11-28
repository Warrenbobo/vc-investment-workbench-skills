# Example template

`visual_design_template.example.html` demonstrates:

- a 1920×1080 (16:9) logical canvas;
- two archetypes, each declaring at least two source occurrences;
- a neutral `[LOGO]` slot;
- recurring decorative asset usage independent of archetype geometry;
- one main HTML document with inline CSS and local relative-path SVG assets.

The sample is illustrative and is not a claim that these archetypes were extracted from a real source deck.

`zero_archetype_example.html` demonstrates a valid zero-archetype outcome. The validator accepts it because the page explicitly declares `zero_qualifying_archetypes`; the recurrence threshold must never be weakened to force an archetype.
