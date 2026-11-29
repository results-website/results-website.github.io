from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('left',), [])
    left = robot.arm('left')

    # transfer colorful plastic utensils.
    pose = left.sample_grasp_pose('colorful plastic utensils')
    left_part = approach_grasp(robot, left, 'colorful plastic utensils', pose)
    left.close_gripper()
    place(robot, left, left_part, 'container', 'IN', clearance=0.121)
    left.open_gripper()
