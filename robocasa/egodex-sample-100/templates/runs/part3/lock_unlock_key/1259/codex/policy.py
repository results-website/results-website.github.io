from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'key'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48676, 0.17863, 0.31107], [1, 0, 0, 0])
left.turn([23.01438, -18.56429, -24.76923], [-0.01106, -0.00828, 0.00127], 52)
left.translate([-0.00304, -0.00364, 0.00392], [-8.69241, 1.60829, -1.7975], 52)
left.hold(52)
left.turn([10.54923, 13.5532, 19.88399], [-0.00302, 0.00149, -0.00059], 52)
left.open_at(5)
left.close_at(67)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47324, -0.17863, 0.32893], [1, 0, 0, 0])
right.turn([12.03268, 15.37974, 17.55042], [-0.02073, 0.03111, 0.02313], 52)
right.translate([-0.00919, 0.01403, 0.00548], [9.77461, 8.06934, -0.23245], 52)
right.translate([0.00671, -0.00183, -0.01871], [7.02128, 2.02372, 0.54439], 52)
right.turn([-20.15654, -15.85423, -17.59136], [0.01706, -0.03412, -0.00693], 52)
right.close_at(7)

run_together({'left': left, 'right': right}, 209, step=advance_frame)
