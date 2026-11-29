from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white plastic desk component', 'base of desk', 'EXTRACT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # extract white plastic desk component relative to base of desk.
    check_attachment(robot, 'white plastic desk component', 'base of desk', 'EXTRACT')
    pose = right.sample_grasp_pose('desk base')
    approach_grasp(robot, right, 'desk base', pose)
    right.close_gripper()
    pose = left.sample_grasp_pose('white plastic desk component')
    left_part = approach_grasp(robot, left, 'white plastic desk component', pose)
    left.close_gripper()
    mate(robot, left, left_part, 'base of desk', 'EXTRACT')
    right.open_gripper()
