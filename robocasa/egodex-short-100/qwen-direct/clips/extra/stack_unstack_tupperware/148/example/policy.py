# Pick up the clear tupperware from the wooden table with the right hand and place it on the shelf.
p, q = sample_grasp_pose("clear tupperware")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Move to the shelf location
shelf_pose = get_object_pose("shelf", return_bbox_extent=True)[0]  # Use the center of the shelf
goto_pose(shelf_pose, q, z_approach=0.06)
# Place the tupperware on the shelf
open_gripper()
