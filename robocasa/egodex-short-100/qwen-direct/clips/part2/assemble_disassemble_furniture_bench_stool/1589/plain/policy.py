# Grasp the white cylindrical shade object
sample_grasp_pose('shade')

# Grasp the white base object
sample_grasp_pose('base')

# Move to the base object and grasp it
goto_pose(base_position, base_quaternion)

# Move to the shade object and grasp it
goto_pose(shade_position, shade_quaternion)

# Close the gripper to pick up the shade object
close_gripper()

# Move to the base object and place the shade object on top of it
goto_pose(base_position, base_quaternion)
open_gripper()
