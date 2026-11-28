from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-21.05598, 22.79085, 7.43415], [-0.005, 0.02882, 0.03683], 14)
    right.translate([0.00745, 0.00105, 0.00837], [-10.21145, 0.05852, -2.89388], 14)
    right.hold(15)
    right.turn([26.15054, -12.68111, -9.73167], [0.01938, -0.03654, -0.05502], 14)
    right.close_at(9)

    run_together({'right': right}, 58, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([17.67981, -14.00609, -8.69205], [-0.02746, -0.03469, 0.04294], 19)
    left.translate([-0.00656, -0.01253, -0.00925], [-1.47129, -1.08278, 3.41183], 19)
    left.hold(18)
    left.hold(19)

    run_together({'left': left}, 76, step=advance_frame)
