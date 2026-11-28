from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.0239, 0.0353, 0.02765], [-6.75935, -9.61554, 2.00668], 37)
    right.turn([21.24409, 28.56303, 9.58253], [0.01744, 0.05999, 0.03317], 38)
    right.translate([-0.0007, -0.00191, -0.00275], [23.44062, 1.93693, -4.18041], 37)
    right.hold(38)
    right.translate([0.01345, -0.02018, -0.00095], [2.73246, -0.22533, -1.0574], 37)
    right.lift(0.10847, [0.05099, -0.02364], [-22.66228, -0.5924, 3.35331], 37)
    right.lower(0.16118, [-0.04332, -0.03401], [-22.92839, -14.28431, -5.10908], 38)
    right.lift(0.02852, [-0.02183, 0.0169], [-0.29438, -2.29497, 3.70076], 37)
    right.close_at(0)
    right.open_at(41)
    right.close_at(58)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool BD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.02185, -0.07107, -0.0086], [20.84094, -7.69396, -0.76073], 15)
    right.stroke([0.02007, 0.09438, 0.06216], [21.63899, 13.0657, 19.97346], 44)
    right.turn([27.53951, 9.35758, -6.9362], [0.00492, -0.02038, 0.03163], 59)
    right.translate([0.00227, -0.00506, 0.00455], [-15.15712, 1.43943, -2.29364], 58)
    right.lower(0.09192, [-0.03141, -0.05566], [-41.64343, -11.77654, -9.78787], 59)
    right.close_at(11)

    run_together({'right': right}, 236, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01041, 0.13979, 0.03248], [0.90667, 20.38963, 26.5608], 37)
    right.translate([0.00263, -0.12726, 0.01319], [67.58416, -9.43475, -21.77374], 38)
    right.lift(0.02685, [-0.01287, -0.00075], [-4.01776, -7.72425, 15.51765], 37)
    right.translate([0.00349, -0.00122, -0.00388], [10.82484, 5.66563, -1.81119], 38)
    right.turn([-65.43848, 11.62561, 14.42471], [-0.02164, 0.03344, -0.03072], 37)
    right.stroke([0.01444, -0.01793, -0.03724], [-0.00725, -27.36343, -29.22603], 28)
    right.stroke([-0.03269, 0.07993, 0.11445], [-36.99894, 6.34521, 15.25246], 9)
    right.turn([104.18578, 8.23571, -16.05447], [0.04762, 0.00591, -0.03608], 38)
    right.turn([-9.6589, -22.11457, 25.12109], [-0.00585, -0.01889, 0.01889], 37)
    right.close_at(0)
    right.open_at(23)
    right.close_at(175)
    right.open_at(227)
    right.close_at(253)

    run_together({'right': right}, 300, step=advance_frame)
