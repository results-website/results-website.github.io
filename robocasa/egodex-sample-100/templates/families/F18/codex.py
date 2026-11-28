from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.064, -0.09952, 0.01951], [-40.03611, 23.95592, -23.81231], 176)
    left.stroke([0.0314, 0.03608, -0.00454], [49.94671, -26.08898, 10.93256], 177)
    left.translate([0.00602, 0.0139, 0.01518], [2.45401, -5.3109, -6.14591], 352)
    left.translate([0.02279, -0.10434, -0.01257], [-27.94336, -1.81443, -14.12302], 353)
    left.translate([0.0324, -0.02125, 0.00628], [16.32625, 3.43489, -5.28209], 352)
    left.translate([-0.02977, 0.00626, -0.00819], [-9.38062, -2.77242, 10.83357], 353)
    left.stroke([-0.00746, 0.00082, 0.08148], [44.75559, 15.43574, -15.8945], 88)
    left.stroke([0.01363, 0.01873, -0.03908], [-35.53593, -2.01389, 17.2998], 265)
    left.stroke([0.00553, -0.03887, 0.00505], [22.42763, -17.49576, -5.84021], 176)
    left.stroke([0.0029, 0.08492, -0.03963], [-4.59217, -1.83215, 8.89963], 176)
    left.turn([-13.92357, -0.85342, 23.14755], [0.02306, 0.03839, -0.0233], 353)
    left.close_at(11)
    left.open_at(56)
    left.close_at(68)
    left.open_at(116)
    left.close_at(135)
    left.open_at(336)
    left.close_at(449)
    left.open_at(705)
    left.close_at(719)
    left.open_at(968)
    left.close_at(1007)
    left.open_at(2375)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.09788, [0.01561, 0.02872], [-21.46878, 37.87992, 7.58585], 353)
    right.lower(0.07556, [0.06605, 0.04526], [22.73504, -11.34201, 10.11248], 352)
    right.translate([-0.1537, -0.10713, 0.04517], [-21.44191, -0.12066, -10.04], 353)
    right.translate([0.0862, 0.00455, -0.05529], [20.61379, -17.15763, -5.74281], 352)
    right.stroke([-0.03294, -0.03821, 0.03351], [-2.98745, 9.45485, 4.77141], 265)
    right.stroke([0.01881, 0.03236, -0.04155], [8.73232, -3.65928, -21.04846], 88)
    right.translate([0.00796, -0.00433, 0.00904], [-3.3481, 1.29002, 3.18098], 353)
    right.translate([-0.0908, 0.06846, 0.07185], [-38.88677, 2.06011, 41.81391], 352)
    right.translate([0.02755, -0.11277, -0.07877], [40.41353, -16.29289, -53.26945], 353)
    right.close_at(14)
    right.open_at(37)
    right.close_at(76)
    right.open_at(175)
    right.close_at(181)
    right.open_at(982)
    right.close_at(1007)
    right.open_at(2133)
    right.close_at(2138)
    right.open_at(2683)
    right.close_at(2714)

    run_together({'left': left, 'right': right}, 2822, step=advance_frame)

def variant_2(start):
    """Pool B using 2 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([-34.93775, -5.26018, -31.7557], [-0.01212, -0.02876, 0.0002], 22)
    left.turn([35.28263, 7.17302, 34.8747], [0.01285, 0.04163, 0.00243], 22)
    left.open_at(0)

    run_together({'left': left}, 45, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.14003, -0.06335, 0.07924], [34.7588, -22.24929, -6.14521], 91)
    left.stroke([-0.04541, -0.0476, 0.01591], [4.03311, 0.47794, -0.32187], 22)
    left.stroke([0.10498, 0.00555, -0.07701], [-44.35711, 18.45794, 20.5393], 68)
    left.translate([-0.07117, 0.06402, 0.05492], [35.09417, -13.64452, -21.00827], 91)
    left.translate([0.04483, -0.05723, -0.05072], [-28.29109, 9.14884, 40.43748], 90)
    left.stroke([-0.05351, 0.03073, 0.06354], [32.18863, -3.30784, -39.70358], 46)
    left.stroke([0.06179, 0.0023, -0.06241], [-38.21526, 11.06443, 38.65448], 45)
    left.translate([-0.0095, -0.01775, 0.00811], [10.40695, -0.65894, 5.55373], 91)
    left.stroke([-0.09456, -0.01636, 0.04686], [28.0744, -11.52804, -31.83131], 45)
    left.stroke([0.08013, 0.02731, -0.03542], [-21.83825, 6.58276, 37.76001], 45)
    left.translate([-0.11142, 0.08073, -0.03789], [28.4033, -1.44173, -4.85372], 91)
    left.close_at(0)
    left.open_at(11)
    left.close_at(96)
    left.open_at(698)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.08289, 0.13217, 0.07443], [-36.47704, -24.04753, 42.8078], 68)
    right.stroke([0.06389, -0.16393, -0.00995], [-7.7245, 30.46595, -21.7557], 23)
    right.translate([0.08653, 0.02232, -0.05631], [41.08749, 4.06527, -8.76254], 90)
    right.translate([-0.08897, -0.00984, 0.05025], [-19.16899, 11.03264, 8.54254], 91)
    right.translate([0.06329, 0.01988, -0.05023], [14.22318, -15.10998, -17.72689], 90)
    right.translate([-0.07965, -0.03264, 0.05049], [-14.12682, 2.23689, 4.81116], 91)
    right.translate([0.06762, 0.03621, -0.04168], [12.36065, -0.70553, -14.45887], 91)
    right.stroke([-0.12587, 0.00584, 0.06394], [-28.17044, 16.49568, 16.23903], 45)
    right.stroke([0.11138, -0.02945, -0.06788], [32.36275, -15.71671, -12.45553], 45)
    right.translate([-0.09139, -0.05309, -0.01712], [-1.6234, -16.64265, -7.41154], 91)
    right.open_at(11)
    right.close_at(108)
    right.open_at(366)
    right.close_at(372)
    right.open_at(674)

    run_together({'left': left, 'right': right}, 726, step=advance_frame)

def variant_4(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.00695, -0.07743, 0.00683], [-38.83466, -9.73577, -24.59167], 98)
    right.stroke([0.01112, 0.1553, -0.00715], [51.66356, 11.65281, 24.78267], 296)
    right.translate([0.0214, -0.10057, 0.04497], [-80.89767, -4.58583, -12.30357], 393)
    right.translate([-0.00544, 0.09278, -0.04132], [34.81874, -7.57626, 14.60123], 393)
    right.translate([0.01236, -0.05963, 0.0267], [2.2202, -1.37058, -15.26687], 394)
    right.stroke([0.00749, -0.04483, 0.02995], [-34.41974, 25.49211, -1.22676], 197)
    right.stroke([0.01317, 0.07707, -0.03104], [22.66855, -14.28808, 4.90395], 197)
    right.stroke([-0.0137, -0.13245, 0.03143], [-16.17465, 22.25807, -24.5453], 98)
    right.stroke([0.01994, 0.10983, -0.05283], [21.25852, -28.65601, 19.46864], 295)
    right.stroke([-0.00793, -0.06953, 0.0675], [-24.33268, 29.48593, 2.73107], 196)
    right.stroke([0.03193, 0.05616, -0.06417], [17.26186, -31.43383, -11.31239], 197)
    right.stroke([-0.12552, -0.12042, 0.01827], [-16.11005, 8.96843, 21.19474], 197)
    right.stroke([0.0406, 0.07889, -0.02923], [46.63655, -13.8003, -9.12009], 197)
    right.close_at(0)
    right.open_at(25)
    right.close_at(116)
    right.open_at(639)
    right.close_at(645)
    right.open_at(894)
    right.close_at(903)

    run_together({'right': right}, 3149, step=advance_frame)
