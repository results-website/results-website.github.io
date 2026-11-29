# Disassemble stool from furniture bench
# Move the white cylindrical part off the base

p, q = sample_grasp_pose("white_cylindrical_part")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("white_base")
goto_pose(p, q, z_approach=0.06)
open_gripper()  # release the cylindrical part
# The cylindrical part is now separate from the base
