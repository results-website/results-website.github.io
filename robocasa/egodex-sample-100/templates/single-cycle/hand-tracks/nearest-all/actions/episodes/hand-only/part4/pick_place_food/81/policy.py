from timed_hand import TimedHand, run_hands


def phase_1_carry_cherry_tomato(right):
    # 0–0.3 s · Hand picks up cherry tomato from plate.
    right.begin(frame=0, position=[0.48429, -0.17387, 0.26856], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=8)

def phase_2_carry_cherry_tomato(right):
    # 0.3–0.7 s · Hand carries cherry tomato to basket and places it inside.
    right.begin(frame=9, position=[0.48312, -0.14716, 0.27852], xyzw=[0.99569, 0.01727, 0.01365, 0.09011])
    right.translate([-0.0145, 0.12618, -0.01388], turn_deg=[-35.57979, 5.37915, 27.07945], frames=6)
    right.open_at(frame=17)
    right.lower(meters=0.04192, drift_xy=[-0.00954, 0.03526], turn_deg=[-15.11117, 9.9826, 7.15981], frames=5)

def phase_3_other_none(right):
    # 0.7–2 s · Hand moves away from basket and remains idle.
    right.begin(frame=21, position=[0.45753, 0.01786, 0.21983], xyzw=[-0.80583, -0.34049, 0.11023, -0.47176])
    right.close_at(frame=24)
    right.lift(meters=0.01919, drift_xy=[0.00346, 0.00796], turn_deg=[0.91176, -5.8103, -1.94969], frames=5)
    right.lift(meters=0.13635, drift_xy=[-0.01148, 0.07752], turn_deg=[28.54302, -16.81264, 2.07198], frames=7)
    right.translate([0.03172, 0.01041, -0.03229], turn_deg=[-13.12924, 9.11536, -8.16001], frames=7)
    right.translate([0.00556, -0.12414, 0.0362], turn_deg=[22.00553, -12.04479, -13.50391], frames=7)
    right.translate([0.00688, -0.18277, -0.09659], turn_deg=[18.23013, 6.16107, -25.17707], frames=7)
    right.translate([-0.01098, -0.04214, -0.00372], turn_deg=[28.82801, -12.9979, 0.47957], frames=5)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_cherry_tomato(right)
    phase_2_carry_cherry_tomato(right)
    phase_3_other_none(right)
    run_hands({'right': right}, frame_count=64, step=advance_frame)


perform()
