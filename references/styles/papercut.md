# Style: layered papercut (3D)

Flat shapes cut from coloured card and stood up in layers like a pop-up book, with deep soft shadows between the layers. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/papercut.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Every shape is a flat sheet with a visible thickness; the cut edge shows the white core of the card |
| 2 | Shapes are stacked two or three deep, each layer a lighter tint of the one behind it |
| 3 | Rows of wavy strips at the back in fading tones of one colour |
| 4 | Paper grain on every face and a strong soft shadow from each layer onto the next |
| 5 | Sheets slide up out of the ground, back row first |
| 6 | The camera moves only a little, sideways, so the layers slide against each other |
| 7 | Ending: a last sheet rises with the wordmark cut into it |

## Look
- **Palette**: card `#efe6d6`, floor `#e2d5bd`, teal `#2f4858`, cream `#fbf7ee`, red `#e4572e`, mustard `#e9b949`, sage `#8fb5a3`.
- **Fonts**: Source Serif 4. Korean: Nanum Myeongjo.
- **How**: `ExtrudeGeometry` with a depth of about .07 and no bevel, and a material array (a face with a grain map, a white edge); light from the front and above.
- **Not this look**: rounded 3D solids, gloss, gradients, sheets too thin to show an edge, a single layer.
