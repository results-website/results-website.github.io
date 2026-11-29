# Remove blacktip AirPods from case
p, q = sample_grasp_pose("AirPods case")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Open the case
open_gripper()
# Wait for case to open
# Close the case
close_gripper()
