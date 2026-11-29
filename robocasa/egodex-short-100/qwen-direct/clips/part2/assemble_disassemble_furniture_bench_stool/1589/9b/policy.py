import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects and landmarks
object_names = ["ball", "shade"]
landmark_names = ["bed"]

# Sample grasp poses for the objects
ball_pose = sample_grasp_pose("ball")
shade_pose = sample_grasp_pose("shade")

# Move to the ball's grasp pose
goto_pose(ball_pose[0], ball_pose[1], z_approach=0.06)
close_gripper()

# Move to the shade's grasp pose
goto_pose(shade_pose[0], shade_pose[1], z_approach=0.06)
close_gripper()

# Move the shade to the ball's position
shade_center, _, _ = get_object_pose("shade", return_bbox_extent=False)
ball_center, _, _ = get_object_pose("ball", return_bbox_extent=False)

# Calculate the target position for the shade above the ball
target_position = ball_center + np.array([0, 0, 0.06])
target_quaternion = shade_pose[1]  # Use the same orientation as the shade's initial pose

# Move the shade to the target position above the ball
goto_pose(target_position, target_quaternion, z_approach=0.06)
close_gripper()

# Move the shade down to cover the ball
target_position = ball_center
goto_pose(target_position, target_quaternion, z_approach=0.0)
close_gripper()
