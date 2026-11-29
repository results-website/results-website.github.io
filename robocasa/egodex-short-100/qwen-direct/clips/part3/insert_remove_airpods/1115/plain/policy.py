# Grasp the white object (AirPods case) on the table
sample_grasp_pose("airpods_case")

# Open the gripper to release the AirPods case
open_gripper()

# Grasp the AirPods case again to ensure it's held
sample_grasp_pose("airpods_case")

# Close the gripper to secure the AirPods case
close_gripper()

# Move to a new position to place the AirPods case
goto_pose(position=np.array([0.2, 0.0, 0.0]), quaternion_wxyz=np.array([0.0, 0.0, 0.0, 1.0]))

# Open the gripper to release the AirPods case on the new position
open_gripper()
