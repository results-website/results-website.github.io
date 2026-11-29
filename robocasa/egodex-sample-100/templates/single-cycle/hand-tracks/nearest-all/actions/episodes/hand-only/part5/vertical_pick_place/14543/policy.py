from timed_hand import TimedHand, run_hands


def phase_1_other_keychain(right):
    # 0–0.8 s · right hand moves toward keychain, picks it up, and holds it briefly before placing it down again
    right.begin(frame=0, position=[0.48181, -0.11945, 0.238], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.translate([-0.00264, 0.00933, 0.0011], turn_deg=[-1.33014, -1.32993, 1.31917], frames=6)
    right.translate([-0.04318, 0.11333, 0.00803], turn_deg=[-17.33523, -11.08244, 20.74115], frames=11)
    right.lower(meters=0.02786, drift_xy=[-0.00137, 0.02319], turn_deg=[-21.2478, 8.92451, 4.55578], frames=6)

def phase_2_carry_keychain(right):
    # 0.8–1.7 s · right hand carries keychain to container and places it inside
    right.begin(frame=24, position=[0.44015, 0.0288, 0.21553], xyzw=[0.90605, 0.26139, 0.00348, 0.33277])
    right.approach_grasp(start=24, at=25, locate=lambda: sample_grasp_pose('keychain'))
    right.close_at(frame=25)
    right.lift(meters=0.12205, drift_xy=[0.04372, 0.01363], turn_deg=[19.1395, -8.64458, -0.8037], frames=8)
    right.translate([0.06224, -0.02269, 0.04802], turn_deg=[9.2557, -8.6987, -12.40091], frames=5)
    right.translate([0.02652, -0.01951, -0.00865], turn_deg=[1.87302, -3.38927, -4.35827], frames=5)
    right.translate([-0.03481, -0.00171, -0.0095], turn_deg=[2.00864, 0.31203, 7.56109], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_keychain(right)
    phase_2_carry_keychain(right)
    run_hands({'right': right}, frame_count=54, step=advance_frame)


perform()
