from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.09559, [0.051, 0.0724], [-37.90679, 29.03354, 4.27734], 35)
    right.stroke([0.02439, 0.10207, -0.029], [-3.20637, 0.13625, -9.53305], 26)
    right.stroke([-0.0078, -0.02218, 0.04707], [2.4568, 3.24382, 6.36258], 9)
    right.lower(0.04792, [-0.00493, -0.01424], [-6.69733, 11.46585, -10.723], 35)
    right.stroke([-0.03336, -0.07247, 0.0844], [25.07389, 10.87269, 35.87171], 18)
    right.stroke([-0.00122, 0.06026, -0.04947], [-23.8731, -21.30143, -10.97188], 17)
    right.stroke([0.00145, 0.03881, -0.01537], [2.34727, 2.99151, -8.61359], 18)
    right.stroke([-0.02818, -0.0833, 0.06036], [16.11503, 14.99098, 17.96373], 18)
    right.stroke([0.00748, 0.15973, -0.04929], [-28.14193, -15.72809, 16.3929], 26)
    right.stroke([0.01263, -0.0369, 0.01095], [20.84583, 3.61785, -0.17647], 9)
    right.stroke([-0.00416, -0.10684, 0.05483], [9.52877, 8.26474, -11.88893], 9)
    right.stroke([0.01609, 0.12255, -0.05482], [-23.02616, -17.17254, 14.51578], 26)
    right.translate([-0.04114, -0.17638, -0.01713], [38.60494, 3.65165, -17.48637], 35)
    right.open_at(25)
    right.close_at(165)
    right.open_at(196)

    run_together({'right': right}, 282, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.05876, -0.22333, 0.02004], [32.62644, -14.21503, -32.84488], 50)
    left.stroke([-0.09449, 0.12805, -0.00979], [7.11744, 2.26609, 0.19761], 17)
    left.translate([0.06798, -0.11258, -0.01698], [-15.33991, -18.96807, 1.41259], 68)
    left.translate([0.07018, 0.0689, -0.0062], [0.10471, 8.9631, 26.88795], 67)
    left.translate([-0.06236, -0.05893, -0.005], [-9.95187, -23.52474, -33.93135], 68)
    left.turn([-20.62477, 21.54387, 3.39725], [0.01474, 0.00211, 0.00827], 67)
    left.stroke([0.07359, 0.02443, -0.00441], [31.66023, 17.82671, 9.43347], 17)
    left.stroke([-0.09146, -0.00455, -0.00172], [-3.20765, -27.37694, -23.33484], 50)
    left.translate([-0.04163, 0.04861, 0.00105], [-11.23939, -8.03219, -1.54966], 68)
    left.stroke([0.02418, -0.05635, -0.00095], [-18.13466, 11.20804, 11.54425], 50)
    left.stroke([-0.0703, 0.09207, 0.02548], [-18.14017, 33.0969, -8.26892], 17)
    left.close_at(0)
    left.open_at(16)
    left.close_at(145)
    left.open_at(180)
    left.close_at(204)
    left.open_at(268)
    left.close_at(419)
    left.open_at(496)
    left.close_at(505)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01848, 0.01981, 0.00262], [-4.52949, 3.37505, -1.57288], 67)
    right.lift(0.11977, [0.05628, 0.07224], [3.93551, 10.95998, 29.59842], 68)
    right.translate([0.09779, -0.01494, -0.08077], [-22.90762, 10.24639, -36.62684], 67)
    right.translate([-0.03898, 0.09273, 0.03942], [-14.72921, -2.58258, 40.2622], 68)
    right.stroke([-0.14174, -0.00969, -0.06975], [-14.19237, -30.9712, 22.94297], 17)
    right.stroke([0.13954, -0.00089, 0.08523], [14.05849, 16.07806, -25.45789], 50)
    right.stroke([0.05063, -0.08602, -0.04194], [-0.50336, 16.73008, -25.90031], 34)
    right.stroke([-0.02775, 0.10759, 0.02097], [43.47826, 2.02689, 14.37748], 33)
    right.translate([-0.10529, -0.08628, -0.05239], [-53.29892, -45.05151, 9.44346], 68)
    right.stroke([0.08842, 0.09006, 0.05127], [40.19138, 20.98514, -21.17043], 50)
    right.stroke([-0.117, -0.10743, -0.06302], [21.96429, -19.02018, 6.77809], 17)
    right.close_at(98)
    right.open_at(118)
    right.close_at(135)
    right.open_at(231)
    right.close_at(306)
    right.open_at(344)
    right.close_at(516)

    run_together({'left': left, 'right': right}, 540, step=advance_frame)

def variant_3(start):
    """Pool D using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.03117, 0.017, 0.02922], [46.06763, 28.96548, -20.51612], 17)
    left.stroke([-0.07821, -0.08371, -0.00349], [-1.7372, -5.475, -13.47554], 51)
    left.translate([0.00102, 0.00071, -0.01033], [-3.21588, -4.50848, 0.03738], 67)
    left.hold(68)
    left.hold(67)
    left.hold(68)
    left.hold(68)
    left.hold(67)
    left.stroke([0.13375, 0.00471, 0.0374], [22.89093, 15.82544, -3.0306], 34)
    left.stroke([-0.09633, -0.01125, 0.0206], [-42.67163, -35.00023, 0.79787], 34)
    left.open_at(2)
    left.close_at(76)
    left.open_at(498)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.03062, 0.09545, 0.02939], [-43.5616, -20.09141, 18.2118], 68)
    right.stroke([0.144, 0.0047, 0.01252], [9.27777, 22.40966, -10.71704], 34)
    right.stroke([-0.11637, -0.0346, -0.01831], [16.83591, -13.31898, -2.82601], 33)
    right.stroke([0.03652, -0.11599, -0.01686], [30.96292, 16.8797, -49.80047], 51)
    right.stroke([-0.00981, 0.18774, 0.06541], [32.6548, 7.54144, 50.80432], 17)
    right.stroke([0.05046, -0.17108, -0.03588], [-45.80872, 13.63218, -42.47722], 17)
    right.stroke([-0.01765, 0.03642, 3e-05], [11.57536, -10.98413, 14.09452], 50)
    right.translate([-0.06346, 0.1013, 0.01252], [-48.95428, -30.44608, 63.58069], 68)
    right.stroke([0.0921, -0.11472, 0.00432], [35.95027, 26.08801, -57.58988], 17)
    right.stroke([-0.0186, 0.07065, 0.01361], [18.01625, -0.63835, 29.52277], 51)
    right.stroke([0.05937, -0.06017, -0.03093], [-7.41713, 6.21928, -44.51712], 50)
    right.stroke([-0.1056, 0.10247, 0.04583], [-29.53118, -52.18544, 41.84735], 17)
    right.lower(0.07417, [-0.00407, -0.04697], [19.85735, 37.79314, -11.53979], 68)
    right.close_at(0)
    right.open_at(124)
    right.close_at(178)
    right.open_at(380)
    right.close_at(425)

    run_together({'left': left, 'right': right}, 542, step=advance_frame)
