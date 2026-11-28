from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.02266, 0.14638, 0.01507], [-44.15969, -11.73366, -6.78272], 78)
    right.translate([-0.01795, 0.01348, -0.00381], [17.44049, 0.91409, 3.86454], 78)
    right.translate([0.0128, -0.11708, -0.00282], [13.7795, 6.4476, 2.2125], 77)
    right.translate([-0.0186, -0.03646, -0.00804], [8.84861, 3.42196, 2.34503], 78)
    right.close_at(0)
    right.open_at(54)

    run_together({'right': right}, 312, step=advance_frame)

def variant_2(start):
    """Pool CD using 2 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00506, -0.07042, -0.03676], [-25.99716, -1.86709, 2.26095], 34)
    left.translate([0.01938, 0.07426, 0.01998], [-4.39401, -10.04882, 0.66459], 35)
    left.open_at(3)

    run_together({'left': left}, 70, step=advance_frame)
