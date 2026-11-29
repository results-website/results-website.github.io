# Sample grasp pose for the white USB
p, q = sample_grasp_pose("white USB")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the white USB
close_gripper()

# Move away from the white USB
goto_pose(p + np.array([0.0, 0.0, 0.1]), q, z_approach=0.0)

# Open the gripper to release the white USB
open_gripper()
