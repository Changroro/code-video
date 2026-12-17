# Style: isometric miniature (3D)

A tiny room or a block of a world seen from the classic isometric corner view, with no perspective, in soft pastels. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/isometric.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | An orthographic camera at the isometric angle: parallel lines stay parallel and nothing shrinks with distance |
| 2 | The world sits on a thick square tile floating in an empty pastel field |
| 3 | Two back walls and an open front; furniture and objects built from simple boxes |
| 4 | A pastel palette, soft light, short soft shadows |
| 5 | Pieces grow up out of the floor one after another |
| 6 | The tile sways a few degrees; the camera never moves |
| 7 | Ending: the tile slides aside and the wordmark takes the empty half |

## Look
- **Palette**: field `#e9e4f5`, tile `#bdaee6`, floor `#f6efe3`, walls `#b7a6e0` and `#c9bcec`, wood `#e7c9a0`, coral `#ff9f7a`, pink `#ff7a8a`, green `#58b889`, dark `#2f2b45`.
- **Fonts**: Manrope or Poppins. Korean: Pretendard.
- **How**: an `OrthographicCamera` at `(10, 10, 10)` looking at the centre; translate each geometry so it scales up from its base.
- **Not this look**: perspective, a camera orbit, realistic textures, a scene that fills the frame edge to edge.
