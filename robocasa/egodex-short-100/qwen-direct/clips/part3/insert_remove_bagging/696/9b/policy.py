# Sample grasp pose for the plastic object inside the bag
p_plastic, q_plastic = sample_grasp_pose("plastic object")
open_gripper()
goto_pose(p_plastic, q_plastic, z_approach=0.06)
close_gripper()

# Move the plastic object out of the bag
goto_pose(p_plastic + np.array([0.1, 0, 0]), q_plastic, z_approach=0.0)
open_gripper()

# Sample grasp pose for the bunny object inside the bag
p_bunny, q_bunny = sample_grasp_pose("bunny object")
goto_pose(p_bunny, q_bunny, z_approach=0.06)
close_gripper()

# Move the bunny object out of the bag
goto_pose(p_bunny + np.array([0.1, 0, 0]), q_bunny, z_approach=0.0)
open_gripper()
