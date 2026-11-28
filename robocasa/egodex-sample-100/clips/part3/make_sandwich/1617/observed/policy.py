from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.47734, -0.00085, 0.24166], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.hold(frames=36)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.48162, -0.088, 0.31933], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lower(meters=0.05604, drift_xy=[0.01971, 0.01533], turn_deg=[-20.86383, 21.26223, -3.48837], frames=11)
    right.translate([0.00332, 0.02897, 0.0238], turn_deg=[-9.04568, 9.58508, -2.43043], frames=4)
    right.translate([-0.01181, 0.11957, 0.08548], turn_deg=[58.49367, 5.26719, 15.46397], frames=9)
    right.translate([0.00083, 0.02313, -0.00775], turn_deg=[-24.00764, -30.49426, -9.82338], frames=12)

    run_together({'left': left, 'right': right}, frame_count=37, step=advance_frame)

perform()
