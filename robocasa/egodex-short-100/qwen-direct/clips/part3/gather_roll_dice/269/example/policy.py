# Gather two dice with one hand and roll them on a brown background while sitting.
# The robot will use its right hand to gather the dice and roll them.

# Sample grasp pose for the first die
p1, q1 = sample_grasp_pose("die_1")

# Move to the first die and grasp it
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Sample grasp pose for the second die
p2, q2 = sample_grasp_pose("die_2")

# Move to the second die and grasp it
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Roll the dice on the brown background
# Move to a position above the brown background
goto_pose(np.array([0.2, 0.0, 0.0]), np.array([0.0, 0.0, 0.0, 1.0]), z_approach=0.06)

# Open the gripper to release the dice
open_gripper()
