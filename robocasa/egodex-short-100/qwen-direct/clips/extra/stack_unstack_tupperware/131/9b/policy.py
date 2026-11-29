import numpy as np

# Define the object and landmark names
object_name = "clear tupperware"
landmark_name = "shelf"

# Sample grasp pose for the object
p, q = sample_grasp_pose(object_name)

# Move the gripper to the sampled pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Get the pose of the landmark (shelf)
landmark, _, extent = get_object_pose(landmark_name, return_bbox_extent=True)

# Calculate the target position above the landmark
target_position = landmark + np.array([0, 0, 0.06])

# Move the gripper to the target position
goto_pose(target_position, q, z_approach=0.06)

# Open the gripper to release the object
open_gripper()
