# Sample grasp pose for the white block
p, q = sample_grasp_pose("white block")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the white block
close_gripper()

# Move to a new position to place the white block
new_p, new_q = sample_grasp_pose("new position for white block")
goto_pose(new_p, new_q, z_approach=0.06)

# Open the gripper to release the white block
open_gripper()
