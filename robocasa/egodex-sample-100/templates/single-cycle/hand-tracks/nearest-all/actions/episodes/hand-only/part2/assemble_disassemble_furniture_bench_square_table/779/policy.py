from timed_hand import TimedHand, run_hands


def phase_1_carry_cube(left, right):
    # 0–0.5 s · picks up a small white cube from the floor
    left.begin(frame=0, position=[0.58206, 0.1066, 0.31537], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lower(meters=0.07757, drift_xy=[0.00722, -0.0248], turn_deg=[31.15244, 26.49481, -6.07108], frames=7)
    left.lift(meters=0.08215, drift_xy=[-0.02548, -0.00297], turn_deg=[-39.18261, -20.0385, -10.33802], frames=7)
    right.begin(frame=0, position=[0.47292, -0.00743, 0.22102], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=14)

def phase_2_carry_cube(left, right):
    # 0.5–4.5 s · places the cube onto the puzzle base
    left.begin(frame=15, position=[0.54684, 0.07031, 0.33248], xyzw=[0.97775, -0.20087, 0.01643, 0.05817])
    left.translate([-0.04203, -0.03822, -0.00858], turn_deg=[7.97678, -6.38974, -20.74016], frames=8)
    left.translate([-0.01135, -0.0115, -0.01111], turn_deg=[9.27301, -9.33126, -0.10493], frames=17)
    left.close_at(frame=56)
    left.open_at(frame=83)
    left.close_at(frame=96)
    left.open_at(frame=101)
    left.close_at(frame=130)
    left.turn(rotvec_deg=[-4.25648, 26.19366, -11.20999], drift_m=[-0.0042, -0.0129, 0.00229], frames=94)
    right.begin(frame=15, position=[0.47298, -0.00774, 0.22092], xyzw=[1.0, -0.00085, -1e-05, -0.00016])
    right.hold(frames=119)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_cube(left, right)
    phase_2_carry_cube(left, right)
    run_hands({'left': left, 'right': right}, frame_count=137, step=advance_frame)


perform()
