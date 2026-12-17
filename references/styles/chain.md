# Style: chain reaction (3D)

One push sets off a run of dominoes that carries the eye along a path to a payoff, followed by the camera in one shot. Built as the "3D and shaders" section of kit-api.md describes.

Reference frames: `<skill>/docs/styles/chain.jpg`.

## Signature
| # | Item |
|---|---|
| 1 | A long line of dominoes along a curved path; their colour shifts gradually along the line |
| 2 | They fall in sequence at an even pace, each leaning onto the next |
| 3 | The camera travels with the falling front in one unbroken shot |
| 4 | The steps of the story are placed along the path, as labels or as words on the dominoes |
| 5 | A payoff at the end: a flag rises, a ball drops, a switch flips |
| 6 | A light warm ground and soft shadows |
| 7 | Ending: the payoff reveals the wordmark |

## Look
- **Palette**: ground `#f4efe6`, a hue run from red-orange to blue, ink `#1d1b26`, flag `#e2633e`.
- **Fonts**: Poppins or Manrope. Korean: Pretendard.
- **How**: no physics engine: each domino's lean is a function of `t` minus its own start time, with the pivot on its front bottom edge and a final lean of about 73° from upright.
- **Not this look**: a simulation that steps from the previous frame, dominoes falling all at once, cuts, pieces scattering at random.
