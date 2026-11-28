from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(75)
    left.turn([-32.33165, 5.77551, -17.60266], [0.0029, 0.00338, -0.00212], 75)
    left.turn([19.07135, 2.60045, 15.67921], [0.00078, 0.00046, 0.00142], 74)
    left.translate([-0.00508, -0.00503, -0.00105], [11.51192, -6.01913, -1.54086], 75)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([22.78146, 14.10264, 4.38163], [0.00665, -0.00526, -0.00101], 75)
    right.turn([18.46973, 21.82214, 14.99725], [-0.00908, 0.01176, 0.00388], 75)
    right.translate([-0.00078, 0.00412, 0.001], [-19.85003, -12.17575, -1.15023], 74)
    right.stroke([0.2229, 0.10887, 0.04566], [-50.80904, -12.90027, -8.69263], 28)
    right.stroke([-0.20214, -0.21893, 0.01731], [-18.55743, -8.74776, -15.6512], 47)
    right.close_at(21)
    right.open_at(138)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00522, 0.02103, -0.0094], [-0.75183, -3.0165, -1.47387], 37)
    right.turn([-25.83301, -19.57915, 8.48938], [-0.02913, 0.05278, -0.02461], 38)
    right.translate([0.12815, -0.04205, -0.00581], [-16.88052, 15.42358, -27.37789], 37)
    right.translate([-0.10676, -0.02129, 0.02886], [44.92525, -11.76638, 18.01246], 38)
    right.turn([-24.68209, -23.38132, 1.60115], [0.00256, -0.00157, -0.00772], 37)
    right.lift(0.03487, [-0.0048, 0.01724], [-12.62204, 1.68974, -2.66745], 37)
    right.turn([47.18193, 37.24511, 0.4929], [0.02663, -0.01489, -0.04916], 38)
    right.turn([-38.02771, -57.44822, -7.34437], [-0.02524, 0.0229, 0.0224], 37)
    right.close_at(0)
    right.open_at(87)
    right.close_at(137)

    run_together({'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool C using 2 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.00396, -0.00094, -0.0005], [12.93003, -0.36285, -15.56903], 150)
    left.turn([-37.01166, -16.17279, 15.97747], [0.00247, 0.0014, 0.0], 149)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00219, 0.00711, 0.00075], [-10.73604, -14.0089, -15.63032], 150)
    right.turn([-17.28787, 8.54178, 36.11595], [0.00141, 0.00119, -0.00136], 149)
    right.open_at(0)
    right.close_at(45)
    right.open_at(69)
    right.close_at(121)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_4(start):
    """Pool D using 2 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([16.67305, 4.61415, -16.77695], [-0.00084, -0.00349, 0.00066], 150)
    right.translate([-0.00039, 0.00299, 0.00294], [-13.99315, -4.0608, 16.62991], 149)
    right.close_at(17)

    run_together({'right': right}, 300, step=advance_frame)
