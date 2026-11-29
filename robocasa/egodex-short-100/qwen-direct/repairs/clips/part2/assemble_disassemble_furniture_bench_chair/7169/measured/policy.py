from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white plastic chair piece', 'main white chair body', 'INSERT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # insert white plastic chair piece relative to main white chair body.
    check_attachment(robot, 'white plastic chair piece', 'main white chair body', 'INSERT')
    pose = left.sample_grasp_pose('main body')
    approach_grasp(robot, left, 'main body', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('white plastic chair piece')
    right_part = approach_grasp(robot, right, 'white plastic chair piece', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'main white chair body', 'INSERT')
    right.open_gripper()
    left.open_gripper()
