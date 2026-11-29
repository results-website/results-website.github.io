# Insert USB into power strip
p, q = sample_grasp_pose("USB cable")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("power strip")
goto_pose(p, q, z_approach=0.06)
open_gripper()
# Insert USB into power strip
goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)
close_gripper()
