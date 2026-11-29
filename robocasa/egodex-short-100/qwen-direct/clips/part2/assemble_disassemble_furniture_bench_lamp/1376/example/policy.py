# Disassemble the lamp by removing the bulb
# The robot will use its right hand to remove the bulb from the lamp base

# Sample grasp pose for the bulb
p_bulb, q_bulb = sample_grasp_pose("bulb")

# Move to the bulb position and grasp it
goto_pose(p_bulb, q_bulb, z_approach=0.06)
close_gripper()

# Lift the bulb off the lamp base
goto_pose(p_bulb + np.array([0, 0, 0.1]), q_bulb, z_approach=0.0)

# Open the gripper to release the bulb
open_gripper()
