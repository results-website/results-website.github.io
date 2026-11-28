from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([11.86568, -8.66978, 23.99758], [0.04644, -0.02301, 0.05089], 9)
    left.translate([0.10343, 0.00909, -0.05112], [-10.43701, 8.38289, 26.37215], 9)
    left.turn([1.11276, -27.61443, -11.96823], [-0.01169, 0.02361, 0.03406], 9)
    left.translate([-0.09612, -0.00543, 0.05152], [-6.969, -0.98592, -4.45539], 9)
    left.translate([-0.01015, 0.003, 0.00339], [-1.64872, 1.54612, -0.13972], 9)
    left.translate([-0.0023, -0.00192, 0.00057], [-9.33387, 3.64704, -9.10365], 9)
    left.translate([-0.00788, -0.00526, 0.00049], [-0.85738, 5.33452, -4.01276], 9)
    left.turn([-21.58609, 43.99883, -17.00535], [0.01211, 0.00575, 0.0011], 9)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(9)
    right.hold(9)
    right.translate([0.00086, -0.00076, 0.00105], [-7.59731, 15.23284, -7.77315], 9)
    right.translate([0.07356, 0.01698, 0.02067], [-7.59035, 37.3487, -15.45458], 9)
    right.turn([32.92513, -43.87825, 4.16751], [-0.04037, -0.0055, 0.0455], 9)
    right.translate([-0.01525, 0.07269, 0.02228], [-25.30716, 18.0788, 11.27002], 9)
    right.turn([-20.69487, -10.66681, -12.7256], [0.03079, 0.00917, -0.02385], 9)
    right.turn([-6.41909, -33.28435, 34.93205], [-0.0233, 0.01837, -0.01287], 9)
    right.open_at(2)
    right.close_at(63)

    run_together({'left': left, 'right': right}, 73, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(26)
    left.lift(0.07134, [0.01042, -0.04014], [1.0789, 2.83545, 1.49648], 25)
    left.stroke([0.07071, -0.05014, -0.01725], [30.76088, 21.34714, 22.13107], 12)
    left.stroke([-0.09823, 0.09574, -0.0057], [-15.71786, -34.68527, -15.87321], 13)
    left.stroke([0.08143, 0.05998, -0.01894], [-3.69561, 34.57366, 16.12356], 13)
    left.stroke([-0.07584, -0.08204, 0.05323], [-23.82138, 14.62173, -33.80505], 13)
    left.stroke([0.03984, -0.0891, -0.01945], [25.9925, -16.00123, 9.88481], 13)
    left.stroke([-0.024, 0.02589, -0.00819], [-0.65823, -30.49223, -6.63954], 13)
    left.turn([-11.58391, -36.5064, -13.18705], [-0.00681, -0.01774, 0.00155], 25)
    left.translate([0.00094, 0.00664, 0.00591], [8.3099, -5.46707, 4.66783], 25)
    left.translate([0.06976, 0.14243, -0.05285], [-8.91225, 12.333, 22.91126], 26)
    left.open_at(32)
    left.close_at(39)
    left.open_at(121)
    left.close_at(145)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.14499, 0.08359, -0.00959], [-53.28671, 8.34547, -29.01618], 26)
    right.lift(0.07007, [-0.06011, 0.00122], [9.05213, -25.69615, 12.9597], 25)
    right.lower(0.04002, [-0.02614, 0.00091], [7.6665, 2.08642, 8.78703], 25)
    right.hold(26)
    right.turn([7.81283, 24.7037, 4.62024], [-0.01415, -0.03466, 0.05284], 26)
    right.translate([-0.02078, -0.04349, -0.03706], [-4.438, -12.00014, 14.56503], 25)
    right.translate([0.00481, 0.00822, -0.01304], [2.56524, -9.71427, -2.06659], 25)
    right.translate([0.01395, -0.03444, -0.0161], [-2.82578, 6.25496, -7.19567], 26)
    right.open_at(1)
    right.close_at(29)
    right.open_at(127)
    right.close_at(135)

    run_together({'left': left, 'right': right}, 205, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([33.91835, -2.0481, -35.51972], [-0.00913, 0.00012, 0.07224], 14)
    left.translate([-0.00075, -0.04998, -0.01991], [2.26605, -3.61817, 4.34418], 13)
    left.stroke([0.02614, -0.04136, -0.01321], [10.35547, -11.30139, 6.80406], 6)
    left.stroke([-0.04729, 0.02136, 0.02554], [11.93633, 4.6058, -13.93384], 7)
    left.translate([-0.00862, 0.00722, -0.00646], [-9.49852, 12.43426, 5.09359], 14)
    left.turn([-3.92976, -26.53962, 21.08399], [0.03228, -0.01433, -0.02042], 14)
    left.turn([-36.46825, 32.2359, -2.02431], [0.01144, 0.06875, -0.02443], 13)
    left.translate([-0.00602, -0.01773, 0.0], [-18.66461, 5.944, -9.84833], 13)
    left.turn([-12.61117, 1.89241, 31.90876], [0.01137, 0.03312, -0.00127], 14)
    left.open_at(10)
    left.close_at(26)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-27.61531, -20.24176, -4.0451], [0.00262, 0.00516, -0.0025], 14)
    right.translate([-0.00258, 0.00568, 0.00114], [0.37357, -20.00675, 2.0743], 13)
    right.hold(13)
    right.hold(14)
    right.hold(14)
    right.turn([-12.27143, 31.95077, 11.11945], [-0.00227, -0.00235, 0.00632], 13)
    right.translate([-0.00429, 0.03732, -0.00095], [-4.57545, -12.39804, 12.42299], 13)
    right.turn([36.74904, 19.0964, -24.46813], [0.00841, -0.06894, -0.00514], 14)
    right.close_at(7)

    run_together({'left': left, 'right': right}, 109, step=advance_frame)

def variant_4(start):
    """Pool D using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([12.18942, -20.70504, 7.97379], [0.04127, -0.04182, 0.04236], 20)
    left.lift(0.05661, [0.00715, 0.04917], [-67.01936, 40.96115, -8.39391], 19)
    left.turn([38.86365, -27.65033, 10.82778], [-0.00635, 0.01278, 0.02022], 20)
    left.translate([0.0103, 0.01445, 0.00261], [3.22757, 12.15767, -6.15232], 19)
    left.turn([11.83824, -22.59638, 3.72075], [-0.00991, -0.04859, -0.04639], 20)
    left.turn([14.80274, -15.80456, 13.58898], [-0.02871, -0.02294, -0.02323], 20)
    left.turn([5.18955, 27.02288, 9.93903], [0.051, 0.02415, -0.02299], 19)
    left.translate([-0.077, 0.01025, -0.01287], [-4.88646, -14.50574, -42.6839], 20)
    left.close_at(15)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00205, -0.00089, 0.00941], [-7.8621, 1.57908, -7.11617], 20)
    right.lift(0.0925, [0.04582, 0.04073], [32.58694, -2.80596, 10.49573], 19)
    right.translate([-0.00584, 0.01628, 0.00304], [-9.92154, -4.18103, -4.20535], 20)
    right.translate([0.02332, 0.00056, -0.01288], [-1.31343, -0.0036, -3.4118], 19)
    right.turn([-63.76557, 31.50538, 6.6018], [0.03518, 0.0513, -0.02408], 20)
    right.stroke([0.02808, 0.01382, -0.05751], [-1.97864, -8.3786, -9.6246], 10)
    right.stroke([-0.03603, -0.04171, 0.04713], [29.62559, 24.54383, 2.73989], 10)
    right.translate([-0.02397, -0.12283, -0.04712], [-25.19665, -23.35701, -30.57322], 19)
    right.translate([-0.07411, 0.01889, 0.03223], [17.44964, -2.75696, 20.96243], 20)
    right.open_at(3)
    right.close_at(33)
    right.open_at(99)

    run_together({'left': left, 'right': right}, 158, step=advance_frame)
