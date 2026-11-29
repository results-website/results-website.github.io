# Grasp the yellow block
sample_grasp_pose('yellow_block')

# Move to the red block
goto_pose('red_block_position', 'red_block_quaternion')

# Grasp the red block
sample_grasp_pose('red_block')

# Move to the yellow block
goto_pose('yellow_block_position', 'yellow_block_quaternion')

# Place the red block on top of the yellow block
close_gripper()
