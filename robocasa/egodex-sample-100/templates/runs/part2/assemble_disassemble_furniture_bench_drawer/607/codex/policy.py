from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'drawer'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.53586, 0.17717, 0.31789], [1, 0, 0, 0])
left.translate([-0.00366, -0.00056, 0.01244], [6.59617, -6.21187, -1.81136], 11)
left.turn([29.82284, -17.22054, -1.20669], [-0.01632, -0.01186, 0.02295], 11)
left.hold(10)
left.turn([-30.31302, 12.42105, 9.43798], [0.01428, 0.00676, -0.03867], 11)
left.open_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.42414, -0.17717, 0.32211], [1, 0, 0, 0])
right.translate([-0.00393, 0.00662, 0.00643], [-16.17271, -12.86114, -7.83499], 11)
right.translate([0.06376, 0.07361, 0.05175], [-27.34634, -13.22698, -32.90118], 11)
right.translate([-0.02053, -0.02135, -0.0218], [-0.2795, -2.79692, 1.80606], 10)
right.translate([-0.08095, -0.02793, -0.0293], [5.53591, 4.04483, 29.41473], 11)
right.open_at(1)
right.close_at(27)

run_together({'left': left, 'right': right}, 44, step=advance_frame)
