# Grasp the clear tupperware on the shelf
sample_grasp_pose("tupperware")

# Lift the tupperware from the shelf
goto_pose(tupperware_position, tupperware_quaternion, z_approach=0.1)

# Move the tupperware to the wooden table
goto_pose(table_position, table_quaternion, z_approach=0.1)

# Place the tupperware on the wooden table
close_gripper()
