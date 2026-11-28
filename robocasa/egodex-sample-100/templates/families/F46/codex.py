from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-4e-05, 0.00046, 0.00047], [-4.91606, -3.0675, 5.88659], 9)
    right.lift(0.07459, [0.03227, 0.04177], [-32.62078, 4.13823, 15.61437], 9)
    right.translate([-0.00058, 0.04523, 0.03575], [-18.49608, -2.49164, 3.32084], 9)
    right.lift(0.08256, [0.01763, -0.0945], [4.52279, -4.45801, -9.73791], 9)
    right.translate([0.04045, -0.00932, -0.0045], [-3.90788, -2.48467, -14.44897], 8)
    right.translate([0.00205, -0.02423, -0.00626], [-4.45195, 2.34815, -5.1837], 9)
    right.lower(0.09224, [-0.07317, 0.05011], [11.53683, -9.57262, 17.13195], 9)
    right.lower(0.08935, [-0.01178, 0.02069], [30.89094, -0.05761, 8.3593], 9)
    right.close_at(0)

    run_together({'right': right}, 72, step=advance_frame)

def variant_2(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00632, 0.01991, 0.01615], [-4.64847, -2.80467, 4.45239], 6)
    right.translate([0.06016, 0.03627, 0.04355], [-14.69212, 4.64813, 5.15663], 7)
    right.translate([0.06825, 0.02915, 0.00453], [-9.27534, 12.94438, 1.89115], 6)
    right.translate([-0.00201, 0.0103, 0.01417], [-2.70279, 2.96168, 4.59125], 7)
    right.lift(0.08712, [0.00971, -0.04766], [15.59433, -16.30899, -8.42887], 6)
    right.translate([0.02824, -0.0526, 0.01071], [2.71392, -6.56789, -21.9369], 6)
    right.translate([-0.00645, -0.01258, -0.01669], [1.03777, -1.38005, 0.07129], 7)
    right.translate([-0.06442, 0.02383, -0.04844], [6.58704, -8.14442, 18.76853], 6)
    right.close_at(0)
    right.open_at(7)
    right.close_at(49)

    run_together({'right': right}, 52, step=advance_frame)
