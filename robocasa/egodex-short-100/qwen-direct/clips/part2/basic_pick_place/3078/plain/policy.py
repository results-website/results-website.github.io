# Grasp the bread slice
bread_pose = sample_grasp_pose("bread")
goto_pose(bread_pose[0], bread_pose[1])
close_gripper()

# Move to the bowl
bowl_pose = sample_grasp_pose("bowl")
goto_pose(bowl_pose[0], bowl_pose[1])

# Place the bread slice into the bowl
open_gripper()
