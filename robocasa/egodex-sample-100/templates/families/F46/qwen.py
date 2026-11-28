from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.0863, [0.03164, 0.04077], [-31.76945, 7.11298, 17.95381], 19)
    right.stroke([-0.00892, 0.05315, -0.00287], [-31.22904, 0.30497, 9.80164], 12)
    right.stroke([0.01165, -0.05008, 0.05854], [10.97794, -5.09015, -3.89745], 7)
    right.translate([0.04352, -0.08851, 0.07648], [-11.88569, -2.2161, -28.34023], 20)
    right.lower(0.2026, [-0.07148, 0.0753], [40.22462, -17.61607, 30.33754], 19)
    right.close_at(0)

    run_together({'right': right}, 78, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.04936, 0.0492, 0.04859], [-32.93707, -2.65238, 20.66893], 14)
    right.lift(0.09004, [0.0779, -0.00733], [-7.72312, 5.34542, -12.34735], 14)
    right.translate([0.01891, -0.04911, 0.04079], [6.2747, -13.74504, -13.54718], 13)
    right.lower(0.13086, [-0.09285, 0.01099], [28.68658, -6.42348, 14.64122], 14)
    right.close_at(0)

    run_together({'right': right}, 56, step=advance_frame)
