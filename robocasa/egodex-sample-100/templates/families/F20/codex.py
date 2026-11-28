from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([-23.44404, 49.63849, 10.72014], [0.02601, 0.01752, -0.0517], 22)
    left.translate([0.00021, -0.00054, -0.00221], [-2.55977, -7.18419, -5.95004], 22)
    left.translate([-0.00494, -0.00639, 0.00985], [8.16674, -5.50172, -1.8447], 22)
    left.hold(22)
    left.hold(23)
    left.turn([54.78914, -20.8373, -22.50719], [-0.01349, 0.0035, 0.02841], 22)
    left.hold(22)
    left.translate([0.00249, 0.00453, -0.00566], [-8.1634, -0.0711, -3.69473], 22)
    left.close_at(0)
    left.open_at(118)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.07412, [0.01326, 0.02021], [33.14892, -54.12255, -3.90917], 22)
    right.translate([0.10255, 0.06108, 0.02659], [16.6463, 36.95904, 18.02363], 22)
    right.turn([41.45811, 13.12303, -1.35424], [-0.00462, 0.07067, -0.02115], 22)
    right.translate([-0.00019, 0.00312, 0.0004], [6.85677, -0.67956, -6.90492], 22)
    right.lift(0.02827, [-0.02423, -0.01713], [10.03504, -9.11274, -5.08469], 23)
    right.translate([-0.08578, -0.05514, 0.01371], [-19.66818, -9.51954, 3.00287], 22)
    right.turn([-19.95121, -14.35569, -6.35644], [-0.02111, 0.0114, 0.02393], 22)
    right.lower(0.15346, [0.02011, -0.0849], [-51.34597, -10.41701, -17.50707], 22)
    right.open_at(0)
    right.close_at(145)

    run_together({'left': left, 'right': right}, 178, step=advance_frame)

def variant_2(start):
    """Pool BD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.03815, -0.04334, -0.00092], [-4.52696, 9.48278, -17.3673], 28)
    left.translate([0.00363, -0.00548, 0.00274], [-9.56787, -9.6811, -0.02302], 28)
    left.lift(0.03422, [-0.00848, -0.01913], [1.51463, -1.86344, 0.97288], 28)
    left.hold(28)
    left.translate([0.06072, 0.04742, -0.04037], [-7.00187, 15.50039, 18.32456], 29)
    left.lift(0.07618, [0.0269, -0.04842], [6.21841, -10.49215, -13.91418], 28)
    left.translate([-0.00298, 0.00053, -0.00384], [-0.10514, -1.14656, -11.72038], 28)
    left.translate([-0.02287, 0.08908, -0.06151], [2.93517, 17.53728, 31.94265], 28)
    left.close_at(0)
    left.open_at(13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.21303, [0.02378, -0.03645], [-27.60236, 17.17576, 7.49025], 28)
    right.stroke([0.01632, 0.0996, 0.09507], [-32.84357, 26.73976, 19.51974], 7)
    right.stroke([0.02444, -0.05214, -0.09871], [12.20673, 15.34829, 1.69083], 21)
    right.lower(0.07308, [-0.02615, 0.02598], [34.80047, -7.85351, -11.8894], 28)
    right.lower(0.04531, [0.00228, -0.00301], [8.84601, -8.29205, -5.38077], 28)
    right.translate([-0.00344, -0.01735, 0.01767], [0.08856, -6.93132, -2.78026], 29)
    right.lift(0.14558, [0.04318, 0.00344], [-20.26582, -7.87134, 6.34988], 28)
    right.stroke([-0.01253, 0.01799, 0.03971], [-17.90602, -6.09582, 5.20868], 14)
    right.stroke([-0.01432, -0.02503, -0.04627], [18.36726, -1.16625, -9.85796], 14)
    right.lower(0.18131, [-0.00666, -0.06978], [5.47158, 3.09722, -45.45311], 28)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 226, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([3.41489, 1.61856, 39.78815], [-0.02387, 0.03236, -0.00576], 10)
    left.translate([0.09793, 0.00792, -0.00187], [-2.39379, -4.29512, -3.90784], 10)
    left.lift(0.0891, [0.03306, -0.01656], [29.01257, -8.27112, -7.37363], 10)
    left.translate([0.01881, -0.03032, 0.02539], [17.07358, -0.3116, -1.95526], 10)
    left.translate([0.00726, -0.00164, 0.00122], [17.52902, -6.95305, -3.70773], 11)
    left.turn([-35.63234, 4.40193, 6.14218], [-0.02453, 0.02803, -0.01344], 10)
    left.lower(0.09125, [-0.07726, 0.04257], [-33.62066, 15.0243, -2.69751], 10)
    left.translate([-0.10609, -0.00665, 0.00158], [14.2727, 10.51031, 5.15776], 10)
    left.close_at(0)
    left.open_at(10)

    run_together({'left': left}, 82, step=advance_frame)
