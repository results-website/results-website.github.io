# Reusable EgoDex templates

Codex and a local Qwen2.5-Coder-7B-Instruct model each authored one template for each of 53 task families. The author chooses which of four demonstrated motions to pool and a temporal resolution for each variant. A shared compiler automatically fits the numerical policy and emits CaP-X-style calls. The local Qwen arm of the comparison can be regenerated from data without a person specifying a family's actions.

## Inputs and split

The evaluation recordings are the 100 fixed gallery clips from the release-wide draw. For each represented family, four additional HDF5 recordings were sampled from the five main data archives and the extra archive, excluding all gallery clip IDs, duplicate content hashes, and any shared valid, nonzero camera transform rows at float32 precision. Candidate order is seeded. Support selection requires a usable start, at least 17 frames, tracked wrist coverage of at least 75% on an active hand and detectable motion. Different sessions outside the gallery are preferred, then repeated support sessions outside the gallery, then a shared gallery session if necessary. This split holds recordings out of template fitting. It does not establish subject-disjoint or novel-task generalization. Camera-row comparison detects exact duplicates, not near duplicates.

An author sees a task identifier and four summaries. Each summary gives estimated moving hands, duration, the dominant spatial direction in each eighth, path length, peak angular displacement and count of aperture events. Neither author's template construction uses clip captions or object names. Codex wrote a partition and phase count for each task after reading these summaries. The local Qwen author received each summary through the published author instruction and returned its own partition and phase counts. Both authors were constrained to 2, 4 or 8 phases and to using each demonstration exactly once. A template with four singleton variants stores four demonstration prototypes.

The shared fitter registers wrist translation to initial camera heading, holds gravity vertical, chooses hands by strict majority and uses the median support duration. It resamples support wrist tracks at 33 normalized times, pools translations by coordinatewise median and rotations by chordal mean. It classifies phases as translation, lift, lower, turn, hold or a pair of measured reversing strokes. Gripper events use proximity in normalized time and a majority vote on the measured thumb–index aperture state. Different large rotations can cancel. Downsampling can lose fast strokes and finger events. The timed helper dispatches the resulting pose, opening and closing commands to one or two independent simulated Frankas.

## Using a fresh prompt

The family ID is withheld at deployment. BM25 retrieves three candidate families across all 53, using the instruction against family names and support captions. Local Qwen receives those available variants, their source captions and summary motion, the new instruction and an object inventory. It chooses a variant, binds an optional object index, or abstains. Both libraries use identical retrieval, decoding, compiler, controller and scoring code. Exact template choices, unedited model responses, prompts and registered starting wrists are in the download. Greedy bfloat16 decoding used transformers 4.57.6 and PyTorch 2.8 on RTX 3090 GPUs, checkpoint c03e6d358207e414f1eca0bb1891e29f1db0e242. This is the public Qwen coder instruction checkpoint that CaP-X uses to start its RL training. Our comparison used the base instruction checkpoint.

Unzip the reproduction bundle. Use Python with NumPy, SciPy, h5py, PyTorch, Transformers and an accessible local copy of the weights. The supplied initial hand coordinates are in the robot workspace, in meters.

```sh
python templates/new_prompt.py "Wipe the work surface clean" \
    --weights /path/to/Qwen2.5-Coder-7B-Instruct \
    --library-dir data --scene data/example-scene.json --out policy.py
```

A selected object name is descriptive. A household object's 3D pose, contact point and grasp transform are unavailable to the controller in this experiment. Programs execute relative to the initial wrist positions. The open/closed thumb–index labels approximate a gripper state. They cannot establish that the hand holds an object.

## Scoring and video

The first camera and wrist samples are the only pose data available before a program runs. Registration centers the initially visible wrists at [0.48, 0, 0.32] m. The robot starts at the first programmed pose using a neutral downward tool orientation. The reference is the person's wrist displacement and wrist orientation relative to the first frame. The wrist is a proxy for the robot tool center. Evaluation hand tracks never set program duration, distances, phases, robot bases or grasp sites.

MuJoCo executes each emitted policy with actuated Frankas and includes table and inter-arm collisions. Scoring uses measured TCP poses recorded after physics integration, not commanded waypoints. It linearly resamples measured positions to normalized human time. Clip error in centimeters is the root mean squared error across initially visible reference-active hands with equal hand weighting; missing predicted hands stay at their observed start for this score. Extra hands remain visible in the per-hand results. Active hand estimates use the existing motion detector. A separate hold baseline keeps each wrist at its initial position. Duration is scored separately via the displayed human and robot durations. The orientation measure is median angular error. Measured finger gaps above 4 cm count as open. Aperture agreement uses only tracked human thumb–index measurements at or below 3.3 cm or at or above 5.5 cm. It measures a finger-state proxy and is not a grasp or object-contact test. Invalid outputs, abstentions, missing start poses and ties in hand voting retain their original status. Aggregate medians exclude unscored cases, with their denominators displayed.

The two new movies for each execution show the same robot states. The head view uses the held-out human camera transforms for visualization only, normalized to the predicted duration. The writer renders at most 80 frames per view and preserves simulated duration to video frame precision. The older reference beside these methods fits the actual demonstration's full hand trajectory using a different wrist-to-tool registration. Its error is not directly pooled with the two transfer methods. Human and predicted video durations can differ.

## Reproducing the comparison

The included data directory contains support features, IDs, source hashes, session flags, initial evaluation inputs, both template libraries, exact prompts and all raw Qwen generations. Codex author decisions are frozen in templates/codex_templates.json. Full EgoDex archives, the frozen sample manifest, the existing gallery index, the source HDF5 files, CaP-X Panda scene assets and FFmpeg are required to rerun extraction, evaluation and rendering.

1. Use templates/evidence.py with `--sample`, `--archives`, `--clips` and `--out` to recreate the support evidence and initial observations.
2. Run `python templates/experiment.py author data`. Run templates/local_model.py on data/author-requests.json and write data/author-raw-0.jsonl.
3. Run `python templates/experiment.py bind data`. Run the same local model on data/bind-requests.json and write data/bind-raw-0.jsonl. The model runner also supports disjoint shards.
4. Run templates/run_trials.py with `--root data`, `--clips`, `--atlas`, `--out`, `--model` and `--ffmpeg`. Set MUJOCO_GL=egl for headless rendering. It resumes from completed result.json files.
5. Run templates/score_grippers.py with `--clips` and `--out`, then templates/package.py with `--root data`, `--atlas` and `--out`. The atlas directory contains the original 100-row index.json. Serve the comparison under the original atlas to resolve the existing demonstration videos, hand overlays, reference movies and shared styles.

Dataset and API sources: [Apple EgoDex](https://github.com/apple-aiml-research/ml-egodex), [CaP-X](https://github.com/capgym/cap-x), [CaP-X training configuration](https://github.com/capgym/cap-x/blob/main/docs/rl-training.md), [Qwen checkpoint](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct).
