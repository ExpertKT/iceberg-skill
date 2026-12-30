# Game / 3D / Real-Time Engine Blind-Spot Lens

Consult this addendum alongside `SKILL.md` when auditing a game, 3D scene, shader pipeline, or real-time engine project.

- **Format, space & visual alignment**: coordinate handedness, normal-map channel/color-space (`Linear` vs `sRGB`, `+Y` vs `-Y`), non-integer pixel scaling (mixels), `flip_h` normal inversion, post-process/UI layer contamination, texel-density mismatch between 2D sprites and 3D geometry.
- **Dynamic vs. static gaps**: camera motion shimmer (pixel swimming), physics vs. render refresh-rate stutter, slope/stair footing on wide stances, shader compile hitch, runtime VRAM/shadow-caster explosion as scenes scale.
- **Asset & input pipeline fragility**: brittle string matching on re-import, uncleaned AI/external assets (origin offset, unit scale, baked lighting, excess tris), raw keycodes bypassing input maps, missing automated grounding/budget assertions.
- **Readability & pacing**: combat telegraphs surviving dark lighting/desaturating post-process, honest affordances (no fake climbable ledges), boss/landmark reveal pacing.
