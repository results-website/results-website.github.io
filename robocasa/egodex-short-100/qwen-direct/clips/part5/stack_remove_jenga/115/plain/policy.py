# Sample grasp pose for the block on the table
block_pose = sample_grasp_pose("block")
# Move to the block's position
goto_pose(block_pose[0], block_pose[1])
# Close gripper to pick up the block
close_gripper()
# Sample grasp pose for the top of the Jenga tower
tower_top_pose = sample_grasp_pose("jenga_tower_top")
# Move to the top of the Jenga tower
goto_pose(tower_top_pose[0], tower_top_pose[1])
# Open gripper to place the block on the tower
open_gripper()
