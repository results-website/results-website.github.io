# Grasp the top white block on the table
sample_grasp_pose("top_block")

# Move to the position of the bottom white block
goto_pose("bottom_block_position", "bottom_block_quaternion")

# Grasp the bottom white block
sample_grasp_pose("bottom_block")

# Move to the position of the left white block
goto_pose("left_block_position", "left_block_quaternion")

# Grasp the left white block
sample_grasp_pose("left_block")

# Move to the position of the right white block
goto_pose("right_block_position", "right_block_quaternion")

# Grasp the right white block
sample_grasp_pose("right_block")
