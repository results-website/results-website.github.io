def perform(start_position, start_wrist):
    withdraw = start_position + [-0.1193, -0.0264, 0.0376]
    goto_pose(withdraw, start_wrist)

perform(start_position, start_wrist)
