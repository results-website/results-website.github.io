from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.13308, -0.0319, 0.00454], [19.71784, -18.25117, 12.87284], 47)
    left.translate([-0.00059, 8e-05, 0.00015], [8.01503, -3.78026, -2.37339], 47)
    left.hold(47)
    left.translate([-0.11778, 0.03009, 0.00499], [-25.97477, 12.21461, -10.46383], 47)
    left.open_at(27)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.12513, 0.03503, 0.03409], [-25.5131, -0.4994, -25.89833], 47)
    right.translate([0.02348, 0.07236, 0.01815], [-17.25454, -21.67448, 19.82443], 47)
    right.translate([-0.04278, -0.04053, -0.00589], [6.53214, -0.02151, -12.69562], 47)
    right.stroke([0.04591, 0.01268, -0.02512], [10.767, 13.63228, -16.61634], 24)
    right.stroke([-0.14596, -0.06779, -0.01574], [26.27702, 6.20677, 31.43905], 23)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 189, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.10842, -0.02082, 6e-05], [13.96119, -14.8693, 30.05999], 44)
    left.hold(45)
    left.hold(45)
    left.translate([-0.10654, 0.01203, -0.00274], [-20.85517, 12.377, -31.32432], 44)
    left.open_at(20)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.13388, 0.06548, 0.02379], [-47.78903, -17.34884, -17.49217], 44)
    right.translate([0.05266, 0.12354, 0.00996], [50.6432, 4.11489, 18.71412], 45)
    right.translate([-0.06361, -0.08318, 0.05509], [-14.49145, -20.11306, -8.61013], 45)
    right.translate([-0.12375, -0.11187, -0.08414], [10.11201, 36.92499, 10.99608], 44)
    right.open_at(21)

    run_together({'left': left, 'right': right}, 179, step=advance_frame)
