from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AC using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.05036, -0.11338, 0.00168], [34.37573, -10.65627, 24.36263], 44)
    left.hold(44)
    left.hold(43)
    left.translate([-0.04944, 0.11846, -0.00616], [-35.43988, 8.48902, -15.67527], 44)
    left.close_at(0)
    left.open_at(10)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0631, 0.10844, 0.03064], [-9.57151, -5.94696, -15.57805], 44)
    right.translate([-0.00183, -0.00082, 0.00141], [-2.83996, -5.73304, 5.59643], 44)
    right.turn([-24.90066, 16.53914, -8.20541], [0.01033, -0.05391, 0.02505], 43)
    right.translate([-0.0762, -0.08349, -0.05756], [41.51182, 0.46874, 10.54971], 44)
    right.open_at(17)

    run_together({'left': left, 'right': right}, 176, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.09652, [0.06793, -0.0322], [-20.42547, 6.47679, -5.53243], 26)
    right.translate([0.03209, 0.05802, 0.03797], [-32.66919, 12.66842, 2.29046], 26)
    right.translate([0.00684, -0.01807, 0.002], [0.06597, -1.44721, -2.53186], 26)
    right.lower(0.06074, [-0.04508, -0.02238], [11.11732, -18.68109, -5.78429], 26)
    right.open_at(2)
    right.close_at(49)
    right.open_at(55)
    right.close_at(87)

    run_together({'right': right}, 105, step=advance_frame)

def variant_3(start):
    """Pool D using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(12)
    left.translate([0.07176, -0.06182, 0.03864], [42.36269, -21.05416, 11.91556], 12)
    left.translate([0.07228, -0.06795, -0.04544], [11.34499, -6.79775, 0.04394], 13)
    left.hold(12)
    left.hold(12)
    left.translate([-5e-05, 9e-05, 0.0004], [5.3277, -2.63151, -1.11587], 13)
    left.translate([-0.11489, 0.07386, 0.01131], [-28.36678, 5.40237, 1.03737], 12)
    left.translate([-0.01807, 0.02052, -0.00463], [-15.09086, 5.55523, 1.62666], 12)
    left.open_at(15)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(12)
    right.translate([0.08278, 0.05544, 0.07159], [-17.33498, -13.15932, -11.93916], 12)
    right.translate([0.06642, 0.06021, -0.02704], [10.60294, -0.76336, -3.48956], 13)
    right.lift(0.03375, [-0.00552, 0.00076], [10.62916, -8.07563, -6.0569], 12)
    right.translate([-0.00705, -0.09318, -0.04883], [-3.66346, 7.57418, -13.3876], 12)
    right.lower(0.03317, [-0.00321, -0.01231], [-9.55054, 5.90261, 0.45555], 13)
    right.translate([-0.10926, -0.00469, 0.00593], [21.15263, 6.03981, 8.56332], 12)
    right.translate([-0.0064, -0.00763, -0.00775], [-2.40371, -3.12263, 13.81128], 12)
    right.open_at(20)

    run_together({'left': left, 'right': right}, 99, step=advance_frame)
