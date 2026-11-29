# Assemble the drawer from furniture bench
# The robot is sitting at a table with a red tablecloth and lavender background

# Grasp the small white cube
p1, q1 = sample_grasp_pose("small white cube")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the large white cube
p2, q2 = sample_grasp_pose("large white cube")
open_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Place the small cube on top of the large cube
p3, q3 = sample_grasp_pose("large white cube")
goto_pose(p3, q3, z_approach=0.06)
open_gripper()
goto_pose(p3 + np.array([0, 0, 0.05]), q3, z_approach=0.0)
close_gripper()
