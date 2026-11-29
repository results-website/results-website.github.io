p, q = sample_grasp_pose("yellow die")
goto_pose(p, q, z_approach=0.06)
close_gripper()
tub_pose = get_object_pose("tub")[0]
goto_pose(tub_pose, q, z_approach=0.06)
open_gripper()
