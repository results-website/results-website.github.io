from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-22.1337, -8.73166, -7.87546], [-0.02928, -0.0038, 0.00535], 75)
    right.translate([0.0095, -0.07239, 0.0537], [9.10613, -23.52646, 3.04762], 75)
    right.lower(0.11189, [-0.00992, 0.0471], [-16.64762, -0.38665, -5.44776], 74)
    right.stroke([0.07086, 0.0408, -0.02546], [20.38489, 30.38951, 7.12136], 47)
    right.stroke([-0.10564, -0.01132, 0.03582], [-1.08428, -4.02985, -5.18716], 28)
    right.close_at(177)
    right.open_at(244)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(37)
    left.hold(38)
    left.translate([0.00127, 0.00202, 0.00055], [4.61808, 4.07388, -1.07098], 37)
    left.hold(38)
    left.translate([0.00082, 0.00124, 0.00014], [-7.55054, -5.46878, -6.16958], 37)
    left.translate([-0.05098, 0.09117, 0.06861], [21.0205, 0.31692, 35.6434], 37)
    left.lower(0.16748, [-0.09686, 0.084], [-55.6959, 11.22678, 19.64474], 38)
    left.translate([-0.02693, 0.07338, 0.06294], [22.26852, 3.03226, 40.08543], 37)
    left.open_at(3)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(37)
    right.translate([-0.0004, -0.00045, -0.00111], [-6.46092, -5.28861, 4.64398], 38)
    right.hold(37)
    right.translate([-0.00025, 0.00021, 0.00031], [5.52083, 2.26431, -1.54667], 38)
    right.translate([-0.00072, 9e-05, 0.00029], [-6.48355, 1.7803, -0.98336], 37)
    right.hold(37)
    right.hold(38)
    right.turn([-28.34259, -16.38117, -6.06295], [-0.03958, 0.02048, 0.00027], 37)
    right.open_at(0)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
