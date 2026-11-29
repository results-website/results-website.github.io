# Disassemble the leg from the stool
# The video shows hands removing a white plastic leg from a white plastic stool base

p, q = sample_grasp_pose("stool_leg")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("stool_base")
goto_pose(p, q, z_approach=0.06)
close_gripper()
open_gripper()  # release the leg from the base
goto_pose(p, q, z_approach=0.06)
close_gripper()  # re-grasp the leg
open_gripper()  # release the leg on the table
