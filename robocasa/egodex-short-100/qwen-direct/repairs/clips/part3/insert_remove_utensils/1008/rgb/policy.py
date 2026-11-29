from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer colorful utensils.
    pose = right.sample_grasp_pose('colorful utensils')
    right_part = approach_grasp(robot, right, 'colorful utensils', pose)
    right.close_gripper()
    place(robot, right, right_part, 'container on green tablecloth', 'IN', clearance=0.06)
    right.open_gripper()
