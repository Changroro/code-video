# Style: low-poly (3D)

Shapes built from a few flat faces, each face one flat tone, in a soft pastel world. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/lowpoly.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Every object has few faces and every face is flat: no smooth gradient runs across a surface |
| 2 | Round things are visibly faceted: a ball is an icosahedron, a cylinder has six to eight sides |
| 3 | Four or five pastel colours on a tinted sky background |
| 4 | One sun and a crisp-edged shadow on the ground |
| 5 | Objects pop in with a small overshoot, then hop or turn; the camera orbits slowly |
| 6 | 2D labels in a rounded sans |
| 7 | Ending: the objects gather around the wordmark |

## Look
- **Palette**: sky `#bfe3e0`, ground `#f2e9d0`, navy `#33475b`, cream `#fff6e5`, coral `#ff7a59`, teal `#5cb8a7`.
- **Fonts**: Manrope or DM Sans. Korean: Pretendard.
- **How**: `flatShading: true`, low segment counts, `roughness: 1`.
- **Not this look**: smooth shading, textures, gloss, outlines, more than five colours.
