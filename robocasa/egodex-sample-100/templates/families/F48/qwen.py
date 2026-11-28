from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00781, 0.11653, -0.01336], [-18.15486, 11.70181, 11.21953], 32)
    right.turn([-40.402, -11.18369, 1.38966], [-0.02556, -0.01757, 0.04742], 33)
    right.translate([-0.03601, -0.05662, -0.00583], [8.68118, -16.14998, -0.76438], 33)
    right.stroke([0.03942, 0.05396, -0.02454], [-5.30251, 8.40467, 9.90236], 20)
    right.stroke([0.00159, -0.08297, 0.00872], [32.78376, -0.39694, -9.59681], 12)
    right.close_at(4)

    run_together({'right': right}, 131, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-23.29459, -21.34484, -16.72838], [0.04994, 0.04418, -0.00961], 29)
    right.turn([3.5255, 27.74704, 17.54667], [-0.06748, -0.00241, 0.0152], 29)
    right.turn([0.35182, -25.2362, 5.83988], [-0.01046, 0.00461, 0.00748], 30)
    right.turn([17.33849, 31.22955, -10.78412], [0.03433, -0.03135, -0.01784], 29)
    right.close_at(0)

    run_together({'right': right}, 118, step=advance_frame)
