# Disassemble the drawer from furniture bench
# The robot will open the drawer and separate it from the main unit

# Sample grasp pose for the drawer
p, q = sample_grasp_pose("drawer")

# Move to the drawer position
goto_pose(p, q, z_approach=0.06)

# Open the gripper to grasp the drawer
open_gripper()

# Close the gripper to grasp the drawer
close_gripper()

# Move to the position to open the drawer
goto_pose(p, q, z_approach=0.06)

# Open the drawer
open_gripper()

# Move to the position to separate the drawer from the main unit
goto_pose(p, q, z_approach=0.06)

# Close the gripper to separate the drawer from the main unit
close_gripper()
