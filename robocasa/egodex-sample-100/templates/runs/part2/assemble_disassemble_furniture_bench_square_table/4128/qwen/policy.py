from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'square table'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.38882, -0.11809, 0.30597], [1, 0, 0, 0])
right.turn([-21.05598, 22.79085, 7.43415], [-0.005, 0.02882, 0.03683], 14)
right.translate([0.00745, 0.00105, 0.00837], [-10.21145, 0.05852, -2.89388], 14)
right.hold(15)
right.turn([26.15054, -12.68111, -9.73167], [0.01938, -0.03654, -0.05502], 14)
right.close_at(9)

run_together({'right': right}, 58, step=advance_frame)
