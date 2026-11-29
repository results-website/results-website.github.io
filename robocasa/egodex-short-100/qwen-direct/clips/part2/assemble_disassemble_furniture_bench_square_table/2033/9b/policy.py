# Disassemble the square table while sitting at a green tablecloth-covered table against a white background.

# Step 1: Grasp the first object (left side)
p1, q1 = sample_grasp_pose("left_object")
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Step 2: Move the first object to a new position
p2, q2 = sample_grasp_pose("new_position_left")
goto_pose(p2, q2, z_approach=0.06)
open_gripper()

# Step 3: Grasp the second object (right side)
p3, q3 = sample_grasp_pose("right_object")
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Step 4: Move the second object to a new position
p4, q4 = sample_grasp_pose("new_position_right")
goto_pose(p4, q4, z_approach=0.06)
open_gripper()
