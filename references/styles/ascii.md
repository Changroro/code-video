# Style: ASCII render (3D)

A lit 3D scene shown entirely as rows of monospace characters: dense characters where it is bright, sparse where it is dim, each tinted with the colour underneath. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/ascii.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | The whole frame is a grid of monospace characters; no pixel of the 3D render shows |
| 2 | Brightness picks the character from a ramp such as ` .,:;-=+*oa#%@` |
| 3 | Characters take the hue of the scene under them; the background is near-black and empty |
| 4 | Simple, bold 3D forms under strong light, so the shape reads |
| 5 | Smooth 3D motion under a fixed grid: characters change as the form moves |
| 6 | Real text (title, numbers) is typed on the same grid in white |
| 7 | Ending: the form dissolves and the same cells type out the wordmark |

## Look
- **Palette**: background `#05070a`, forms `#ff8a4c`, `#59c8ff`, `#8dff9a`, text white.
- **Fonts**: IBM Plex Mono. Korean: NanumGothicCoding, whose Hangul is two cells wide.
- **How**: draw the WebGL canvas into a 160×54 canvas, read it with `getImageData`, and `fillText` one character per cell at 12×20 px.
- **Not this look**: cells so small they read as pixels, flat low-contrast lighting, proportional fonts, a coloured background.
