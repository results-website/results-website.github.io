from timed_hand import TimedHand, run_hands


def phase_1_carry_rubber_duck(right):
    # 0–0.7 s · picks up rubber duck
    right.begin(frame=0, position=[0.48741, -0.11308, 0.27653], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.translate([-0.02052, 0.08821, -0.0204], turn_deg=[-29.13569, 1.62424, 20.85994], frames=11)
    right.approach_grasp(start=4, at=19, locate=lambda: sample_grasp_pose('rubber duck'))
    right.close_at(frame=19)
    right.translate([0.00936, 0.04089, -0.04109], turn_deg=[-25.39535, -2.76239, 8.47444], frames=9)

def phase_2_carry_rubber_duck(right):
    # 0.7–1.7 s · carries duck to container
    right.begin(frame=21, position=[0.47797, 0.02062, 0.21823], xyzw=[0.85464, 0.23889, -0.00262, 0.461])
    right.lift(meters=0.1324, drift_xy=[0.0526, -0.0174], turn_deg=[14.07632, -13.65642, -9.32139], frames=9)
    right.translate([0.07091, -0.04457, 0.01492], turn_deg=[6.30939, -10.63288, -12.22502], frames=6)
    right.hold(frames=6)
    right.translate([-0.06503, 0.03839, -0.00027], turn_deg=[8.84026, -2.55804, 17.93296], frames=8)

def phase_3_other_rubber_duck(right):
    # 1.7–2.4 s · releases duck into water
    right.begin(frame=51, position=[0.51205, 0.00657, 0.3457], xyzw=[0.94004, 0.13104, 0.23099, 0.21399])
    right.lower(meters=0.10286, drift_xy=[-0.0465, 0.01259], turn_deg=[-3.9037, 18.32593, 9.35108], frames=8)
    right.open_at(frame=61)
    right.close_at(frame=71)
    right.turn(rotvec_deg=[7.44979, 6.43358, -4.94489], drift_m=[0.00493, -0.01197, 0.00407], frames=12)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_rubber_duck(right)
    phase_2_carry_rubber_duck(right)
    phase_3_other_rubber_duck(right)
    run_hands({'right': right}, frame_count=78, step=advance_frame)


perform()
