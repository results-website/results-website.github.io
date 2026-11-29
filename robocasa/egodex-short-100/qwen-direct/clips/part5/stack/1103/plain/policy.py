# Grasp the lid
sample_grasp_pose('lid')

# Move to the box
goto_pose(box_pose[0], box_pose[1], z_approach=0.1)

# Place the lid on the box
close_gripper()
