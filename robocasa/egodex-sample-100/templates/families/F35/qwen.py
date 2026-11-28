from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.04002, [-0.01374, 0.0012], [-4.45005, -10.04611, 0.79237], 17)
    right.translate([-0.02711, 0.11996, 0.02725], [-47.10866, 24.47268, 31.4483], 17)
    right.lift(0.12341, [0.0501, 0.00116], [13.33761, -18.05621, -8.69228], 18)
    right.stroke([0.04278, 0.00449, -0.05846], [-0.18038, 7.34705, -5.61797], 8)
    right.stroke([-0.03191, -0.02643, 0.01061], [-0.4177, -8.64038, -0.87489], 9)
    right.close_at(0)

    run_together({'right': right}, 70, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.08025, [0.02592, 0.02626], [-20.82494, -1.68846, 6.52467], 14)
    right.translate([0.04598, 0.07793, -0.01288], [-30.09117, 10.66139, 9.61186], 14)
    right.translate([0.04989, -0.01742, 0.02592], [4.82843, -7.72217, -13.90434], 13)
    right.translate([-0.08832, -0.05942, -0.01426], [9.81001, -3.72094, 3.43181], 14)
    right.open_at(2)
    right.close_at(23)

    run_together({'right': right}, 56, step=advance_frame)
