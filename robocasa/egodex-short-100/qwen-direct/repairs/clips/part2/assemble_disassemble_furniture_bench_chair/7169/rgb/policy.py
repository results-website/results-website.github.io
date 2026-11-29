from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('small white piece', 'main white piece', 'INSERT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # insert small white piece relative to main white piece.
    check_attachment(robot, 'small white piece', 'main white piece', 'INSERT')
    pose = left.sample_grasp_pose('main white piece')
    approach_grasp(robot, left, 'main white piece', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('small white piece')
    right_part = approach_grasp(robot, right, 'small white piece', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'main white piece', 'INSERT')
    right.open_gripper()
    left.open_gripper()
