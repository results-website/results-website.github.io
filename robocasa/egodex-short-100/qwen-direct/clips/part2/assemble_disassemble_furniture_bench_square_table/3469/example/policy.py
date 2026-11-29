# Disassemble the square table by removing the white table component
p, q = sample_grasp_pose("white table component")
goto_pose(p, q, z_approach=0.06)
open_gripper()
close_gripper()  # release the white table component
