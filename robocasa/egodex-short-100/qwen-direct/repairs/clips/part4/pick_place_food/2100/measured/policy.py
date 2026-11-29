from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer hamburger.
    pose = right.sample_grasp_pose('hamburger')
    right_part = approach_grasp(robot, right, 'hamburger', pose)
    right.close_gripper()
    place(robot, right, right_part, 'food basket', 'IN', clearance=0.11)
    right.open_gripper()
