# Grasp the white mouse
p, q = sample_grasp_pose("mouse")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Place the mouse into the case
case_pos, case_quat, _ = get_object_pose("case", return_bbox_extent=True)
goto_pose(case_pos + np.array([0, 0, 0.05]), case_quat, z_approach=0.06)
open_gripper()
goto_pose(case_pos + np.array([0, 0, 0.05]), case_quat, z_approach=0.06)
close_gripper()

# Zip up the case
zipper_pos, zipper_quat, _ = get_object_pose("case", return_bbox_extent=True)
goto_pose(zipper_pos + np.array([0, 0, 0.05]), zipper_quat, z_approach=0.06)
open_gripper()
goto_pose(zipper_pos + np.array([0, 0, 0.05]), zipper_quat, z_approach=0.06)
close_gripper()
