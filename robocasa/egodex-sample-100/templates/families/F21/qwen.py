from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([-6.68464, 34.66586, 14.85234], [0.02892, 0.06712, 0.01207], 75)
    left.translate([0.00034, -0.00793, -0.01197], [10.12365, -16.91106, -12.37275], 75)
    left.translate([-0.0015, 0.00183, 0.0064], [8.09531, -14.91573, 0.91233], 74)
    left.turn([-36.17272, 67.82387, -32.18582], [-0.00066, 0.00855, 0.00622], 75)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([23.01367, 20.49635, -33.468], [0.02217, -0.05576, -0.01902], 75)
    right.stroke([0.03789, 0.13958, 0.06285], [-64.32057, -27.59835, 35.80781], 47)
    right.stroke([-0.02398, -0.03972, -0.01448], [30.09758, 29.56089, -3.99649], 28)
    right.stroke([0.00306, -0.03549, -0.05114], [13.16958, 4.52116, -10.45163], 18)
    right.stroke([0.00227, 0.08528, 0.04921], [-20.58994, 0.49103, 22.02482], 56)
    right.translate([0.00365, -0.00769, 0.01004], [6.38519, -2.24177, 1.45234], 75)
    right.open_at(0)
    right.close_at(36)
    right.open_at(74)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([1e-05, -0.00118, -0.00152], [-2.16525, -9.99036, 5.56704], 59)
    left.translate([0.0003, 0.00209, 0.00201], [-3.5311, 5.91511, -3.87888], 59)
    left.translate([-0.00013, 1e-05, -0.00167], [6.2149, -2.61621, -7.49537], 60)
    left.translate([0.00432, -0.00823, -0.00188], [-13.27038, 3.05933, 4.07274], 59)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01948, 0.06022, 0.00618], [-9.65003, 6.05125, 19.91568], 59)
    right.lower(0.02207, [0.00732, -0.01341], [-8.27979, -12.02841, -4.94084], 59)
    right.translate([0.00144, -0.0031, 0.00306], [-0.67205, -6.97917, -14.14321], 60)
    right.translate([0.00808, -0.02888, -0.00134], [-15.32102, 2.23662, 3.31229], 59)
    right.open_at(4)

    run_together({'left': left, 'right': right}, 238, step=advance_frame)
