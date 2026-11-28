def perform():
    item = 'blue lego brick'
    grasp, wrist = sample_grasp_pose(item)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)
    close_gripper()  # Source frame 45

    center, _, size = get_object_pose(item, return_bbox_extent=True)
    demonstrated_lift = 0.0099
    receiver = 'lid'
    grasp_to_bottom = grasp[2] - (center[2] - size[2] / 2)
    landing, _, _ = get_object_pose('flat upper surface of the ' + receiver, return_bbox_extent=True)
    receiver_center, _, bounds = get_object_pose(receiver, return_bbox_extent=True)
    clearance = receiver_center[2] + bounds[2] / 2 + grasp_to_bottom + 0.02
    travel_height = max(grasp[2] + demonstrated_lift, clearance)
    release = landing + [0, 0, grasp_to_bottom + 0.004]
    goto_pose([grasp[0], grasp[1], travel_height], wrist)
    lifted, _, _ = get_object_pose(item, return_bbox_extent=True)
    if lifted[2] < center[2] + 0.01:
        raise RuntimeError("The object did not lift with the gripper")
    goto_pose([release[0], release[1], travel_height], wrist)
    goto_pose(release, wrist)
    open_gripper()  # Source frame 54
    withdraw = release + [0.0109, -0.1876, -0.0109]
    goto_pose([release[0], release[1], travel_height], wrist)
    withdraw[2] = max(withdraw[2], travel_height)
    goto_pose(withdraw, wrist)

perform()
