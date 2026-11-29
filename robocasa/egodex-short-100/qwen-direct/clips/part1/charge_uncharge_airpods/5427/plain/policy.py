# Grasp the AirPods case
sample_grasp_pose("airpods_case")

# Open the AirPods case
open_gripper()

# Extract the AirPods from the case
# (Assuming the AirPods are inside and can be extracted with the gripper)
# This step is approximated as a single grasp and extraction motion
# The actual extraction may require multiple steps or a different approach
# For now, we assume the AirPods are now free and can be handled separately

# Close the gripper to secure the AirPods
close_gripper()

# Move to a position to disconnect the lightning connector
goto_pose(position, quaternion_wxyz, z_approach=0.0)

# Open the gripper to disconnect the lightning connector
open_gripper()

# Close the gripper to secure the disconnection
close_gripper()
