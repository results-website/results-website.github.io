def perform(start_position, start_wrist):
    withdraw = start_position + [0.0108, -0.0095, 0.0174]
    goto_pose(withdraw, start_wrist)

perform(start_position, start_wrist)
