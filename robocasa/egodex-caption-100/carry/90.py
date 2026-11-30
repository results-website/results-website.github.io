import numpy as np

up = np.array([0., 0., 1.])

brace_center = get_object_pose('base').center
brace_xyz, brace_quat = sample_grasp_pose('base', arm_name='arm0')
goto_pose_arm0(brace_xyz, brace_quat, z_approach=0.065)
close_gripper_arm0()

item_pose = get_object_pose('cup', return_bbox_extent=True)

grip_xyz, grip_quat = sample_grasp_pose('cup', arm_name='arm1')
goto_pose_arm1(grip_xyz, grip_quat, z_approach=0.065)
close_gripper_arm1()
grip_offset = grip_xyz - item_pose.center

goal_pose = get_object_pose('base', return_bbox_extent=True)
landing = goal_pose.center.copy()
landing[2] += (goal_pose.span[2] + item_pose.span[2]) / 2
release_xyz = landing + grip_offset
carry_vector = release_xyz - grip_xyz
carry_distance = np.linalg.norm(carry_vector[:2])
carry_apex = grip_xyz + 0.562 * carry_vector
entry_clearance = 0.01
measured_rise = 0.812 * carry_distance
peak_z = max(grip_xyz[2], release_xyz[2]) + measured_rise
carry_apex[2] = max(peak_z, release_xyz[2] + entry_clearance)
goto_pose_arm1(carry_apex, grip_quat)
goto_pose_arm1(release_xyz, grip_quat, z_approach=entry_clearance)
open_gripper_arm1()
goto_pose_arm1(release_xyz + 0.065 * up, grip_quat)

open_gripper_arm0()

goto_pose_arm0(brace_xyz + 0.065 * up, brace_quat)
