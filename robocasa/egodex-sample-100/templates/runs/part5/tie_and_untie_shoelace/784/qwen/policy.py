from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'shoelace'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50237, 0.15215, 0.31883], [1, 0, 0, 0])
left.translate([0.10252, -0.05236, -0.04942], [9.53694, 30.11348, -55.2743], 88)
left.turn([6.98982, 11.36899, 40.59406], [0.00855, 0.03928, -0.01581], 88)
left.turn([20.70022, -11.82749, -33.69322], [0.0094, -0.04561, -0.02716], 87)
left.translate([-0.0041, 0.06261, 0.00552], [-5.70087, 6.00365, 15.26186], 88)
left.close_at(1)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45763, -0.15215, 0.32117], [1, 0, 0, 0])
right.translate([0.1544, 0.12723, 0.14182], [5.08341, 40.00128, 62.74079], 88)
right.translate([0.00745, -0.0515, -0.01037], [5.31231, 1.76289, -18.84586], 88)
right.translate([0.01436, 0.03124, -0.02426], [-6.52094, 1.89772, 22.31444], 87)
right.turn([-3.01519, -14.23118, -43.73427], [0.00928, -0.04817, -0.0171], 88)
right.close_at(0)

run_together({'left': left, 'right': right}, 352, step=advance_frame)
