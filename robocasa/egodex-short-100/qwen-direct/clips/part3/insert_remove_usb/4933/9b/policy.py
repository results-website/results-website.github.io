import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the USB and the power strip as objects
usb = "usb"
power_strip = "power_strip"

# Sample grasp pose for the USB
p_usb, q_usb = sample_grasp_pose(usb)

# Move to the USB's grasp pose
goto_pose(p_usb, q_usb, z_approach=0.06)

# Close the gripper to grasp the USB
close_gripper()

# Get the pose of the power strip
p_strip, q_strip, _ = get_object_pose(power_strip, return_bbox_extent=True)

# Move to the power strip's position
goto_pose(p_strip, q_strip, z_approach=0.06)

# Open the gripper to release the USB
open_gripper()

# Move back to the USB's grasp pose
goto_pose(p_usb, q_usb, z_approach=0.06)

# Close the gripper to grasp the USB again
close_gripper()

# Move to the power strip's position again
goto_pose(p_strip, q_strip, z_approach=0.06)

# Open the gripper to release the USB into the power strip
open_gripper()
