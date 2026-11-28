from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.0303, 0.09838, 0.00487], [-28.53191, -12.505, 16.68683], 39)
    right.turn([-12.89536, -7.40737, -23.44229], [0.05296, 0.048, 0.0102], 39)
    right.translate([-0.01744, 0.0216, -0.00183], [19.42612, 8.56693, 11.00699], 39)
    right.translate([-0.00051, -0.00811, -0.00198], [-1.8619, -6.51157, -8.17671], 39)
    right.translate([0.01123, -0.09968, -0.00112], [17.57438, 2.56659, -0.2366], 38)
    right.translate([0.00158, -0.0174, -0.0017], [-3.71254, 3.4542, 3.0898], 39)
    right.translate([-0.01838, -0.03663, -0.00752], [9.19631, 3.06539, 2.14672], 39)
    right.hold(39)
    right.close_at(0)
    right.open_at(54)

    run_together({'right': right}, 312, step=advance_frame)

def variant_2(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lower(0.09913, [0.00596, -0.05475], [17.66117, 0.94032, -5.60393], 11)
    left.translate([-0.02375, -0.07342, -0.00455], [-16.832, -9.59171, -16.87178], 11)
    left.turn([4.08762, -31.62362, 11.49686], [0.00811, 0.01298, -0.0093], 12)
    left.turn([-50.14748, 26.20565, 8.36335], [-0.00039, 0.00092, 0.00742], 11)
    left.turn([-66.67856, 42.54842, -12.63213], [0.01227, 0.0262, 0.02772], 11)
    left.turn([104.31791, -97.86275, 13.25077], [-0.00695, -0.01761, -0.02074], 12)
    left.turn([-32.89543, 24.4367, 4.76628], [0.01081, 0.02696, 0.02179], 11)
    left.turn([-25.94395, 12.92248, -0.70436], [0.00652, 0.05283, 0.04546], 11)
    left.open_at(0)
    left.close_at(24)

    run_together({'left': left}, 91, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([71.77794, -2.5778, -30.91253], [0.00523, -0.06884, 0.01426], 12)
    left.turn([-84.42354, 24.30502, 29.95325], [-0.00529, 0.04226, 0.01778], 12)
    left.translate([0.00903, 0.03552, -0.03009], [14.71142, -10.11347, 1.95578], 12)
    left.translate([0.00709, 0.02463, -0.00418], [-13.62498, -3.99775, -4.14307], 12)
    left.open_at(4)
    left.close_at(19)

    run_together({'left': left}, 49, step=advance_frame)
