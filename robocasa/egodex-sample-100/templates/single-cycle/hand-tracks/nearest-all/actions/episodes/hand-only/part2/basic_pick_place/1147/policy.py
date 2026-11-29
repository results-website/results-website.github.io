from timed_hand import TimedHand, run_hands


def phase_1_carry_green_cone(right):
    # 0–0.3 s · right hand picks up the green cone from the table
    right.begin(frame=0, position=[0.48291, -0.01807, 0.27657], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.05358, drift_xy=[-0.02773, -0.01091], turn_deg=[-6.43104, 25.42386, -4.3142], frames=8)

def phase_2_other_green_cone(right):
    # 0.3–1.4 s · right hand carries the green cone to the yellow bowl and places it inside
    right.begin(frame=9, position=[0.45663, -0.02756, 0.2181], xyzw=[0.9723, -0.03776, -0.22343, 0.05729])
    right.close_at(frame=10)
    right.lift(meters=0.10253, drift_xy=[0.03077, 0.03889], turn_deg=[-6.3758, -10.11459, 8.31159], frames=15)
    right.translate([0.12114, 0.0405, -0.01861], turn_deg=[-0.94148, 2.33218, -1.73235], frames=10)
    right.lower(meters=0.04481, drift_xy=[0.0358, 0.00223], turn_deg=[-4.68699, 0.37327, -4.15816], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_green_cone(right)
    phase_2_other_green_cone(right)
    run_hands({'right': right}, frame_count=43, step=advance_frame)


perform()
