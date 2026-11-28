from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.20086, -0.19056, 0.19638], [-57.50457, 43.18211, -28.59727], 94)
    right.stroke([-0.14583, 0.1395, -0.17511], [-2.31658, -20.22159, 58.72554], 654)
    right.stroke([0.04692, 0.03492, 0.04982], [36.51529, 63.45009, -18.95972], 654)
    right.stroke([-0.155, 0.02031, -0.23989], [12.15963, 1.21806, 26.5156], 94)
    right.stroke([0.2683, -0.00943, 0.35969], [8.18921, -17.74407, -41.51645], 654)
    right.stroke([-0.02658, -0.0312, -0.12034], [-66.8565, -9.76162, 10.39574], 93)
    right.stroke([0.11319, 0.11821, 0.21682], [19.35692, -14.74401, -6.88834], 94)
    right.stroke([-0.30718, -0.06847, -0.35686], [42.75959, -2.28755, 4.94016], 654)
    right.close_at(0)
    right.open_at(85)
    right.close_at(196)
    right.open_at(918)
    right.close_at(1295)
    right.open_at(1409)
    right.close_at(1440)
    right.open_at(2122)
    right.close_at(2168)

    run_together({'right': right}, 2992, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.12529, [0.10281, -0.09702], [-11.72801, -7.327, -24.33189], 412)
    right.stroke([-0.1294, 0.15004, -0.144], [20.81381, 36.70005, 48.66065], 258)
    right.stroke([0.07959, -0.03717, 0.00287], [-33.27173, -46.73089, -26.65607], 155)
    right.stroke([0.01209, -0.03459, 0.15256], [-7.71624, 15.64054, -4.2551], 206)
    right.stroke([-0.0098, 0.02376, -0.11798], [27.63098, 39.19666, 18.01722], 207)
    right.stroke([0.16546, 0.1599, 0.16248], [-13.05266, -33.61134, -11.12506], 206)
    right.stroke([-0.05762, -0.09942, -0.05136], [13.14509, -27.41303, 6.04995], 206)
    right.open_at(12)

    run_together({'right': right}, 1651, step=advance_frame)
