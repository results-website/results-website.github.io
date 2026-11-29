import numpy as np


def perform(selected_object):
    # Right hand, source frames 55–60.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 55

    # Steady to the measured pose at frame 60.
    steady = grasp + [-0.0038, -0.0063, 0.0051]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 60
    withdraw = steady + [-0.0298, 0.002, 0.0394]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
