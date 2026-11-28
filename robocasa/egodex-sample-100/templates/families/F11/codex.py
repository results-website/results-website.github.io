from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.1275, -0.01652, 0.00591], [20.52303, -18.32565, 18.30669], 43)
    left.translate([0.00045, -0.00042, -0.0003], [6.0387, -2.24803, -1.558], 43)
    left.hold(42)
    left.translate([-0.13004, 0.01906, -0.00161], [-25.85642, 12.09615, -14.95139], 43)
    left.close_at(0)
    left.open_at(20)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.20683, 0.08828, 0.04601], [-30.34943, -2.74478, -22.46102], 43)
    right.turn([-3.79814, -17.61798, 18.54429], [-0.05695, 0.03796, 0.01032], 43)
    right.translate([-0.05995, -0.0599, -0.02276], [-14.37467, -3.23541, -13.82507], 42)
    right.translate([-0.09271, -0.05504, -0.02777], [45.46328, 29.2933, 15.81417], 43)
    right.close_at(0)
    right.open_at(16)
    right.close_at(91)
    right.open_at(114)

    run_together({'left': left, 'right': right}, 172, step=advance_frame)

def variant_2(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.07338, -0.02698, 0.05074], [9.19916, 10.7233, 22.7302], 24)
    left.lower(0.06038, [0.02294, -0.02128], [1.914, -22.47426, 6.56966], 24)
    left.translate([0.00075, -0.00066, 0.00275], [6.48754, -1.7512, -0.5696], 24)
    left.translate([0.0016, 0.00186, -0.00087], [-4.66646, 3.27829, 2.6289], 24)
    left.hold(24)
    left.hold(24)
    left.translate([0.02172, 0.04412, 0.02426], [5.28505, 0.40378, -9.19492], 24)
    left.translate([-0.10205, -0.03433, -0.01787], [-19.66808, 15.42054, -29.1388], 24)
    left.open_at(20)
    left.close_at(183)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-41.7514, -19.08294, -18.88782], [0.05056, -0.02045, 0.03615], 24)
    right.lower(0.03691, [-0.00034, 0.00294], [-17.22335, -7.11918, 0.52516], 24)
    right.translate([0.09345, 0.13129, 0.04773], [38.87416, 17.53836, 17.68662], 24)
    right.translate([0.05553, 0.07132, -0.0358], [41.87667, 5.9367, 2.58805], 24)
    right.translate([-0.00064, 0.00277, -0.00022], [-6.92211, -10.03551, 0.62135], 24)
    right.lift(0.13316, [-0.04262, -0.04253], [31.70431, -14.824, -5.4468], 24)
    right.translate([0.04239, -0.12087, -0.10238], [-103.5205, 31.90796, -31.65177], 24)
    right.translate([-0.18806, -0.04474, -0.04155], [62.08631, 10.07713, 12.94618], 24)
    right.close_at(15)
    right.open_at(21)
    right.close_at(177)

    run_together({'left': left, 'right': right}, 193, step=advance_frame)
