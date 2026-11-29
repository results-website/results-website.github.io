import numpy as np


def perform(selected_object):
    # Right hand, source frames 69–108.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 69

    center, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    receiver = 'baking tray'
    landing, _, _ = get_object_pose('flat upper surface of the ' + receiver, return_bbox_extent=True)
    receiver_center, _, bounds = get_object_pose(receiver, return_bbox_extent=True)
    grasp_to_bottom = grasp[2] - (center[2] - size[2] / 2)
    clearance = receiver_center[2] + bounds[2] / 2 + grasp_to_bottom + 0.02
    carry_height = max(grasp[2] + 0.0618, clearance)
    goto_pose([grasp[0], grasp[1], carry_height], grasp_wrist)
    lifted, _, _ = get_object_pose(selected_object, return_bbox_extent=True)
    if lifted[2] < center[2] + 0.01:
        raise RuntimeError('Object did not lift with the gripper')
    above_receiver = [landing[0], landing[1], carry_height]
    goto_pose(above_receiver, grasp_wrist)
    place = landing + [0, 0, grasp_to_bottom + 0.004]
    goto_pose(place, grasp_wrist)
    open_gripper()  # Estimated release at source frame 108
    goto_pose(above_receiver, grasp_wrist)


perform(selected_object)
