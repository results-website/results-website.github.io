# Move to the USB and unplug it
p, q = sample_grasp_pose("USB")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Move to the power strip and unplug the USB
p, q = sample_grasp_pose("power strip")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Move to the USB and plug it back in
p, q = sample_grasp_pose("USB")
goto_pose(p, q, z_approach=0.06)
close_gripper()
