p, q = sample_grasp_pose("pink phone")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("USB-C cable")
goto_pose(p, q, z_approach=0.06)
close_gripper()
open_gripper()  # release the USB-C cable from the phone
