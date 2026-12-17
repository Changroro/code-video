# Style: point cloud (3D)

Everything is made of tens of thousands of glowing points on black. The points fly in from a scattered cloud and settle on the surfaces of the forms. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/pointcloud.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | No solid surfaces: only points, placed on the surfaces of the shapes |
| 2 | Near-black background; points add up where they overlap, so dense areas glow |
| 3 | One colour per form; the ground is a dim disc of points |
| 4 | A scene begins as a scattered cloud that gathers into the forms, and ends by scattering again |
| 5 | A slow orbit, so depth reads through parallax |
| 6 | White mono type |
| 7 | Ending: the points gather into the wordmark |

## Look
- **Palette**: background `#06070b`, dim `#3b5a7a`, `#8fd3ff`, white, `#ff8a4c`, `#6ff0d0`.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: sample the meshes once in `setup` with `MeshSurfaceSampler` and `setRandomGenerator(seeded)`; one `Points` object with a `from` attribute and a uniform that mixes scatter to place in the vertex shader; additive blending, `depthWrite: false`, point size divided by depth.
- **Not this look**: lines between points, solid meshes, a lit floor, a light background.
