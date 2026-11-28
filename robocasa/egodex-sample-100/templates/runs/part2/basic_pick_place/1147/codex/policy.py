from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'chess piece'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.4285, -0.3269, 0.35592], [1, 0, 0, 0])
right.lift(0.02301, [0.00497, -0.00186], [0.05733, 2.57468, 3.05395], 13)
right.lift(0.10446, [0.01979, 0.07486], [-9.97944, 16.41803, 15.12916], 12)
right.turn([-24.64751, 21.45033, -0.47257], [0.01304, 0.0275, -0.04973], 13)
right.lift(0.03775, [0.03452, 0.02598], [5.00151, -12.7288, -2.47186], 12)
right.translate([0.03558, 0.04407, -0.02258], [3.33249, 0.90387, -3.71969], 13)
right.translate([-0.01543, 0.02586, -0.00931], [-2.03841, -3.66923, 10.07331], 13)
right.translate([-0.08275, -0.08498, 0.00239], [7.45765, 0.71146, 6.19466], 12)
right.lower(0.08104, [-0.03272, -0.06972], [17.05542, -10.66262, -8.53152], 13)
right.close_at(0)

run_together({'right': right}, 102, step=advance_frame)
