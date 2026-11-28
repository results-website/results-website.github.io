from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.10696, 0.1497, 0.02592], [-26.96152, -9.71837, 10.00429], 54)
    right.translate([-0.04074, -0.0369, 0.02954], [-8.30136, -7.60522, 8.54556], 54)
    right.translate([0.05309, 0.00335, -0.02481], [3.2279, 11.40697, -11.76262], 53)
    right.translate([-0.11522, -0.09408, -0.03377], [20.18618, 9.02723, -3.69982], 54)
    right.close_at(0)

    run_together({'right': right}, 216, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.01466, -0.08947, -0.00417], [26.89537, -20.82924, -4.06714], 43)
    left.hold(43)
    left.hold(42)
    left.translate([-0.02545, 0.07196, 0.00172], [-29.05516, 27.97733, -3.8771], 43)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0897, 0.08145, 0.03897], [-10.47908, 22.45634, 19.93475], 43)
    right.turn([27.55773, -43.44936, -8.06538], [-0.0397, 0.02834, 0.00916], 43)
    right.turn([-34.48311, 11.53855, -4.99991], [0.01766, -0.01555, -0.02728], 42)
    right.translate([-0.0645, -0.09065, -0.01644], [21.15948, 15.55666, -6.71295], 43)

    run_together({'left': left, 'right': right}, 172, step=advance_frame)
