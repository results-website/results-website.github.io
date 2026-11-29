# Grasp the Purell bottle
sample_grasp_pose("purell_bottle")

# Pick up the Purell bottle
close_gripper()

# Move to a new location on the table
goto_pose(new_location_position, new_location_quaternion)

# Place the Purell bottle vertically
open_gripper()
