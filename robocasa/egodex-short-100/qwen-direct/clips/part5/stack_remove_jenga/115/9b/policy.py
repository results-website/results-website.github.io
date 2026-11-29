import numpy as np
from scipy.spatial.transform import Rotation as R

# Sample grasp pose for the block
p_block, q_block = sample_grasp_pose("block")

# Move to the block's position
goto_pose(p_block, q_block, z_approach=0.06)

# Close the gripper to pick up the block
close_gripper()

# Get the pose of the jenga tower
p_tower, q_tower, _ = get_object_pose("jenga tower", return_bbox_extent=True)

# Calculate the target position above the jenga tower
target_position = p_tower + np.array([0, 0, 0.06])

# Move to the target position above the jenga tower
goto_pose(target_position, q_tower, z_approach=0.0)

# Open the gripper to place the block
open_gripper()

# Move back to the block's original position
goto_pose(p_block, q_block, z_approach=0.06)

# Close the gripper to release the block
close_gripper()
