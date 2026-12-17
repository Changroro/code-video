# Style: glass and chrome (3D)

Clear glass, one tinted glass, and mirror chrome on a soft pastel gradient: the look of a premium product render. The glass bends whatever is behind it and the chrome reflects a bright studio. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/glass.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Three materials only: clear glass, one tinted glass in the brand accent, and polished or brushed chrome |
| 2 | A two-colour pastel gradient background that the glass refracts and the chrome reflects |
| 3 | Thick, rounded forms; their edges catch a thin rainbow fringe |
| 4 | A pale glossy floor or plinth with soft contact shadows |
| 5 | Slow motion only: gentle turns, floats, and a slow orbit, so reflections slide across the surfaces |
| 6 | 2D type in near-black sits on the gradient, never on top of the glass |
| 7 | Ending: the wordmark with one glass object beside it |

## Look
- **Palette**: gradient `#c3d3f2` to `#f5d3c4`, floor `#dfe4ef`, chrome white, tint = the brand accent, ink `#1d1b26`.
- **Fonts**: Geist or Inter. Korean: Pretendard.
- **How**: `MeshPhysicalMaterial` with `transmission: 1`, `roughness` near .03, `thickness` about 1, `ior` 1.5 and a little `dispersion`; tint glass with `attenuationColor`, not `color`; `scene.environment` from `RoomEnvironment` through `PMREMGenerator`; ACES tone mapping. A frame costs about five times a matte scene.
- **Not this look**: opaque coloured plastic, dark backgrounds, more than one tint, a floor that blows out to white, fast spins.
