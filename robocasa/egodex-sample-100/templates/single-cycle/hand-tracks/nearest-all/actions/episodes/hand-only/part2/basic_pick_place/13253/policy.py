from timed_hand import TimedHand, run_hands


def phase_1_carry_screwdriver(right):
    # 0–0.3 s · right hand picks up the screwdriver from the table
    right.begin(frame=0, position=[0.4221, 0.00609, 0.25971], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=4)
    right.hold(frames=8)

def phase_2_carry_screwdriver(right):
    # 0.3–0.8 s · right hand carries the screwdriver to the container
    right.begin(frame=9, position=[0.42075, 0.00752, 0.26461], xyzw=[0.99921, 0.01339, 0.00946, -0.03629])
    right.translate([0.03208, -0.0353, 0.04408], turn_deg=[-26.86983, 5.74107, -10.08792], frames=9)
    right.translate([0.02848, -0.02422, -0.02586], turn_deg=[-17.71148, 26.15816, -5.68895], frames=5)

def phase_3_put_down_screwdriver(right):
    # 0.8–1.2 s · right hand puts the screwdriver into the container
    right.begin(frame=24, position=[0.4844, -0.06092, 0.25982], xyzw=[-0.87399, 0.07971, 0.30218, -0.37213])
    right.lower(meters=0.04127, drift_xy=[0.00381, -0.01051], turn_deg=[-4.06235, 10.08482, -1.62829], frames=6)
    right.close_at(frame=34)
    right.lift(meters=0.03244, drift_xy=[0.01307, 0.02602], turn_deg=[-2.32985, -8.35691, 9.47166], frames=5)

def phase_4_other_none(right):
    # 1.2–1.5 s · right hand moves away from the container
    right.begin(frame=36, position=[0.50573, -0.01425, 0.27585], xyzw=[-0.85226, 0.02161, 0.25602, -0.45568])
    right.translate([0.00138, 0.20595, 0.07849], turn_deg=[-3.40161, -9.32319, 30.30435], frames=5)
    right.translate([-0.00805, 0.09825, -0.00729], turn_deg=[-3.90405, 3.05125, 10.31536], frames=3)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_screwdriver(right)
    phase_2_carry_screwdriver(right)
    phase_3_put_down_screwdriver(right)
    phase_4_other_none(right)
    run_hands({'right': right}, frame_count=82, step=advance_frame)


perform()
