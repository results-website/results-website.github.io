from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AC using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.11222, -0.08778, 0.03821], [38.42345, 17.85568, 7.87303], 27)
    left.translate([0.00315, -0.00393, 0.00224], [10.56202, -0.5713, -3.59353], 27)
    left.hold(28)
    left.turn([-35.23841, -1.34862, -0.05812], [-0.04668, 0.05542, 0.0101], 27)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.15247, 0.14303, 0.03576], [47.44961, 28.95515, 13.30217], 27)
    right.translate([0.00091, 0.00419, 0.00566], [9.02038, -1.53416, -16.04675], 27)
    right.hold(28)
    right.translate([-0.10391, -0.0852, -0.02378], [-40.03955, -22.45725, 13.47154], 27)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 110, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-39.07891, 34.17892, 6.51513], [0.04429, 0.00399, -0.04845], 37)
    right.lift(0.06473, [-0.05655, 0.00693], [15.15256, -54.89835, -4.92896], 38)
    right.translate([0.01887, 0.01894, -0.00401], [-5.42472, 10.27058, -3.66104], 37)
    right.lower(0.06922, [0.04482, -0.03319], [-4.07687, 32.56331, -1.5893], 38)
    right.translate([-0.21257, 0.1353, -0.0595], [-33.20016, -7.80676, 18.40508], 37)
    right.stroke([-0.05229, -0.09957, 0.00209], [-4.57352, 10.22968, -14.5602], 18)
    right.stroke([0.05152, 0.0634, 0.01176], [-2.67021, -1.08643, 10.56674], 19)
    right.stroke([0.1039, 0.20865, 0.00723], [-5.84732, 7.89623, 32.8406], 19)
    right.stroke([-0.04539, -0.04031, -0.00104], [-6.61054, -3.07135, -15.4548], 19)
    right.stroke([0.02098, 0.02732, -0.0132], [14.23693, 3.97942, 12.03598], 9)
    right.stroke([-0.06582, -0.2002, 0.00232], [1.7011, -7.17543, -31.44907], 28)
    right.open_at(17)
    right.close_at(94)
    right.open_at(130)
    right.close_at(168)
    right.open_at(182)

    run_together({'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(75)
    right.hold(75)
    right.lift(0.21852, [-0.00162, 0.19322], [-44.63595, -6.95917, 41.39692], 74)
    right.stroke([-0.04453, 0.11811, -0.19938], [-29.8592, 21.73404, 10.78165], 19)
    right.stroke([0.00113, -0.1122, 0.10754], [51.08846, -37.34714, -4.50908], 56)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)
