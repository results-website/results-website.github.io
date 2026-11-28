from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.39179, -0.07459, 0.26034], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.turn(rotvec_deg=[21.35842, -0.98536, 1.41355], drift_m=[-0.00405, -0.00137, -0.00028], frames=41)
    left.turn(rotvec_deg=[-15.44033, -6.67888, -3.49185], drift_m=[0.00104, -0.00075, -0.00044], frames=38)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.59347, 0.20844, 0.26296], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=1)
    right.lower(meters=0.02392, drift_xy=[-0.00953, -0.00187], turn_deg=[-6.29198, 5.84128, 2.49453], frames=19)
    right.lift(meters=0.06389, drift_xy=[-0.01555, -0.01525], turn_deg=[-0.08439, -0.26714, 1.2195], frames=16)
    right.translate([0.03636, -0.06262, 0.02083], turn_deg=[4.0764, 2.78866, -2.38511], frames=16)
    right.translate([0.0453, -0.04855, -0.02611], turn_deg=[1.31168, 10.34258, -13.162], frames=12)
    right.close_at(frame=70)
    right.translate([0.02042, -0.00732, 0.01173], turn_deg=[6.09944, -5.71947, -4.7287], frames=16)

    run_together({'left': left, 'right': right}, frame_count=80, step=advance_frame)

perform()
