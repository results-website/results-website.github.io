from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cloud slime'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.46873, 0.15998, 0.32496], [1, 0, 0, 0])
left.translate([-0.00222, -0.00242, 0.00336], [-2.05331, 7.27715, -0.39371], 75)
left.translate([-0.00708, -0.00568, 0.00403], [0.38787, 1.77781, -5.34941], 75)
left.hold(74)
left.hold(75)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.49127, -0.15998, 0.31504], [1, 0, 0, 0])
right.translate([-0.00622, 0.0066, 0.00119], [22.0573, 6.36062, -6.29458], 75)
right.turn([-31.64807, -14.1311, -20.01126], [-0.00362, 0.00317, 0.0026], 75)
right.turn([56.98023, 23.25812, 20.55407], [0.00661, -0.02144, 0.00706], 74)
right.turn([-41.74122, -12.23709, 5.98622], [0.00138, 0.01127, -0.01802], 75)
right.close_at(0)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
