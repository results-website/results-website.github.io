# Franka execution and failure diagnosis

Three transfer policies were compiled deterministically from EgoDex labels and hand motion. The evaluator executes the generated Python on the Panda model distributed with CaP-X, with each Cartesian command driving position actuators through inverse kinematics. Free objects move under gravity and contact. The scorer uses the settled object geometry, support and finger contacts. Each trace includes the executed Python's SHA-256, the source line of every API call and robot/object states at 25 Hz. The SO-101 fit is a separate visualization.

## What changed the outcome

We crossed two factors on the same three policies and eight seeded layouts each. Seeds 0–2 are the original gallery layouts. Seeds 3–7 are additional layouts of the same three proxy scenes. The grasp sampler, controller, masses, motion IR and independent scorer were held fixed.

| Contact model | Policy placement check | Successful physical transfers / 24 | Normal program returns / 24 |
| --- | --- | ---: | ---: |
| Original | 2 cm from goal center | 16 | 12 |
| Original | Footprint on measured support | 16 | 16 |
| Multi-contact | 2 cm from goal center | 24 | 11 |
| Multi-contact | Footprint on measured support | 24 | 23 |

The triangle drifted 3.39–3.78 cm horizontally over two seconds with the arm parked under the original simulator settings. Its contact mesh penetrated the bowl floor. Enabling MuJoCo 3.3.2's multi-contact collision detection reduced drift to below 0.01 mm in every layout. The original generated Python then physically transferred the triangle eight times in eight attempts. This is a simulator contact-model effect. The original human clip also contains tracked thumb and index fingertips, with a median separation of 4.51 cm over the five frames centered at the proposed grasp. Finger separation provides a grasp cue and does not measure applied force.

All of the cup placements were physically successful under both contact settings. The original 2 cm rule rejected two of the first three cup placements. The goal annotation asks for the cup to be inside the case. The new check uses a measured destination footprint and accepts all eight cup placements under each contact setting.

For the remaining disagreement, the actual triangular footprint cleared the edge by 0.23 mm in the simulator. Its enclosing rectangle crossed the edge by 6.17 mm. As a diagnostic, we captured metric depth of the support before placing and of the object afterward. The overhead view saw zero item pixels. Four oblique views saw the object and put the clearance of the visible points from the observed support bounds at 0.24 mm. This is below the 0.5 mm sampling interval. Those partial observations do not establish full-object containment. This diagnostic did not supply actions to the generated program.

## What the code measures

The label supplies the relation `in` or `on`. The policy aims at the support center, then queries whether the supported region can accommodate the object before opening the gripper and after release. The optional `get_support_region(destination, relation)` returns the world-XY origin of the lower-left cell edge, cell pitch in metres and a boolean grid indexed [Y,X]. The simulated implementation raycasts a calibrated pinhole depth camera and uses oracle pixel identity to segment the support. Reprojection retains only measured pixels within 3 mm of the queried horizontal surface. Occlusions, holes and missing depth are unknown. The goal is assumed stationary. The measured guard conservatively requires every cell under the object's enclosing rectangle to lie in the visible region. The target grid pitch is 2.5 mm. Real deployment needs aligned metric depth, a segmented support, the camera intrinsics and its pose in robot coordinates. The included `support_from_depth` function also accepts those arrays from a physical camera. Object boxes and the vertical grasp proposal still come from simulator geometry. With the stock CaP-X API alone the generated code retains its legacy center proxy and marks `footprint_verified` false on return.

Physical success independently requires both fingers to contact the object, at least 2 cm of lift while grasped, and release. After one second, the modeled footprint must lie inside the goal, contact its support, clear the hand, have a support gap within 1 cm and move under 5 mm net over that second. The proxy geometry, mass and friction approximate the original scenes. The scores concern tabletop transfer on this simulated Franka.

## Reproduction

Use Python with MuJoCo 3.3.2, NumPy and SciPy, and ffmpeg with libx264 for videos. The diagnosis also uses h5py. Put `evaluate_franka.py`, `support_depth.py` and `diagnose_franka.py` together. Download each gallery prediction and action IR into `assets/CLIP/policy_CLIP.py` and `assets/CLIP/policy_CLIP.ir.json` for clips 122, 96 and 154. The labels from the IR select proxy scene objects. Physics uses the commands actually executed. Obtain the original policy files from the baseline snapshot, using the same directory layout in `original-assets`. [Baseline snapshot](https://github.com/results-website/results-website.github.io/tree/0b4e197/robocasa/egodex-so101/assets)

```sh
git clone --filter=blob:none --no-checkout https://github.com/capgym/cap-x.git cap-x
git -C cap-x sparse-checkout set capx/envs/assets/franka_pick_place
git -C cap-x checkout acac62fcb1b6f9e02975004a2c729a65e11bffed
panda_model=cap-x/capx/envs/assets/franka_pick_place/panda_scene.xml
export OPENBLAS_NUM_THREADS=1
for version in old new; do
  policies=assets
  if [ "$version" = old ]; then policies=original-assets; fi
  python evaluate_franka.py --model "$panda_model" --assets "$policies" --seeds 0 1 2 3 4 5 6 7 --output "runs/$version-fixed"
  python evaluate_franka.py --model "$panda_model" --assets "$policies" --seeds 0 1 2 3 4 5 6 7 --output "runs/$version-original" --legacy-contacts
done
python diagnose_franka.py --model "$panda_model" --assets assets --demos /path/to/test/basic_pick_place --runs runs --out franka-ablation.json
MUJOCO_GL=egl python evaluate_franka.py --model "$panda_model" --assets assets --seeds 0 1 2 --output videos --video
```
