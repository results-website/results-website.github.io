from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABC using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([32.5924, -11.53056, -21.6235], [0.0008, 0.0001, 0.00341], 18)
    left.translate([-0.00017, -0.0001, 0.00043], [-10.2989, 5.15876, -2.53783], 19)
    left.hold(19)
    left.translate([0.00065, -0.00017, 0.00011], [7.79346, -2.29651, 1.35014], 18)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-30.48108, 0.37282, 27.68776], [0.00054, -0.00045, 0.00041], 18)
    right.translate([-0.00049, 0.00085, 0.00032], [4.66302, -13.51433, -5.93567], 19)
    right.translate([0.00081, 0.00053, -7e-05], [1.04675, 12.45215, 4.30383], 19)
    right.hold(18)
    right.open_at(4)

    run_together({'left': left, 'right': right}, 75, step=advance_frame)

def variant_2(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00406, -0.01141, 0.00193], [9.50918, -18.04324, -6.60456], 16)
    left.translate([-0.0056, -0.00369, -0.00101], [-13.11906, 8.97436, 3.11336], 17)
    left.turn([21.95726, -15.74256, -0.45456], [0.00044, 0.00698, 0.00908], 17)
    left.turn([-20.00952, 23.90381, 5.79178], [0.00631, 0.00328, -0.00702], 16)
    left.open_at(0)
    left.close_at(31)
    left.open_at(49)
    left.close_at(59)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-21.57959, 8.84037, 28.95745], [0.00115, -0.00222, 0.00103], 16)
    right.turn([32.35424, 7.73942, 5.89354], [0.00095, -0.00103, -0.0004], 17)
    right.hold(17)
    right.hold(16)
    right.close_at(0)
    right.open_at(9)
    right.close_at(23)

    run_together({'left': left, 'right': right}, 67, step=advance_frame)
