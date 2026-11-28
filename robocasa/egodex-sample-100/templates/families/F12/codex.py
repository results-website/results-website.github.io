from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(10)
    left.hold(10)
    left.hold(11)
    left.hold(10)
    left.translate([0.0034, 8e-05, 0.00055], [13.38354, 4.05236, -0.43514], 10)
    left.hold(11)
    left.translate([0.00275, -0.0014, 0.00098], [-9.31775, -3.22321, -1.6917], 10)
    left.hold(10)
    left.open_at(46)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(10)
    right.lift(0.12185, [-0.01101, 0.07439], [-23.57707, -2.3256, 24.84534], 10)
    right.translate([0.03059, 0.10244, 0.0051], [-40.96579, 29.6846, 15.26209], 11)
    right.translate([0.03729, 0.11557, 0.00917], [0.97248, -9.63069, 7.34386], 10)
    right.translate([0.0345, 0.17439, -0.04219], [7.80539, -1.43468, 9.83345], 10)
    right.translate([-0.01254, -0.08384, 0.01839], [12.46931, -1.8666, -5.5855], 11)
    right.translate([-0.05175, -0.28473, -0.06648], [23.42903, -8.5802, -37.34127], 10)
    right.translate([-0.02078, -0.07306, -0.04401], [27.51625, -3.46419, -14.14529], 10)
    right.close_at(0)
    right.open_at(24)

    run_together({'left': left, 'right': right}, 83, step=advance_frame)

def variant_2(start):
    """Pool BC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.02301, [0.00497, -0.00186], [0.05733, 2.57468, 3.05395], 13)
    right.lift(0.10446, [0.01979, 0.07486], [-9.97944, 16.41803, 15.12916], 12)
    right.turn([-24.64751, 21.45033, -0.47257], [0.01304, 0.0275, -0.04973], 13)
    right.lift(0.03775, [0.03452, 0.02598], [5.00151, -12.7288, -2.47186], 12)
    right.translate([0.03558, 0.04407, -0.02258], [3.33249, 0.90387, -3.71969], 13)
    right.translate([-0.01543, 0.02586, -0.00931], [-2.03841, -3.66923, 10.07331], 13)
    right.translate([-0.08275, -0.08498, 0.00239], [7.45765, 0.71146, 6.19466], 12)
    right.lower(0.08104, [-0.03272, -0.06972], [17.05542, -10.66262, -8.53152], 13)
    right.close_at(0)

    run_together({'right': right}, 102, step=advance_frame)

def variant_3(start):
    """Pool D using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.01113, -0.01537, 0.01468], [14.51103, -7.49238, 1.74431], 11)
    left.translate([-0.07565, -0.12753, 0.0978], [36.25356, 41.65812, -8.0111], 11)
    left.lower(0.02511, [-0.00657, -0.01319], [17.58477, 12.72204, -4.33558], 12)
    left.lift(0.05759, [0.00033, 0.00597], [-19.17334, -11.84959, -0.92209], 11)
    left.translate([0.14265, -0.02157, 0.03582], [-18.17744, -9.75188, -14.20784], 11)
    left.lower(0.08511, [0.0284, -0.01969], [-1.52424, 3.52458, 7.17366], 12)
    left.lower(0.02415, [-0.01588, 0.02296], [-7.88888, -2.18532, 1.77107], 11)
    left.translate([-0.1468, 0.03558, -0.08687], [-20.44948, 4.78697, -8.35827], 11)
    left.open_at(1)

    run_together({'left': left}, 91, step=advance_frame)
