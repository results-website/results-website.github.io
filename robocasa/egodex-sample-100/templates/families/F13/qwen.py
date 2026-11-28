from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""
    raise ValueError('no hand has a majority in this variant')

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.19146, [0.02231, 0.12717], [-7.07048, -1.63886, -0.64084], 50)
    right.stroke([0.00454, -0.06116, -0.07259], [-4.01223, 7.35331, 0.82617], 19)
    right.stroke([0.02844, 0.12159, 0.06024], [-19.54522, -9.20911, 7.48633], 31)
    right.stroke([-0.0594, -0.12879, -0.15431], [7.52517, 14.92525, 15.12207], 31)
    right.stroke([-0.05346, 0.07736, 0.15074], [-15.60931, -22.71895, -19.95268], 18)
    right.stroke([0.14028, 0.11952, 0.02428], [16.87857, 5.79733, -3.99147], 25)
    right.stroke([-0.11932, -0.20457, -0.15166], [-0.61724, -14.61116, -1.07425], 25)
    right.open_at(11)

    run_together({'right': right}, 200, step=advance_frame)
