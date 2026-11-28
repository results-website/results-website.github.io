from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(13)
    left.translate([-0.00798, -0.00612, 0.0116], [13.02902, -9.27082, -1.31519], 13)
    left.hold(12)
    left.translate([0.00722, 0.00335, -0.01936], [-15.09601, 7.16844, 4.6861], 13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00138, 0.02749, 0.00405], [-14.66251, -6.94141, -2.878], 13)
    right.turn([-16.69814, -7.52214, -20.54384], [0.03813, 0.05145, 0.02666], 13)
    right.translate([-0.02641, -0.05876, -0.00251], [3.62207, -8.06994, 2.37581], 12)
    right.translate([-0.03301, -0.02008, -0.01974], [4.48598, 13.80408, 3.89841], 13)

    run_together({'left': left, 'right': right}, 52, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00197, 0.06122, -0.01364], [-7.44549, 11.06273, 1.80659], 19)
    right.translate([0.00786, -2e-05, 0.00197], [0.97259, -5.70494, -8.42314], 19)
    right.translate([0.00394, -0.03528, 0.0146], [11.59946, -12.67522, -2.02603], 18)
    right.turn([-10.20787, 28.81225, -13.5099], [0.01826, -0.01074, -0.0079], 19)

    run_together({'right': right}, 76, step=advance_frame)
