from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plates'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.45716, -0.10853, 0.31806], [1, 0, 0, 0])
right.translate([-0.01385, 0.03428, -0.01751], [-1.62795, -4.45831, 6.14289], 75)
right.stroke([0.07428, -0.0355, 0.0027], [-10.13641, 9.70416, -20.31923], 47)
right.stroke([-0.06813, 0.00971, 0.01076], [34.29736, 5.02069, 20.22636], 28)
right.turn([-28.05674, -17.40976, 1.93812], [-0.00151, 0.0099, 0.01408], 74)
right.stroke([0.12487, 0.04692, -0.0018], [-4.01868, 8.97245, -13.25816], 28)
right.stroke([-0.1138, -0.09794, 0.01991], [-27.30085, -29.64437, -5.74], 47)
right.close_at(10)

run_together({'right': right}, 300, step=advance_frame)
