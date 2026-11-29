# Grasp the purple rectangle block
sample_grasp_pose("purple_rectangle_block")

# Move to the pink bowl
goto_pose("pink_bowl", "wxyz_quaternion")

# Place the purple rectangle block in the pink bowl
close_gripper()
