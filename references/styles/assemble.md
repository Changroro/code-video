# Style: self-assembly (3D)

Scattered pieces fly in from all sides, stop tumbling, and lock together into one object. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/assemble.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | It starts with the pieces scattered and tumbling in space |
| 2 | Each piece travels on its own arc to its place and stops turning as it arrives; pieces arrive as a wave, not all at once |
| 3 | When the last piece lands, the remaining gaps close in one beat |
| 4 | The finished object turns once so the result can be seen |
| 5 | Pieces share one shape and take their colour from their place: a two-colour gradient runs through the object |
| 6 | A light neutral background and a soft shadow |
| 7 | Ending: the finished object shrinks to sit beside the wordmark |

## Look
- **Palette**: background `#eef0f4`, gradient from `#4b4be0` to `#ff6a4d`, ink `#1d1b26`.
- **Fonts**: Geist or Manrope. Korean: Pretendard.
- **How**: one `InstancedMesh`; each piece gets a seeded start position and rotation in `setup`; mix start to end from `t` with a delay per piece.
- **Not this look**: pieces fading in where they belong, everything landing at once, a simulation that steps from the previous frame, an explosion at the end.
