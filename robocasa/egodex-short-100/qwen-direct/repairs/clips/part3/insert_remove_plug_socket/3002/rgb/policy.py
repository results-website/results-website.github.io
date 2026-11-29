from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('plug of power strip', 'socket on power strip', 'INSERT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # insert plug of power strip relative to socket on power strip.
    check_attachment(robot, 'plug of power strip', 'socket on power strip', 'INSERT')
    pose = left.sample_grasp_pose('power strip')
    approach_grasp(robot, left, 'power strip', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('plug of power strip')
    right_part = approach_grasp(robot, right, 'plug of power strip', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'socket on power strip', 'INSERT')
    right.open_gripper()
    left.open_gripper()
