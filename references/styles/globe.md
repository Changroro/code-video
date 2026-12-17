# Style: globe routes (3D)

A dark globe made of dots with a blue rim of atmosphere. Bright arcs draw themselves from point to point as the globe turns. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/globe.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | The globe is a sphere of small dots, brighter on land; no photo texture |
| 2 | A thin blue glow around the rim |
| 3 | Routes are arcs lifted off the surface that draw from start to end with a bright head |
| 4 | Small white markers at both ends, and a label that follows one marker |
| 5 | The globe turns slowly; routes on the far side are hidden |
| 6 | Dark navy space behind |
| 7 | Ending: the globe moves to one side and the wordmark takes the other |

## Look
- **Palette**: space `#050a18`, dots `#22406f` and `#7fb4ff`, arcs `#ffb84d`, markers white.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: dots on a Fibonacci lattice as an `InstancedMesh` of small discs facing outward, over a dark inner sphere; arcs as `TubeGeometry` revealed with `setDrawRange`. Land and city positions need a data file found in the research step; without one, keep the dots uniform.
- **Not this look**: a satellite photo texture, a flat map, routes drawn straight through the globe, coastlines or cities placed from memory.
