def perform():
    item = 'black case'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 125

    center, _, size = get_object_pose(item, return_bbox_extent=True)
    demonstrated_lift = 0.2912
    travel_height = grasp[2] + demonstrated_lift
    release = grasp + [-0.0116, -0.0336, -0.0061]  # Demonstrated displacement
    goto_pose([grasp[0], grasp[1], travel_height], wrist)
    lifted, _, _ = get_object_pose(item, return_bbox_extent=True)
    if lifted[2] < center[2] + 0.01:
        raise RuntimeError("The object did not lift with the gripper")
    goto_pose([release[0], release[1], travel_height], wrist)
    goto_pose(release, wrist)
    open_gripper()  # Source frame 264
    withdraw = release + [-0.0397, 0.0053, -0.0017]
    goto_pose(withdraw, wrist)

perform()
