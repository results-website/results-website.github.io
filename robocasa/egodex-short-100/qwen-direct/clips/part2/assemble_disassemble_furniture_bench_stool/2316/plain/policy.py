# Grasp the white object (leg of the bench stool) with the gripper
sample_grasp_pose("leg")

# Pull the leg apart to disassemble it
goto_pose(position, quaternion_wxyz, z_approach=0.0)
open_gripper()
