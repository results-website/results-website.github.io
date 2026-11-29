from timed_hand import TimedHand, run_hands


def phase_1_carry_toy_car(right):
    # 0–0.8 s · The right hand picks up a small white toy car from the red surface.
    right.begin(frame=0, position=[0.48138, -0.0396, 0.25614], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=15)
    right.lift(meters=0.01427, drift_xy=[-0.0026, 0.01159], turn_deg=[-5.63529, 24.37782, -2.61912], frames=8)

def phase_2_carry_yellow_block(right):
    # 0.8–1.4 s · The right hand picks up a yellow block from the red surface.
    right.begin(frame=24, position=[0.47952, -0.02405, 0.2735], xyzw=[0.96896, -0.02623, -0.23914, 0.05699])
    right.open_at(frame=24)
    right.lower(meters=0.05622, drift_xy=[0.0054, 0.02308], turn_deg=[-9.25337, 22.13214, -8.11253], frames=17)

def phase_3_carry_yellow_block(right):
    # 1.4–2.5 s · The right hand places the yellow block onto the blue plate.
    right.begin(frame=42, position=[0.48589, -0.00273, 0.21764], xyzw=[0.89438, -0.10113, -0.41851, 0.12126])
    right.translate([-0.00888, 0.07308, 0.07358], turn_deg=[7.37068, -8.1019, 10.30805], frames=14)
    right.translate([-0.024, 0.05373, -0.04441], turn_deg=[-4.485, 0.75751, 10.05783], frames=7)
    right.translate([0.00892, -0.02652, 0.01973], turn_deg=[10.24862, -1.24192, -1.41995], frames=11)

def phase_4_other_none(right):
    # 2.5–2.7 s · The right hand releases the yellow block after placing it on the plate.
    right.begin(frame=75, position=[0.4636, 0.0862, 0.27637], xyzw=[0.9369, 0.0947, -0.33473, 0.03477])
    right.translate([-0.01353, -0.0143, 0.01954], turn_deg=[30.65907, 12.82418, 4.92309], frames=5)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_toy_car(right)
    phase_2_carry_yellow_block(right)
    phase_3_carry_yellow_block(right)
    phase_4_other_none(right)
    run_hands({'right': right}, frame_count=83, step=advance_frame)


perform()
