# Executing the generated Python on a Franka

The three gallery predictions each run in three tabletop layouts. Their Python files come from the EgoDex action extractor and compiler. The independent evaluation harness executes those exact bytes with the CaP-X function names in scope. Each trace includes the SHA-256 digest of the executed file, every API call with its source line, and robot and object state sampled at 25 Hz. The video uses the recorded simulator states. API trace lines are one-based Python line numbers.

## What the score measures

The MuJoCo scene contains a free object, contact surfaces, gravity and the Panda model shipped in CaP-X. The arm uses position actuators and the gripper uses finger contacts. Inverse kinematics converts an executed Cartesian command into actuator targets. The scorer reads object position, orientation and contacts from the physics simulation. Human landmarks, fitted SO-101 joints and waypoint replay files are outside the evaluation path.

A successful transfer requires all of the following.

- Both fingers contact the object while the gripper is closed. The measured object center rises by at least 2 cm relative to its initial settled height during bilateral contact.
- The program opens the gripper after closing it.
- After one second of settling, the modeled object footprint fits within the destination, the object touches its support and clears the gripper, its base lies within 1 cm of the support height, and its center has moved less than 5 mm over that second.

The program also has its own checks, including a 2 cm tolerance on distance from the goal center. The trace records both the physical result and any Python error. A stable placement can pass the external score even if the program rejects its own placement.

## Results for these recordings

| Demonstration | Physically successful transfers | Normal program returns | Measured lift while grasped |
| --- | ---: | ---: | ---: |
| Dice box onto plate | 3/3 | 3/3 | 7.4–7.5 cm |
| Cup into speaker case | 3/3 | 1/3 | 18.2–18.3 cm |
| Triangle block from bowl to lid | 0/3 | 0/3 | 0–0.9 cm |

The two cup placements rejected by the program finished 2.17 cm and 3.20 cm from the support center. Both objects were fully within the case and stable on its support. The triangle program stopped at its lift check in every layout. Each failure is included in the gallery.

## Scene and controller assumptions

Seeds 0, 1 and 2 perturb the source and destination positions and the object's initial yaw. The same seed list applies to each policy. Caption labels select simplified proxy objects and supports. Their scale, shape, mass and friction are evaluation assumptions. The scenes have no metric registration to the human video.

The adapter exposes the CaP-X call signatures used by the programs. Its perception functions return simulator object geometry and a shared vertical grasp centered on the object. A Cartesian tracking controller drives a Panda through the requested motions. This evaluates the generated action logic, controller and simulated contacts together. Perception from images, real-world grasp estimation and hardware performance require separate tests. The SO-101 panels in the gallery visualize the human hand fit on its own clock.

## Reproduce the published runs

Use Python with MuJoCo 3.3.2, NumPy and SciPy, plus an ffmpeg binary with libx264. The model and meshes come from the pinned CaP-X repository. Download each gallery policy and IR into `assets/CLIP/policy_CLIP.py` and `assets/CLIP/policy_CLIP.ir.json`, replacing CLIP with 122, 96 or 154. Only the IR object labels are used to build evaluation scenes. With the model checkout next to the evaluator, run

```sh
git clone --filter=blob:none --no-checkout https://github.com/capgym/cap-x.git cap-x
git -C cap-x sparse-checkout set capx/envs/assets/franka_pick_place
git -C cap-x checkout acac62fcb1b6f9e02975004a2c729a65e11bffed
OPENBLAS_NUM_THREADS=1 MUJOCO_GL=egl python evaluate_franka.py \
  --model cap-x/capx/envs/assets/franka_pick_place/panda_scene.xml \
  --assets assets --output executions --seeds 0 1 2 --video
```

Each execution produces a JSON trace and an MP4. Omit `--video` to reproduce the scores without a renderer. The results cover nine trials of three previously inspected demonstrations in one task family.
