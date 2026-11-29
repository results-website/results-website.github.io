from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer yellow duck.
    pose = right.sample_grasp_pose('yellow duck')
    right_part = approach_grasp(robot, right, 'yellow duck', pose)
    right.close_gripper()
    place(robot, right, right_part, 'white dustpan', 'IN', clearance=0.045)
    right.open_gripper()
