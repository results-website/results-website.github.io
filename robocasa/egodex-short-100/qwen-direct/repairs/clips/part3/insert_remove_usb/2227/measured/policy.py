from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white usb', 'usb port on black power strip', 'EXTRACT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # extract white usb relative to usb port on black power strip.
    check_attachment(robot, 'white usb', 'usb port on black power strip', 'EXTRACT')
    pose = right.sample_grasp_pose('black power strip')
    approach_grasp(robot, right, 'black power strip', pose)
    right.close_gripper()
    pose = left.sample_grasp_pose('white usb')
    left_part = approach_grasp(robot, left, 'white usb', pose)
    left.close_gripper()
    mate(robot, left, left_part, 'usb port on black power strip', 'EXTRACT')
    right.open_gripper()
