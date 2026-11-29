# Move to the round table and grasp it
p, q = sample_grasp_pose("round table")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Lift the round table
goto_pose(p + np.array([0, 0, 0.1]), q, z_approach=0.0)

# Move the round table away from the wooden table
goto_pose(p + np.array([0.1, 0, 0]), q, z_approach=0.0)

# Release the round table
open_gripper()
