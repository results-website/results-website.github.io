from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.08133, 0.02038, 0.06264], [-4.29887, 6.90007, -10.80765], 32)
    right.turn([-23.91359, -0.88826, 4.3858], [0.01266, 0.03236, 0.01896], 32)
    right.translate([0.00696, -0.03, 0.01494], [-4.40395, -3.53268, -9.54024], 31)
    right.translate([-0.07065, -0.04016, -0.05901], [17.33929, 2.29503, 7.33523], 32)
    right.close_at(102)

    run_together({'right': right}, 128, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.03798, -0.10815, 0.01818], [46.03292, -17.14062, 13.78817], 37)
    left.translate([0.03491, -0.03287, -0.02228], [6.53625, -3.56102, -0.25828], 37)
    left.hold(38)
    left.translate([-0.083, 0.12514, 0.00114], [-45.50821, 9.05732, -3.43854], 37)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.05732, 0.0997, 0.05213], [-24.2421, -16.12572, -13.31361], 37)
    right.translate([0.03201, 0.02632, 0.00479], [15.91107, -2.87955, -0.39992], 37)
    right.translate([0.00167, -0.08569, -0.02988], [-28.5728, 24.54786, -7.1623], 38)
    right.translate([-0.08592, -0.06068, -0.02984], [39.88998, -6.6133, 9.448], 37)

    run_together({'left': left, 'right': right}, 150, step=advance_frame)
