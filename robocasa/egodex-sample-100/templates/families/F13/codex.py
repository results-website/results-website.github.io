from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.26214, [0.0994, 0.19899], [-40.55438, -27.62687, -2.92157], 39)
    right.stroke([-0.08612, -0.11375, -0.11908], [0.98582, 18.33627, -19.72374], 20)
    right.stroke([0.08338, 0.10724, 0.14562], [11.60687, -1.62813, 22.41305], 19)
    right.translate([-0.1364, -0.25205, -0.23002], [-5.84511, 5.23741, -5.98068], 39)
    right.translate([0.14504, 0.25367, 0.19549], [-21.95239, -3.37486, 0.69797], 39)
    right.lower(0.17407, [-0.11797, -0.14582], [11.50247, 4.58437, 7.97963], 39)
    right.lift(0.09629, [0.03745, 0.06262], [-12.25581, -15.65125, 1.07739], 39)
    right.lower(0.09338, [-0.03428, 0.03294], [14.82078, 15.00732, -12.04468], 39)
    right.translate([-0.06138, -0.16677, -0.03497], [29.12216, -18.49302, -2.11463], 39)
    right.close_at(0)

    run_together({'right': right}, 313, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.168, -0.15984, 0.06469], [56.85868, -56.97467, -9.01602], 57)
    left.stroke([0.1385, 0.05005, 0.06301], [-15.90848, -0.8453, 23.03946], 19)
    left.stroke([0.17072, -0.0137, 0.00477], [-4.20157, 19.66215, 38.88813], 38)
    left.stroke([-0.17082, -0.03844, -0.0362], [-6.78807, 6.30293, -46.08437], 38)
    left.stroke([0.20049, -0.02618, 0.02385], [6.87847, -18.14222, 28.35094], 38)
    left.stroke([-0.17275, -0.03877, -0.0427], [9.09998, 7.565, -46.23052], 38)
    left.translate([0.1737, 0.07459, 0.08979], [-17.79605, 6.63765, 29.07826], 76)
    left.stroke([-0.22032, 0.01617, -0.07953], [33.56293, 8.46602, 16.56654], 38)
    left.stroke([0.16158, -0.00441, 0.03028], [-36.56456, 2.23339, -26.53651], 38)
    left.translate([-0.12955, -0.1807, -0.07834], [12.9885, 1.66005, -25.87181], 76)
    left.translate([0.00785, 0.26795, -0.02964], [-36.89796, 31.38578, 28.21373], 76)
    left.hold(76)
    left.close_at(0)
    left.open_at(37)
    left.close_at(181)
    left.open_at(206)
    left.close_at(242)
    left.open_at(251)
    left.close_at(519)

    run_together({'left': left}, 609, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0788, -0.05776, 0.00579], [-10.44335, 22.87046, 3.74107], 17)
    right.translate([-0.06319, 0.09425, 0.08087], [7.29814, -29.20626, -5.11972], 17)
    right.translate([0.07758, 0.27472, 0.1532], [-8.68759, 13.16667, -15.9799], 17)
    right.translate([-0.01227, -0.16875, -0.12552], [-5.86957, -11.79624, 40.5443], 17)
    right.lower(0.09095, [-0.00392, -0.04385], [-18.18108, 26.87221, 12.58294], 17)
    right.lift(0.19647, [-0.04963, 0.12161], [27.72721, -24.75778, -36.15267], 17)
    right.translate([0.07971, 0.08821, 0.05281], [-5.31159, 10.22879, -21.56195], 17)
    right.lower(0.21577, [-0.07861, -0.15517], [-5.89615, -5.80302, 14.37472], 17)
    right.open_at(5)

    run_together({'right': right}, 137, step=advance_frame)
