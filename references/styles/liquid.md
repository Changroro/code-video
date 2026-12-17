# Style: liquid metal (3D)

Drops of mirror-bright metal drift, touch, and flow into one another in a dark room. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/liquid.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | One material: polished liquid metal that mirrors its surroundings |
| 2 | Separate drops stretch toward each other and join through a smooth neck, then pull apart or settle into one body |
| 3 | A dark gradient background; two or three coloured lights give tinted highlights |
| 4 | Slow, heavy motion and no hard cuts |
| 5 | The last body settles into a simple mark that stands for the product |
| 6 | Thin light type |
| 7 | Ending: the metal holds the mark and the wordmark fades in under it |

## Look
- **Palette**: background `#0b0b12` to `#2a1c3c`, lights pink `#ff4fa8`, cyan `#3fd0ff`, amber `#ffb347`, type white.
- **Fonts**: Geist or Inter, light weight. Korean: Pretendard.
- **How**: the `MarchingCubes` addon at a resolution of about 64: `reset()`, one `addBall()` per drop placed from `t`, then `update()`, every frame; `metalness: 1`, `roughness` under .1, `scene.environment` from `RoomEnvironment`; ACES tone mapping.
- **Not this look**: matte surfaces, hard-edged shapes, bright backgrounds, a spray of many small splashes.
