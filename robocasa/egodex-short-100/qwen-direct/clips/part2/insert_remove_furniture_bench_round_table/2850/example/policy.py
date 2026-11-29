# The video shows a person placing a white cross-shaped object onto a white circular plate on a wooden table.
# Since the task caption mentions inserting a round table into a wooden table, but the video shows placing a cross-shaped object on a plate,
# we will interpret this as placing the cross-shaped object on the plate as per the visual demonstration.

p, q = sample_grasp_pose("cross_object")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Move to the plate and place the cross-shaped object on it
plate_pos, plate_quat, _ = get_object_pose("plate")
goto_pose(plate_pos, plate_quat, z_approach=0.06)
open_gripper()  # Release the cross-shaped object on the plate
