# Object-relative programs and human grasp evidence

The gallery presents the original human recording, sampled SAM 3 masks and fingertips, and two object-relative robot policies. The Python shown below each robot is the executed entry point. The full file contains its helpers. The fixture retrieves object geometry at runtime through the same style of queries used in the 20-example gallery. Changing a goal pose changes the command sent to the arm.

## Reaching, grasping, carrying and releasing in the human video

The source is RGB and EgoDex 3D hand tracking at 30 Hz. The local SAM 3 image model receives a named object query and an unmarked RGB image. The initial query comes from a quoted manipulated-object role or the earlier local model's inventory binding. Six clips had no usable distinct name. The inference samples up to 60 images per clip at no more than about 10 Hz. Longer clips have coarser coverage. The inspector displays the actual sampled image. Its frame buttons can also seek the original human video.

Masks are inferred separately on each sampled frame. The association step uses confidence, area change, camera-corrected centroid continuity and ambiguity between instances. Mask disappearance breaks the track. The tip dots are EgoDex labels. Finger opening is the measured 3D thumb–index distance. Projected fingertips can appear close even when a hand passes in front of an object.

* **Approaching** means projected fingertips get closer to the object.
* **Hand near mask** requires both tips to be within about 1.9% of the image width of the visible mask.
* **Moving together** requires at least three tracked texture features on the object, a background-motion estimate, and coherent hand/object motion across multiple samples. Forward/backward optical-flow consistency filters bad matches. The object and hand must each move at least 0.9% of image width, with matching direction and comparable displacement. The model uses a robust 2D camera-motion estimate. Occlusion, depth parallax, object deformation and changing instance identity can still produce errors.
* **Likely grasp** requires a prior visibly separate hand, a near interval, co-motion and at least 2 cm of subsequent fingertip-midpoint rise measured along gravity. The displayed bounds run from the last observed separation to the first sample meeting all the evidence checks. The first close approach is marked inside that interval. A grasp that stays on the table can be missed.
* **Likely release** requires prior co-motion with rise, visible fingertip separation, and two small successive camera-corrected object motions. The range spans the last near sample through observed separation at rest. Missing masks or absent fingertips cannot establish a release.

A scene can have several hands or repeated interactions. Events are reported independently per side. The detector does not provide a contact-force measurement or exact latched-frame ground truth. The recorded mask coverage, untracked frames and raw candidates can be inspected per clip. No held-out RGB grasp labels enter the transfer policies.

On the yellow-duck example, the right hand is separate at frame 39, near at 46 and visibly carrying the duck by 64. Frames 82–88 bracket separation with the duck in the dustpan. On the rolling-ball example, hand and ball move together during a push without the evidence required for a grasp. Spot inspection of this gallery informed the texture-tracking and lift checks. The gallery is a development set for this detector. An independent, frame-annotated contact test would be needed to report accuracy.

## From support evidence to code

Both authors' original 53-family support libraries and local Qwen family selections are retained. Two local Qwen readings independently extract a requested operation and named roles from each caption. Both must agree on the operation. The chosen arguments must occur in the instruction, and the fixture must support the physical relation. A grammar check distinguishes an explicit destination from background furniture or a pickup surface. A seven-operation vocabulary covers putting an object in or on a target, guided insertion and extraction, rotation about a spindle, tipping a vessel and wiping a flat surface. Coverage depends on the task, available support motions and the fixture. Compound tasks and required bilateral manipulation can remain unresolved.

The generic compiler has an implementation for each physical operation. There is no clip-ID-to-program or task-family-to-operation table. The matched support group supplies the parameters. When its selected variant lacks evidence of the required physical operation, the compiler tries sibling variants within the routed family, and records the selected and fitted variants. The stage generator, grounding checks, evidence thresholds and fixture implementations were written by Codex. Qwen binds roles and proposes the operation. Python fits and emits each individual policy procedurally. During development an initial Qwen checking prompt declined straightforward pick-and-place instructions. The download includes the pilot and the final independent model responses.

The compiler extracts lift height from the rise after a low point, guide travel from straight hand excursions, reciprocal wiping strokes from planar reversals, and rotation or tilt from wrist orientation. Support recordings are separate from the 100 gallery clips. Support-specific RGB grasp estimates are generated with the same detector. When a support hand has both a likely grasp and release on one continuous track with sufficient motion samples, placement or guide travel uses the first-near to last-near interval. Otherwise it uses the full eligible support hand trace. Each fitted support row records its source ID, hand, parameters and grasp window. Of 24 support recordings with eligible named objects, one produced a complete visual grasp and release interval. It was used by one Qwen placement program. The other 29 executed programs used motion measurements without a complete visual contact interval. These settings do not establish that the original person applied a particular force or used a particular robot grasp.

## What the robot video tests

A dedicated single Franka executes the generated file on two seeded fixture layouts (11 and 29); the video shows seed 11. These are tabletop surrogates with simulated perception of named parts. They do not reconstruct the human room. For a placement, the arm samples a grasp, checks that the item rises, clears the receiver rim, lowers to its measured landing surface and releases. The scorer checks bilateral gripper contact, lift, support, footprint containment, separation and stability. For wiping, the robot starts with a loose folded-cloth surrogate, acquires it, lowers it to the surface, then executes the inferred alternating strokes. Passing requires a measured cloth lift and sufficient displacement in the requested directions while held against the surface. If the prompt omits the tool, the fixture supplies a cloth. A successful wipe test measures loaded cloth travel. It does not measure cleanliness. The guided slide fixture starts prealigned and checks physical joint travel. Its success does not establish free-space peg alignment.

Movies and traces come from executed Python. Both camera views use the same stored simulator states. The moving camera uses the human camera path registered from the initial observation; it is time-normalized for visualization. The older wrist-tracking benchmark has its own programs, videos and scores in a separate disclosure on the same page. An unresolved object policy keeps its failure reason.

## Reproduction

Unzip the source bundle. Model revisions and raw local Qwen generations are included. SAM 3 uses the public Facebook checkpoint at revision 3c879f39826c281e95690f02c7821c4de09afae7 with the Transformers SAM 3 image model. The contact pipeline requires OpenCV, NumPy, h5py, SciPy, Pillow and PyTorch. The robot runner also needs the CaP-X Panda assets, MuJoCo and FFmpeg.

1. Build the original support library and uniform draw using the bundled README. Generate and verify object roles with the local model, or use the frozen responses in object-model. The first-pass inputs and final independent inputs are recorded separately.
2. Run templates/visual_inputs.py on the public atlas or templates/support_contact.py prepare on the source archives for support inputs. Run templates/sam_masks.py with the local weights. Run templates/grasp_events.py with the input directory, atlas, HDF5 root and output site. For supports run templates/support_contact.py windows afterward. The bundle includes the complete support-event evidence and fitted interval file.
3. Run templates/run_objects.py with the source model roots, --site, --xml, --clips, --ffmpeg and --contact-windows. The file comparison.json in --site provides the fixed original model choices. Each result links its policy source, source hash, parameter file, robot states and both layout traces. Package the result via templates/publish_objects.py with --site, --raw, --support-contact and --xml. Packaging reruns the first example of each represented operation with gripper closure disabled. All four controls failed their fixture checks.
4. Compile a new instruction with the local runner. For example, run the following from the unzipped directory.

```sh
python templates/relational_prompt.py "Wipe the work surface clean" \
    --author qwen --weights /path/to/Qwen2.5-Coder-7B-Instruct \
    --library-dir data --scene data/example-scene.json --out policy.py
```

Model and API references are the [SAM 3 release](https://github.com/facebookresearch/sam3), the [CaP-X Franka expert program](https://github.com/capgym/cap-x/blob/main/capx/envs/tasks/franka/franka_lift.py) and the [EgoDex data release](https://github.com/apple-aiml-research/ml-egodex).
