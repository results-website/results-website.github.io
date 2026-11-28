from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.3165, 0.10062, 0.30858], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.translate([0.00141, -0.00206, 0.00804], turn_deg=[-0.16195, -1.03493, -0.61879], frames=13)
    left.translate([0.05604, -0.02953, 0.0511], turn_deg=[0.90435, -2.10347, 2.47787], frames=7)
    left.translate([0.09529, -0.0663, -0.06944], turn_deg=[16.17088, -9.26011, 5.25717], frames=9)
    left.open_at(frame=31)
    left.lower(meters=0.04671, drift_xy=[0.01365, -0.00521], turn_deg=[16.85309, -8.96654, 2.61622], frames=9)
    left.hold(frames=74)
    left.lift(meters=0.05344, drift_xy=[-0.01983, 0.02591], turn_deg=[-10.39793, 3.76354, 3.81774], frames=7)
    left.close_at(frame=123)
    left.translate([-0.07794, 0.0327, 0.01994], turn_deg=[-11.13663, 4.62388, -4.81783], frames=6)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.26915, -0.08148, 0.2819], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([0.01927, 0.02287, 0.02645], turn_deg=[-18.30381, -12.02985, 3.47821], frames=18)
    right.translate([0.05527, 0.04061, -0.02088], turn_deg=[-34.96864, -30.1046, 4.5072], frames=6)
    right.translate([0.0456, 0.02538, -0.04785], turn_deg=[-12.98268, -2.50367, -3.48247], frames=6)
    right.lift(meters=0.0295, drift_xy=[0.00777, 0.00943], turn_deg=[10.25274, -8.14122, 3.13377], frames=16)
    right.translate([0.04656, -0.01703, 0.04013], turn_deg=[27.72906, 17.84496, -8.15763], frames=8)
    right.translate([0.04112, 4e-05, -0.00572], turn_deg=[22.33269, 14.16302, -5.2061], frames=10)
    right.turn(rotvec_deg=[-15.18771, -2.00218, 0.18683], drift_m=[-0.00556, -0.0001, -0.01526], frames=49)
    right.translate([-0.14408, -0.06815, 0.05301], turn_deg=[14.40208, 1.55369, 8.3712], frames=12)

    run_together({'left': left, 'right': right}, frame_count=126, step=advance_frame)

perform()
