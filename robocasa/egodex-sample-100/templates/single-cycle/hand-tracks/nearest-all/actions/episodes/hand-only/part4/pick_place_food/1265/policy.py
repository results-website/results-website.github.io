from timed_hand import TimedHand, run_hands


def phase_1_carry_plate(right):
    # 0–0.4 s · Hand picks up the plate with fruits on it.
    right.begin(frame=0, position=[0.40796, 0.01282, 0.21689], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.05455, drift_xy=[0.02345, -0.03286], turn_deg=[5.58933, -19.11468, -15.82956], frames=11)

def phase_2_carry_melon(right):
    # 0.4–1 s · Hand carries the melon from the plate to the basket.
    right.begin(frame=12, position=[0.4476, -0.04352, 0.27449], xyzw=[0.9702, -0.17928, 0.15627, -0.04637])
    right.open_at(frame=15)
    right.translate([0.0221, -0.04496, -0.03841], turn_deg=[2.80566, 19.49806, -13.78734], frames=7)
    right.lift(meters=0.0162, drift_xy=[0.00379, -0.00194], turn_deg=[6.66334, -3.31805, -0.11817], frames=10)

def phase_3_carry_plate(right):
    # 1–2.1 s · Hand carries the plate away from the basket.
    right.begin(frame=30, position=[0.47824, -0.09834, 0.27964], xyzw=[-0.94549, 0.30754, -0.00922, 0.1067])
    right.lift(meters=0.11385, drift_xy=[0.03116, 0.01269], turn_deg=[12.25027, -10.2879, -4.14374], frames=7)
    right.translate([0.01799, 0.11089, 0.0207], turn_deg=[-4.3736, -1.02516, 18.44928], frames=5)
    right.translate([0.03418, 0.0662, -0.03766], turn_deg=[-17.7945, 3.67172, 0.57433], frames=6)
    right.lower(meters=0.0397, drift_xy=[-0.00026, 0.01122], turn_deg=[-5.59709, 18.33978, 9.61424], frames=6)
    right.approach_grasp(start=43, at=58, locate=lambda: sample_grasp_pose('plate'))
    right.close_at(frame=58)
    right.translate([-0.03694, -0.06962, 0.0428], turn_deg=[6.04312, -16.28369, -0.1934], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_plate(right)
    phase_2_carry_melon(right)
    phase_3_carry_plate(right)
    run_hands({'right': right}, frame_count=65, step=advance_frame)


perform()
