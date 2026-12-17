# Style: floating UI cards (3D)

Interface panels hang in space at different depths. They arrive from far away, and the camera slides past so near cards move faster than far ones. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/uicards.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Flat rounded panels that show interface: a chart, a list, toggles, one big number |
| 2 | Panels at four or more depths, turned slightly toward the centre |
| 3 | A soft drop shadow behind each panel and a pale gradient background |
| 4 | Panels fly in from deep in the scene, settle, then hover |
| 5 | A slow sideways camera move makes the layers slide against each other |
| 6 | One accent colour across every panel; the hero panel is larger and in the centre |
| 7 | Ending: the panels line up into one screen and the wordmark sits above it |

## Look
- **Palette**: background `#eef1ff` to `#d3dcff`, panel white, ink `#1f2340`, accent `#5b5bf0`, soft `#e6e9f5`.
- **Fonts**: Inter or Poppins. Korean: Pretendard.
- **How**: draw each panel on a 2D canvas, use it as a `CanvasTexture` on a rounded `ShapeGeometry` (set the texture's `repeat` and `offset` so shape coordinates map to 0 to 1) with `MeshBasicMaterial`; the shadow is a blurred rounded rectangle on a plane just behind. Panel contents come from the research: the product's real screens redrawn, with sourced numbers.
- **Not this look**: panels all in one plane, a tilt steep enough to make the interface unreadable, dark glass panels, paragraphs of filler text.
