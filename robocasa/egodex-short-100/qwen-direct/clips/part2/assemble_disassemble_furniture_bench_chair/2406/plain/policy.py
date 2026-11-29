# Grasp the main chair frame piece
goto_pose(chair_frame_pose, chair_frame_quat)
close_gripper()

# Grasp the left leg piece
goto_pose(left_leg_pose, left_leg_quat)
close_gripper()

# Attach the left leg to the chair frame
goto_pose(chair_frame_pose, chair_frame_quat)
open_gripper()
goto_pose(left_leg_pose, left_leg_quat)
close_gripper()

# Grasp the right leg piece
goto_pose(right_leg_pose, right_leg_quat)
close_gripper()

# Attach the right leg to the chair frame
goto_pose(chair_frame_pose, chair_frame_quat)
open_gripper()
goto_pose(right_leg_pose, right_leg_quat)
close_gripper()

# Grasp the backrest piece
goto_pose(backrest_pose, backrest_quat)
close_gripper()

# Attach the backrest to the chair frame
goto_pose(chair_frame_pose, chair_frame_quat)
open_gripper()
goto_pose(backrest_pose, backrest_quat)
close_gripper()
