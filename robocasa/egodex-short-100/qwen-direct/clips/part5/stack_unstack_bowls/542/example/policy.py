# Stack four bowls on a green tablecloth
# The robot starts with the orange bowl held in the left hand and the light blue bowl in the right hand

# Grasp the orange bowl (left hand)
p1, q1 = sample_grasp_pose("orange bowl")
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the light blue bowl (right hand)
p2, q2 = sample_grasp_pose("light blue bowl")
open_gripper()
goto_pose(p2, q2, z_approach=0.06)
close_gripper()

# Stack the light blue bowl on the orange bowl
goto_pose(p1, q1, z_approach=0.06)
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the purple bowl (right hand)
p3, q3 = sample_grasp_pose("purple bowl")
open_gripper()
goto_pose(p3, q3, z_approach=0.06)
close_gripper()

# Stack the purple bowl on the orange bowl
goto_pose(p1, q1, z_approach=0.06)
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()

# Grasp the green bowl (right hand)
p4, q4 = sample_grasp_pose("green bowl")
open_gripper()
goto_pose(p4, q4, z_approach=0.06)
close_gripper()

# Stack the green bowl on the orange bowl
goto_pose(p1, q1, z_approach=0.06)
open_gripper()
goto_pose(p1, q1, z_approach=0.06)
close_gripper()
