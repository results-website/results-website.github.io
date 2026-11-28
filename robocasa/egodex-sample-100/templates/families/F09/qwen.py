from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""
    raise ValueError('no hand has a majority in this variant')

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([26.21588, -0.7252, -23.14543], [-0.04572, -0.0574, 0.0023], 16)
    left.turn([22.73823, 22.49993, 4.32602], [0.02309, -0.01607, -0.056], 16)
    left.translate([0.01329, 0.10773, 0.075], [-42.05876, -16.89021, 37.17414], 15)
    left.turn([17.76824, 9.09001, -22.1293], [-0.0112, -0.0224, 0.00213], 16)
    left.close_at(0)
    left.open_at(20)

    run_together({'left': left}, 64, step=advance_frame)
