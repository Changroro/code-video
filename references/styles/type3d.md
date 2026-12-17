# Style: 3D kinetic type

Huge extruded letters are the whole scene: they swing up, ripple, and throw long shadows while a low camera sweeps past. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/type3d.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Words as thick extruded letters; the front face is one colour and the sides another |
| 2 | A solid saturated background; the ground shadow is a darker tone of it |
| 3 | Letters enter one at a time: swinging up from lying flat, dropping, or flipping |
| 4 | A low, wide camera that travels along the word |
| 5 | One word or short phrase per scene; the scene changes by swapping the word |
| 6 | No objects other than letters |
| 7 | Ending: the product name as the last word, held still |

## Look
- **Palette**: background `#2a3bff`, faces white, sides `#ff5a36`.
- **Fonts**: Poppins Bold or Anton for the 3D letters. Korean: Black Han Sans.
- **How**: `TextGeometry` with a material array `[face, sides]`; translate each letter so it pivots on its base.
- **Not this look**: thin fonts, more than three colours, long sentences, letters without depth, textures.
