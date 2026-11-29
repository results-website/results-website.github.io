from timed_hand import TimedHand, run_hands


def phase_1_carry_bottle(left, right):
    # 0–0.8 s · Person picks up the bottle from the bed.
    left.begin(frame=0, position=[0.41894, 0.06124, 0.23196], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=23)
    right.begin(frame=0, position=[0.42538, -0.05355, 0.22034], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00314, -0.00632, 2e-05], turn_deg=[-6.80931, -3.90078, -3.11671], frames=15)
    right.translate([0.02625, -0.11271, 0.00186], turn_deg=[-24.14053, 15.36849, -29.34361], frames=8)

def phase_2_carry_bottle(left, right):
    # 0.8–4.9 s · Person places the bottle inside the box.
    left.begin(frame=24, position=[0.41918, 0.0612, 0.2327], xyzw=[1.0, -0.00043, 3e-05, 0.00137])
    left.translate([0.05969, -0.03209, -0.00804], turn_deg=[13.18822, -6.83922, 12.10935], frames=17)
    left.hold(frames=93)
    left.translate([-0.05515, 0.02348, 0.02055], turn_deg=[-14.79487, -0.22576, -10.89288], frames=12)
    right.begin(frame=24, position=[0.45317, -0.18418, 0.20816], xyzw=[-0.91479, 0.26305, 0.13853, -0.27344])
    right.hold(frames=5)
    right.approach_grasp(start=24, at=36, locate=lambda: sample_grasp_pose('bottle'))
    right.close_at(frame=36)
    right.translate([0.05796, 0.10827, 0.09965], turn_deg=[-1.61896, -5.08624, 29.67784], frames=9)
    right.translate([0.01926, 0.04099, -0.01734], turn_deg=[-25.2154, 2.7175, 10.44399], frames=11)
    right.open_at(frame=59)
    right.turn(rotvec_deg=[5.07205, 10.07685, -2.17257], drift_m=[-0.01495, 0.00168, -0.00497], frames=16)
    right.translate([0.02382, -0.0315, -0.00729], turn_deg=[-21.70692, -12.88228, -8.22834], frames=6)
    right.approach_grasp(start=60, at=75, locate=lambda: sample_grasp_pose('bottle'))
    right.close_at(frame=75)
    right.translate([-0.01841, 0.03187, 0.01878], turn_deg=[23.78819, 10.35337, 7.13475], frames=9)
    right.open_at(frame=89)
    right.translate([0.03237, -0.01619, 0.00111], turn_deg=[-23.36897, -23.80164, -6.00585], frames=10)
    right.approach_grasp(start=90, at=93, locate=lambda: sample_grasp_pose('bottle'))
    right.close_at(frame=93)
    right.translate([-0.02367, 0.01689, -0.00946], turn_deg=[13.84788, 19.78603, 5.77689], frames=8)
    right.translate([0.02468, -0.01176, 0.01964], turn_deg=[-15.45082, -24.65499, -4.0839], frames=5)
    right.translate([-0.03063, 0.01301, -0.01793], turn_deg=[15.08675, 27.86161, 1.88558], frames=7)
    right.turn(rotvec_deg=[1.12635, -10.00598, -0.46835], drift_m=[0.01421, -0.00459, -0.00115], frames=19)
    right.open_at(frame=136)
    right.translate([-0.09487, -0.0528, -0.07162], turn_deg=[46.12662, -2.74487, -9.72312], frames=17)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_bottle(left, right)
    phase_2_carry_bottle(left, right)
    run_hands({'left': left, 'right': right}, frame_count=149, step=advance_frame)


perform()
