# Style: felt and stitch (3D)

Flat pieces of thick felt sewn onto a felt board with white running stitch, moved by hand like stop motion. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/felt.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | Soft matte pieces with a fuzzy fibre surface and thick rounded edges |
| 2 | A dashed white running stitch just inside the edge of every piece |
| 3 | Pieces lie flat on a felt board, layered two or three deep, seen from above at an angle |
| 4 | Stop motion: about twelve poses a second, and pieces shift a little between poses |
| 5 | Five or six warm felt colours |
| 6 | Soft daylight and a soft shadow under each piece |
| 7 | Ending: a stitched label with the wordmark is laid on the board |

## Look
- **Palette**: table `#e9dcc6`, board `#3f6b5a`, mustard `#f2b544`, cream `#f6f1e6`, red `#e8604c`, blue `#7fb2d9`, thread `#fffaf0`.
- **Fonts**: Gaegu or Caveat.
- **How**: `ExtrudeGeometry` with a small bevel; the face texture is drawn on a canvas (felt colour, fibre strokes, a dashed inset outline with `setLineDash`); a fibre `bumpMap` and `sheen: 1` give the fuzz; round `t` down to 1/12 s.
- **Not this look**: gloss, smooth plastic, pieces standing upright, fluid 30 fps motion, pieces without stitches.
