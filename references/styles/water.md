# Style: water surface (3D)

Words and marks lie under a sheet of water drawn by a fragment shader. The surface bends the letters, drops send rings across them, and light gathers into caustics. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/water.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Water over the whole frame for the whole video, above a deep teal field that is lighter in the middle |
| 2 | The content is drawn in 2D below the surface (large serif words, big numbers, simple marks, an accent underline) and seen through the refraction |
| 3 | A drop lands on each story beat and sends rings that spread and fade; it lands on the thing the beat is about |
| 4 | Soft caustic light where the surface focuses, and small bright glints on the ring crests |
| 5 | Between beats a larger wave crosses the frame, and the content underneath changes while it is too bent to read |
| 6 | Small mono tags sit above the water and are not bent |
| 7 | Ending: the water goes almost still and the wordmark reads clean |

## Look
- **Palette**: deep teal `#12515f` to `#051d25`, type `#f4f2ee`, caustics a pale cyan, plus the brand accent for one underline or mark.
- **Fonts**: Source Serif 4 at a heavy weight for the words under water, IBM Plex Mono for tags. Korean: Nanum Myeongjo and NanumGothicCoding.
- **Surface**: a height field that is a function of time (a few slow waves plus the drops); while a line is held, the bend stays small enough to read it.
- **Not this look**: text that never settles, hard-edged rings, a flat blue gradient with a wobble filter, bubbles, fish, a 3D ocean with a horizon.
