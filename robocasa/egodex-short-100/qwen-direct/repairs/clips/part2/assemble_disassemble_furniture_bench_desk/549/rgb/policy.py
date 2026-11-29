from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('white plastic bracket', 'mounting slots on desk base', 'EXTRACT')])
    left = robot.arm('left')
    right = robot.arm('right')

    # extract white plastic bracket relative to mounting slots on desk base.
    check_attachment(robot, 'white plastic bracket', 'mounting slots on desk base', 'EXTRACT')
    pose = left.sample_grasp_pose('desk base')
    approach_grasp(robot, left, 'desk base', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('white plastic bracket')
    right_part = approach_grasp(robot, right, 'white plastic bracket', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'mounting slots on desk base', 'EXTRACT')
    place(robot, right, right_part, 'desk base', 'LEFT', clearance=0.06, spacing=0.025)
    right.open_gripper()
    left.open_gripper()
