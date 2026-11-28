from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01385, 0.03428, -0.01751], [-1.62795, -4.45831, 6.14289], 75)
    right.stroke([0.07428, -0.0355, 0.0027], [-10.13641, 9.70416, -20.31923], 47)
    right.stroke([-0.06813, 0.00971, 0.01076], [34.29736, 5.02069, 20.22636], 28)
    right.turn([-28.05674, -17.40976, 1.93812], [-0.00151, 0.0099, 0.01408], 74)
    right.stroke([0.12487, 0.04692, -0.0018], [-4.01868, 8.97245, -13.25816], 28)
    right.stroke([-0.1138, -0.09794, 0.01991], [-27.30085, -29.64437, -5.74], 47)
    right.close_at(10)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(75)
    right.translate([-0.00057, -0.00081, 0.0005], [4.15801, -4.77943, -11.61266], 75)
    right.turn([-27.99209, -12.33171, -1.80255], [-0.00043, 0.0048, -0.00129], 74)
    right.turn([9.93974, 19.82149, 26.26333], [0.00094, -0.00271, 0.00208], 75)

    run_together({'right': right}, 300, step=advance_frame)
