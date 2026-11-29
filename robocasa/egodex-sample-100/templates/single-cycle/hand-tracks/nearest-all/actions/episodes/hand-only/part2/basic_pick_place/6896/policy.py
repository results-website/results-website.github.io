from timed_hand import TimedHand, run_hands


def phase_1_other_rubber_duck(right):
    # 0–0.8 s · Hand moves toward the rubber duck and hovers over it.
    right.begin(frame=0, position=[0.52517, -0.18868, 0.23625], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.00432, 0.00962, -0.00195], turn_deg=[5.33055, 6.27292, 4.42912], frames=14)
    right.open_at(frame=20)
    right.translate([-0.0601, 0.10112, 0.07831], turn_deg=[-0.64293, -5.7133, 14.24213], frames=9)

def phase_2_use_tool_rubber_duck(right):
    # 0.8–2.9 s · Hand picks up the rubber duck and places it into the dustpan.
    right.begin(frame=24, position=[0.45316, -0.05852, 0.31326], xyzw=[0.98516, 0.17017, -0.01808, -0.01311])
    right.translate([0.00193, 0.13, -0.00322], turn_deg=[-18.43985, 5.83504, 6.9491], frames=12)
    right.lower(meters=0.09643, drift_xy=[-0.01334, 0.07007], turn_deg=[-10.54539, 11.10283, 5.93836], frames=13)
    right.lift(meters=0.01643, drift_xy=[0.00223, -0.00502], turn_deg=[4.54156, -2.48218, 1.14496], frames=5)
    right.translate([0.02918, -0.06234, 0.06255], turn_deg=[6.26326, -5.84335, -9.33625], frames=8)
    right.translate([0.01855, -0.06154, -0.02181], turn_deg=[1.50827, 1.70131, -6.40545], frames=7)
    right.lower(meters=0.03959, drift_xy=[-0.00624, -0.02059], turn_deg=[-3.59235, 3.90106, -1.67702], frames=8)
    right.lift(meters=0.03167, drift_xy=[-0.00246, -0.02979], turn_deg=[6.76546, -4.69695, -1.88096], frames=9)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_rubber_duck(right)
    phase_2_use_tool_rubber_duck(right)
    run_hands({'right': right}, frame_count=89, step=advance_frame)


perform()
