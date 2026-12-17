# Style: raymarched fractal (3D)

An endless self-repeating structure computed by one fragment shader. The camera drifts toward it and new detail keeps arriving. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/fractal.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | One mathematical object fills the frame; there are no modelled meshes |
| 2 | Detail repeats at every scale; the camera pushes in slowly so there is always more to see |
| 3 | Two colours mapped by depth or by distance from the centre, on a dark gradient |
| 4 | Light from one side, and darkness in the hollows |
| 5 | No cuts: one continuous drift with a slow rotation |
| 6 | Type is 2D on top, small and mono |
| 7 | Ending: the drift stops on a symmetrical view and the wordmark appears in the centre |

## Look
- **Palette**: background `#0a0d1a` to `#2b1c38`, warm `#ffa852`, cool `#4d99ff`.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: a full-screen quad whose shader marches a distance estimator (a Menger sponge, a Mandelbulb, a folded box) for about 70 steps and darkens by step count; render at half size with `renderer.setViewport(0, 0, W / 2, H / 2)`, fill the 2D canvas, then scale that corner up with `drawImage`.
- **Not this look**: fast spinning, more than two hues, flat colour with no depth cue, strobing.
