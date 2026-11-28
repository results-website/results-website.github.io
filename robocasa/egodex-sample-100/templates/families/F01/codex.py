from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AC using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00222, -0.00242, 0.00336], [-2.05331, 7.27715, -0.39371], 75)
    left.translate([-0.00708, -0.00568, 0.00403], [0.38787, 1.77781, -5.34941], 75)
    left.hold(74)
    left.hold(75)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00622, 0.0066, 0.00119], [22.0573, 6.36062, -6.29458], 75)
    right.turn([-31.64807, -14.1311, -20.01126], [-0.00362, 0.00317, 0.0026], 75)
    right.turn([56.98023, 23.25812, 20.55407], [0.00661, -0.02144, 0.00706], 74)
    right.turn([-41.74122, -12.23709, 5.98622], [0.00138, 0.01127, -0.01802], 75)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.09947, -0.01926, -0.02464], [-42.77745, 70.04996, 8.18413], 54)
    left.turn([11.68999, -26.66734, 23.13774], [0.01037, 0.01245, -0.0007], 54)
    left.turn([36.13366, -21.73376, -27.26774], [0.00409, 0.04087, 0.01421], 54)
    left.translate([-0.01497, -0.01467, -0.00308], [-0.88503, 6.60674, -0.95039], 54)
    left.turn([-26.43787, 7.58125, 21.36446], [-0.01374, -0.03367, -0.00984], 55)
    left.turn([-62.77709, 74.97686, -8.49288], [-0.03844, -0.03498, 0.01253], 54)
    left.translate([0.0615, 0.06084, 0.00114], [107.64744, -72.19923, 8.07659], 54)
    left.turn([12.52995, 1.98588, -24.9065], [-0.02273, -0.04481, -0.01231], 54)
    left.close_at(0)
    left.open_at(258)
    left.close_at(271)
    left.open_at(321)
    left.close_at(336)
    left.open_at(431)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([14.25696, 24.84961, 12.72301], [-0.0119, 0.01124, 0.00516], 54)
    right.turn([-17.70772, -4.77538, -19.45176], [0.00958, -0.01537, -0.002], 54)
    right.turn([-30.29441, -11.67323, 29.32645], [0.01826, -0.0404, 0.00691], 54)
    right.translate([-0.01869, 0.02038, 0.0066], [-4.83039, 7.54244, 6.17474], 54)
    right.translate([-0.01116, 0.03398, -0.01168], [7.05639, 1.74847, -8.24515], 55)
    right.turn([35.18153, 8.44106, 5.63195], [-0.0026, -0.00661, -0.00152], 54)
    right.turn([-16.84443, -33.66463, -22.00282], [0.00042, 0.00602, 0.00673], 54)
    right.turn([4.30736, 35.74304, -11.88693], [0.01378, -0.03448, 0.00491], 54)
    right.close_at(0)
    right.open_at(270)
    right.close_at(284)

    run_together({'left': left, 'right': right}, 434, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00655, -0.01902, -0.00703], [14.4804, -18.43746, -1.89487], 75)
    left.translate([-0.01258, -0.02994, -0.00206], [1.54102, -1.83033, 1.71833], 75)
    left.stroke([0.02117, 0.04657, 0.00434], [-18.99799, 8.84649, 13.07644], 18)
    left.stroke([-0.02058, -0.03246, -0.00379], [17.38875, 6.34572, -26.66938], 56)
    left.translate([0.00698, 0.02244, 0.00217], [-3.54601, -5.99849, -6.43131], 75)
    left.open_at(3)
    left.close_at(57)
    left.open_at(123)
    left.close_at(239)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-11.81484, -1.90871, 21.38611], [-0.00666, 0.03953, -0.00847], 75)
    right.translate([-0.00254, 0.02622, -0.01077], [-3.90504, -13.42865, -1.70497], 75)
    right.stroke([0.00971, -0.06318, 0.02042], [26.60124, 14.43827, -18.2619], 18)
    right.stroke([-0.01399, 0.05981, -0.01882], [-40.08214, -1.72569, 18.46389], 56)
    right.stroke([0.01242, -0.0907, 0.01891], [19.0024, 4.20099, -25.23814], 66)
    right.stroke([-0.00916, 0.05164, -0.0107], [-3.34626, 1.60607, 39.72877], 9)
    right.open_at(0)
    right.close_at(153)
    right.open_at(171)
    right.close_at(249)
    right.open_at(273)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
