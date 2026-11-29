# Place yellow plate on table
p, q = sample_grasp_pose("yellow_plate")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place red plate on table
p, q = sample_grasp_pose("red_plate")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place blue plate on table
p, q = sample_grasp_pose("blue_plate")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place green plate on table
p, q = sample_grasp_pose("green_plate")
goto_pose(p, q, z_approach=0.06)
close_gripper()
