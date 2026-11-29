# Disassemble the desk by removing the white object from its base
p, q = sample_grasp_pose("white object")
goto_pose(p, q, z_approach=0.06)
close_gripper()  # grasp the white object
open_gripper()  # release the white object to disassemble the desk
