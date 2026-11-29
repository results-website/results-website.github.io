from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white lightning cable', 'charging port on airpods case', 'EXTRACT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # extract white lightning cable relative to charging port on airpods case.
    check_attachment(robot, 'white lightning cable', 'charging port on airpods case', 'EXTRACT')
    pose = right.sample_grasp_pose('airpods case')
    approach_grasp(robot, right, 'airpods case', pose)
    right.close_gripper()
    pose = left.sample_grasp_pose('white lightning cable')
    left_part = approach_grasp(robot, left, 'white lightning cable', pose)
    left.close_gripper()
    mate(robot, left, left_part, 'charging port on airpods case', 'EXTRACT')
    right.open_gripper()
