# Disassemble the leg of a furniture bench stool
# The robot will separate the two parts of the stool leg

# Grasp the top part of the stool leg
p1, q1 = sample_grasp_pose("stool_leg_top")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the bottom part of the stool leg
p2, q2 = sample_grasp_pose("stool_leg_bottom")
open_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Separate the two parts by moving them apart
# Move top part away from bottom part
goto_pose(p1 + np.array([0.05, 0, 0]), q1, z_approach=0.06)
open_gripper()

# Move bottom part away from top part
goto_pose(p2 + np.array([0, 0, 0.05]), q2, z_approach=0.06)
open_gripper()
