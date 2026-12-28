# Blender notes

Scene scripts import `common.py`, build once, then define `update(t)` (t = seconds in the whole clip) and end with `run(scene_number, start, end, update, samples=..)`. The example scenes:

| File | Shows |
|---|---|
| s1.py | glass of water, water surface, drops, particles that light up |
| s2.py | underwater dive, metallic atom cluster, hologram label |
| s3.py | underground cutaway: well, rock, mine, groundwater, grass |
| s4.py | hologram body with organs lighting up |
| s5.py | bright lab, boiling beaker, test tubes, water filter |
| s6.py | family of three MakeHuman people drinking, warm garden light |

`humans.py` creates people (`person`), poses arms (`reach`, `hand`, `curl`) and removes printed clothing (`recolor`). It needs `setup.sh ... humans`.

## Speed
- 720x1280 with denoising, enlarged to 1080x1920 in `post.py`, looks close to native and takes under half the time.
- Compare 8, 12 and 24 samples on one still per scene. In the example the difference was invisible after grading, and halving samples halved render time.
- `use_persistent_data` keeps the scene loaded between frames. Avoid rebuilding meshes in `update`; move vertices or objects.
- If a background render loop is stopped, check that its Blender process ended too, or it will keep competing for the GPU. Stop only processes you started.

## Quality
- `reset()` returns the scene: write `S = reset(...)`.
- Glass: use `glass()`, whose shadow rays pass through, or shadows turn black and noisy. Thin tubes need a low IOR (about 1.1) and more bounces or they render black.
- Hide area lights from glossy and transmission rays (`visible_glossy = False`) when they appear as bright shapes in glass or on a table.
- Emissive particles are black dots before they light up. Scale them from zero or stagger the reveal.
- Move the camera with `spline()` keys for continuous motion. Transitions at scene changes are added in `post.py`, so scenes should simply fill their time range.
- `common.py` picks the first GPU type available and falls back to CPU.
