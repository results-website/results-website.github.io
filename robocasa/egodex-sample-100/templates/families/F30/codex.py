from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(37)
    left.translate([0.00027, -0.00127, 0.00174], [-7.76357, -10.07321, 4.42172], 38)
    left.translate([-0.28257, 0.04953, 0.0192], [-16.00938, 36.89194, 28.75611], 37)
    left.turn([-4.09235, -10.13787, -28.57008], [0.0016, -0.01828, -0.00768], 38)
    left.translate([0.00355, 0.02117, 0.00604], [-1.32987, 11.80941, 6.91068], 37)
    left.stroke([0.14045, -0.01744, 0.10612], [12.5008, -26.02157, -1.75995], 18)
    left.stroke([-0.05388, -0.02537, -0.02577], [-4.27915, 8.92046, -11.03291], 19)
    left.translate([-0.14569, 0.16888, 0.0187], [2.63273, -71.87408, 105.49665], 38)
    left.turn([19.26084, -7.83817, 31.84233], [-0.03305, 0.04059, 0.00495], 37)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00221, 0.00251, 0.004], [-18.88293, -7.3495, -1.81549], 37)
    right.turn([26.35525, -11.63909, -11.70938], [-0.00386, -0.00529, 0.00138], 38)
    right.translate([-0.25602, -0.04598, -0.10176], [13.97724, -5.09999, -30.24731], 37)
    right.lower(0.03132, [-0.00806, -0.02514], [-9.11988, 19.81271, 8.81157], 38)
    right.lift(0.08677, [0.02392, -0.04721], [-6.20277, -16.44384, -2.08392], 37)
    right.stroke([-0.11307, -0.05891, 0.04205], [-11.86507, -8.34846, -31.39517], 18)
    right.stroke([0.17683, 0.18102, 0.07553], [30.86748, 33.24132, 78.10868], 19)
    right.stroke([0.02212, 0.03053, 0.00129], [10.02895, 13.31558, 8.7567], 10)
    right.stroke([-0.03063, -0.03964, -0.01079], [-11.57853, -5.00186, -4.07331], 28)
    right.translate([-0.04064, -0.01399, -0.03053], [8.0076, 7.88149, -13.34189], 37)
    right.close_at(0)
    right.open_at(97)
    right.close_at(188)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([40.69318, 19.90314, 20.26145], [-0.03604, -0.02587, 0.02246], 75)
    right.translate([0.00067, -0.00784, 0.00913], [-1.39196, -3.11626, 4.95578], 75)
    right.turn([-10.6517, -37.78398, -11.95428], [-0.00451, 0.00955, -0.0019], 74)
    right.translate([0.06893, 0.03157, -0.02826], [-14.74808, 15.02725, -24.87526], 75)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00917, -0.11455, 0.0003], [-2.69846, -0.18396, -16.00453], 44)
    left.hold(43)
    left.translate([0.00145, 5e-05, 0.00152], [7.52474, 0.67539, -1.95939], 44)
    left.translate([-0.00602, -0.00914, 0.00382], [-10.34405, 7.60657, 1.4306], 43)
    left.turn([24.40983, -17.36339, 2.93176], [0.03566, 0.03891, -0.00109], 44)
    left.turn([-19.81601, 21.71553, -5.18367], [-0.05342, -0.03714, 0.00363], 44)
    left.hold(43)
    left.translate([0.03374, 0.1093, -0.00358], [4.47194, -5.76434, 17.92258], 44)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.0081, 0.05964, 0.00568], [0.23247, 6.13865, 17.34106], 22)
    right.stroke([0.04251, -0.07849, 0.03359], [-16.93439, 19.15823, -26.65488], 22)
    right.translate([-0.03509, 0.07483, -0.0344], [69.33257, -4.76315, 5.94317], 43)
    right.translate([-0.00518, 0.00031, 0.00947], [12.3871, 2.51189, 3.15697], 44)
    right.translate([0.00229, -0.00712, 0.00695], [-13.49963, -8.83177, -4.48783], 43)
    right.translate([-0.003, -0.00349, 0.00181], [-11.67162, -9.74774, -4.54701], 44)
    right.turn([-51.911, 14.4837, -15.09092], [0.06306, -0.03281, 0.00048], 44)
    right.turn([41.99409, 5.999, 22.3389], [-0.06573, 0.02538, 0.00197], 43)
    right.turn([-5.35359, -14.28593, -18.78498], [-0.00471, -0.06384, -0.03377], 44)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 350, step=advance_frame)

def variant_4(start):
    """Pool D using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([57.01657, 4.99269, 38.14784], [-0.00024, -0.0082, 0.00579], 75)
    right.translate([-3e-05, -0.00789, 0.00409], [-10.25405, 1.25277, -18.58861], 75)
    right.turn([-44.45178, 7.0433, -9.4834], [0.00759, -0.00322, -0.01011], 74)
    right.translate([-0.03036, 0.07108, 0.00887], [90.814, 29.07295, 39.78845], 75)
    right.close_at(35)
    right.open_at(161)
    right.close_at(209)

    run_together({'right': right}, 300, step=advance_frame)
