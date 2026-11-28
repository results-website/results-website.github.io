from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([15.84497, 0.07681, 57.98141], [0.03031, 0.05054, 0.02508], 63)
    left.translate([0.02547, -0.091, -0.02411], [-38.24982, 12.83199, -36.10931], 63)
    left.turn([-10.59024, -25.1392, -6.56269], [-0.0081, 0.00669, -0.00956], 63)
    left.translate([-0.00466, 0.01049, 0.00045], [11.7883, 14.88906, 1.72261], 63)
    left.turn([-87.60266, 33.162, 50.41681], [0.0204, 0.00868, 0.01423], 62)
    left.turn([53.92713, -18.8835, -50.39801], [-0.03712, -0.0156, -0.01545], 63)
    left.turn([-22.46119, 42.31886, -30.67055], [0.01429, 0.02342, 0.01164], 63)
    left.stroke([0.03527, 0.0724, 0.02436], [17.98121, -7.8515, 104.3722], 32)
    left.stroke([-0.04651, -0.06793, -0.02592], [14.83011, -1.07356, -52.03406], 31)
    left.close_at(19)
    left.open_at(49)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.02529, 0.09051, 0.01296], [-27.74435, 93.45151, 45.60363], 63)
    right.translate([-0.01071, 0.09451, 0.00241], [72.50976, -6.85999, 10.59273], 63)
    right.turn([41.84836, -9.92143, 3.94402], [0.00573, 0.00434, -0.03587], 63)
    right.stroke([0.00947, -0.04455, 0.00859], [13.4005, 11.56927, -35.37605], 32)
    right.stroke([-0.01812, 0.0607, -0.004], [-40.47734, -29.83454, 6.18933], 31)
    right.turn([-12.7861, 19.86275, 4.29464], [0.01365, -0.03972, -0.0046], 62)
    right.turn([10.63008, -18.28739, -14.30683], [-0.02241, 0.03088, 0.0277], 63)
    right.turn([-17.34047, 5.80426, 17.48365], [0.01464, -0.03066, -0.01247], 63)
    right.turn([22.96022, 17.81644, -23.60063], [-0.00819, 0.00836, -0.01014], 63)
    right.close_at(0)
    right.open_at(8)
    right.close_at(294)
    right.open_at(375)
    right.close_at(411)
    right.open_at(435)

    run_together({'left': left, 'right': right}, 504, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([36.41068, 25.66196, -17.18544], [-0.00037, -0.03182, -0.01677], 19)
    left.lift(0.05326, [-0.03786, -0.04846], [-57.51039, -18.29123, 5.22743], 18)
    left.translate([-0.05286, -0.12291, 0.01894], [34.35236, 15.37364, -15.13832], 19)
    left.turn([34.9513, -35.9147, 11.61208], [-0.03969, -0.03042, -0.01933], 18)
    left.translate([0.09456, 0.12064, -0.02769], [15.98178, 36.60082, 18.01566], 19)
    left.translate([-0.04643, -0.05386, 0.03857], [-93.95399, -1.76854, 8.06661], 19)
    left.turn([41.86773, -34.00739, 12.79938], [-0.01214, -0.03169, -0.03226], 18)
    left.translate([0.04957, 0.05645, -0.00396], [3.79668, 29.6692, -52.8086], 19)
    left.open_at(5)
    left.close_at(31)
    left.open_at(55)
    left.close_at(80)
    left.open_at(92)
    left.close_at(115)
    left.open_at(134)

    run_together({'left': left}, 150, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00408, 0.14966, -0.05435], [-42.63147, 28.68199, 31.99432], 10)
    right.translate([0.00861, 0.00174, -0.01217], [-16.37745, 7.26479, 1.46716], 10)
    right.translate([-0.00553, 0.00712, 0.00391], [-1.83784, -4.92303, 3.80356], 10)
    right.turn([48.54371, -20.12368, -2.94236], [0.01242, -0.02916, -0.00055], 10)
    right.lower(0.03033, [0.00918, -0.00552], [14.18012, 5.74094, 5.51335], 10)
    right.lift(0.13449, [-0.04404, -0.06493], [-7.1382, -2.18224, -13.58113], 10)
    right.turn([-31.96909, 34.26734, -13.78337], [0.04682, -0.01113, -0.00666], 10)
    right.turn([8.38337, -22.79248, -1.23348], [-0.0234, -0.01224, 0.00866], 10)
    right.close_at(0)
    right.open_at(5)

    run_together({'right': right}, 81, step=advance_frame)

def variant_4(start):
    """Pool D using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.12728, [0.00021, 0.03676], [-95.11687, -6.42439, 34.72473], 25)
    right.turn([-13.59568, 15.66776, -15.50146], [0.00718, 0.02975, 0.0136], 25)
    right.translate([0.00288, -0.05788, 0.02223], [4.63671, -16.18685, 11.88003], 26)
    right.translate([-0.00973, -0.10122, -0.06494], [1.75, -11.98785, -9.25089], 25)
    right.close_at(4)

    run_together({'right': right}, 102, step=advance_frame)
