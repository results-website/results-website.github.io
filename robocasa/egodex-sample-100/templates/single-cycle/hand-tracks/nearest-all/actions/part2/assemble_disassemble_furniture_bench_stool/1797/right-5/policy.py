def perform(start_position, start_wrist):
    withdraw = start_position + [0.008, -0.0346, 0.0438]
    goto_pose(withdraw, start_wrist)

perform(start_position, start_wrist)
