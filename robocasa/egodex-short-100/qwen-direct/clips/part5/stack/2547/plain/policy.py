# Grasp the yellow duck
duck_pose = sample_grasp_pose("duck")
goto_pose(duck_pose[0], duck_pose[1], z_approach=0.05)
close_gripper()

# Move to the yellow box
box_pose = sample_grasp_pose("box")
goto_pose(box_pose[0], box_pose[1], z_approach=0.05)

# Place the duck on top of the box
goto_pose(box_pose[0], box_pose[1], z_approach=0.05)
open_gripper()
