# Style: cel-shaded (3D)

3D that looks like a cartoon cel: flat colour in two or three hard steps of shade, a black outline around every form, and bouncy motion. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/toon.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Shade falls in two or three hard steps, never a gradient |
| 2 | A black outline of even width around every form |
| 3 | A bright flat palette on a warm solid background |
| 4 | Squash and stretch: forms stretch as they jump and flatten as they land |
| 5 | Flat shadow shapes on the ground |
| 6 | Bold rounded type in solid ink |
| 7 | Ending: the forms bounce into a row over the wordmark |

## Look
- **Palette**: background `#ffe9a8`, floor `#fffaf0`, navy `#3a4275`, white, red `#ff5d5d`, mint `#3ec1a4`, ink `#1d1b26`.
- **Fonts**: Poppins Bold or Bangers. Korean: Black Han Sans.
- **How**: `MeshToonMaterial` with a three-texel `gradientMap` (`NearestFilter`); the outline is a copy of the mesh pushed out along smooth normals and drawn `BackSide` in flat ink.
- **Not this look**: soft gradients, reflections, thin grey outlines, realistic textures.
