import numpy as np


def perform(selected_object):
    # Right hand, source frames 59–64.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 59

    # Shift to the measured pose at frame 64.
    shift = grasp + [-0.0244, 0.0187, 0.0069]
    goto_pose(shift, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
