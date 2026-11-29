# Move to the power strip and plug
p, q = sample_grasp_pose("power strip")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Move to the plug and grasp it
p, q = sample_grasp_pose("plug")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Insert the plug into the power strip
p, q = sample_grasp_pose("power strip")
goto_pose(p, q, z_approach=0.06)
open_gripper()
