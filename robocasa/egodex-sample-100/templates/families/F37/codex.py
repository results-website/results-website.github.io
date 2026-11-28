from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.09493, 0.06115, 0.01952], [1.98941, 13.64891, -38.14509], 23)
    right.translate([-0.07614, -0.04325, -0.00461], [4.36518, -25.75832, 11.25244], 23)
    right.stroke([0.01783, -0.06592, -0.013], [-25.14354, 13.98571, 6.06173], 11)
    right.stroke([-0.00491, 0.04513, 0.00545], [-7.94281, 10.86888, -0.17003], 11)
    right.translate([0.07957, 0.09421, 0.01028], [30.35138, 10.17808, -12.74466], 23)
    right.translate([-0.11869, -0.05286, -0.00546], [-17.72978, -17.00404, 9.85408], 23)
    right.translate([0.08753, 0.04799, 0.0094], [-2.90178, 12.49849, -5.01862], 22)
    right.turn([27.18529, 2.3477, -3.59011], [0.0359, 0.00589, 0.00168], 23)
    right.translate([-0.15135, -0.06522, -0.03552], [-42.22284, 10.26356, 25.17192], 23)
    right.open_at(0)
    right.close_at(37)
    right.open_at(84)
    right.close_at(110)
    right.open_at(146)

    run_together({'right': right}, 183, step=advance_frame)

def variant_2(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0074, 0.10639, 0.03468], [-47.70195, -8.06238, 18.37783], 13)
    right.translate([0.03118, 0.12719, -0.01532], [-29.72861, -9.0088, 3.92064], 13)
    right.turn([37.82328, -11.08264, -1.36166], [0.00242, -0.05411, -0.02673], 12)
    right.translate([-0.00014, -0.11056, -0.01532], [59.4545, 7.84412, -37.58653], 13)
    right.translate([0.02615, 0.01199, -0.01], [4.32318, 6.21796, -1.97323], 13)
    right.translate([0.0051, -0.008, 0.01211], [-12.63636, 14.9771, 8.2448], 12)
    right.translate([0.0047, -0.04285, 0.02061], [-19.61885, 6.43602, 10.94413], 13)
    right.turn([-14.54707, -16.65029, -16.02952], [0.02509, 0.02432, -0.02175], 13)
    right.open_at(0)
    right.close_at(61)
    right.open_at(78)
    right.close_at(88)

    run_together({'right': right}, 103, step=advance_frame)
