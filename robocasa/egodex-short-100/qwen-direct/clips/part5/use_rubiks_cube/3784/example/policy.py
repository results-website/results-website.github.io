p, q = sample_grasp_pose("rubik's cube")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# twist the cube 4 times
for _ in range(4):
    goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)
    open_gripper()
    goto_pose(p, q, z_approach=0.06)
    close_gripper()
