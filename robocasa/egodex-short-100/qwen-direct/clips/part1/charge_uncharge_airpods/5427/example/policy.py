# Uncharge AirPods by disconnecting lightning connector
# Robot starts with empty gripper

# Grasp the AirPods case
p, q = sample_grasp_pose("AirPods case")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Lift the AirPods case
goto_pose(p + np.array([0, 0, 0.1]), q, z_approach=0.0)

# Open the AirPods case
open_gripper()

# Grasp the lightning connector
p, q = sample_grasp_pose("lightning connector")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Disconnect the lightning connector
goto_pose(p + np.array([0, 0, 0.05]), q, z_approach=0.0)
open_gripper()
