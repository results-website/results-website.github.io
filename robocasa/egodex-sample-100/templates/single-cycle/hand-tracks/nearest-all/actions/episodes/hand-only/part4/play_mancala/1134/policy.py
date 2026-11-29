from timed_hand import TimedHand, run_hands


def phase_1_carry_marble(right):
    # 0–0.8 s · Hand picks up a marble from the tray.
    right.begin(frame=0, position=[0.49607, 0.0, 0.33572], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=10)
    right.translate([-0.01013, 0.01338, -0.00534], turn_deg=[-2.50659, 2.38438, 1.53256], frames=12)
    right.translate([-0.02051, 0.14125, -0.05436], turn_deg=[-8.90092, 19.55728, 13.4369], frames=11)

def phase_2_carry_marble(right):
    # 0.8–2.2 s · Hand carries the marble to another position on the tray.
    right.begin(frame=24, position=[0.47109, 0.1791, 0.27158], xyzw=[0.96622, 0.13179, -0.1974, 0.10039])
    right.translate([0.02605, 0.0472, -0.04301], turn_deg=[-7.59053, 3.65248, -2.15723], frames=8)
    right.translate([-0.02243, 0.01738, -0.00846], turn_deg=[-16.92445, -14.66819, 0.58267], frames=23)
    right.lift(meters=0.02198, drift_xy=[0.00365, -0.00227], turn_deg=[22.24382, -1.42067, 2.79575], frames=10)

def phase_3_carry_marble(right):
    # 2.2–3 s · Hand places the marble down on the tray.
    right.begin(frame=66, position=[0.48301, 0.22162, 0.26607], xyzw=[0.98756, 0.09317, -0.08568, 0.09333])
    right.approach_grasp(start=66, at=66, locate=lambda: sample_grasp_pose('marble'))
    right.close_at(frame=66)
    right.translate([0.02124, -0.14691, 0.05764], turn_deg=[13.89659, -1.90018, -13.42737], frames=6)
    right.translate([0.00124, -0.12237, -0.02865], turn_deg=[1.85343, 2.98885, -13.18056], frames=5)
    right.lower(meters=0.0474, drift_xy=[-0.00145, -0.04245], turn_deg=[3.20209, 6.17566, -4.19726], frames=12)

def phase_4_carry_marble(right):
    # 3–4.9 s · Hand picks up another marble and moves it around the tray.
    right.begin(frame=90, position=[0.50368, -0.09114, 0.24835], xyzw=[0.97222, -0.16482, -0.14368, -0.08349])
    right.translate([-0.02393, 0.00031, 0.01397], turn_deg=[-1.79492, 3.52938, 12.132], frames=25)
    right.translate([-0.03805, 0.08685, -0.01882], turn_deg=[-4.02007, 1.0937, 17.92134], frames=31)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_marble(right)
    phase_2_carry_marble(right)
    phase_3_carry_marble(right)
    phase_4_carry_marble(right)
    run_hands({'right': right}, frame_count=149, step=advance_frame)


perform()
