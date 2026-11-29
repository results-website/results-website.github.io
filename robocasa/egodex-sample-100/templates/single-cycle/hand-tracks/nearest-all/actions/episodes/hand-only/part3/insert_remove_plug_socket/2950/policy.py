from timed_hand import TimedHand, run_hands


def phase_1_other_power_strip(left):
    # 0–0.8 s · adjusts position of power strip on bed
    left.begin(frame=0, position=[0.47136, 0.08386, 0.27761], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lower(meters=0.03008, drift_xy=[0.01657, 0.00946], turn_deg=[29.40882, -3.92716, 9.61109], frames=7)
    left.translate([0.02623, -0.03684, -0.01216], turn_deg=[16.43666, 4.77975, -7.89358], frames=16)

def phase_2_other_power_strip(left, right):
    # 0.8–2.4 s · unplugs white plug from power strip
    left.begin(frame=24, position=[0.51799, 0.06584, 0.26803], xyzw=[0.95268, 0.01088, -0.00336, -0.30377])
    left.lift(meters=0.10754, drift_xy=[-0.02053, 0.0311], turn_deg=[-55.74897, 2.4243, 1.77376], frames=4)
    left.close_at(frame=30)
    left.translate([-0.03137, -0.0154, 0.02831], turn_deg=[-9.59787, -3.52404, -6.80161], frames=2)
    left.translate([-0.0521, -0.06393, -0.02513], turn_deg=[8.7515, 6.46836, -15.47127], frames=3)
    left.lower(meters=0.09238, drift_xy=[-0.03688, -0.04731], turn_deg=[15.29908, 18.54068, -8.38947], frames=4)
    left.open_at(frame=40)
    left.lower(meters=0.03744, drift_xy=[0.02458, 0.02497], turn_deg=[-1.16287, 12.27421, 12.80633], frames=4)
    left.translate([0.10479, 0.01693, 0.03332], turn_deg=[-8.26951, -9.55672, 13.29821], frames=8)
    left.close_at(frame=51)
    left.lift(meters=0.02623, drift_xy=[0.00164, 0.00607], turn_deg=[1.96514, -20.63272, 8.2853], frames=12)
    left.lift(meters=0.0325, drift_xy=[-0.01237, 0.00474], turn_deg=[1.87005, -7.51592, 0.91878], frames=2)
    left.lift(meters=0.16253, drift_xy=[-0.08122, 0.04079], turn_deg=[-22.22895, -20.52466, -8.75525], frames=4)
    left.translate([-0.02187, -0.01168, -0.01261], turn_deg=[2.27953, 9.83665, -12.17846], frames=4)
    right.begin(frame=24, position=[0.44074, -0.19358, 0.2658], xyzw=[0.99124, -0.05663, -0.10885, 0.04886])
    right.translate([0.00974, 0.07872, 0.02478], turn_deg=[-22.25398, -0.05144, 12.90532], frames=6)
    right.open_at(frame=32)
    right.translate([0.03619, 0.11172, -0.06551], turn_deg=[-24.57672, 11.15686, 12.83499], frames=9)
    right.hold(frames=32)

def phase_3_other_white_plug(left, right):
    # 2.4–3.1 s · holds white plug after unplugging from power strip
    left.begin(frame=72, position=[0.38757, 0.04652, 0.46273], xyzw=[0.90332, -0.16769, -0.01084, 0.39468])
    left.lower(meters=0.14577, drift_xy=[0.02077, -0.04113], turn_deg=[-0.94893, 30.59029, -12.74264], frames=8)
    left.lower(meters=0.05545, drift_xy=[-0.00362, -0.01467], turn_deg=[9.90606, 14.82216, -3.89934], frames=12)
    right.begin(frame=72, position=[0.4806, -0.01943, 0.2296], xyzw=[-0.87186, -0.14387, 0.16626, -0.43763])
    right.translate([-0.01675, -0.10533, 0.05773], turn_deg=[16.70561, -7.10359, -17.44601], frames=7)
    right.translate([-0.02657, -0.0529, -0.02732], turn_deg=[6.04359, -7.9511, -8.88999], frames=13)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_power_strip(left)
    phase_2_other_power_strip(left, right)
    phase_3_other_white_plug(left, right)
    run_hands({'left': left, 'right': right}, frame_count=93, step=advance_frame)


perform()
