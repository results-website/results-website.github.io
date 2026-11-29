# Grasp the plush rabbit
rabbit_pose = sample_grasp_pose("rabbit")
goto_pose(rabbit_pose[0], rabbit_pose[1])
close_gripper()

# Lift the plush rabbit
goto_pose(rabbit_pose[0] + np.array([0, 0, 0.1]), rabbit_pose[1])

# Place the plush rabbit back on the table
goto_pose(rabbit_pose[0] + np.array([0, 0, 0.0]), rabbit_pose[1])
open_gripper()
