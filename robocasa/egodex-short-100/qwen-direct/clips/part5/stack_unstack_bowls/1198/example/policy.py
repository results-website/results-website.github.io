# Stack bowls on the table in the order shown in the video
# Start with the light blue bowl on the right, then orange, then light blue again, then light blue again, and finally the large teal bowl

# Grasp and stack the light blue bowl on the right
p1, q1 = sample_grasp_pose("light blue bowl right")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp and stack the orange bowl
p2, q2 = sample_grasp_pose("orange bowl")
open_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Grasp and stack the light blue bowl (middle right)
p3, q3 = sample_grasp_pose("light blue bowl middle right")
open_gripper()
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Grasp and stack the light blue bowl (middle left)
p4, q4 = sample_grasp_pose("light blue bowl middle left")
open_gripper()
goto_pose(p4, q4, z_approach=0.06)
close_gripper()

# Grasp and stack the large teal bowl
p5, q5 = sample_grasp_pose("large teal bowl")
open_gripper()
goto_pose(p5, q5, z_approach=0.06)
close_gripper()
