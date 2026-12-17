# Style: retro low-res 3D

Early console 3D: a tiny picture scaled up with hard pixels, few colours with dither patterns, faceted models whose edges wobble as they move, and a pixel-font HUD. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/retro3d.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Rendered at 320×180 and scaled up six times with no smoothing |
| 2 | Colours cut to a few levels per channel, with a visible ordered-dither pattern |
| 3 | Low-poly flat-shaded models; vertices snap to a coarse grid, so edges jitter in motion |
| 4 | A checkerboard floor fading into coloured fog |
| 5 | A HUD in a pixel font: stage, score, and counters that carry the story's numbers |
| 6 | Constant motion: spinning pickups and an orbiting camera |
| 7 | Ending: a title screen with the wordmark and PRESS START |

## Look
- **Palette**: fog `#1a1440`, floor `#2b2170` and `#3a2e94`, teal `#28c2c9`, red `#ff6a5c`, yellow `#ffd04d`, white.
- **Fonts**: Press Start 2P. Korean: Galmuri11.
- **How**: `setViewport(0, 0, 320, 180)`, copy that corner to a small canvas, quantise it with a 4×4 Bayer matrix, and scale up with `imageSmoothingEnabled = false`; snap vertices with one line added after `project_vertex` in `onBeforeCompile`.
- **Not this look**: smooth shading, smoothed upscaling, HD textures, a named console's logo or characters.
