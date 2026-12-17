# Style: turntable (3D)

One product on a rotating stand in a dark studio. It makes a full turn while a callout names each face as it comes round. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/turntable.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | One object centred on a round dark stand, and nothing else in the scene |
| 2 | A steady rotation of the object; the camera stays fixed |
| 3 | A callout (dot, leader line, short mono label) appears when its feature faces the camera and fades as it turns away |
| 4 | A dark seamless backdrop, a soft key light, and a cool rim light from behind |
| 5 | A degree readout and a tick scale at the bottom that move with the rotation |
| 6 | Each callout is a sourced fact about that feature |
| 7 | Ending: the object stops facing front and the wordmark appears under it |

## Look
- **Palette**: backdrop `#4a4e57` to `#101114`, stand `#17181c`, body `#e9e6df`, dark parts `#23252b`, plus the brand accent on the details.
- **Fonts**: IBM Plex Mono for callouts, Geist for the title. Korean: NanumGothicCoding and Pretendard.
- **How**: put the object in a group and set `rotation.y` from `t`; a callout's opacity is the dot product of its feature's world normal and the direction to the camera.
- **Not this look**: a camera orbit in place of the object turning, more than one object, callouts showing on the far side, bright backgrounds.
