# Open the fridge door
goto_pose(fridge_door_handle_pose, fridge_door_handle_quat)
open_gripper()
# Pick up food from the table
goto_pose(food_pose, food_quat)
close_gripper()
# Place food into the fridge
goto_pose(fridge_interior_pose, fridge_interior_quat)
close_gripper()
# Close the fridge door
goto_pose(fridge_door_handle_pose, fridge_door_handle_quat)
close_gripper()
