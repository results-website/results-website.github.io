from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABCD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([23.91011, -8.62998, -16.03967], [0.00033, 0.00044, 0.00193], 9)
    left.hold(9)
    left.hold(8)
    left.translate([-0.00015, 8e-05, 9e-05], [-6.86826, 1.64632, -0.44611], 9)
    left.translate([-4e-05, 0.0002, 8e-05], [4.17153, -6.63778, 0.2749], 9)
    left.hold(8)
    left.hold(9)
    left.hold(9)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-19.76178, 2.0558, 16.28377], [1e-05, -0.00026, -5e-05], 9)
    right.translate([0.00062, -0.0003, 0.00078], [-8.45254, 1.28268, 11.70258], 9)
    right.translate([0.0001, 0.00041, 7e-05], [12.19618, 1.67655, 2.0038], 8)
    right.translate([6e-05, 0.0005, -0.00011], [-0.83913, -9.40924, -5.8887], 9)
    right.translate([7e-05, 0.00016, -0.00048], [-1.3663, 5.46414, 3.04555], 9)
    right.hold(8)
    right.hold(9)
    right.translate([0.00057, -0.00024, -1e-05], [-5.90612, 1.47897, 0.57407], 9)
    right.open_at(6)

    run_together({'left': left, 'right': right}, 71, step=advance_frame)
