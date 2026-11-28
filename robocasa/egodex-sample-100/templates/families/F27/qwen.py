from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-28.94051, 17.0462, -1.95358], [-0.00803, 0.01205, 0.00634], 24)
    right.translate([-0.0036, 0.00888, -0.00132], [7.76404, -4.17387, 5.46966], 24)
    right.translate([0.00813, -0.01682, 0.00487], [8.2894, 12.25729, 6.57438], 25)
    right.turn([12.58395, 3.72262, -28.55197], [0.0018, -0.01303, 0.00241], 24)
    right.close_at(3)

    run_together({'right': right}, 98, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.02914, -0.03201, 0.0194], [9.27027, 21.75254, 0.02579], 20)
    right.turn([-35.63827, 4.08195, 29.37435], [0.00191, 0.05816, 0.01745], 20)
    right.turn([-15.00392, -8.10437, -24.89297], [0.00766, 0.0264, -0.00799], 21)
    right.turn([40.21851, -0.52534, 12.24452], [0.00182, -0.01428, -0.00276], 20)
    right.open_at(41)

    run_together({'right': right}, 82, step=advance_frame)
