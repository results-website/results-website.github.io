from timed_hand import TimedHand, run_hands


def phase_1_other_containers(left, right):
    # 0–1.3 s · picks up top container
    left.begin(frame=0, position=[0.49305, 0.00157, 0.21978], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=38)
    right.begin(frame=0, position=[0.46045, -0.29933, 0.29138], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=6)
    right.translate([-0.05721, 0.11121, 0.02804], turn_deg=[-26.67324, -12.06009, 47.89122], frames=21)
    right.close_at(frame=24)
    right.lift(meters=0.01798, drift_xy=[0.01535, 0.00627], turn_deg=[1.41098, -5.79604, -8.1726], frames=17)

def phase_2_carry_container(right):
    # 1.3–2.8 s · places container on shelf
    right.begin(frame=39, position=[0.40844, -0.17178, 0.36488], xyzw=[-0.90862, -0.30663, -0.15371, -0.23823])
    right.lift(meters=0.13299, drift_xy=[-0.00345, 0.09425], turn_deg=[-4.9891, -6.69222, -14.61341], frames=9)
    right.translate([0.05999, 0.1012, 0.02829], turn_deg=[-3.72251, 10.48166, -1.6712], frames=8)
    right.translate([0.03874, 0.05197, -0.06348], turn_deg=[-19.90838, 1.96217, 3.63223], frames=13)
    right.translate([0.02411, 0.00194, 0.00338], turn_deg=[-7.62917, -11.22846, -4.57392], frames=9)
    right.lift(meters=0.03317, drift_xy=[-0.01658, -0.00047], turn_deg=[10.4362, -19.97974, 4.65699], frames=5)

def phase_3_other_containers(left, right):
    # 2.8–3.5 s · picks up bottom container
    left.begin(frame=84, position=[0.49134, 0.00062, 0.22042], xyzw=[0.99998, -0.00066, -0.00019, 0.00548])
    left.hold(frames=20)
    right.begin(frame=84, position=[0.46037, 0.0529, 0.50655], xyzw=[-0.81672, -0.07484, -0.32721, -0.46936])
    right.close_at(frame=86)
    right.translate([-0.0694, -0.09309, -0.05389], turn_deg=[6.15155, -10.30622, -0.63032], frames=4)
    right.open_at(frame=92)
    right.translate([0.00468, -0.16835, -0.14768], turn_deg=[13.3962, 22.96618, -10.69843], frames=7)
    right.lower(meters=0.04741, drift_xy=[-0.01562, 0.03146], turn_deg=[-3.85322, 26.01445, 22.94555], frames=9)

def phase_4_carry_container(right):
    # 3.5–6.2 s · places container on shelf
    right.begin(frame=105, position=[0.38598, -0.17614, 0.25452], xyzw=[-0.90985, -0.21976, -0.03886, -0.34982])
    right.approach_grasp(start=105, at=106, locate=lambda: sample_grasp_pose('container'))
    right.close_at(frame=106)
    right.lift(meters=0.02395, drift_xy=[0.01014, -0.00952], turn_deg=[4.77477, -6.33044, -14.55555], frames=10)
    right.lift(meters=0.16425, drift_xy=[-0.0242, 0.0529], turn_deg=[1.46779, -21.30205, 6.11783], frames=6)
    right.lift(meters=0.05918, drift_xy=[0.01115, 0.04664], turn_deg=[-0.57667, -0.58383, 4.40214], frames=3)
    right.translate([0.10188, 0.09057, 0.02622], turn_deg=[10.41447, 17.48456, 4.04731], frames=9)
    right.translate([0.0233, 0.04148, 0.04224], turn_deg=[-0.82759, -1.46123, 1.67563], frames=11)
    right.lower(meters=0.05705, drift_xy=[-0.03232, 0.03891], turn_deg=[-29.26365, 7.85032, 20.32654], frames=11)
    right.translate([0.0326, 0.00069, 0.00656], turn_deg=[7.46711, -19.61083, -19.36164], frames=18)
    right.translate([-0.11147, -0.08311, -0.09061], turn_deg=[4.84679, -21.61982, 2.28124], frames=5)
    right.lower(meters=0.12086, drift_xy=[0.00555, -0.09079], turn_deg=[-1.35155, 15.49427, -8.1363], frames=4)
    right.translate([0.00671, -0.05016, -0.02865], turn_deg=[0.87415, 1.8138, -5.19651], frames=3)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_containers(left, right)
    phase_2_carry_container(right)
    phase_3_other_containers(left, right)
    phase_4_carry_container(right)
    run_hands({'left': left, 'right': right}, frame_count=189, step=advance_frame)


perform()
