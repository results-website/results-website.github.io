from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.57602, 0.01078, 0.24209], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.translate([-0.00875, -0.00466, 0.00365], turn_deg=[2.98033, -5.26792, -2.88538], frames=13)
    left.translate([-0.08799, 0.01727, 0.02693], turn_deg=[1.24613, -18.08633, -8.38692], frames=14)
    left.translate([-0.00386, -0.00776, -0.00722], turn_deg=[1.40036, 3.24429, -0.96612], frames=61)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.52519, -0.07509, 0.28817], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.translate([-0.08362, 0.05827, -0.03608], turn_deg=[-28.17331, 16.32905, 30.39541], frames=9)
    right.translate([-0.0152, -4e-05, -0.0114], turn_deg=[-8.23761, -0.58836, 1.23008], frames=5)
    right.translate([0.00672, 0.00147, 0.00648], turn_deg=[1.58837, -2.50551, -2.29632], frames=5)
    right.translate([0.06005, -0.0018, 0.05186], turn_deg=[46.78621, 20.46632, -27.18393], frames=11)
    right.turn(rotvec_deg=[-12.31399, -3.26274, 0.10875], drift_m=[-0.00575, 0.0046, -0.01451], frames=58)

    run_together({'left': left, 'right': right}, frame_count=89, step=advance_frame)

perform()
