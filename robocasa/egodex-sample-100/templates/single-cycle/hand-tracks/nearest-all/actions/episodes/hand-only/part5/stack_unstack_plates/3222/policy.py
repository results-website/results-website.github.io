from timed_hand import TimedHand, run_hands


def phase_1_carry_plate(right):
    # 0–0.6 s · Hand picks up blue plate and places it on the bed.
    right.begin(frame=0, position=[0.48195, -0.04372, 0.29686], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.approach_grasp(start=4, at=9, locate=lambda: sample_grasp_pose('plate'))
    right.close_at(frame=9)
    right.translate([-0.00777, 0.05948, -0.05379], turn_deg=[-36.16625, 12.03863, 20.94096], frames=17)

def phase_2_carry_plate(right):
    # 0.6–1.1 s · Hand picks up green plate and places it on the bed.
    right.begin(frame=18, position=[0.47768, 0.00928, 0.24775], xyzw=[-0.93199, -0.15954, 0.09478, -0.3114])
    right.translate([0.01236, -0.05411, -0.01052], turn_deg=[-1.82503, 3.07851, -22.69609], frames=8)
    right.lower(meters=0.01914, drift_xy=[-0.00421, 0.01208], turn_deg=[-4.33453, 8.00138, 7.80572], frames=6)

def phase_3_carry_plate(right):
    # 1.1–1.7 s · Hand picks up red plate and places it on the bed.
    right.begin(frame=33, position=[0.48454, -0.02598, 0.21724], xyzw=[-0.90728, -0.07214, 0.22078, -0.35057])
    right.translate([-0.0008, 0.02417, 0.01499], turn_deg=[0.18214, -8.07417, 9.43135], frames=17)

def phase_4_carry_plate(right):
    # 1.7–2.6 s · Hand picks up yellow plate and places it on the bed.
    right.begin(frame=51, position=[0.48308, 0.00399, 0.24206], xyzw=[-0.91654, -0.1233, 0.10351, -0.36611])
    right.translate([-0.02269, 0.0568, -0.00134], turn_deg=[-0.86695, -1.48843, 18.33651], frames=9)
    right.translate([0.01801, -0.03186, -0.01757], turn_deg=[-3.60475, 6.32533, -16.54586], frames=10)
    right.open_at(frame=73)
    right.lift(meters=0.02173, drift_xy=[-0.00911, 0.01214], turn_deg=[11.52896, -3.76224, 7.39124], frames=7)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_plate(right)
    phase_2_carry_plate(right)
    phase_3_carry_plate(right)
    phase_4_carry_plate(right)
    run_hands({'right': right}, frame_count=80, step=advance_frame)


perform()
