# Grasp the black USB cable
sample_grasp_pose("black_usb_cable")

# Grasp the white USB stick
sample_grasp_pose("white_usb_stick")

# Insert the black USB cable into the white USB stick
goto_pose(white_usb_stick_position, white_usb_stick_quaternion, z_approach=0.0)
close_gripper()
