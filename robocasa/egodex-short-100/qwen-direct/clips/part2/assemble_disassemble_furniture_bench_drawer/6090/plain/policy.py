# Grasp the white box on the right
sample_grasp_pose("white_box_right")

# Move to the position of the white box on the left
goto_pose("white_box_left_position", "white_box_left_quaternion")

# Grasp the white box on the left
sample_grasp_pose("white_box_left")

# Move to the position of the white box in the middle
goto_pose("white_box_middle_position", "white_box_middle_quaternion")

# Grasp the white box in the middle
sample_grasp_pose("white_box_middle")

# Assemble the drawer by placing the boxes together
# (This step involves physically connecting the boxes, which is not directly supported by the API)
# Approximation: Move the gripper to a position where the boxes can be connected
goto_pose("assembly_position", "assembly_quaternion")
