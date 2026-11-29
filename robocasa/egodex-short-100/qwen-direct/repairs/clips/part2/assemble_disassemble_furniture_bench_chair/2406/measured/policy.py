from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('small white cube', 'upper rear corner of main chair frame', 'FASTEN')])
    left = robot.arm('left')
    right = robot.arm('right')

    # fasten small white cube relative to upper rear corner of main chair frame.
    check_attachment(robot, 'small white cube', 'upper rear corner of main chair frame', 'FASTEN')
    pose = left.sample_grasp_pose('main chair frame')
    approach_grasp(robot, left, 'main chair frame', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('small white cube')
    right_part = approach_grasp(robot, right, 'small white cube', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'upper rear corner of main chair frame', 'FASTEN')
    right.open_gripper()
    left.open_gripper()
