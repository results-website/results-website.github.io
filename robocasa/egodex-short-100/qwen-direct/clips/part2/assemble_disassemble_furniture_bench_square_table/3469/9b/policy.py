# Sample grasp pose for the white object
p, q = sample_grasp_pose("white object")

# Move to the grasp pose
goto_pose(p, q, z_approach=0.06)

# Close the gripper to grasp the object
close_gripper()

# Get the object's pose
object_pose = get_object_pose("white object", return_bbox_extent=False)
center_position, quaternion_wxyz, _ = object_pose

# Move to the object's position
goto_pose(center_position, quaternion_wxyz, z_approach=0.06)

# Open the gripper to release the object
open_gripper()
