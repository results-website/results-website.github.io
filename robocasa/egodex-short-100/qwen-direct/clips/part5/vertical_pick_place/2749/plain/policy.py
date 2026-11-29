# Grasp the pink duck on the wooden table
duck_pose = sample_grasp_pose("duck")
goto_pose(duck_pose[0], duck_pose[1], z_approach=0.05)
close_gripper()

# Move the gripper to a new location above the table
new_location = duck_pose[0] + np.array([0.1, 0.0, 0.0])  # Move 0.1m to the right
goto_pose(new_location, duck_pose[1], z_approach=0.05)

# Place the duck vertically on the table
open_gripper()
