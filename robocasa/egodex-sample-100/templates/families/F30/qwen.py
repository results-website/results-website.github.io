from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([24.24325, 1.6894, 1.54871], [-0.02106, -0.01432, 0.01392], 75)
    right.translate([-0.13171, -0.03948, -0.06198], [-3.76653, 7.34211, -7.73065], 75)
    right.lift(0.10122, [0.04159, 0.04222], [-2.2778, -15.88999, 18.72468], 74)
    right.lower(0.03414, [0.00989, 0.00423], [-4.43451, 16.5011, -15.52459], 75)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([56.08787, 14.73483, 25.23847], [0.00764, 0.02389, 0.00533], 81)
    right.translate([-0.00146, -0.00735, 0.01026], [-6.5572, -2.60268, -9.25084], 81)
    right.turn([-54.57051, 5.70073, -12.26404], [0.03382, -0.01976, -0.00391], 81)
    right.stroke([-0.04781, 0.04684, 0.00701], [68.50171, 14.34605, 27.43255], 40)
    right.stroke([-0.00259, -0.03053, -0.01847], [-3.5967, -2.88424, -8.99162], 41)

    run_together({'right': right}, 325, step=advance_frame)
