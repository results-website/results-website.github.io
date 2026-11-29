# Assemble the drawer from furniture bench on a blue tablecloth while sitting against a pink background.
# The video shows a person assembling a drawer by placing its parts together.

# Grasp the top part of the drawer
p1, q1 = sample_grasp_pose("drawer_top")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the bottom part of the drawer
p2, q2 = sample_grasp_pose("drawer_bottom")
open_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Place the top part on the bottom part to assemble the drawer
p3, q3 = sample_grasp_pose("drawer_bottom")
goto_pose(p3, q3, z_approach=0.06)
open_gripper()
goto_pose(p3 + np.array([0, 0, 0.05]), q3, z_approach=0.0)
close_gripper()
