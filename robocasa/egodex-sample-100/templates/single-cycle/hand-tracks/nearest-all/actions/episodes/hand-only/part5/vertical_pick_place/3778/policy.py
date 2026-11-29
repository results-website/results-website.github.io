from timed_hand import TimedHand, run_hands


def phase_1_carry_lid(right):
    # 0–0.4 s · picks up the lid
    right.begin(frame=0, position=[0.47054, -0.03325, 0.27794], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=5)
    right.translate([-0.01135, 0.11075, -0.02973], turn_deg=[-71.9776, 7.37992, 40.70174], frames=11)

def phase_2_carry_lid(right):
    # 0.4–1.8 s · places the lid inside the container
    right.begin(frame=12, position=[0.45811, 0.08251, 0.23645], xyzw=[-0.72321, -0.33889, 0.08559, -0.59564])
    right.turn(rotvec_deg=[-11.99181, 0.89222, 1.77793], drift_m=[-0.00182, -0.00025, 0.00331], frames=11)
    right.lift(meters=0.14163, drift_xy=[0.04717, -0.0595], turn_deg=[13.24673, -9.44837, -12.6679], frames=5)
    right.translate([0.0595, -0.08114, -0.00011], turn_deg=[-8.05485, 2.30938, -18.97375], frames=5)
    right.lower(meters=0.04035, drift_xy=[0.0092, -0.02916], turn_deg=[-6.97777, 9.7743, -6.70934], frames=5)
    right.hold(frames=7)
    right.translate([-0.06745, 0.09177, 0.01031], turn_deg=[19.56611, -23.74305, 23.63813], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_lid(right)
    phase_2_carry_lid(right)
    run_hands({'right': right}, frame_count=71, step=advance_frame)


perform()
