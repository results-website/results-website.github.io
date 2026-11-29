import numpy as np


def perform(selected_object):
    # Left hand, source frames 24–88.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Acquire the object to reproduce the observed in-hand motion.

    # Steady to the measured pose at frame 88.
    steady = grasp + [-0.0003, -0.0009, 0.0028]
    goto_pose(steady, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object)
