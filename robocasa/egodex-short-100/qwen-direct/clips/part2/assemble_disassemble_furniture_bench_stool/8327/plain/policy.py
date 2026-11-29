# Grasp the white cylindrical object (stool part) and lift it off the base.
sample_grasp_pose("stool_cylinder")
goto_pose(stool_cylinder_position, stool_cylinder_quaternion, z_approach=0.1)
open_gripper()
close_gripper()

# Grasp the white base of the stool and lift it.
sample_grasp_pose("stool_base")
goto_pose(stool_base_position, stool_base_quaternion, z_approach=0.1)
open_gripper()
close_gripper()

# Place the cylindrical part on the table.
goto_pose(stool_cylinder_position, stool_cylinder_quaternion, z_approach=0.1)
open_gripper()
close_gripper()

# Place the base on the table.
goto_pose(stool_base_position, stool_base_quaternion, z_approach=0.1)
open_gripper()
close_gripper()
