from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([10.33388, -15.00216, -43.46099], [-0.00723, -0.01747, 0.00216], 34)
    left.translate([-0.01017, -0.01247, -0.00191], [6.54536, -7.71535, 11.7594], 34)
    left.hold(34)
    left.translate([-0.00428, -0.00243, 0.00323], [8.52872, -4.88418, 3.76595], 34)
    left.close_at(0)
    left.open_at(46)
    left.close_at(70)
    left.open_at(77)
    left.close_at(85)
    left.open_at(92)
    left.close_at(104)
    left.open_at(109)

    run_together({'left': left}, 137, step=advance_frame)

def variant_2(start):
    """Pool BD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.04966, -0.07982, -0.00034], [21.68522, -8.13872, 3.64609], 35)
    left.translate([0.01701, -0.0013, 0.00139], [3.63718, 6.34401, -1.0802], 35)
    left.hold(36)
    left.translate([-0.05762, 0.09814, -0.00119], [-39.40982, 10.82923, 10.58941], 35)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.11585, [0.06646, 0.0128], [-38.60854, 0.0006, -13.78711], 35)
    right.lift(0.07133, [0.04208, 0.05276], [-26.64746, 33.13521, 5.91772], 35)
    right.translate([0.00979, -0.00068, 0.0032], [-0.55793, 0.71042, -4.19551], 36)
    right.lower(0.14293, [-0.14743, -0.01643], [33.75714, -27.80065, 10.11066], 35)
    right.open_at(35)
    right.close_at(125)

    run_together({'left': left, 'right': right}, 142, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(18)
    left.hold(17)
    left.translate([-0.01268, -0.19082, 0.00816], [12.43667, -0.28649, -9.43759], 17)
    left.translate([0.02943, -0.0308, -0.00738], [17.95232, -15.10579, -1.87884], 18)
    left.hold(18)
    left.hold(17)
    left.hold(17)
    left.translate([-0.01788, 0.12654, 0.00249], [-19.21186, 6.57782, 3.56385], 18)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(18)
    right.translate([-0.0535, 0.06212, 0.04971], [-33.99629, 5.46497, 6.33347], 17)
    right.translate([0.0515, -0.14314, 0.10635], [4.35866, -13.93312, -27.46961], 17)
    right.turn([-10.20066, 19.61485, 17.40969], [0.01184, -0.01491, -0.01069], 18)
    right.lift(0.04604, [0.01246, 0.02722], [-20.09107, 5.27349, -0.44796], 18)
    right.translate([0.00289, 0.00915, -0.00496], [-7.99316, -3.68636, -6.68716], 17)
    right.translate([0.0023, -0.0042, 0.00071], [8.1519, 4.59175, 5.10822], 17)
    right.lower(0.10716, [-0.04499, 0.03943], [24.61609, -25.24455, 20.70621], 18)
    right.close_at(0)
    right.open_at(22)
    right.close_at(53)
    right.open_at(68)

    run_together({'left': left, 'right': right}, 141, step=advance_frame)
