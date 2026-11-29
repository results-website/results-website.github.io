# Sample grasp pose for the left leg of the stool
p_left_leg, q_left_leg = sample_grasp_pose("left_leg")
open_gripper()
goto_pose(p_left_leg, q_left_leg, z_approach=0.06)
close_gripper()

# Move the left leg to a new position
p_new_left_leg = p_left_leg + np.array([0.1, 0.0, 0.0])
goto_pose(p_new_left_leg, q_left_leg, z_approach=0.06)
open_gripper()

# Sample grasp pose for the right leg of the stool
p_right_leg, q_right_leg = sample_grasp_pose("right_leg")
open_gripper()
goto_pose(p_right_leg, q_right_leg, z_approach=0.06)
close_gripper()

# Move the right leg to a new position
p_new_right_leg = p_right_leg + np.array([0.1, 0.0, 0.0])
goto_pose(p_new_right_leg, q_right_leg, z_approach=0.06)
open_gripper()
