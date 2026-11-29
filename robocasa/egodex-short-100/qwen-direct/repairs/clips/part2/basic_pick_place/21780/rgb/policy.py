from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer red screwdriver.
    pose = right.sample_grasp_pose('red screwdriver')
    right_part = approach_grasp(robot, right, 'red screwdriver', pose)
    right.close_gripper()
    place(robot, right, right_part, 'baking tray', 'ON', clearance=0.06)
    right.open_gripper()
