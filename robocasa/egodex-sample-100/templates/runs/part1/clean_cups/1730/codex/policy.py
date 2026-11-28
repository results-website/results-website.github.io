from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cups'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50892, 0.12233, 0.30582], [1, 0, 0, 0])
left.translate([0.00025, -0.00128, -0.00114], [-0.16023, -11.30844, 4.9107], 75)
left.translate([-0.00092, -0.00032, 0.00198], [9.58848, -7.35133, -2.87963], 75)
left.hold(74)
left.turn([-34.30335, 50.94582, -17.2327], [-0.00078, 0.00013, -0.00136], 75)
left.open_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45108, -0.12233, 0.33418], [1, 0, 0, 0])
right.turn([5.61749, 25.97338, -0.7927], [-0.00747, 0.03015, -0.00687], 75)
right.turn([-26.16939, -17.24662, 24.04084], [-0.01172, 0.04924, -0.01986], 75)
right.turn([-11.16585, -16.04951, -14.90563], [0.00099, -0.00369, 0.00517], 74)
right.translate([-0.00331, 0.00649, -0.00101], [-1.60512, 11.07919, 4.39083], 75)
right.open_at(5)
right.close_at(35)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
