# Grasp the white USB cable
sample_grasp_pose("white_usb")
# Pull the USB cable out of the port
goto_pose(white_usb.position, white_usb.quaternion_wxyz, z_approach=0.1)
open_gripper()
