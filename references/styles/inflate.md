# Style: inflated (3D)

Letters and shapes blown up like vinyl balloons: fat rounded edges, glossy candy colours, soft bounces. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/inflate.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Every form looks filled with air: thick, with fully rounded edges and no flat face left |
| 2 | Glossy vinyl in candy colours with a sharp highlight |
| 3 | Words are the heroes: big inflated letters, one colour each |
| 4 | Forms pump up from flat, then breathe with a slow swell |
| 5 | Small pills and balls float around the letters |
| 6 | A pastel gradient background and a soft shadow underneath |
| 7 | Ending: the product name inflates as the last word |

## Look
- **Palette**: background `#ffe1ef` to `#dfe6ff`, pink `#ff5fa2`, yellow `#ffc93c`, blue `#4cc3ff`, green `#6fdc8c`.
- **Fonts**: Poppins Bold for the 3D letters. Korean: Black Han Sans.
- **How**: `TextGeometry` with a deep bevel (`bevelThickness` about .3, `bevelSize` about .17, 12 segments); `MeshPhysicalMaterial` with `roughness` .16 and `clearcoat: 1`.
- **Not this look**: sharp edges, matte surfaces, thin letters, dark backgrounds.
