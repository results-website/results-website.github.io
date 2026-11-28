from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-44.59813, 31.14229, -3.33213], [0.01263, 0.03472, -0.01972], 82)
    right.translate([0.00279, 0.03581, -0.00569], [16.73223, 8.39681, 10.46788], 82)
    right.turn([-26.5433, -16.88642, 0.32328], [-0.02278, 0.0408, -0.00411], 81)
    right.translate([0.01, -0.11608, 0.01662], [28.5838, -4.54753, -4.75005], 82)
    right.close_at(11)

    run_together({'right': right}, 328, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0477, 0.12888, 0.05568], [-30.44589, 28.68493, 25.12846], 26)
    right.translate([0.03505, 0.04134, -0.01736], [-7.30191, 15.61576, -2.79517], 25)
    right.translate([-0.00475, -0.05965, 0.0088], [0.36363, 5.93135, -5.51243], 26)
    right.translate([-0.05648, -0.0443, -0.04322], [14.33818, -22.51367, 1.69066], 25)
    right.translate([-0.04527, 0.01392, 0.00063], [-10.02784, 8.16572, 7.97796], 26)
    right.translate([0.01138, 0.00286, 0.02084], [5.29078, 5.56964, -4.55624], 26)
    right.translate([0.09068, 0.08559, 0.02476], [14.63141, -2.12806, -5.03111], 25)
    right.translate([-0.08192, -0.06059, -0.04078], [-10.46708, -11.21121, -3.53829], 26)

    run_together({'right': right}, 206, step=advance_frame)
