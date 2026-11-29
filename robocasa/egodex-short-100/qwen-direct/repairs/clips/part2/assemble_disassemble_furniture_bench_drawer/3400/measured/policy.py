from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white cube drawer front', 'drawer body', 'EXTRACT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # extract white cube drawer front relative to drawer body.
    check_attachment(robot, 'white cube drawer front', 'drawer body', 'EXTRACT')
    pose = left.sample_grasp_pose('drawer body')
    approach_grasp(robot, left, 'drawer body', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('white cube drawer front')
    right_part = approach_grasp(robot, right, 'white cube drawer front', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'drawer body', 'EXTRACT')
    place(robot, right, right_part, 'drawer body', 'LEFT', clearance=0.043, spacing=0.02)
    right.open_gripper()
    left.open_gripper()
