import numpy as np

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center = get_object_pose('stack').center
brace_xyz, brace_quat = sample_grasp_pose('stack', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('cup', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

grip_xyz = grip_xyz + 0.1 * up
goto_pose_arm1(grip_xyz, grip_quat)

# The clip ends while this hand still holds the part.
