from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('black plug', 'socket on power strip', 'INSERT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # insert black plug relative to socket on power strip.
    check_attachment(robot, 'black plug', 'socket on power strip', 'INSERT')
    pose = left.sample_grasp_pose('power strip')
    approach_grasp(robot, left, 'power strip', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('black plug')
    right_part = approach_grasp(robot, right, 'black plug', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'socket on power strip', 'INSERT')
    right.open_gripper()
    left.open_gripper()
