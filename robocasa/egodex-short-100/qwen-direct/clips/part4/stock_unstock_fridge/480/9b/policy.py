# Open the fridge door
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=0.06)
open_gripper()
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=-0.06)
close_gripper()

# Pick up food from the table
p, q = sample_grasp_pose("food")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place food into the fridge
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=0.06)
open_gripper()
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=-0.06)
close_gripper()

# Close the fridge door
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=0.06)
open_gripper()
goto_pose([0.5, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], z_approach=-0.06)
close_gripper()
