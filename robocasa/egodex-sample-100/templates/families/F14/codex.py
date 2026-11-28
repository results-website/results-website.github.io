from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01316, -0.00291, 0.00261], [1.05777, -1.64797, 1.82102], 37)
    right.translate([-0.04084, -0.00758, 0.00925], [3.02497, -2.18569, -0.53972], 38)
    right.translate([-0.08775, -0.06516, -0.00793], [18.46567, -4.76348, -11.31491], 37)
    right.lift(0.11918, [0.11441, -0.07757], [-14.92432, -29.91292, -0.21354], 38)
    right.lower(0.13777, [-0.06697, 0.04274], [-7.33476, -11.89554, -41.12078], 37)
    right.lower(0.08695, [0.05098, 0.05203], [-23.63997, 15.99368, 22.97241], 37)
    right.translate([0.13747, 0.07544, -0.06596], [30.37811, 65.63683, 20.1799], 38)
    right.translate([-0.20581, -0.01771, 0.08813], [-3.36759, -11.06936, -12.2668], 37)
    right.open_at(174)
    right.close_at(184)
    right.open_at(234)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-48.3396, -13.39203, -17.01353], [-0.00457, 0.0029, -0.00116], 75)
    right.translate([-0.00767, -0.00205, -0.00386], [14.98763, -10.05138, 6.82674], 75)
    right.hold(74)
    right.hold(75)
    right.open_at(5)
    right.close_at(170)
    right.open_at(254)

    run_together({'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool C using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00094, 0.0009, -0.00042], [-4.64818, 8.90509, 1.45722], 75)
    left.translate([0.00187, 0.00297, 0.00039], [6.58066, -0.20064, 1.1762], 75)
    left.translate([0.00229, 0.00265, 0.0004], [-4.28851, -2.57509, -3.76444], 74)
    left.translate([-0.04886, 0.1457, 0.12615], [25.38669, -33.23881, 72.80847], 75)
    left.open_at(7)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(75)
    right.translate([0.00082, -0.00132, 0.00014], [6.08952, 1.94676, 0.61888], 75)
    right.hold(74)
    right.translate([-0.00297, 0.00312, -0.00133], [-10.41834, -0.06088, -9.55032], 75)
    right.open_at(0)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_4(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00579, 0.00242, -0.00148], [-0.6317, -5.93633, -1.2118], 75)
    left.translate([0.00219, 0.00357, 0.00089], [-3.39491, 2.01677, -6.5646], 75)
    left.translate([-0.10261, 0.18216, 0.13709], [30.82555, -10.41885, 62.52407], 74)
    left.lower(0.33521, [-0.1987, 0.16905], [-99.73161, -11.25872, 40.20809], 75)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00112, 0.00339, 0.0017], [-12.03575, -6.07473, -0.18836], 75)
    right.translate([-0.00129, 0.00284, 0.0018], [4.13635, 1.96132, -6.68186], 75)
    right.hold(74)
    right.translate([-0.07476, 0.03769, -0.00012], [-45.90947, -35.26121, -5.29563], 75)
    right.open_at(0)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
