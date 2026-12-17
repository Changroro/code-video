# Style: shape morph (3D)

A single glossy form flows from one shape into the next without a cut. Each shape stands for one idea in the story. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/morph.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | One object on screen from start to end |
| 2 | It changes shape smoothly and holds each shape for a beat before moving on |
| 3 | A pearly, slightly iridescent surface in one colour |
| 4 | A soft gradient background and a soft shadow below |
| 5 | A caption under the form names the current idea and changes with the shape |
| 6 | The form turns slowly the whole time |
| 7 | Ending: the form settles into the simplest shape and the wordmark replaces the caption |

## Look
- **Palette**: background `#f7efe9` to `#e3e7f8`, form `#7d5cff` or the brand accent, ink `#1d1b26`.
- **Fonts**: Source Serif 4 italic for captions. Korean: Nanum Myeongjo.
- **How**: keep a unit direction for every vertex and recompute positions each frame (for example a superellipsoid whose exponent moves 2, 9, 1 for ball, cube, octahedron), then `computeVertexNormals()`; or morph targets with influences set from `t`.
- **Not this look**: cross-fading between two meshes, cuts, several objects, shapes that pass without a hold.
