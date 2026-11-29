import numpy as np


def perform(selected_object):
    # Left hand, source frames 89–144.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 89

    # Lower to the measured pose at frame 144.
    lower = grasp + [0.0268, 0.0041, -0.0305]
    goto_pose(lower, grasp_wrist)
    open_gripper()  # Estimated release at source frame 144
    withdraw = lower + [-0.0011, 0.0594, -0.0773]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
