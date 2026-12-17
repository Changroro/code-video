# Style: cinematic 3D

Widescreen, dark, and slow: silhouettes in haze lit from behind, a slow push in, film grain, and black bars. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/cinematic.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | A 2.39:1 picture between black bars |
| 2 | Backlight: a low warm light behind the subject, so shapes read as silhouettes with a bright rim |
| 3 | Haze that swallows the distance; teal shadow against orange light |
| 4 | One slow camera move per shot, a push in or a drift, and nothing fast |
| 5 | A thin horizontal lens streak through the light, a dark vignette, fine grain that changes every frame |
| 6 | Sparse type, small, serif or widely spaced |
| 7 | Ending: cut to black, then the wordmark alone |

## Look
- **Palette**: haze `#14272c`, light `#ffb277`, streak `#8cc8ff`, type `#f1ead9`.
- **Fonts**: Cormorant or Playfair Display. Korean: Nanum Myeongjo.
- **How**: `FogExp2`; the glow, streak, vignette, grain, and bars are drawn in 2D over the WebGL frame (`lighter`, `multiply`, `overlay`); the grain is a noise tile built once from a seeded generator and offset by a hash of the frame number.
- **Not this look**: bright even lighting, fast cuts, rainbow colours, a full-frame 16:9 picture.
