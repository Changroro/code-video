# Style: halftone print (3D)

3D turned into a printed picture: every tone is a round dot on a tilted grid, bigger where darker, in a few flat ink colours on cream paper. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/halftone.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | All shading is dots; there is no continuous tone anywhere |
| 2 | Dots sit on a regular grid tilted about 30°; the size of a dot carries the darkness |
| 3 | A dot takes a flat ink colour from the form under it; white areas are bare paper |
| 4 | Few, bold colours: red, blue, yellow, green on cream |
| 5 | Forms pop and bounce as in a cartoon |
| 6 | Bold comic type in solid black |
| 7 | Ending: the wordmark printed in solid ink over a field of dots |

## Look
- **Palette**: paper `#f6eedb`, red `#ff3b30`, blue `#2740c9`, yellow `#ffd23f`, green `#17b890`, ink `#1d1b26`.
- **Fonts**: Bangers or Anton. Korean: Black Han Sans.
- **How**: render flat toon colours on white, read the frame back at quarter size, and draw one circle per grid cell with its radius from the darkness.
- **Not this look**: dots too small to see, smooth gradients, grey mud from many overlapping colours, dark paper.
