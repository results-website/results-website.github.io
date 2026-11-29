# Grasp the plushie
plushie_pose = sample_grasp_pose("plushie")
goto_pose(plushie_pose[0], plushie_pose[1], z_approach=0.1)
close_gripper()

# Move to the box
box_pose = get_object_pose("box")[0]
goto_pose(box_pose, box_pose[1], z_approach=0.1)

# Place the plushie on the box
open_gripper()
goto_pose(box_pose + np.array([0, 0, 0.1]), box_pose[1], z_approach=0.0)
close_gripper()
