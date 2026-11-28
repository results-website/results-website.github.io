from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(9)
    right.translate([0.0033, 0.06189, -0.00269], [-16.2953, -0.40934, -0.0263], 8)
    right.translate([0.01595, 0.02704, -0.0016], [-3.74472, -0.40022, -5.64772], 9)
    right.translate([-0.00697, -0.00577, -0.00012], [-0.6018, -4.32637, 2.80846], 8)
    right.translate([-0.03414, -0.03842, 0.00391], [-0.81437, -10.38831, 8.42193], 9)
    right.translate([0.00445, -0.04448, 0.01422], [18.73179, -6.47757, -4.81206], 9)
    right.turn([-5.56839, 27.18358, -16.40154], [0.01866, -0.01779, -0.02019], 8)
    right.translate([-0.00078, 0.00483, 0.00691], [0.47389, 14.68005, -4.57059], 9)
    right.close_at(0)

    run_together({'right': right}, 70, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00366, -0.00056, 0.01244], [6.59617, -6.21187, -1.81136], 11)
    left.turn([29.82284, -17.22054, -1.20669], [-0.01632, -0.01186, 0.02295], 11)
    left.hold(10)
    left.turn([-30.31302, 12.42105, 9.43798], [0.01428, 0.00676, -0.03867], 11)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00393, 0.00662, 0.00643], [-16.17271, -12.86114, -7.83499], 11)
    right.translate([0.06376, 0.07361, 0.05175], [-27.34634, -13.22698, -32.90118], 11)
    right.translate([-0.02053, -0.02135, -0.0218], [-0.2795, -2.79692, 1.80606], 10)
    right.translate([-0.08095, -0.02793, -0.0293], [5.53591, 4.04483, 29.41473], 11)
    right.open_at(1)
    right.close_at(27)

    run_together({'left': left, 'right': right}, 44, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(18)
    left.translate([0.15193, -0.00858, 0.08125], [-10.40723, 35.02775, 74.66476], 17)
    left.lower(0.02327, [0.01548, -0.01943], [-0.62433, 9.87334, 3.18689], 17)
    left.hold(18)
    left.close_at(0)
    left.open_at(36)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([5.27273, 23.21062, 4.76589], [-0.00232, 0.03779, -0.02377], 18)
    right.translate([0.01025, -0.01329, 0.00895], [2.78866, -0.81351, -20.11226], 17)
    right.translate([0.03498, -0.00093, 0.00972], [-1.45531, 0.24581, -0.15334], 17)
    right.translate([0.01568, -0.00782, 0.00059], [-10.92599, 1.98811, -7.42703], 18)
    right.close_at(10)

    run_together({'left': left, 'right': right}, 71, step=advance_frame)
