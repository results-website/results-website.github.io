from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.04025, -0.06554, 0.00838], [4.85644, -4.22346, -25.08874], 66)
    left.stroke([0.04801, 0.01425, -0.00435], [-0.42613, -4.14107, 16.68035], 22)
    left.stroke([-0.03514, 0.01735, 0.00188], [-5.41872, 1.79693, -12.19421], 78)
    left.stroke([0.03658, -0.01818, -0.00083], [9.93944, -1.92604, 13.75674], 11)
    left.stroke([-0.05195, 0.02882, 0.00229], [-1.83553, 2.53051, -9.29355], 78)
    left.stroke([0.03909, -0.0298, 0.0008], [-5.15544, 11.72228, 3.2454], 11)
    left.translate([-0.0188, 0.07861, -0.00939], [-9.80672, -11.11219, 1.47764], 88)
    left.close_at(12)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.03802, 0.09008, 0.01988], [-6.60417, 15.31253, 20.15116], 33)
    right.stroke([0.01267, -0.03444, 0.01823], [5.9024, 1.77739, -5.44466], 55)
    right.stroke([-0.06162, -0.0045, -0.02404], [-12.7304, 1.203, 21.01835], 33)
    right.stroke([0.0444, 0.01383, -0.0015], [-1.82467, -5.32896, -5.41551], 56)
    right.stroke([-0.07498, -0.0155, 0.00412], [2.22361, 0.88087, 4.07681], 22)
    right.stroke([0.0662, 0.00624, -0.00423], [-8.54678, -1.92406, -0.82108], 67)
    right.translate([-0.05578, -0.05512, -0.00605], [19.08067, -11.02748, -16.51515], 88)
    right.open_at(4)
    right.close_at(18)

    run_together({'left': left, 'right': right}, 355, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.01254, -0.09081, 0.00381], [9.35108, -1.88465, -10.99942], 49)
    left.stroke([-0.0129, 0.04445, 0.00459], [-6.66109, -3.04117, 2.54078], 49)
    left.translate([0.00853, -0.03835, 0.00066], [-4.16582, 8.93049, 2.88029], 98)
    left.translate([-0.0281, 0.03447, 0.00348], [20.21995, -6.5947, -7.38432], 99)
    left.turn([-24.65465, 4.542, 7.99236], [0.03008, 0.03035, -0.01178], 98)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.01364, 0.11598, 0.01347], [-18.15891, 8.43184, 5.8064], 24)
    right.stroke([0.01892, -0.02795, 0.02687], [22.85511, -0.31234, 4.39881], 74)
    right.turn([-8.07486, 18.2899, 16.12164], [0.00229, -0.05223, 0.0215], 98)
    right.lower(0.04844, [-0.01956, 0.03252], [-5.52637, -17.61041, -12.86494], 99)
    right.translate([-0.002, -0.04044, -0.00694], [9.37372, -4.14224, 4.61964], 98)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 394, step=advance_frame)
