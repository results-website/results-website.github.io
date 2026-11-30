import numpy as np

up = np.array([0., 0., 1.])

item_pose = get_object_pose('lamp shade', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('lamp shade')
goto_pose(grip_xyz, grip_quat, z_approach=0.065)
close_gripper()
grip_offset = grip_xyz - item_pose.center

grip_xyz = grip_xyz + 0.015 * up
goto_pose(grip_xyz, grip_quat)

# The clip ends while this hand still holds the part.
