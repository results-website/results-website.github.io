# Grasp the USB cable
usb_cable_pose = sample_grasp_pose("usb_cable")
goto_pose(usb_cable_pose[0], usb_cable_pose[1], z_approach=0.1)
close_gripper()

# Grasp the power strip
power_strip_pose = sample_grasp_pose("power_strip")
goto_pose(power_strip_pose[0], power_strip_pose[1], z_approach=0.1)
close_gripper()

# Insert the USB cable into the power strip
usb_cable_pose = sample_grasp_pose("usb_cable")
goto_pose(usb_cable_pose[0], usb_cable_pose[1], z_approach=0.1)
open_gripper()
goto_pose(power_strip_pose[0], power_strip_pose[1], z_approach=0.1)
close_gripper()
