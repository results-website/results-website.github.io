from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.51603, 0.06977, 0.29553], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=8)
    left.lower(meters=0.05843, drift_xy=[-0.02007, -0.02415], turn_deg=[33.25443, 6.14722, -12.40551], frames=14)
    left.translate([-0.04891, -0.05257, 0.0466], turn_deg=[-17.47554, -3.6734, -21.54649], frames=21)
    left.close_at(frame=41)
    left.lift(meters=0.02263, drift_xy=[0.01166, 0.01219], turn_deg=[-13.72312, 5.79172, 3.2887], frames=10)
    left.translate([0.04076, 0.04751, 0.01599], turn_deg=[-16.44545, 7.62299, 18.7433], frames=7)
    left.lower(meters=0.01995, drift_xy=[0.0084, 0.00618], turn_deg=[17.13358, -1.68653, 6.42303], frames=10)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.48025, -0.03617, 0.32267], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.close_at(frame=14)
    right.lower(meters=0.06025, drift_xy=[0.01346, 0.00316], turn_deg=[-15.82785, 17.37716, -2.04256], frames=16)
    right.translate([-0.03855, 0.03304, 0.00372], turn_deg=[-3.13908, -6.45268, 20.2044], frames=17)
    right.lift(meters=0.02292, drift_xy=[0.00653, -0.00744], turn_deg=[8.77748, -3.38625, -2.97395], frames=16)
    right.lower(meters=0.03289, drift_xy=[0.00175, 0.00035], turn_deg=[-10.27645, 8.02284, 0.86762], frames=13)

    run_together({'left': left, 'right': right}, frame_count=63, step=advance_frame)

perform()
