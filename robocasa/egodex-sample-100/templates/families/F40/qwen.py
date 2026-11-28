from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.00878, -0.06037, 0.01873], [-15.64831, 11.80231, 0.57832], 82)
    left.translate([-0.05266, -0.06808, -0.00475], [36.07185, -5.4944, 0.0898], 81)
    left.stroke([0.05748, 0.06466, -0.00673], [-35.64501, 43.70525, 34.31119], 40)
    left.stroke([-0.04178, -0.03473, 0.01156], [-20.51158, -28.57386, -17.37832], 41)
    left.stroke([0.03926, 0.06441, 0.0132], [80.24313, -53.92419, -149.72621], 62)
    left.stroke([-0.01902, -0.03808, -0.02627], [-68.35068, 52.18507, 136.44534], 20)
    left.open_at(21)

    run_together({'left': left}, 327, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00237, 0.09408, 0.03038], [-77.05878, 17.8611, 34.28823], 23)
    right.translate([0.00704, 0.00385, 0.00848], [17.88307, -0.42034, -1.14774], 23)
    right.lift(0.0632, [-0.01599, -0.06416], [5.78927, -10.8185, -1.66306], 22)
    right.translate([0.00684, -0.0623, -0.03147], [-10.15493, -2.18701, -19.20789], 23)
    right.close_at(2)

    run_together({'right': right}, 92, step=advance_frame)
