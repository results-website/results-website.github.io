# Grasp the lamp shade
sample_grasp_pose("shade")

# Move to the lamp base
goto_pose(lamp_base_pose, lamp_base_quat)

# Close the gripper to attach the shade to the lamp
close_gripper()
