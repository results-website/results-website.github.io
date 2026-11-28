from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00166, -0.00178, -0.00027], [12.56399, -1.86746, -10.66879], 75)
    left.turn([-27.09133, 9.72763, -3.81156], [0.00085, 0.0013, 0.00013], 75)
    left.translate([0.00023, -0.00015, 0.00019], [-2.33452, 2.1919, 12.96709], 74)
    left.translate([-0.00106, -0.00039, 0.00016], [2.83699, -0.76439, 9.35647], 75)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00019, 0.00195, -0.00156], [-5.23459, 4.17289, -10.68048], 75)
    right.translate([-0.00096, -0.00186, 0.0005], [-15.89681, 3.61351, 3.8742], 75)
    right.turn([-22.39261, 4.92427, 8.02694], [0.00088, -0.00312, 0.00162], 74)
    right.turn([15.53835, -6.76044, -19.32851], [9e-05, 0.001, -0.00183], 75)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00198, -0.00026, -0.00044], [12.89283, -4.02122, -0.78031], 37)
    left.translate([0.00091, 0.00024, -0.00032], [-1.38285, -7.02879, 5.1088], 38)
    left.translate([0.00022, -0.00022, 0.0007], [-16.61888, 6.24068, -6.29148], 37)
    left.translate([-0.00049, 0.00338, -0.00015], [-4.5837, 1.10751, -12.80743], 38)
    left.turn([26.69196, -17.06372, 13.11768], [-0.00165, -0.00294, 0.00138], 37)
    left.hold(37)
    left.translate([-0.00072, 8e-05, 0.00047], [-11.62542, 10.30464, -2.4674], 38)
    left.hold(37)
    left.close_at(9)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([7e-05, -0.00046, -0.00066], [4.47285, -1.2796, 11.19622], 37)
    right.translate([-0.0001, -0.00023, -0.00017], [-3.59428, -5.49611, -4.51389], 38)
    right.translate([-0.0005, -0.00067, 0.00011], [-1.25691, 7.32016, 3.04984], 37)
    right.translate([-6e-05, -0.00015, -0.00046], [-2.92693, -2.19108, -7.25139], 38)
    right.translate([-0.00012, 0.00021, -0.00014], [-0.24095, -0.28062, 7.65096], 37)
    right.hold(37)
    right.translate([-0.00023, -0.00058, -0.00022], [-11.63952, 2.15838, -1.53605], 38)
    right.translate([0.00037, 0.00073, 0.00039], [6.42612, -2.64718, -12.48074], 37)
    right.close_at(210)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
