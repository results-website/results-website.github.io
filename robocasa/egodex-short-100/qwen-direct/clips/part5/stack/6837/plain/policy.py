# Grasp the creamer
creamer_pose = sample_grasp_pose("creamer")
goto_pose(creamer_pose[0], creamer_pose[1], z_approach=0.1)
close_gripper()

# Move to the box
box_pose = sample_grasp_pose("box")
goto_pose(box_pose[0], box_pose[1], z_approach=0.1)

# Place the creamer on the box
goto_pose(box_pose[0] + np.array([0, 0, 0.05]), box_pose[1], z_approach=0.0)
open_gripper()
