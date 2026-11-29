from timed_hand import TimedHand, run_hands


def phase_1_roll_dice(right):
    # 0–2 s · hand rolls dice on fabric surface
    right.begin(frame=0, position=[0.48259, -0.09059, 0.38832], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.0229, drift_xy=[0.00173, 0.0172], turn_deg=[-6.79627, 7.38424, 5.35296], frames=3)
    right.open_at(frame=4)
    right.lower(meters=0.13042, drift_xy=[-0.02685, 0.08095], turn_deg=[-38.78991, 26.11627, 20.14239], frames=6)
    right.close_at(frame=16)
    right.translate([-0.0336, 0.07973, -0.01475], turn_deg=[-6.43095, -13.2178, 19.27363], frames=7)
    right.lift(meters=0.04304, drift_xy=[0.03, -0.01918], turn_deg=[27.76529, -6.52739, -8.81991], frames=8)
    right.translate([0.04596, -0.0867, 0.05138], turn_deg=[77.27873, 37.17828, -19.48464], frames=5)
    right.translate([0.01036, -0.03562, -0.00655], turn_deg=[29.02895, 13.57744, -2.57868], frames=3)
    right.turn(rotvec_deg=[-2.27984, 4.61527, 9.68729], drift_m=[-0.00151, 0.00875, 0.00126], frames=11)
    right.translate([-0.03024, 0.05589, -0.02621], turn_deg=[-79.70811, -26.34404, 32.25372], frames=8)
    right.turn(rotvec_deg=[-9.70973, -5.43908, 4.85047], drift_m=[-0.0049, -0.01103, 0.00989], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_roll_dice(right)
    run_hands({'right': right}, frame_count=62, step=advance_frame)


perform()
