# Grasp the Rubik's cube
cube_pose = sample_grasp_pose("rubiks_cube")
goto_pose(cube_pose[0], cube_pose[1], z_approach=0.05)
close_gripper()

# Twist the Rubik's cube four times
for _ in range(4):
    # Rotate the cube 90 degrees around the vertical axis
    goto_pose(cube_pose[0], cube_pose[1], z_approach=0.05)
    # Rotate the cube 90 degrees around the vertical axis
    goto_pose(cube_pose[0], cube_pose[1], z_approach=0.05)
    # Rotate the cube 90 degrees around the vertical axis
    goto_pose(cube_pose[0], cube_pose[1], z_approach=0.05)
    # Rotate the cube 90 degrees around the vertical axis
    goto_pose(cube_pose[0], cube_pose[1], z_approach=0.05)
