# Sample grasp pose for the Gatorade bottle
bottle_pose = sample_grasp_pose("Gatorade bottle")
goto_pose(bottle_pose[0], bottle_pose[1], z_approach=0.06)
close_gripper()

# Move the bottle to a new position
new_bottle_pose = bottle_pose[0] + np.array([0.1, 0.0, 0.0])
goto_pose(new_bottle_pose, bottle_pose[1], z_approach=0.06)
close_gripper()

# Sample grasp pose for the cap
cap_pose = sample_grasp_pose("cap")
goto_pose(cap_pose[0], cap_pose[1], z_approach=0.06)
close_gripper()

# Move the cap to a new position
new_cap_pose = cap_pose[0] + np.array([0.1, 0.0, 0.0])
goto_pose(new_cap_pose, cap_pose[1], z_approach=0.06)
close_gripper()
