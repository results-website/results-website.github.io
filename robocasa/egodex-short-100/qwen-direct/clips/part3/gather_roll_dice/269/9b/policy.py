import numpy as np

# Define the objects
dice1 = "dice1"
dice2 = "dice2"

# Sample grasp poses for the dice
p1, q1 = sample_grasp_pose(dice1)
p2, q2 = sample_grasp_pose(dice2)

# Move to the first die and grasp it
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Move to the second die and grasp it
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Move both dice to a new position on the table
new_position = np.array([0.5, 0.5, 0.0])  # Example new position
new_quaternion = np.array([1.0, 0.0, 0.0, 0.0])  # Example quaternion

# Move to the new position and release the dice
goto_pose(new_position, new_quaternion, z_approach=0.06)
open_gripper()
