from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([13.95906, 41.30458, -27.49016], [-0.00489, -0.04003, 0.01701], 92)
    left.hold(92)
    left.translate([0.00665, 0.01451, -0.00682], [15.52775, -10.41399, 10.92234], 93)
    left.stroke([0.02433, 0.0354, -0.00352], [-34.39714, -21.46867, 27.69479], 46)
    left.stroke([-0.0549, -0.05491, 0.11847], [23.81923, 3.06485, -51.61762], 46)
    left.lower(0.11646, [0.05245, 0.07413], [-21.21909, 2.89461, 41.92642], 92)
    left.turn([49.83426, -3.08659, -11.0026], [0.00026, -0.05444, 0.0023], 93)
    left.stroke([-0.04717, -0.01489, 0.115], [-34.32364, 32.72916, -7.36602], 46)
    left.stroke([0.036, 0.0182, -0.04848], [-41.33186, 34.8942, -8.58437], 46)
    left.turn([12.81684, -38.06472, 34.88467], [-0.02602, -0.00818, 0.04309], 92)
    left.close_at(0)
    left.open_at(10)
    left.close_at(322)
    left.open_at(442)
    left.close_at(453)
    left.open_at(546)
    left.close_at(561)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.10047, [-0.02725, -0.01732], [-23.87382, 20.7448, 1.03295], 92)
    right.stroke([0.02025, -0.05268, -0.07255], [21.13483, -26.71466, -28.34846], 46)
    right.stroke([-0.00977, 0.06113, 0.04661], [-14.72612, 13.62369, 41.21361], 46)
    right.stroke([0.03524, -0.03676, -0.07949], [3.40654, -19.98381, -27.38175], 46)
    right.stroke([-0.03576, 0.03088, 0.10651], [-9.01877, 7.65499, 23.61911], 47)
    right.lower(0.10392, [0.03248, -0.04429], [32.623, -6.04288, -30.97591], 92)
    right.translate([0.07633, 0.02731, 0.03772], [-13.32853, 13.23082, 38.66724], 92)
    right.stroke([-0.10236, -0.01575, 0.04189], [0.42633, -24.48003, 14.33113], 23)
    right.stroke([0.02455, 0.00376, -0.08173], [47.63108, 16.64971, -34.99322], 70)
    right.hold(92)
    right.turn([-18.05574, -27.29624, -7.90488], [-0.01044, 0.01319, -0.00696], 92)
    right.open_at(15)
    right.close_at(64)
    right.open_at(89)
    right.close_at(222)
    right.open_at(527)
    right.close_at(592)
    right.open_at(663)

    run_together({'left': left, 'right': right}, 739, step=advance_frame)

def variant_2(start):
    """Pool BD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lower(0.03311, [0.02583, -0.01141], [-0.53427, 20.35408, -7.51939], 40)
    left.stroke([0.03101, 0.04289, -0.06603], [-15.74432, 6.51224, 52.65797], 31)
    left.stroke([-0.01121, 0.00465, 0.03862], [17.12163, 7.56721, -26.45954], 10)
    left.turn([-12.09966, 2.46004, -33.64446], [-0.00374, -0.05485, -0.03292], 40)
    left.stroke([0.03221, 0.01487, -0.03016], [18.92656, -6.38145, 21.01464], 20)
    left.stroke([-0.01162, 0.0153, 0.04278], [-11.73862, 4.87419, -6.82333], 21)
    left.translate([0.00788, 0.00252, -0.01148], [-18.16513, 8.4202, -8.71621], 40)
    left.translate([-0.01516, 0.03702, 0.02218], [13.65371, -10.15564, 9.88301], 40)
    left.turn([23.29988, 4.45384, -3.92102], [-0.00316, -0.05201, 0.00064], 41)
    left.lower(0.02899, [0.01785, 0.01596], [-6.72882, -14.27274, 7.20412], 40)
    left.open_at(79)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-29.08049, -10.95595, -16.76801], [0.00982, 0.00968, -0.01627], 40)
    right.translate([-0.00547, 0.02901, 0.01217], [-11.85307, 11.99254, 16.43541], 41)
    right.turn([35.51237, 33.35406, 3.20001], [-0.00435, -0.00811, 0.01087], 40)
    right.turn([-4.3496, -13.0908, -38.96798], [0.02352, -0.03566, -0.03894], 41)
    right.translate([0.04544, 0.07412, 0.03813], [-2.83954, 27.26689, 39.47194], 40)
    right.stroke([-0.02626, -0.05081, 0.00414], [21.19967, -14.65353, -14.81857], 20)
    right.stroke([0.00673, 0.05382, 0.01449], [-22.10015, 4.73447, -1.2202], 20)
    right.stroke([-0.0131, -0.03093, 0.02635], [12.41966, 5.82236, 22.36955], 20)
    right.stroke([0.04591, 0.01849, -0.08015], [-23.85752, -17.56937, -36.77684], 21)
    right.stroke([-0.02407, 0.00811, 0.0506], [-5.20861, 22.29015, 17.52126], 10)
    right.stroke([-0.02718, -0.01157, -0.04882], [-3.74978, -14.65028, -8.10405], 30)
    right.open_at(7)

    run_together({'left': left, 'right': right}, 324, step=advance_frame)

def variant_3(start):
    """Pool C using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-16.79423, -18.69725, -8.22832], [0.00249, -0.0197, 0.0019], 73)
    right.lift(0.08225, [0.01763, -0.00277], [-30.03822, 19.71099, 7.68852], 73)
    right.stroke([0.04511, 0.0962, -0.03424], [0.77306, 3.43846, -2.03014], 45)
    right.stroke([-0.06668, -0.04466, 0.02378], [-7.68597, 12.46184, 25.02115], 27)
    right.lower(0.07451, [-0.0039, -0.0503], [-14.19381, -22.50879, -2.28049], 73)
    right.close_at(0)
    right.open_at(14)
    right.close_at(65)
    right.open_at(253)
    right.close_at(268)

    run_together({'right': right}, 292, step=advance_frame)
