# Grasp the USB-C cable near the pink phone
sample_grasp_pose("usb_cable")
# Grasp the pink phone
sample_grasp_pose("pink_phone")
# Unplug the USB-C cable from the pink phone
close_gripper()
# Open the gripper to release the cable
open_gripper()
