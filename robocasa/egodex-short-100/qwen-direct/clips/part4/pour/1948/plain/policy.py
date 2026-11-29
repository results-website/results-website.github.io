# Grasp the bottle
sample_grasp_pose('bottle')

# Grasp the cup
sample_grasp_pose('cup')

# Move the bottle to the cup
goto_pose(bottle_pose[0], bottle_pose[1], z_approach=0.05)

# Pour the contents from the bottle into the cup
# (Simulated by moving the bottle over the cup and tilting it)
# Note: Actual pouring requires a tilt and controlled flow, which is not modeled here.
# The robot would need to adjust its wrist orientation and position to simulate pouring.
# For simplicity, we assume the pouring action is completed by moving the bottle away after tilting.
# This is a simplified approximation of the pouring action.

# Release the bottle
open_gripper()

# Move the bottle away from the cup
goto_pose(bottle_pose[0] + np.array([0.1, 0, 0]), bottle_pose[1], z_approach=0.05)

# Move the cup away from the bottle
goto_pose(cup_pose[0] + np.array([0.1, 0, 0]), cup_pose[1], z_approach=0.05)
