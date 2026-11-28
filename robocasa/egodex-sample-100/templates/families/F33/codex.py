from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00572, 0.06942, 0.01227], [-12.47824, -7.10751, 18.62447], 16)
    right.translate([0.06164, 0.08919, 0.02115], [-18.08497, 10.42014, -1.94464], 16)
    right.translate([0.00858, 0.01015, -0.0073], [-15.90252, -6.17348, -4.45088], 16)
    right.turn([47.96019, 3.79019, -1.91063], [0.0072, -0.04621, 0.0477], 16)
    right.lower(0.04251, [0.01351, 0.01801], [-12.42256, 9.69345, 6.27939], 17)
    right.translate([0.02201, 0.0627, -0.01659], [-12.29352, -6.66347, 0.39532], 16)
    right.translate([-0.06454, -0.1176, -0.01255], [2.45322, -9.00859, 7.06286], 16)
    right.translate([-0.0246, -0.05366, -0.00525], [9.92653, 14.59264, -15.42375], 16)
    right.close_at(0)

    run_together({'right': right}, 130, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.08416, -0.11889, 0.00306], [20.21083, -35.72364, 26.39256], 38)
    left.hold(37)
    left.hold(37)
    left.hold(38)
    left.hold(38)
    left.hold(37)
    left.translate([-0.00217, 0.00168, 0.0029], [13.41923, -11.53831, -4.21381], 37)
    left.translate([-0.08819, 0.08246, -0.00016], [-17.19753, 38.50716, -21.46758], 38)
    left.close_at(0)
    left.open_at(21)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.16994, 0.11087, 0.04235], [-66.57048, -30.40261, -0.44811], 38)
    right.turn([40.10841, 7.5098, 9.07657], [-0.01193, 0.02991, -0.02394], 37)
    right.translate([-0.00632, 0.00567, 0.00238], [-7.84799, -4.18051, -2.4866], 37)
    right.translate([-0.09093, -0.04342, 0.0163], [-44.69907, -7.52938, 12.35974], 38)
    right.translate([0.071, -0.07445, 0.00775], [40.2791, 15.68888, -20.15849], 38)
    right.hold(37)
    right.translate([0.00063, -0.00259, -0.00564], [4.88596, 8.9705, -1.21093], 37)
    right.translate([-0.14194, -0.0143, -0.0441], [22.56521, 4.4517, 2.97817], 38)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 301, step=advance_frame)

def variant_3(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.01466, -0.08947, -0.00417], [26.89537, -20.82924, -4.06714], 43)
    left.hold(43)
    left.hold(42)
    left.translate([-0.02545, 0.07196, 0.00172], [-29.05516, 27.97733, -3.8771], 43)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0897, 0.08145, 0.03897], [-10.47908, 22.45634, 19.93475], 43)
    right.turn([27.55773, -43.44936, -8.06538], [-0.0397, 0.02834, 0.00916], 43)
    right.turn([-34.48311, 11.53855, -4.99991], [0.01766, -0.01555, -0.02728], 42)
    right.translate([-0.0645, -0.09065, -0.01644], [21.15948, 15.55666, -6.71295], 43)

    run_together({'left': left, 'right': right}, 172, step=advance_frame)
