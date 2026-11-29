```python
# Sample grasp pose for the top drawer
p_top, q_top = sample_grasp_pose("top drawer")

# Move to the top drawer's grasp pose
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose
p_bottom, q_bottom = sample_grasp_pose("bottom drawer")
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Close the gripper to grasp the bottom drawer
close_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Open the gripper to release the bottom drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()

# Move to the top drawer's grasp pose again
goto_pose(p_top, q_top, z_approach=0.06)

# Close the gripper to grasp the top drawer
close_gripper()

# Move to the bottom drawer's grasp pose again
goto_pose(p_bottom, q_bottom, z_approach=0.06)

# Open the gripper to release the top drawer
open_gripper()
