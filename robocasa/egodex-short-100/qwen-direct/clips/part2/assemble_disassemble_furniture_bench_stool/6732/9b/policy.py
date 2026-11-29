# Sample grasp pose for the stool leg
p_leg, q_leg = sample_grasp_pose("stool leg")

# Move to the stool leg's grasp pose
goto_pose(p_leg, q_leg, z_approach=0.06)

# Close the gripper to grasp the stool leg
close_gripper()

# Get the pose of the stool leg
p_leg, q_leg, extent = get_object_pose("stool leg", return_bbox_extent=True)

# Move to a position above the stool leg
p_above_leg = p_leg + np.array([0, 0, 0.06])
goto_pose(p_above_leg, q_leg, z_approach=0.0)

# Open the gripper to release the stool leg
open_gripper()

# Move to the stool base's grasp pose
p_base, q_base = sample_grasp_pose("stool base")

# Move to the stool base's grasp pose
goto_pose(p_base, q_base, z_approach=0.06)

# Close the gripper to grasp the stool base
close_gripper()

# Get the pose of the stool base
p_base, q_base, extent = get_object_pose("stool base", return_bbox_extent=True)

# Move to a position above the stool base
p_above_base = p_base + np.array([0, 0, 0.06])
goto_pose(p_above_base, q_base, z_approach=0.0)

# Open the gripper to release the stool base
open_gripper()
