import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('white box', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('white box')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

# The clip ends while this hand still holds the part.
