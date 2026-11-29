import numpy as np


def perform(selected_object):
    # Left hand, source frames 25–30.
    # Resolve the named object or supplied visual instance in the current scene.
    _, _, size = get_object_pose(selected_object, return_bbox_extent=True)
    approach_height = np.clip(size[2] + 0.02, 0.04, 0.10)
    grasp, grasp_wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, grasp_wrist, z_approach=approach_height)
    close_gripper()  # Estimated acquisition at source frame 25

    # Steady to the measured pose at frame 30.
    steady = grasp + [0.0031, -0.0023, 0.0003]
    goto_pose(steady, grasp_wrist)
    open_gripper()  # Estimated release at source frame 30
    withdraw = steady + [-0.0273, -0.0269, 0.1332]
    goto_pose(withdraw, grasp_wrist)


perform(selected_object)
