# Style: scale jump (3D)

One unbroken zoom through nested worlds: the dot in the middle of each world turns out to be the next world, many times smaller. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/zoom.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | A continuous zoom at a constant rate: the scale multiplies by the same factor every second |
| 2 | Each level is a complete small world, and its centre holds the next one |
| 3 | Each level has its own pair of colours |
| 4 | A scale readout in the corner (× 8, × 64, and so on) with a progress bar for the current level |
| 5 | The camera keeps a slow turn while it zooms |
| 6 | A clean bright background, flat light, thin ink rings |
| 7 | Ending: the zoom stops on the last level, which holds the wordmark |

## Look
- **Palette**: background `#fbfaf7`, ink `#1d1b26`, pairs `#f4d9cc` and `#e2633e`, `#d5e6f3` and `#2f6fb5`, `#dcefd8` and `#3f9a5a`, `#efe3f6` and `#8a4fc0`.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: nested groups, each scaled by the same factor; camera distance is `d0 * factor ** (-t / T)`; set `camera.near` and `far` from that distance every frame and call `updateProjectionMatrix()`; leave shadow maps off, because their size does not follow the scale.
- **Not this look**: cuts between levels, a zoom that speeds up and slows down, levels that look alike.
