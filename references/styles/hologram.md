# Style: hologram (3D)

A projection of light: see-through blue forms with bright rims and moving scanlines, floating over an emitter ring in the dark. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/hologram.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Forms are transparent; only their rims are bright, brighter where the surface turns away from the viewer |
| 2 | Fine horizontal scanlines drift up through the forms, and a bright sweep line passes now and then |
| 3 | One hue: cyan-blue on near-black |
| 4 | An emitter ring on a dark base, with a faint cone of light up to the forms |
| 5 | A small flicker in brightness, and now and then a thin band slips sideways for a frame |
| 6 | The forms turn slowly as one group |
| 7 | Ending: the projection collapses into the wordmark and the emitter dims |

## Look
- **Palette**: background `#03060c`, cyan `#59e6ff`, deep blue `#1ab8ff`, base `#0d1420`.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: a `ShaderMaterial`, additive, double-sided, `depthWrite: false`; alpha is `pow(1 - abs(dot(normal, view)), 2)` times a sine of world height; the flicker comes from a hash of the frame number; bloom by drawing the frame again blurred with `lighter`.
- **Not this look**: solid surfaces, a second hue, glitch heavy enough to hide the forms, light backgrounds.
