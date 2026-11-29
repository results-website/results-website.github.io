# Grasp the bread
bread_pose = sample_grasp_pose("bread")
goto_pose(bread_pose[0], bread_pose[1])
close_gripper()

# Lift the bread
goto_pose(bread_pose[0] + np.array([0, 0, 0.1]), bread_pose[1])

# Place the bread vertically
goto_pose(bread_pose[0] + np.array([0, 0, 0.05]), bread_pose[1])
open_gripper()
