# Define the objects and landmarks
tupperware1 = "tupperware1"
tupperware2 = "tupperware2"
shelf = "shelf"

# Sample grasp pose for the first tupperware
p1, q1 = sample_grasp_pose(tupperware1)

# Move to the first tupperware
goto_pose(p1, q1, z_approach=0.06)

# Close the gripper to grasp the first tupperware
close_gripper()

# Get the pose of the first tupperware
pose1, _, _ = get_object_pose(tupperware1, return_bbox_extent=False)

# Move to the shelf
shelf_pose, _, _ = get_object_pose(shelf, return_bbox_extent=False)
goto_pose(shelf_pose, q1, z_approach=0.06)

# Open the gripper to place the first tupperware on the shelf
open_gripper()

# Sample grasp pose for the second tupperware
p2, q2 = sample_grasp_pose(tupperware2)

# Move to the second tupperware
goto_pose(p2, q2, z_approach=0.06)

# Close the gripper to grasp the second tupperware
close_gripper()

# Get the pose of the second tupperware
pose2, _, _ = get_object_pose(tupperware2, return_bbox_extent=False)

# Move to the shelf
goto_pose(shelf_pose, q2, z_approach=0.06)

# Open the gripper to place the second tupperware on the shelf
open_gripper()
