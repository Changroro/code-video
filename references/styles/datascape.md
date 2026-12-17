# Style: data sculpture (3D)

Numbers become a landscape: a field of bars rises out of a dark grid, coloured by height, and the peak gets a label. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/datascape.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | A grid of bars, or a surface, whose heights are the data |
| 2 | Colour follows height: deep blue low, cyan in the middle, a warm accent only at the top |
| 3 | A dark navy ground with a fine grid, fading into fog |
| 4 | Bars rise in a wave that spreads from the highest point |
| 5 | A callout follows the peak and counts up to its value |
| 6 | A slow orbit |
| 7 | Every height is a real, sourced number |
| 8 | Ending: the field sinks back except the peak, beside the wordmark |

## Look
- **Palette**: background `#0a0f1f`, grid `#1d2b66`, `#2643a8`, `#42d6ff`, `#ffb44a`, type white.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding.
- **How**: an `InstancedMesh` of unit boxes with their base at 0, `instanceColor` by height, `scale.y` from `t`.
- **Not this look**: invented numbers, rainbow colour maps, bars with no ground grid, pie charts.
