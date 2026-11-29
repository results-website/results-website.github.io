from timed_hand import TimedHand, run_hands


def phase_1_other_blocks(left, right):
    # 0–0.5 s · Both hands adjust position of white block structure on green surface.
    left.begin(frame=0, position=[0.47869, 0.06055, 0.21998], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=14)
    right.begin(frame=0, position=[0.48845, -0.13498, 0.27818], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=8)
    right.open_at(frame=12)
    right.translate([-0.0058, 0.07164, 0.00144], turn_deg=[8.748, 8.15036, 34.76843], frames=6)

def phase_2_other_blocks(right):
    # 0.5–4.5 s · Right hand gently taps and adjusts the right side of the block structure.
    right.begin(frame=15, position=[0.47958, -0.03104, 0.27961], xyzw=[-0.93844, -0.31968, 0.10442, 0.07891])
    right.close_at(frame=22)
    right.translate([0.00806, 0.0341, -0.01869], turn_deg=[-3.24938, 1.8838, 0.25755], frames=8)
    right.open_at(frame=47)
    right.close_at(frame=52)
    right.open_at(frame=70)
    right.close_at(frame=100)
    right.open_at(frame=111)
    right.close_at(frame=117)
    right.lift(meters=0.01699, drift_xy=[-0.01317, -0.00514], turn_deg=[6.36822, -4.24313, 5.35995], frames=111)

def phase_3_carry_blocks(right):
    # 4.5–5.5 s · Right hand lifts and carries away the rightmost stack of blocks.
    right.begin(frame=135, position=[0.47314, -0.0034, 0.28085], xyzw=[-0.92094, -0.37078, 0.07817, 0.09101])
    right.translate([0.00677, -0.03266, 0.0246], turn_deg=[10.93814, 0.52678, -7.47105], frames=6)
    right.translate([0.02274, -0.05812, -0.02373], turn_deg=[-8.99864, 14.74068, -26.92683], frames=6)
    right.lower(meters=0.0313, drift_xy=[0.0069, -0.00107], turn_deg=[-32.74774, 5.26237, -5.99904], frames=10)
    right.hold(frames=7)

def phase_4_other_none(right):
    # 5.5–6 s · Right hand rests flat on the green surface after carrying away the blocks.
    right.begin(frame=165, position=[0.50721, -0.1073, 0.25467], xyzw=[0.98801, -0.00714, -0.15391, 0.00932])
    right.translate([-0.02874, -0.07798, 0.02782], turn_deg=[67.69611, -27.15123, 10.01686], frames=8)
    right.hold(frames=7)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_blocks(left, right)
    phase_2_other_blocks(right)
    phase_3_carry_blocks(right)
    phase_4_other_none(right)
    run_hands({'left': left, 'right': right}, frame_count=181, step=advance_frame)


perform()
