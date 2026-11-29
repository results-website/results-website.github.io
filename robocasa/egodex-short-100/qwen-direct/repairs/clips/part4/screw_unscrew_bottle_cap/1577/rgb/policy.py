from runtime import approach_grasp, mate, place, check_attachment


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left', 'right'), [('red cap of coke bottle', 'threaded neck of coke bottle', 'UNSCREW')])
    left = robot.arm('left')
    right = robot.arm('right')

    # unscrew red cap of coke bottle relative to threaded neck of coke bottle.
    check_attachment(robot, 'red cap of coke bottle', 'threaded neck of coke bottle', 'UNSCREW')
    pose = left.sample_grasp_pose('coke bottle')
    approach_grasp(robot, left, 'coke bottle', pose)
    left.close_gripper()
    pose = right.sample_grasp_pose('red cap of coke bottle')
    right_part = approach_grasp(robot, right, 'red cap of coke bottle', pose)
    right.close_gripper()
    mate(robot, right, right_part, 'threaded neck of coke bottle', 'UNSCREW')
    place(robot, right, right_part, 'coke bottle', 'RIGHT', clearance=0.06, spacing=0.025)
    right.open_gripper()
    left.open_gripper()
