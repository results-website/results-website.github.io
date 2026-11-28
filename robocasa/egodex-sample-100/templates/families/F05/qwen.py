from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.02045, -0.07595, 0.00254], [22.08442, -14.90566, -23.6018], 36)
    left.translate([-0.00215, -0.00551, -0.00082], [4.37216, 0.80402, 4.35142], 35)
    left.hold(35)
    left.translate([-0.02546, 0.06638, 0.00027], [-15.86104, 11.56043, 5.53488], 36)
    left.close_at(0)

    run_together({'left': left}, 143, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.02469, -0.01294, -0.00176], [6.85094, -1.35893, 5.27835], 34)
    left.translate([0.02245, -0.11284, 0.00164], [20.1887, -4.17439, -4.77205], 34)
    left.hold(35)
    left.translate([-0.04296, 0.0933, 0.00124], [-26.49947, 3.60511, 6.61496], 34)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.06287, [0.00869, 0.05814], [-24.25739, 1.9153, 4.31262], 34)
    right.lift(0.10633, [0.06129, -0.02905], [-31.38848, 15.49785, 0.1918], 34)
    right.translate([0.01337, 0.02226, 0.01648], [-16.32449, -0.17069, -8.08436], 35)
    right.lower(0.1252, [-0.09249, -0.0089], [35.75871, -24.50567, 21.71236], 34)
    right.close_at(0)
    right.open_at(68)

    run_together({'left': left, 'right': right}, 138, step=advance_frame)
