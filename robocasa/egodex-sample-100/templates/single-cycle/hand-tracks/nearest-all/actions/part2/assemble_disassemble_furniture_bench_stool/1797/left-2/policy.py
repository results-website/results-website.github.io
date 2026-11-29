def perform(start_position, start_wrist):
    withdraw = start_position + [-0.0175, 0.0087, 0.0124]
    goto_pose(withdraw, start_wrist)

perform(start_position, start_wrist)
