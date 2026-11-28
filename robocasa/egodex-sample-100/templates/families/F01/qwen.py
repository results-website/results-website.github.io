from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.05356, -0.00544, -0.00991], [-7.71566, 11.91281, 5.09532], 92)
    left.translate([-0.01163, 0.00643, 0.00808], [18.07721, -3.5322, -11.34863], 91)
    left.turn([-35.30105, 50.38632, 9.10616], [-0.02418, -0.03268, -0.00023], 91)
    left.turn([39.64526, -53.85682, 2.7796], [0.0207, 0.00929, -0.00816], 92)
    left.close_at(297)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.0067, 0.00504, 0.00264], [13.45931, 2.86621, -13.94597], 92)
    right.turn([-22.69091, -1.17361, 14.89508], [-0.00308, -0.00904, 0.01128], 91)
    right.turn([27.92581, 6.23858, 2.59325], [-0.00079, -0.00385, -0.00126], 91)
    right.translate([0.00609, -0.00197, -0.009], [-15.8269, 6.74076, -13.19736], 92)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 367, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00414, -0.0099, -0.00292], [-9.57123, 3.24933, 5.07957], 75)
    left.translate([-0.00718, -0.01398, 0.00049], [1.90298, -2.26738, -7.01983], 75)
    left.translate([0.00021, 0.00712, 0.00083], [-0.0605, 7.39186, -0.31764], 74)
    left.translate([0.00411, 0.01104, 0.00104], [-0.10217, -2.16785, -12.05693], 75)
    left.open_at(1)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00401, 0.01925, -0.00409], [2.68397, 12.1368, 13.67723], 75)
    right.turn([-27.91813, -30.92241, -14.98244], [-0.00202, 0.01531, -0.00731], 75)
    right.turn([38.28862, 40.306, 14.01039], [-0.00163, -0.00559, 0.00252], 74)
    right.turn([-23.43702, -16.95743, 12.52394], [0.00403, -0.02052, 0.00091], 75)
    right.close_at(152)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)
