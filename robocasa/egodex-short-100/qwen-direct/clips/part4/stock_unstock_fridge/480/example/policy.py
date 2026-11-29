# Open the fridge door
p, q = sample_grasp_pose("fridge door")
goto_pose(p, q, z_approach=0.06)
open_gripper()
close_gripper()

# Pick up food from the table
p, q = sample_grasp_pose("food")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place food into the fridge
p, q = sample_grasp_pose("fridge interior")
goto_pose(p, q, z_approach=0.06)
open_gripper()

# Close the fridge door
p, q = sample_grasp_pose("fridge door")
goto_pose(p, q, z_approach=0.06)
close_gripper()
