# Style: glitch VHS (3D)

The 3D picture plays back like a worn tape: colour channels drift apart, bands tear sideways in bursts, scanlines and a tracking bar run over it, and a tape-deck readout sits on top. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/glitch.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Red, green, and blue are always slightly offset, and pull far apart in short bursts |
| 2 | In a burst, horizontal bands jump sideways for a frame or two |
| 3 | Fine dark scanlines over the whole frame, and a noisy tracking bar that crawls down |
| 4 | An on-screen display in a pixel font: PLAY ▶ and a running tape counter |
| 5 | Saturated neon colours on dark purple |
| 6 | Bursts land on the beats of the story, such as a reveal or a number |
| 7 | Ending: the picture snaps clean for the wordmark, then the tape stops |

## Look
- **Palette**: background `#1b1033`, cyan `#18e0ff`, pink `#ff3d8b`, yellow `#ffe14d`, white.
- **Fonts**: Press Start 2P. Korean: Galmuri11.
- **How**: three tinted copies of the frame (`multiply` with pure red, green, and blue) added back with `lighter` at different x offsets; tear by copying strips of the 2D canvas onto itself; every offset comes from a hash of the frame number.
- **Not this look**: constant heavy glitch that hides the content, `Math.random()`, a clean HD picture, pastel colours.
