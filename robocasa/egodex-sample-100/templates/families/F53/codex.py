from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.02622, -0.08517, 0.00158], [-6.0061, -8.30738, -11.82943], 66)
    left.turn([32.12062, -28.153, 12.86049], [0.00067, -0.03865, 0.03311], 66)
    left.stroke([-0.00066, 0.11277, -0.02502], [-27.15268, 21.86807, 24.49017], 16)
    left.stroke([0.0001, -0.07154, 0.00143], [34.17478, -21.07313, -29.59788], 49)
    left.stroke([0.02364, 0.04001, 0.02959], [-20.93136, 0.93451, 14.27562], 50)
    left.stroke([-0.05387, -0.08501, -0.04087], [27.91055, -9.33358, -22.61165], 16)
    left.translate([0.11191, 0.1046, 0.01567], [-47.45878, 39.45333, 44.68878], 66)
    left.stroke([-0.1142, 0.03038, 0.04207], [27.28526, -3.86718, -60.34333], 49)
    left.stroke([0.03361, -0.00116, -0.01737], [-12.20715, 0.1122, 14.68897], 16)
    left.turn([-16.08334, -1.98345, 19.84843], [0.03005, 0.0223, -0.03993], 66)
    left.translate([-0.05285, 0.02178, -0.00018], [-6.35172, 3.39564, 3.88292], 66)
    left.close_at(0)
    left.open_at(402)
    left.close_at(471)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.04443, 0.0507, 0.01054], [9.15044, -5.23899, 7.71609], 66)
    right.turn([-33.51844, -20.03731, -0.26083], [-0.00718, 0.01627, -0.00254], 66)
    right.translate([0.01948, -0.00653, 0.01213], [-1.20833, 18.14033, -2.7999], 65)
    right.translate([0.06192, 0.01982, 0.04471], [14.50849, 12.82279, -7.19248], 66)
    right.stroke([-0.00805, -0.10673, 0.00429], [5.02262, 2.17251, -5.1062], 33)
    right.stroke([0.00774, 0.02177, -0.0289], [-14.26502, -13.51117, -10.39327], 33)
    right.translate([-0.12059, 0.0228, 0.01578], [0.65397, 11.86413, 22.41975], 65)
    right.translate([0.04911, 0.08231, -0.02628], [-11.10268, -15.01466, -5.85402], 66)
    right.stroke([-0.03428, -0.18538, 0.00842], [5.54087, 3.33232, -19.51531], 16)
    right.stroke([-0.03203, 0.05607, -0.04271], [21.14702, -11.84634, 8.15246], 50)
    right.close_at(0)
    right.open_at(88)
    right.close_at(97)
    right.open_at(460)
    right.close_at(503)

    run_together({'left': left, 'right': right}, 527, step=advance_frame)

def variant_2(start):
    """Pool BC using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.03282, 0.0534, 0.00146], [14.49458, 0.50909, 4.83613], 139)
    left.stroke([-0.07854, -0.0468, 0.0083], [11.90209, -28.86867, -8.30296], 104)
    left.stroke([0.06416, 0.01613, 0.01296], [5.87101, 29.03181, 11.54345], 34)
    left.stroke([0.08099, -0.09758, 0.0293], [9.58393, 4.48814, -8.12245], 104)
    left.stroke([-0.02579, 0.07136, 0.03628], [9.33738, 5.24816, 9.67403], 35)
    left.lower(0.06426, [-0.03612, 0.03118], [-49.21048, -10.84059, -3.28027], 138)
    left.translate([-0.0163, -0.11233, 0.01555], [-1.47225, 5.57986, -0.82272], 139)
    left.stroke([0.01322, -0.04114, 0.0124], [23.10336, -15.76141, -14.20224], 104)
    left.stroke([-0.00129, 0.04508, -0.05211], [-22.15964, -8.35967, 13.87505], 35)
    left.translate([-0.00036, 0.02839, 0.00535], [9.71517, 8.83335, -13.0373], 138)
    left.translate([-0.03982, 0.02196, 2e-05], [-7.22293, 10.78953, 17.01085], 139)
    left.close_at(0)
    left.open_at(981)
    left.close_at(1043)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.17592, 0.13001, 0.05016], [-2.15084, 19.8823, -15.5215], 70)
    right.stroke([-0.1292, -0.04924, -0.02415], [10.06197, -6.52013, 28.30083], 69)
    right.stroke([-0.07578, -0.00439, 0.00345], [-41.13739, -34.72058, 7.76887], 104)
    right.stroke([0.09066, -0.02652, -0.00058], [4.86222, 24.99931, -12.39273], 34)
    right.stroke([0.05949, 0.06986, 0.04024], [-4.98987, 5.55419, 1.24788], 35)
    right.stroke([-0.03833, -0.0546, -0.02254], [12.97854, -8.40424, 3.41229], 104)
    right.translate([-0.04279, 0.06458, -0.02705], [-3.5652, -4.06197, 12.4982], 138)
    right.translate([0.02272, 0.02334, 0.01186], [-4.20349, -10.95138, -8.70978], 139)
    right.stroke([-0.00019, -0.084, 0.01094], [28.97106, 25.95405, -5.87653], 70)
    right.stroke([0.0184, 0.08902, -0.01099], [-3.59031, -24.66899, -1.23841], 69)
    right.translate([-0.01884, -0.06518, -0.03051], [-5.00151, 10.45123, 20.09985], 138)
    right.turn([14.1786, 6.65982, -30.16538], [-0.05482, -0.0462, 0.00472], 139)
    right.close_at(0)
    right.open_at(103)
    right.close_at(154)
    right.open_at(288)
    right.close_at(594)
    right.open_at(659)
    right.close_at(999)

    run_together({'left': left, 'right': right}, 1110, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.07857, 0.08018, 0.06526], [-16.81684, 20.75558, -5.15332], 16)
    right.translate([0.02954, 0.01734, -0.00962], [1.99123, -5.30542, 1.20123], 17)
    right.translate([-0.09406, 0.05458, -0.02397], [-6.5276, 9.41376, 24.59639], 17)
    right.translate([-0.0144, -0.01937, 0.01786], [-6.10018, -3.57338, -3.29713], 16)
    right.open_at(5)

    run_together({'right': right}, 67, step=advance_frame)
