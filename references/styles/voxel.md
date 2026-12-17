# Style: voxel (3D)

A world made of small cubes on one grid, built up cube by cube. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/voxel.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Everything is cubes of one size on one grid; curves are stair-stepped |
| 2 | Each cube is one flat colour, with a slight tone difference from cube to cube |
| 3 | The scene sits on a voxel base, like one tile cut out of a larger world |
| 4 | Cubes drop into place layer by layer from the bottom |
| 5 | A soft sun, a clear shadow, and a slow orbit |
| 6 | Labels in a pixel font |
| 7 | Ending: the last cubes complete the wordmark or logo in voxels |

## Look
- **Palette**: sky `#cfe8f7`, grass `#7cc96b`, orange `#ff7a45`, white `#fbfaf5`, blue `#4a7bd8`, navy `#2c2f48`, yellow `#f3c545`.
- **Fonts**: Press Start 2P. Korean: Galmuri11.
- **How**: one `InstancedMesh` of boxes; fill a shape by testing each grid cell against a formula; set every matrix from `t`.
- **Not this look**: smooth or rounded meshes, cubes of mixed sizes, cubes left rotated, textures.
