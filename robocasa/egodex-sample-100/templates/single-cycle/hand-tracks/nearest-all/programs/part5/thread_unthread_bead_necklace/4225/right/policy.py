import numpy as np


def perform(selected_object, held_position, held_wrist):
    # Right hand, source frames 127–182.
    # Entry condition: the gripper is already holding the selected object.
    grasp, grasp_wrist = held_position, held_wrist

    # Lower to the measured pose at frame 182.
    lower = grasp + [-0.0478, -0.0157, -0.0585]
    goto_pose(lower, grasp_wrist)
    # The observed interval ends with the object still near the hand.


perform(selected_object, held_position, held_wrist)
