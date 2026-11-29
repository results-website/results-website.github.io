# Grasp the white cylindrical object and lift it off the base
sample_grasp_pose("cylinder")
goto_pose(cylinder_position, cylinder_quaternion, z_approach=0.1)
close_gripper()

# Place the cylinder on the table
goto_pose(cylinder_position, cylinder_quaternion, z_approach=0.0)
open_gripper()

# Grasp the white base object and lift it
sample_grasp_pose("base")
goto_pose(base_position, base_quaternion, z_approach=0.1)
close_gripper()

# Place the base on the table
goto_pose(base_position, base_quaternion, z_approach=0.0)
open_gripper()
