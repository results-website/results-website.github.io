import numpy as np

up = np.array([0., 0., 1.])

brace_center = get_object_pose('power strip').center
brace_xyz, brace_quat = sample_grasp_pose('power strip', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('black plug', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('black plug', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

forward = grip_xyz - brace_xyz
forward[2] = 0.0
if np.linalg.norm(forward) < 0.001:
    raise ValueError('The two grasp positions do not define a horizontal direction')
forward = forward / np.linalg.norm(forward)
pull_offset_m = [-0.009, -0.004, -0.014]
sideways = np.cross(up, forward)
grip_xyz = grip_xyz + pull_offset_m[0] * forward + pull_offset_m[1] * sideways + pull_offset_m[2] * up
goto_pose_arm1(grip_xyz, grip_quat)

# The clip ends while this hand still holds the part.
