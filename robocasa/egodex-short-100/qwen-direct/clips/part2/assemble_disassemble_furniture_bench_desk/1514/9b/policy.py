# Sample grasp pose for the first white block
p1, q1 = sample_grasp_pose("white block 1")
# Move to the grasp pose and close the gripper
goto_pose(p1, q1, z_approach=0.06)
close_gripper()
# Open the gripper to release the block
open_gripper()

# Sample grasp pose for the second white block
p2, q2 = sample_grasp_pose("white block 2")
# Move to the grasp pose and close the gripper
goto_pose(p2, q2, z_approach=0.06)
close_gripper()
# Open the gripper to release the block
open_gripper()

# Sample grasp pose for the third white block
p3, q3 = sample_grasp_pose("white block 3")
# Move to the grasp pose and close the gripper
goto_pose(p3, q3, z_approach=0.06)
close_gripper()
# Open the gripper to release the block
open_gripper()

# Sample grasp pose for the fourth white block
p4, q4 = sample_grasp_pose("white block 4")
# Move to the grasp pose and close the gripper
goto_pose(p4, q4, z_approach=0.06)
close_gripper()
# Open the gripper to release the block
open_gripper()
