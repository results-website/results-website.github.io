# Sample grasp pose for the bulb
p, q = sample_grasp_pose("bulb")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the bulb
close_gripper()

# Move the bulb away from its original position
new_position = p + np.array([0.1, 0.0, 0.0])
goto_pose(new_position, q, z_approach=0.06)

# Open the gripper to release the bulb
open_gripper()
