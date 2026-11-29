from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer creamer.
    pose = right.sample_grasp_pose('creamer')
    right_part = approach_grasp(robot, right, 'creamer', pose)
    right.close_gripper()
    place(robot, right, right_part, 'box', 'ON', clearance=0.123)
    right.open_gripper()
