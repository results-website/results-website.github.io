from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.29645, 0.06256, 0.27337], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.lift(meters=0.02608, drift_xy=[0.02192, -0.0056], turn_deg=[1.32459, -5.93144, 2.13164], frames=12)
    left.translate([0.12611, -0.01699, -0.02742], turn_deg=[14.36889, -23.38757, 17.74918], frames=10)
    left.translate([0.03509, 0.00321, -0.03197], turn_deg=[2.88988, 1.08366, 9.132], frames=12)
    left.open_at(frame=121)
    left.hold(frames=87)
    left.lift(meters=0.03512, drift_xy=[-0.03044, 0.00379], turn_deg=[-4.57588, -2.50595, -6.3971], frames=7)
    left.translate([-0.11383, 0.01105, 0.01962], turn_deg=[-11.13873, 19.68901, -17.77958], frames=7)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.29417, -0.04107, 0.26545], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.turn(rotvec_deg=[-6.01027, -9.54251, -4.71486], drift_m=[0.01287, -0.0077, 0.00853], frames=8)
    right.translate([0.10923, -0.09144, 0.00828], turn_deg=[-35.50111, 2.55137, -29.1775], frames=8)
    right.lower(meters=0.04983, drift_xy=[0.02627, -0.02086], turn_deg=[9.83034, 21.73426, -7.84394], frames=7)
    right.translate([0.0089, 0.03976, 0.03693], turn_deg=[33.97042, 3.90419, -5.70685], frames=18)
    right.translate([0.01929, 0.04561, 0.03705], turn_deg=[-3.22273, -17.37517, 1.37121], frames=6)
    right.translate([0.0131, 0.03111, -0.0163], turn_deg=[-20.61959, -19.01084, 5.45357], frames=6)
    right.lower(meters=0.02185, drift_xy=[-0.00408, -0.00385], turn_deg=[0.4743, -0.36026, 6.28469], frames=69)
    right.lift(meters=0.04814, drift_xy=[-0.0296, -0.01665], turn_deg=[5.46121, -2.33464, -4.14429], frames=7)
    right.translate([-0.08165, 0.00778, 0.01943], turn_deg=[18.22433, 6.44337, 9.32594], frames=6)

    run_together({'left': left, 'right': right}, frame_count=136, step=advance_frame)

perform()
