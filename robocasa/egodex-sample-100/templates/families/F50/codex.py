from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.05582, -0.04278, 0.03699], [10.02006, -2.37189, 12.17404], 33)
    left.translate([0.11335, -0.00726, 0.00754], [-12.5845, 10.46924, 35.5525], 34)
    left.turn([-21.60525, 21.81186, -5.87697], [-0.01724, 0.00302, 0.00468], 33)
    left.translate([-0.00828, -0.00889, -0.00472], [-13.01308, 5.94389, 8.04335], 34)
    left.turn([21.10608, -23.9336, 1.60266], [0.0155, 0.03156, -0.00031], 33)
    left.turn([28.14973, -1.52128, 11.86017], [0.00334, 0.01637, 0.02809], 33)
    left.turn([-2.92284, 14.30396, -20.0866], [-0.01777, -0.01077, 0.00353], 34)
    left.translate([-0.1332, 0.055, -0.05333], [-8.10335, -9.54448, -21.44053], 33)
    left.close_at(36)
    left.open_at(61)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.16746, -0.03298, 0.0611], [-33.03669, -4.15966, -36.06528], 33)
    right.turn([12.29705, 18.19301, 30.34542], [-0.02647, 0.02998, -0.00457], 34)
    right.translate([-0.00489, 0.02469, 0.00463], [0.34019, -2.84479, 1.98067], 33)
    right.translate([0.00146, -0.00061, 0.00101], [14.46173, 7.0254, -4.87524], 34)
    right.translate([-0.00288, 0.0031, 0.00278], [-15.21513, -15.59446, 1.48895], 33)
    right.turn([-9.01883, -14.13852, -19.82606], [0.03889, 0.00313, -0.0406], 33)
    right.translate([-0.04015, 0.00372, 0.03207], [-2.43585, 11.26194, 6.49652], 34)
    right.translate([-0.14043, -0.05728, -0.03976], [25.90969, 5.28436, 4.41459], 33)
    right.close_at(188)
    right.open_at(255)

    run_together({'left': left, 'right': right}, 268, step=advance_frame)

def variant_2(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.00663, -0.0257, 8e-05], [-11.88735, -3.7, -9.25402], 23)
    left.translate([-0.00079, -0.0012, -0.00184], [-18.69668, -1.29767, 5.6222], 23)
    left.translate([-0.00061, -0.00062, -0.0007], [11.89619, -3.48995, -8.06114], 23)
    left.translate([0.00019, -0.00101, -0.00187], [-10.97308, -0.44984, 1.74955], 23)
    left.translate([0.00321, -0.00145, -0.00191], [0.51268, -5.48847, 5.75469], 24)
    left.translate([0.00016, 0.00127, 0.00055], [-9.14195, 6.40714, 8.66091], 23)
    left.turn([26.71126, 13.44454, 6.92567], [0.0026, 0.00382, 0.00305], 23)
    left.translate([0.00314, 0.00052, 0.00042], [-2.64847, -8.00021, 4.04676], 23)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.06154, 0.06156, 0.03739], [8.51453, 12.55591, 12.04009], 23)
    right.stroke([-0.02598, 0.0275, 0.01462], [4.22951, -2.14853, 10.84025], 12)
    right.stroke([0.02198, -0.04976, -0.00395], [0.06132, -2.31401, -23.34339], 11)
    right.turn([-2.80345, -2.19623, 25.19709], [-0.02692, 0.04668, 0.01887], 23)
    right.stroke([0.05135, -0.0873, -0.06712], [-11.92418, -0.64601, -35.66325], 12)
    right.stroke([-0.04099, 0.0713, 0.06349], [3.77057, 0.5727, 36.6981], 11)
    right.translate([-0.00084, 0.00369, 0.0001], [-4.40668, -8.82399, -7.15692], 24)
    right.turn([-28.52688, 27.52413, -5.05166], [0.00708, -0.0443, 0.0139], 23)
    right.stroke([-0.03038, 0.07974, -0.01231], [20.23635, -33.43321, 20.58522], 12)
    right.stroke([0.01862, -0.04853, 0.03766], [26.37829, 3.38729, -17.49689], 11)
    right.stroke([0.08831, 0.02395, -0.05271], [-39.45671, 30.76278, -7.59186], 17)
    right.stroke([-0.03983, -0.05338, 0.07294], [11.54312, -15.84271, -2.23167], 6)
    right.open_at(2)
    right.close_at(45)
    right.open_at(53)

    run_together({'left': left, 'right': right}, 186, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.19803, -0.02907, 0.07708], [21.76012, -6.21634, 34.35321], 86)
    left.translate([-0.00651, -0.01446, 0.00292], [8.48263, -3.41901, -3.67622], 85)
    left.translate([-0.00502, 0.00217, 0.0048], [-6.1074, 1.35435, -3.94848], 85)
    left.translate([-0.08745, 0.00511, -0.00346], [-2.39362, -33.441, -2.90851], 86)
    left.close_at(22)
    left.open_at(43)
    left.close_at(340)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.16204, 0.13714, 0.0424], [-45.75278, -4.43126, -9.24672], 86)
    right.translate([0.02391, -0.04695, 0.01402], [2.8175, 16.20843, -0.07009], 85)
    right.stroke([0.01436, -0.06033, -0.01175], [2.59006, -10.66764, -17.22458], 53)
    right.stroke([-0.03028, 0.07737, 0.03765], [23.653, -14.60087, 8.29201], 32)
    right.translate([-0.07969, -0.05444, 0.00732], [-12.49563, -4.84807, 6.62787], 86)
    right.open_at(45)

    run_together({'left': left, 'right': right}, 343, step=advance_frame)
