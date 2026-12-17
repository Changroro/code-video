# Style: neon wireframe (3D)

Forms drawn only by their edges in glowing coloured lines, over a dark grid floor that slides toward the viewer. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/wireframe.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Only edges are drawn; faces are black and hide the lines behind them |
| 2 | Low-poly forms, so the edges make a cage that reads at a glance |
| 3 | One line colour per form, from a set of four neon colours, with a soft bloom |
| 4 | A dark blue grid floor out to the horizon, sliding slowly |
| 5 | Forms turn steadily; the camera orbits a little |
| 6 | White mono type with the same glow |
| 7 | Ending: the wordmark drawn as an outlined sign |

## Look
- **Palette**: background `#04050a`, grid `#1d2b6b`, blue `#2b5cff`, cyan `#33e1ff`, pink `#ff3fa4`, lime `#9dff5c`, white.
- **Fonts**: IBM Plex Mono; Tilt Neon for a title. Korean: NanumGothicCoding.
- **How**: `EdgesGeometry` into `LineSegmentsGeometry` into `LineSegments2` with `LineMaterial` (`linewidth` 3), because plain GL lines are one pixel wide; a black `MeshBasicMaterial` copy with `polygonOffset` hides the back lines; bloom is the WebGL canvas drawn again in 2D with `ctx.filter = 'blur()'` and `globalCompositeOperation = 'lighter'`.
- **Not this look**: filled or shaded faces, see-through cages, light backgrounds, more than four line colours.
