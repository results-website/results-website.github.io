# Scaling EgoDex programs to rolling and wiping

The local EgoDex test split has 3,243 HDF5 clips in 111 family directories. This experiment selected all 73 clips from three families before testing policies. Predictions are deterministic outputs of the extractor and compiler. Shared recognition rules, the tool adapters, and the scorer are authored. The baseline transfer experiments are separate.

| Family | Emitted / examined | Physical passes / executions | Air-control passes |
| --- | ---: | ---: | ---: |
| Roll ball | 13 / 13 | 25 / 39 | 0 / 13 |
| Wipe screen | 14 / 16 | 37 / 42 | 0 / 14 |
| Clean surface | 21 / 44 | 13 / 63 | 0 / 21 |

The three layout seeds vary position, yaw and size. Every emitted program runs in all three. The air control runs every emitted program again in layout zero with all requested tool heights raised 10 cm. It uses the same initial state, collision model and independent scorer. No air-control run touched the target. Layout repetitions measure transfer within this proxy distribution.

## Source observations and generated actions

For rolling, the extractor uses the selected instruction and object label, locates color and shape candidates every third RGB frame, and projects camera rays onto a horizontal plane estimated from index-fingertip heights. Bounded, sufficiently observed intervals of ball travel become `roll_across` instructions. Direction is expressed relative to the initial camera heading and transferred into a live work-surface frame. The Franka pushes from behind the ball with an attached rounded tool and checks object displacement. Source travel is approximate and occluded or inconsistent segments are omitted. A generated program can cover part of a demonstration.

For wiping, the extractor chooses the hand with stronger local oscillatory motion. For a phone held in the other hand, it uses relative wrist motion when both tracks pass the tracking gate. Reversals on the dominant local motion axis determine stroke counts, typical span, and lateral lane change for `wipe_back_and_forth`. The surface's long axis supplies the deployment orientation. The simulation starts with the pad mounted and the target fixed. Twenty-one roller or other unsupported cleaning instructions and four weakly directional tracks across the two wiping families abstained. The compiler does not infer tool pickup, cleaning force, stain state, or the human's exact contact patch.

We visually estimated ball centers on frames 49, 79, 109, 139, 169 and 199 in the highest-numbered clip per ball class. These frames fall between detector samples. The labels were written after freezing the programs and do not feed generation. Twelve of the 18 frames had a scorable center. Interpolation between nearby detections supplied an estimate for nine of those 12, with median error 2.59 pixels at 480 × 270. This small image-space check covers neither metric depth nor the whole roll sequence. Wiping source segmentation has no independent contact or stroke-count annotation in this experiment.

## What the Franka test represents

The simulator contains the pinned CaP-X Franka Panda, a free sphere or a stationary planar surface, and an attached pusher or pad. Source and target scenes have no measured metric registration. Mass, friction, compliance and dimensions are assumed. Target pose and dimensions are oracle inputs to the existing CaP-X `get_object_pose` call. The simulator executes the predicted Python; `goto_pose` drives actuators through an IK controller. Scores use physical contacts, ball motion and the loaded tool path. The experiment evaluates these proxy outcomes rather than real cleaning or human-joint matching.

- Each generated roll must produce tool–ball contact, signed progress of at least 2.5 cm and at least 40% of observed travel, and signed grounded rotation whose arc length is at least 25% of that progress. The ball must finish the stroke on the support and remain there after one second. Every generated stroke must pass. Twelve of the fourteen failed roll trials ended off the tabletop.
- A wipe needs a loaded, approximately flat pad, at least 20% coverage of the target footprint, at least one measured reversal, at least 80% of the requested sweeps detected under load, and separation at the end. Coverage accumulates the circular pad footprint on a 40 × 28 grid. A measured sweep spans at least 8 mm under contact. All 63 surface-cleaning trials touched the target. Of 50 failures, 42 covered less than 20%. These criteria leave dirt removal and equipment protection unevaluated.
- Wiping is position-controlled with a 2 mm commanded compression. The reported peak normal forces reached 215 N. A pass certifies the declared coverage/motion criteria only. The trials have no human-derived target force or force ceiling.

The gallery plays the first accepted clip and first seed-zero failure (by numeric ID) from each family. Human video and robot video have independent clocks. Robot videos show every fourth 25 Hz simulator frame at 25 fps (4×). The aggregate results retain all 192 runs and their policy digests.

## Reproduction

Use Python with NumPy, SciPy, h5py and OpenCV. Physics additionally needs MuJoCo 3.3.2, the Panda model and meshes under `capx/envs/assets/franka_pick_place` from the pinned checkout, and an H.264-capable ffmpeg for optional videos. [CaP-X model source](https://github.com/capgym/cap-x/tree/acac62fcb1b6f9e02975004a2c729a65e11bffed/capx/envs/assets/franka_pick_place)

From the source bundle directory run

```sh
python infer.py scan /path/to/EgoDex/test --families roll_ball wipe_screen clean_surface --out coverage.csv --programs-jsonl predictions.jsonl
python emit_scene_policy.py extract /path/to/EgoDex/test/roll_ball/0.hdf5 --out roll.ir.json
python compile_action_ir.py roll.ir.json --out predicted.py
export OPENBLAS_NUM_THREADS=1
python evaluate_contact.py --model /path/to/panda_scene.xml --predictions predictions.jsonl --out runs --seeds 0 1 2
python evaluate_contact.py --model /path/to/panda_scene.xml --predictions predictions.jsonl --out runs --seeds 0 --air-control
python summarize.py --predictions predictions.jsonl --runs runs --output .
```

For rolling, the unpacked source MP4 must be next to the HDF5. Batch scanning also supports the original ZIP. Optional `--family`, `--clips` and `--video` flags select a subset for recording. The source package includes the audit labels used by the summary.
