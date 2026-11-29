from runtime import approach_grasp, mate, place


def perform(robot):
    # Entry condition: each requested arm has an empty, open gripper.
    robot.require(('right',), [])
    right = robot.arm('right')

    # transfer pink lego brick.
    pose = right.sample_grasp_pose('pink lego brick')
    right_part = approach_grasp(robot, right, 'pink lego brick', pose)
    right.close_gripper()
    place(robot, right, right_part, 'green lego brick', 'ON', clearance=0.06)
    right.open_gripper()

    # transfer yellow lego brick.
    pose = right.sample_grasp_pose('yellow lego brick')
    right_part = approach_grasp(robot, right, 'yellow lego brick', pose)
    right.close_gripper()
    place(robot, right, right_part, 'pink lego brick', 'ON', clearance=0.06)
    right.open_gripper()

    # transfer white lego brick.
    pose = right.sample_grasp_pose('white lego brick')
    right_part = approach_grasp(robot, right, 'white lego brick', pose)
    right.close_gripper()
    place(robot, right, right_part, 'yellow lego brick', 'ON', clearance=0.06)
    right.open_gripper()
