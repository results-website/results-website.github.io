from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([23.10696, -27.25389, -24.69561], [-0.01014, -0.01104, 0.00424], 45)
    left.translate([-0.00435, 0.001, -0.00015], [-6.4983, 2.67878, 0.10454], 45)
    left.translate([-0.00354, -0.00338, -0.00021], [-6.88381, -2.62492, -2.01279], 44)
    left.turn([9.38445, 17.47103, 17.53579], [0.00774, 0.00642, -0.00021], 45)
    left.open_at(11)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.02374, 0.03983, 0.02314], [4.87727, 13.14419, 13.3761], 45)
    right.translate([-0.006, 0.00741, -0.00697], [1.96183, -11.57944, 3.50326], 45)
    right.turn([16.32437, 26.54587, -1.30979], [-0.00131, -0.00252, 0.00632], 44)
    right.turn([-14.62137, -18.61776, -17.03914], [0.01857, -0.03035, -0.01558], 45)

    run_together({'left': left, 'right': right}, 180, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.05254, -0.00882, 0.03772], [30.27246, 9.02332, -12.6598], 16)
    left.stroke([0.00962, -0.00644, -0.03344], [-6.83376, -1.55311, -3.99038], 17)
    left.translate([0.00791, -0.00023, -0.00704], [-17.28243, 3.99546, -8.08944], 32)
    left.translate([-0.00536, -0.0041, -0.00024], [-12.11489, 2.37939, -6.63218], 33)
    left.translate([-0.00622, -0.00224, 0.00584], [1.45599, -11.08302, 12.83659], 32)
    left.translate([0.00386, 0.00324, 0.00125], [-5.73045, 19.6823, 2.83632], 33)
    left.translate([-0.00236, -0.00124, -0.00222], [-0.90111, -1.25002, -10.41047], 33)
    left.translate([-0.00221, -0.00316, -0.00092], [-3.59538, 10.03975, 2.42479], 32)
    left.turn([32.60187, -13.2459, 8.85118], [0.00355, 0.00558, 0.00569], 33)
    left.open_at(2)
    left.close_at(104)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01569, -0.0095, 0.01112], [-6.04641, -1.44818, 19.37031], 33)
    right.turn([23.83099, 17.16363, -0.9671], [-0.01991, 0.0226, 0.00735], 32)
    right.translate([-0.00158, 0.00241, -0.00213], [-0.5892, 1.85462, 11.70176], 33)
    right.turn([14.80176, 24.83033, -6.98442], [-0.00552, 0.00435, 0.00593], 32)
    right.turn([-12.33339, -31.22677, -2.04265], [0.00335, 0.00129, -0.0198], 33)
    right.turn([5.24416, 34.85599, 6.36125], [0.00378, -0.00543, 0.02231], 33)
    right.turn([-18.0696, -32.49996, -4.55808], [0.00728, -0.00479, -0.00409], 32)
    right.translate([0.01302, -0.01776, -0.01899], [-5.96493, -3.21213, -12.2595], 33)
    right.close_at(7)

    run_together({'left': left, 'right': right}, 262, step=advance_frame)
