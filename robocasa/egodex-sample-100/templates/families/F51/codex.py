from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.13661, 0.05882, 0.03546], [-21.72109, 14.28694, -2.39541], 26)
    right.translate([0.04052, 0.04655, 0.00682], [-16.72337, 15.63068, -2.42676], 27)
    right.turn([53.4981, 6.5817, 0.10459], [-0.0201, -0.02277, 0.03594], 26)
    right.turn([-49.69868, -14.58848, 16.82594], [0.00057, 0.03134, -0.01348], 27)
    right.turn([134.41266, -2.5993, -34.40315], [-0.05332, 0.00485, 0.03558], 26)
    right.turn([-51.18548, 6.65035, 3.72236], [0.0106, 0.0215, -0.0522], 26)
    right.turn([-19.79783, 5.20378, 16.24702], [-0.0014, 0.0167, -0.00576], 27)
    right.translate([-0.09194, -0.11527, -0.03688], [-16.88624, -15.70894, 3.80213], 26)
    right.close_at(0)

    run_together({'right': right}, 212, step=advance_frame)

def variant_2(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.09835, 0.08805, 0.00893], [-45.22412, 11.18289, -4.36474], 26)
    right.translate([0.06231, -0.01808, 0.01318], [11.16004, 3.44007, -8.96712], 26)
    right.translate([0.02758, 0.15322, -0.00774], [8.23838, -4.68756, 20.55027], 25)
    right.translate([0.00237, -0.05081, 0.01528], [-9.80599, 7.23481, -10.69511], 26)
    right.translate([-0.06617, 0.07957, 0.00164], [-15.05182, -1.26291, 22.92799], 26)
    right.translate([-0.06669, -0.1301, -0.00018], [121.97764, 27.83912, -15.65259], 25)
    right.translate([-0.00426, -0.02378, 0.01287], [1.40286, 0.31005, -3.73346], 26)
    right.translate([-0.05862, -0.08022, -0.04308], [-69.28222, -5.27473, -12.01891], 26)
    right.close_at(0)
    right.open_at(6)
    right.close_at(16)
    right.open_at(188)

    run_together({'right': right}, 207, step=advance_frame)

def variant_3(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(16)
    right.translate([0.18939, 0.0983, 0.03927], [-32.60812, 15.36885, -0.37698], 17)
    right.turn([82.29378, 9.67267, -14.13102], [-0.02426, 0.02333, 0.02935], 17)
    right.turn([-75.38277, -15.38835, 14.07196], [-0.01419, 0.03822, -0.03285], 16)
    right.translate([-0.02021, -0.08061, 0.05807], [19.51029, 16.52468, -6.49256], 16)
    right.translate([-0.01787, -0.00721, -0.01755], [-16.91903, -5.93091, 4.78864], 17)
    right.translate([-0.01704, -0.02761, -0.00874], [-0.01539, -5.47196, -2.4359], 17)
    right.translate([-0.09508, -0.02468, -0.04448], [12.22394, -8.5593, 4.67399], 16)
    right.close_at(0)

    run_together({'right': right}, 133, step=advance_frame)
