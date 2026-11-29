import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 298–298.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist
    open_gripper()  # Estimated release at source frame 298


perform(selected_object, held_position, held_wrist)
