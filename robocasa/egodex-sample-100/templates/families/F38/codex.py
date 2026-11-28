from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABCD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.0012, -0.00156, -0.00055], [12.17398, -6.17472, -2.76214], 75)
    left.turn([-24.09925, 9.16566, -11.58964], [9e-05, 0.00285, 0.00041], 75)
    left.translate([-8e-05, -0.0015, -0.00085], [11.11945, -5.40422, 13.9226], 74)
    left.translate([-0.00079, 0.00062, 0.0002], [-4.48929, 2.73879, 5.65134], 75)
    left.close_at(18)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(75)
    right.translate([-0.00072, -0.00179, -0.00024], [-9.83522, 3.80854, -0.54577], 75)
    right.translate([0.00021, -3e-05, 0.00115], [-10.57164, 1.94441, 9.25835], 74)
    right.translate([-0.0001, 0.00015, -0.00136], [5.58676, -1.79364, -17.15421], 75)
    right.close_at(214)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
