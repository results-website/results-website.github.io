def perform():
    item = 'small green toy'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 25

    center, _, size = get_object_pose(item, return_bbox_extent=True)
    demonstrated_lift = 0.1257
    travel_height = grasp[2] + demonstrated_lift
    release = grasp + [0.0772, -0.1429, 0.1174]  # Demonstrated displacement
    goto_pose([grasp[0], grasp[1], travel_height], wrist)
    lifted, _, _ = get_object_pose(item, return_bbox_extent=True)
    if lifted[2] < center[2] + 0.01:
        raise RuntimeError("The object did not lift with the gripper")
    goto_pose([release[0], release[1], travel_height], wrist)
    goto_pose(release, wrist)
    open_gripper()  # Source frame 59
    withdraw = release + [-0.0127, 0.0159, -0.0031]
    goto_pose(withdraw, wrist)

perform()
