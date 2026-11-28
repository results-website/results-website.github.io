from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00424, -0.15808, 0.03051], [-3.04545, -0.52894, -44.15461], 75)
    left.stroke([-0.11452, -0.0401, 0.00375], [12.23317, -20.00626, -13.10519], 38)
    left.stroke([0.09819, 0.05217, -0.00524], [9.57926, -0.25417, 19.22247], 38)
    left.translate([-0.00344, 0.07927, -0.02892], [-9.72168, 3.55899, 17.48464], 75)
    left.turn([-13.52394, 0.08335, 20.88745], [0.03785, 0.04102, -0.01167], 76)
    left.hold(75)
    left.hold(75)
    left.translate([-0.06138, -0.07105, 0.05473], [1.9644, -4.1689, -23.39341], 76)
    left.translate([0.04892, 0.05893, -0.04688], [-6.29653, 4.04764, 15.41012], 75)
    left.close_at(0)
    left.open_at(143)
    left.close_at(160)
    left.open_at(499)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.10158, 0.18464, 0.03818], [-42.4578, 22.85796, 28.37089], 75)
    right.stroke([-0.06191, -0.02287, -0.04086], [14.93016, -5.32898, 18.7946], 38)
    right.stroke([0.16732, -0.05726, 0.02127], [-3.53968, 11.92437, -31.40942], 38)
    right.stroke([-0.1981, 0.05024, 0.02808], [13.31972, 35.28612, 48.59778], 19)
    right.stroke([0.03556, -0.05282, -0.02369], [5.16712, 0.36943, -27.98692], 56)
    right.lift(0.0912, [0.02291, 0.08215], [-11.54174, -17.29859, -7.09062], 76)
    right.stroke([-0.1249, -0.01255, 0.01335], [4.73314, -30.01137, 29.10073], 56)
    right.stroke([0.04672, 0.03081, -0.05246], [-32.31871, 33.85801, -6.18315], 19)
    right.stroke([-0.0414, -0.00588, 0.12375], [65.27557, -87.10573, 3.12287], 19)
    right.stroke([0.02734, 0.03634, -0.11276], [-51.20218, 67.51138, -2.57361], 56)
    right.lift(0.11058, [0.00916, -0.03218], [52.65081, -59.11782, -8.26184], 76)
    right.lower(0.19209, [0.07558, -0.12073], [7.1174, 69.88812, -18.66728], 75)
    right.open_at(27)
    right.close_at(153)
    right.open_at(174)
    right.close_at(249)
    right.open_at(295)
    right.close_at(313)
    right.open_at(341)
    right.close_at(425)
    right.open_at(477)

    run_together({'left': left, 'right': right}, 604, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.05532, -0.06254, 0.05691], [-38.62578, -9.40301, -1.03478], 37)
    left.translate([0.09078, -0.05195, -0.03884], [11.39077, 4.39842, 3.15512], 36)
    left.hold(37)
    left.hold(36)
    left.hold(37)
    left.hold(37)
    left.translate([0.0121, 0.04637, -0.00538], [-4.11814, 7.04513, 7.85071], 36)
    left.translate([-0.13571, 0.15824, -0.0256], [17.60496, 0.10582, 17.81028], 37)
    left.open_at(45)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.14213, 0.17047, 0.07264], [-26.96206, 2.95457, 12.82903], 37)
    right.translate([-0.06076, -0.15527, 0.14047], [12.57157, -14.78235, -1.33504], 36)
    right.stroke([0.19664, 0.14687, -0.1278], [-27.0481, 33.83456, -8.04082], 18)
    right.stroke([-0.08463, 0.0221, 0.04062], [48.35859, 18.64931, 34.25396], 19)
    right.stroke([0.071, 0.09215, -0.04518], [-36.07214, 1.13012, -7.17595], 9)
    right.stroke([-0.07289, -0.04633, 0.04581], [25.34673, -35.41203, -2.65552], 27)
    right.stroke([-0.10973, -0.18543, -0.07238], [-9.6399, 9.13673, -1.04436], 18)
    right.stroke([0.18617, 0.12324, 0.01659], [-29.40572, 20.28821, -23.93576], 19)
    right.stroke([-0.00224, 0.12496, 0.0047], [17.73242, 4.44647, 29.2285], 9)
    right.stroke([-0.10695, -0.28077, 0.00689], [18.91481, -39.23105, -42.08662], 28)
    right.stroke([0.09125, 0.20054, 0.00993], [-14.21803, 27.4935, 31.33032], 9)
    right.stroke([-0.18069, -0.33923, -0.09031], [26.06307, -17.60797, -60.00476], 27)
    right.translate([-0.1192, 0.05251, -0.01462], [4.27611, -24.16017, 2.93052], 37)
    right.close_at(0)
    right.open_at(11)
    right.close_at(61)
    right.open_at(85)
    right.close_at(95)
    right.open_at(113)
    right.close_at(155)
    right.open_at(255)
    right.close_at(282)

    run_together({'left': left, 'right': right}, 294, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(13)
    left.translate([-0.00043, 0.00427, -0.01101], [-2.2199, -5.2731, 3.43334], 14)
    left.hold(13)
    left.hold(14)
    left.translate([0.0166, 0.01814, 0.00124], [-14.2242, 5.84396, -2.6102], 13)
    left.translate([-0.02176, -0.00424, -0.00166], [-0.46166, 1.60864, -1.37866], 13)
    left.translate([0.01581, 0.01964, 0.00044], [-13.59915, 3.13179, -6.53015], 14)
    left.turn([-7.65353, -25.59933, 34.55853], [-0.0023, 0.00158, -0.00023], 13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.14341, 0.00228, 0.06537], [-11.219, 10.63452, -8.86958], 13)
    right.translate([0.25335, -0.01956, -0.02889], [-29.82291, 46.58553, -14.65737], 14)
    right.lift(0.07397, [-0.0807, -0.0293], [23.88861, -35.95445, -8.63481], 13)
    right.translate([-0.22754, -0.09938, -0.01349], [3.75959, -50.38389, -9.74884], 14)
    right.translate([-0.13158, -0.02014, -0.05751], [-2.88473, 53.4651, -7.52455], 13)
    right.translate([0.09261, 0.11932, -0.08003], [-4.64436, -3.20072, 9.51317], 13)
    right.translate([0.08354, 0.16104, 0.00145], [-7.55188, 8.45612, -10.6524], 14)
    right.stroke([0.07412, 0.01614, -0.01061], [0.43644, 0.04571, -0.90613], 6)
    right.stroke([-0.04247, 0.01327, -0.00842], [-0.19164, -4.84556, 1.3757], 7)
    right.open_at(16)
    right.close_at(45)
    right.open_at(59)

    run_together({'left': left, 'right': right}, 108, step=advance_frame)
