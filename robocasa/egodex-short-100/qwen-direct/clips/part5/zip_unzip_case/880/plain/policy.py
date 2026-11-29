# Grasp the white mouse
sample_grasp_pose("mouse")
# Place the mouse into the open case
goto_pose(case_position, case_quaternion, z_approach=0.1)
# Close the case
close_gripper()
# Zip up the case
goto_pose(zipper_position, zipper_quaternion, z_approach=0.1)
