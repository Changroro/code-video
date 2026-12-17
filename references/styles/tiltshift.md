# Style: tilt-shift miniature (3D)

A wide scene seen from high up that looks like a tabletop model: only a narrow band is sharp, the colours are boosted, and tiny things move. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/tiltshift.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | A high oblique view over a wide layout of many small objects |
| 2 | A sharp horizontal band about a fifth of the frame high; above and below it the picture blurs |
| 3 | Saturated sunny colours and crisp small shadows |
| 4 | Tiny moving things on fixed paths give it life |
| 5 | A slow sideways drift of the camera |
| 6 | Labels are 2D, sharp, and placed inside the sharp band |
| 7 | Ending: the band widens until the whole frame is sharp, then the wordmark |

## Look
- **Palette**: grass `#a9d98a`, road `#555b66`, walls `#fbf7ef`, `#ffd9a0`, `#f79f86`, `#a9d4f2`, roofs `#e2633e`, trees `#3f9a5a`.
- **Fonts**: Manrope or Poppins. Korean: Pretendard.
- **How**: draw the frame with `ctx.filter = 'saturate(1.45)'`; draw a blurred copy on an offscreen canvas, mask it with a vertical gradient through `destination-in`, and draw it over. Clear the offscreen canvas every frame.
- **Not this look**: blur over the focus band, close-up framing, dull colours, a blurred label.
