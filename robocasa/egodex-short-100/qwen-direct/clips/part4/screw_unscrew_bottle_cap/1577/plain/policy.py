# Grasp the Coca-Cola bottle to stabilize it
sample_grasp_pose("coca_cola_bottle")

# Grasp the bottle cap
sample_grasp_pose("bottle_cap")

# Unscrew the cap by rotating it counter-clockwise
# This is approximated as a single action since the robot arm can't perform fine-grained screwing
# The cap is removed and placed on the table
goto_pose(bottle_cap_position, bottle_cap_quaternion, z_approach=0.0)
open_gripper()
close_gripper()
