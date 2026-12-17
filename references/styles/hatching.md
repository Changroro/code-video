# Style: pencil hatching (3D)

3D shaded like a pencil drawing: light areas are bare paper, darker areas fill with hatch lines and then cross-hatch, and the lines shift a few times a second like a flipbook. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/hatching.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Tone is drawn with parallel pencil lines; a darker tone adds a second set crossing the first, then a denser third |
| 2 | Lines keep the same width on screen however far away the object is |
| 3 | A wash of light colour under the lines, one colour per form |
| 4 | A dark hand-drawn outline around every form |
| 5 | The whole picture is redrawn about eight times a second: motion steps and the lines jitter |
| 6 | Paper background; shadows are hatched patches on the ground |
| 7 | Ending: the wordmark is written in the same pencil |

## Look
- **Palette**: paper `#f3efe6`, pencil `#2b2a28`, washes `#9fb4d6`, `#f0a58a`, `#a9d3b4`.
- **Fonts**: Caveat. Korean: Gaegu.
- **How**: a `ShaderMaterial` that picks hatch layers from `dot(normal, light)` and draws the lines in `gl_FragCoord` space; round `t` down to 1/8 s for both the motion and the line seed.
- **Not this look**: smooth shading, shadow maps, fluid 30 fps motion, glossy highlights.
