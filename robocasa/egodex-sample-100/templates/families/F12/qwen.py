from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.1077, [0.01839, 0.0572], [-12.28678, 2.69433, 15.19941], 21)
    right.translate([0.04267, 0.12446, -0.0338], [-33.92329, 19.75023, 6.58046], 21)
    right.stroke([0.01542, 0.10724, 0.01178], [12.36937, -3.52656, 10.44819], 12)
    right.stroke([-0.02718, -0.02416, 0.00905], [3.21487, -2.16516, 4.48629], 8)
    right.translate([-0.06197, -0.20901, -0.08771], [26.54489, -5.75059, -28.24287], 21)
    right.close_at(0)

    run_together({'right': right}, 84, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""
    raise ValueError('no hand has a majority in this variant')
