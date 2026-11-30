import numpy as np

up = np.array([0., 0., 1.])

brace_center = get_object_pose('white block structure').center
brace_xyz, brace_quat = sample_grasp_pose('white block structure', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('protruding block piece', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('protruding block piece', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

# Recorded motion unresolved. Stop here with the current grasp.
