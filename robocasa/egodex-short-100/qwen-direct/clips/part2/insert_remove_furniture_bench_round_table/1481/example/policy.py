# The video shows a person placing a white cross-shaped object onto a white circular plate.
# Since the task caption mentions inserting a round table into a wooden table, but the video shows placing a cross-shaped object on a plate,
# we will interpret this as placing the cross-shaped object on the plate as per the visual demonstration.

p, q = sample_grasp_pose("cross_object")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()

# The cross-shaped object is now grasped.
# We need to move it to the plate and place it on it.
plate_pos, plate_quat, _ = get_object_pose("plate")
goto_pose(plate_pos, plate_quat, z_approach=0.06)
close_gripper()  # Place the cross-shaped object on the plate
