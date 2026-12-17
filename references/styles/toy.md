# Style: toy blocks (3D)

Glossy plastic building bricks with round studs that drop and click together on a studded baseplate. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/toy.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Bricks with studs on top, in a few standard sizes, stacked with overlapping joints |
| 2 | Glossy plastic in primary colours: red, blue, yellow, green, white |
| 3 | A pale studded baseplate under everything |
| 4 | Bricks drop from above one at a time and stop dead on the studs below |
| 5 | Bright, even studio light and a soft shadow |
| 6 | Things are built brick by brick; what gets built stands for the idea in the story |
| 7 | Ending: the last brick completes the build and the wordmark appears beside it |

## Look
- **Palette**: background `#eef0f3`, plate `#c9ced6`, red `#e3342f`, blue `#2f6fe3`, yellow `#f6c62d`, green `#2fae5e`, white `#f6f6f2`.
- **Fonts**: Poppins Bold. Korean: Black Han Sans.
- **How**: a brick is a rounded box and its stud cylinders merged with `mergeGeometries` (make both non-indexed first); `MeshPhysicalMaterial` with `clearcoat: 1` and a low environment intensity so the colours stay saturated.
- **Not this look**: a real brand's name on the studs, matte or pastel bricks, bricks left floating at an angle, smooth tops without studs.
