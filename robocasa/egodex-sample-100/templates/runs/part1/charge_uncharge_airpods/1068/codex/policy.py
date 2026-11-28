from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'airpods'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.47965, 0.13281, 0.32451], [1, 0, 0, 0])
left.translate([-0.00883, -0.00305, 0.00918], [7.12567, -0.61422, -15.65117], 10)
left.translate([-0.00786, -0.00069, 0.01325], [-5.80743, 0.0302, -6.08192], 10)
left.translate([0.04555, 0.04446, 0.00098], [-8.77969, -5.36146, 14.41681], 9)
left.translate([0.00857, -0.00455, -0.01909], [8.53645, 5.65522, 17.83914], 10)
left.close_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.48035, -0.13281, 0.31549], [1, 0, 0, 0])
right.turn([-17.94682, 2.01958, 23.34048], [-0.00215, 0.0127, 0.00131], 10)
right.turn([32.80894, 3.65971, -2.3572], [-0.00147, 0.00283, -0.00393], 10)
right.translate([0.00364, -0.0544, 0.03222], [2.55711, 3.28092, -15.84675], 9)
right.translate([0.00387, 0.00264, -0.00802], [-15.65294, 10.99309, -7.97653], 10)
right.open_at(4)

run_together({'left': left, 'right': right}, 40, step=advance_frame)
