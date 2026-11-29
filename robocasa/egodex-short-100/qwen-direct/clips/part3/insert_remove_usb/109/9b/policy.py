# Sample grasp pose for the white USB
p_white_usb, q_white_usb = sample_grasp_pose("white USB")

# Move to the white USB and grasp it
goto_pose(p_white_usb, q_white_usb, z_approach=0.06)
close_gripper()

# Sample grasp pose for the black USB
p_black_usb, q_black_usb = sample_grasp_pose("black USB")

# Move to the black USB and grasp it
goto_pose(p_black_usb, q_black_usb, z_approach=0.06)
close_gripper()

# Move to the white USB and insert the black USB into it
goto_pose(p_white_usb, q_white_usb, z_approach=0.06)
open_gripper()
goto_pose(p_black_usb, q_black_usb, z_approach=0.06)
close_gripper()
