# kit.js

Global scripts. `index.html` loads kit.js → main.js in that order. `window.VIDEO = { w, h, fps, dur, blur, shutter }` sets the canvas size, length, and optional motion blur.

## Globals
`W`, `H`, `FPS`, `DUR` from `window.VIDEO`, `ctx` (the 2D context of the `#c` canvas), `T` (video time in seconds), `IMG` (loaded images). `render.mjs` calls `renderFrame(f)` and captures the `#c` canvas, so frame `f` must look the same however many times it is drawn.

## Boot
```js
boot({
  scenes: [[start, end, fn], ...],        // fn(t) - t is seconds since the scene started
  images: { logo: 'assets/logo.png' },    // → IMG.logo
  fonts: [['PRE', 'Aa'], ['PIX', 'A']],   // @font-face name and sample characters
  setup: () => { /* pre-render offscreen canvases after fonts load */ },
});
```
`?t=12.3` previews one frame, and `?play` plays in real time.

## Render
- `node render.mjs stills 1.2 3.4 30-31.5 ...` → `stills/t<seconds>.png`; a range gives six evenly spaced frames across it, which shows motion a single still misses (something leaving the frame, a card that never appears).
- `node render.mjs check` draws 8 frames in two orders on two pages and fails if any differ. The video's pages each draw a different subset of frames, so unseeded random or state kept between frames shows up as flicker.
- `CRF=25 WORKERS=4 node render.mjs video out.mp4` → H.264, yuv420p, faststart, at the size and fps in `window.VIDEO`. Frames are captured as JPEG (2–3× faster than PNG, visually identical after H.264); `CAPTURE=png` forces lossless capture. About 1–2 minutes for 30 s at 1080p; more workers than 4 usually slows Chrome down.
- `QUERY=lang=ko node render.mjs …` appends `?lang=ko` to the page URL, for rendering two versions from one `main.js`.
- If `audio.wav` exists in the work folder, the video gets an AAC track normalised to -14 LUFS.

## 3D and shaders
The frame is still the `#c` 2D canvas: draw WebGL on a second canvas, copy it in with `ctx.drawImage(glCanvas, 0, 0)`, and draw type and labels over it in 2D. `render.mjs` runs WebGL on the graphics card when the machine has one (`GPU=0` forces software). In software a lit 1080p scene with shadows takes about 1.5× its length to render.
- Raw WebGL2 needs nothing installed. For built scenes run `npm i three` in the work folder and load it in `setup`: `THREE = await import('./node_modules/three/build/three.module.js')`.
- `new THREE.WebGLRenderer({ canvas: glCanvas, antialias: true, preserveDrawingBuffer: true })`, then `setPixelRatio(1)` and `setSize(W, H, false)`.
- The contract is the same: set every position, camera, and uniform from `t`. No `Clock`, no `Math.random()` while drawing, no simulation that steps from the previous frame.
- A 2D label follows a 3D point through `v.project(camera)`: `x = (v.x + 1) / 2 * W`, `y = (1 - v.y) / 2 * H`.
- Load textures and models in `setup` and await them (`loadAsync`).
- Addons (`RoundedBoxGeometry`, `RoomEnvironment`, `MarchingCubes`, `LineSegments2`, `TextGeometry`, `MeshSurfaceSampler`) import `three` by name. Put an import map before the scripts in `index.html`, then `await import('three/addons/...')`: `<script type="importmap">{"imports":{"three":"./node_modules/three/build/three.module.js","three/addons/":"./node_modules/three/examples/jsm/"}}</script>`.
- 3D letters: the npm package ships no typeface files. Use a font from `assets/fonts`: `new FontLoader().parse(await new TTFLoader().loadAsync('assets/fonts/<file>.ttf'))`.
- Effects over the whole frame (bloom, blur, grain, dots, characters, big pixels) are 2D canvas work on the copied frame: `ctx.filter`, `globalCompositeOperation`, or `getImageData` on a small copy. An offscreen canvas kept between frames must be cleared or fully overwritten every frame, or `check` fails.
- A heavy fragment shader can render at half size: `renderer.setViewport(0, 0, W / 2, H / 2)`, fill the 2D canvas, then `ctx.drawImage(glCanvas, 0, H / 2, W / 2, H / 2, 0, 0, W, H)`.
- In software, glass (`transmission`) costs about five times a matte frame, and a full-screen raymarch at half size about the same.
- A `fract(sin(x) * 43758.)` hash in a shader gives different values on different graphics cards. Pass per-vertex random values in as an attribute built from a seeded generator.

## Review
`uv run --with numpy --with pillow python <skill>/scripts/review.py out.mp4 review [seconds]` measures the finished MP4 and writes sheets into `review/`. `FAIL` lines are faults (wrong length, audio shorter than the video, a one-frame flash, more than 40% frozen); `LOOK` lines need eyes (nothing moving for a second or more, a blank frame, loudness outside −17..−12 LUFS, silence). The sheets are `overview.png` (24 frames at phone width), `hook.png` (the first 3 seconds), and `motion-N.png` (12 consecutive frames from each of the four busiest moments).

## Sound
- `uv run --with numpy --with scipy python <skill>/scripts/audio.py audio.json audio.wav`: synthesized music (pad, bass, arpeggio, drums by section energy) and effects (`whoosh`, `pop`, `click`, `chime`, `ping`, `thud`, `sand`, `wave`, `type`, `tear`, `paper`), each peaking at its cue time. The schema is in the script's docstring. With `"song"` set, a licensed track replaces the synthesized music.
- `uv run --with librosa python <skill>/scripts/beats.py song.mp3 [offset] > beats.json`: BPM, beats, downbeats, and the drop, for cutting on the beat.
