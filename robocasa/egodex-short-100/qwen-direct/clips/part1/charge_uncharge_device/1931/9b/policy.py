import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
phone = "small pink phone"
usb_cable = "USB-C cable"

# Sample grasp pose for the phone
p_phone, q_phone = sample_grasp_pose(phone)

# Move to the phone's position
goto_pose(p_phone, q_phone, z_approach=0.06)

# Close the gripper to grasp the phone
close_gripper()

# Get the pose of the USB-C cable
p_cable, q_cable, _ = get_object_pose(usb_cable, return_bbox_extent=True)

# Move to the USB-C cable's position
goto_pose(p_cable, q_cable, z_approach=0.06)

# Open the gripper to release the phone
open_gripper()

# Move to the phone's position again to unplug the cable
goto_pose(p_phone, q_phone, z_approach=0.06)

# Close the gripper to grasp the phone
close_gripper()

# Move to the USB-C cable's position to unplug it
goto_pose(p_cable, q_cable, z_approach=0.06)

# Open the gripper to release the phone
open_gripper()
