import numpy as np


def perform(selected_object):
    # Right hand, source frames 40–55.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 40

    # Shift to the measured pose at frame 55.
    shift = grasp + [0.0371, 0.0115, -0.0244]
    goto_pose(shift, grasp_wrist)
    open_gripper()  # Estimated release at source frame 55
    withdraw = shift + [-0.022, -0.0677, 0.0489]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
