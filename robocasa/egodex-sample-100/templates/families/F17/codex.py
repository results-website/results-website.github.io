from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00047, -0.0007, -0.0014], [-4.05194, 7.99187, -2.84757], 37)
    left.turn([102.64914, -91.83193, 28.53806], [0.00888, 0.01586, 0.04391], 38)
    left.turn([23.4086, -25.6594, 27.20963], [-0.01172, -0.01234, -0.01246], 37)
    left.translate([-0.01197, 0.00646, 0.0033], [16.48007, 1.84704, -16.90918], 38)
    left.hold(37)
    left.translate([-0.00859, -0.00535, 0.00801], [1.63476, 0.85388, 4.70349], 37)
    left.turn([3.35889, -24.04106, 13.29987], [-0.01958, 0.01966, 0.03164], 38)
    left.turn([-114.66686, 87.18919, -37.787], [0.00999, -0.01866, -0.04323], 37)
    left.open_at(13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01594, 0.0292, 0.02207], [-9.42913, 5.8601, 3.20783], 37)
    right.turn([24.81832, -15.94437, 10.07934], [-0.03077, -0.00029, -0.03905], 38)
    right.lower(0.0314, [-0.01468, -0.02428], [-1.42494, -5.3983, -10.29705], 37)
    right.translate([-0.00235, -0.01236, 0.01091], [5.68742, 15.50877, 6.80558], 38)
    right.lift(0.0408, [0.00145, 0.02012], [-4.30881, 4.86167, 14.22797], 37)
    right.lift(0.02282, [-0.01879, 0.00371], [-7.88631, 4.47553, -5.55557], 37)
    right.translate([-0.02334, 0.01591, 5e-05], [9.17206, -8.31247, 5.34016], 38)
    right.translate([0.0128, -0.03966, -0.02098], [-2.92176, -0.239, -6.90137], 37)
    right.close_at(13)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool C using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(75)
    left.hold(75)
    left.hold(74)
    left.hold(75)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.04474, -0.05107, -0.01174], [3.00798, -4.90958, 20.40471], 9)
    right.stroke([-0.0424, 0.04925, 0.01304], [-7.45041, 3.02936, -19.60048], 66)
    right.stroke([0.04501, -0.05064, -0.01287], [6.38187, -3.69546, 22.38936], 9)
    right.stroke([-0.04063, 0.04762, 0.01677], [-8.27857, 3.20226, -16.6188], 66)
    right.stroke([0.0407, -0.04669, -0.01278], [8.11794, -1.24267, 16.40572], 56)
    right.stroke([-0.04791, 0.05246, 0.00737], [-6.57027, -0.35334, -20.33278], 18)
    right.translate([0.05337, -0.05701, -0.015], [3.48032, -4.56648, 24.87823], 75)
    right.close_at(11)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(23)
    left.hold(23)
    left.translate([-0.07249, 0.0674, 0.08213], [16.68485, -10.70226, 1.21059], 24)
    left.translate([-0.15313, 0.12009, -0.03633], [30.08836, 30.19256, -5.7462], 23)
    left.close_at(8)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(23)
    right.translate([0.01947, -0.02509, -0.00154], [12.80228, 0.49554, 8.89445], 23)
    right.translate([-0.00762, -0.05571, -0.03686], [8.33607, 5.78238, -14.31455], 24)
    right.translate([-0.13299, -0.04853, -0.00691], [72.71827, 4.18262, 4.36799], 23)
    right.close_at(39)
    right.open_at(82)
    right.close_at(87)

    run_together({'left': left, 'right': right}, 94, step=advance_frame)
