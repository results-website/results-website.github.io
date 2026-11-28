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
    right.stroke([0.01652, 0.1086, -0.10353], [-54.7789, 47.13595, 5.20365], 31)
    right.stroke([0.01761, -0.11481, 0.00132], [57.32418, 10.85122, -19.75911], 52)
    right.translate([0.08916, 0.03528, 0.03939], [-0.86465, -30.99286, -23.88], 83)
    right.translate([0.00341, 0.04098, -0.02192], [-7.81426, -11.1665, 1.6469], 82)
    right.translate([-0.12156, -0.009, 0.05228], [-26.38734, 26.87383, 17.48563], 83)
    right.open_at(2)
    right.close_at(17)

    run_together({'right': right}, 332, step=advance_frame)
