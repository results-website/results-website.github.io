from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.02301, -0.07568, 0.00154], [-6.92945, -8.83643, -11.58099], 76)
    left.translate([0.03306, -0.02037, 0.0003], [9.54354, -0.16583, 16.20371], 76)
    left.stroke([-0.08156, 0.02978, 0.00282], [-8.77847, 3.44186, -21.26109], 19)
    left.stroke([0.0404, 0.00545, 0.0039], [22.21817, 1.5879, 8.06048], 58)
    left.translate([-0.02798, 0.07998, -0.01037], [-27.09481, -2.33274, 0.95562], 76)
    left.close_at(18)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.04557, 0.05797, 0.00401], [-5.3551, 7.61084, 18.42133], 76)
    right.lift(0.05119, [0.01222, -0.02035], [1.2538, 16.41094, 6.07997], 76)
    right.stroke([-0.06112, 0.01538, -0.0507], [-11.69326, -18.54921, 0.07398], 19)
    right.stroke([0.03333, -0.01146, 0.00235], [-5.35765, -0.34512, 0.1377], 58)
    right.translate([-0.0802, -0.0622, -0.00238], [14.56423, -1.4522, -9.65979], 76)
    right.close_at(10)

    run_together({'left': left, 'right': right}, 306, step=advance_frame)

def variant_2(start):
    """Pool BC using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.02975, -0.05056, 0.00819], [9.98695, 3.67352, -15.14126], 55)
    left.translate([-0.01094, 0.02859, 0.00269], [5.04092, -9.27411, 9.48693], 55)
    left.translate([-0.01311, -0.01994, 0.00304], [7.18323, 5.43175, -6.97984], 56)
    left.translate([-0.00998, 0.00113, -0.00164], [-16.73338, 7.11721, -2.23098], 55)
    left.translate([-0.00379, -0.0042, 0.00384], [13.54927, -12.38603, 6.99752], 55)
    left.translate([0.004, 0.00245, -0.00399], [-14.01919, 11.90059, -7.09197], 56)
    left.hold(55)
    left.translate([0.04769, 0.03108, -0.01149], [-8.47438, -2.84147, 6.64586], 55)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.02187, 0.13847, 0.0424], [6.08123, 15.6777, 13.42123], 41)
    right.stroke([-0.01177, -0.06138, 0.00035], [-7.19106, -6.96203, 1.44772], 14)
    right.stroke([-0.0156, -0.05304, -0.00684], [-8.5808, 11.70494, -14.01045], 41)
    right.stroke([0.01589, 0.06165, 0.03853], [19.19261, -7.21867, 6.0572], 14)
    right.stroke([0.00113, 0.04726, -0.04658], [-11.94669, 4.16567, 10.03692], 14)
    right.stroke([-0.0262, -0.07649, 0.01128], [3.80425, 5.09871, 6.7108], 42)
    right.stroke([0.02372, 0.0375, 0.01828], [4.189, -2.562, -12.19212], 28)
    right.stroke([-0.02579, -0.03081, -0.03821], [-20.67498, -6.68531, 20.33989], 27)
    right.translate([0.01313, 0.02229, -0.00132], [12.30274, -0.91423, -10.60582], 55)
    right.translate([-0.01367, -0.00295, 0.00111], [-6.12882, 1.27745, 0.70007], 56)
    right.translate([0.00676, -0.0003, -0.00674], [1.32104, -7.09227, 5.06219], 55)
    right.translate([0.01566, -0.03307, -0.00388], [13.34124, -5.80973, -7.30048], 55)
    right.close_at(19)

    run_together({'left': left, 'right': right}, 443, step=advance_frame)
