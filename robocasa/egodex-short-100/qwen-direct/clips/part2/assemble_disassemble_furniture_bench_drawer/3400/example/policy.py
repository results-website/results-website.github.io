# Disassemble the drawer from furniture bench on a blue tablecloth with a pink background while sitting.
# The robot will open the drawer and separate the two parts.

p, q = sample_grasp_pose("drawer")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Grasp the drawer and lift it slightly to separate the two parts
goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)
open_gripper()
# Release the drawer and let it fall back onto the table
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Grasp the top part of the drawer
p_top, q_top = sample_grasp_pose("drawer_top")
goto_pose(p_top, q_top, z_approach=0.06)
close_gripper()
# Grasp the bottom part of the drawer
p_bottom, q_bottom = sample_grasp_pose("drawer_bottom")
goto_pose(p_bottom, q_bottom, z_approach=0.06)
close_gripper()
# Separate the two parts of the drawer
goto_pose(p_top + np.array([0, 0, 0.05]), q_top, z_approach=0.0)
open_gripper()
goto_pose(p_bottom + np.array([0, 0, 0.05]), q_bottom, z_approach=0.0)
open_gripper()
