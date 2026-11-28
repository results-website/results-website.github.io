from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.17714, 0.10538, 0.04228], [-38.46544, 30.01664, -3.92917], 53)
    right.lift(0.02246, [-0.01953, 0.00857], [2.2831, 0.44993, 18.27867], 53)
    right.stroke([-0.05948, -0.00166, 0.05078], [128.40977, -1.9128, -28.33091], 20)
    right.stroke([0.01676, 0.02801, -0.06741], [-44.76667, 8.03958, -1.16584], 32)
    right.translate([-0.09334, -0.09857, -0.04264], [-38.82328, -8.63556, 16.40654], 53)
    right.close_at(0)

    run_together({'right': right}, 212, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.17688, 0.08639, 0.03252], [-34.67181, 17.07415, -4.26825], 42)
    right.translate([-0.00425, 0.08198, 0.00202], [3.104, 0.01136, 6.64623], 42)
    right.translate([-0.08547, -0.06918, 0.02099], [55.94551, 8.54414, -0.15337], 43)
    right.translate([-0.0875, -0.07815, -0.04171], [-27.65112, -14.01078, -7.51271], 42)
    right.close_at(0)

    run_together({'right': right}, 170, step=advance_frame)
