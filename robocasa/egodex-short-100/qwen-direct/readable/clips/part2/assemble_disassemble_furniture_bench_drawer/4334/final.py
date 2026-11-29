import numpy as np

up = np.array([0., 0., 1.])

# Arm 0 takes the left-hand role and arm 1 the right. Both use robot0 base coordinates.

brace_center = get_object_pose('large white box').center
brace_xyz, brace_quat = sample_grasp_pose('large white box', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('small white box', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('small white box', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

fitting_pose = get_object_pose('threaded neck on large white box', return_bbox_extent=True)
axis = fitting_pose.axes[:, np.argmax(fitting_pose.size)]
outward = item_pose.center - fitting_pose.center
facing = np.dot(axis, outward)
if abs(facing) < 0.002:
    raise ValueError("Cannot distinguish the outward side of the fitting")
axis = -axis if facing < 0 else axis
part_length = np.dot(np.abs(item_pose.axes.T @ axis), item_pose.size)
rail_length = max(fitting_pose.size)
entry = fitting_pose.center + axis * rail_length / 2 + grip_offset
goto_pose_arm1(grip_xyz + 0.065 * up, grip_quat)
goto_pose_arm1(entry + 0.025 * axis, grip_quat)
goto_pose_arm1(entry, grip_quat)
grip_xyz = entry - axis * rail_length
goto_pose_arm1(grip_xyz, grip_quat)

open_gripper_arm1()

open_gripper_arm0()
