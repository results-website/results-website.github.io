def perform(start_position, start_wrist):
    withdraw = start_position + [-0.0567, 0.0371, -0.0409]
    goto_pose(withdraw, start_wrist)

perform(start_position, start_wrist)
