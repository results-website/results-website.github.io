from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.02306, -0.07284, -0.01422], [25.25378, -9.23439, -2.16281], 28)
    right.stroke([-0.00048, 0.0848, 0.05125], [-3.74916, 12.7334, 17.10033], 47)
    right.turn([31.96772, 6.99583, -10.40782], [0.01004, -0.01218, 0.02476], 75)
    right.stroke([0.0494, -0.03258, 0.0904], [-14.18359, -0.30534, 2.50773], 65)
    right.stroke([-0.01434, 0.00621, -0.03229], [1.75531, 1.82106, 0.133], 9)
    right.lower(0.11815, [-0.05318, -0.04373], [-24.24748, -15.33571, -7.51774], 75)
    right.close_at(4)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.00904, 0.12046, 0.04429], [-12.49, 28.47636, 15.25666], 30)
    right.stroke([0.01602, -0.05521, 0.02549], [75.14663, -7.59741, -14.85322], 29)
    right.translate([-0.00983, -0.0103, 0.01602], [10.62398, 0.90837, 7.97137], 59)
    right.turn([-62.44816, -4.59086, -4.59656], [-0.02051, 0.04712, 0.02344], 58)
    right.lower(0.0487, [0.01008, -0.02698], [19.03406, -7.46316, 2.24291], 59)
    right.close_at(8)
    right.open_at(21)

    run_together({'right': right}, 236, step=advance_frame)
