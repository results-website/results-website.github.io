from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'dice'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48869, -0.16699, 0.31875], [1, 0, 0, 0])
right.translate([0.17714, 0.10538, 0.04228], [-38.46544, 30.01664, -3.92917], 53)
right.lift(0.02246, [-0.01953, 0.00857], [2.2831, 0.44993, 18.27867], 53)
right.stroke([-0.05948, -0.00166, 0.05078], [128.40977, -1.9128, -28.33091], 20)
right.stroke([0.01676, 0.02801, -0.06741], [-44.76667, 8.03958, -1.16584], 32)
right.translate([-0.09334, -0.09857, -0.04264], [-38.82328, -8.63556, 16.40654], 53)
right.close_at(0)

run_together({'right': right}, 212, step=advance_frame)
