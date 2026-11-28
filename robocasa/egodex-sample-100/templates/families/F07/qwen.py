from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-8.34313, 42.92942, -3.99234], [-0.01522, 0.02858, 0.03173], 78)
    right.translate([0.00352, -0.01403, -0.00607], [8.51337, -4.78875, 2.37416], 78)
    right.translate([-0.01828, 0.05143, -0.0335], [1.34274, -19.95838, -7.47925], 77)
    right.translate([0.03071, -0.0482, -0.01897], [11.20735, -19.28736, 5.52444], 78)
    right.close_at(0)

    run_together({'right': right}, 312, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.01738, 0.09878, -0.0274], [-11.83683, 10.03584, 18.42829], 23)
    right.stroke([0.01622, -0.05319, 0.01584], [-4.93946, 13.28687, -16.72871], 38)
    right.translate([-0.00284, -0.00961, 0.0095], [-0.8428, -8.6018, -5.61876], 61)
    right.hold(62)
    right.lower(0.06764, [-0.00128, 0.0572], [35.51226, -38.30063, 11.21879], 61)
    right.close_at(0)

    run_together({'right': right}, 246, step=advance_frame)
