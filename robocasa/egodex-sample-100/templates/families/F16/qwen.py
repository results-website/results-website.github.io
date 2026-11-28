from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lower(0.19767, [-0.03889, -0.07017], [-0.95929, 41.06441, -7.793], 75)
    right.stroke([0.02461, 0.06862, -0.03202], [7.25341, 6.52398, 8.69897], 38)
    right.stroke([-0.05058, -0.02434, 0.18125], [0.72484, -27.74148, -1.45491], 37)
    right.stroke([0.0755, -0.03434, -0.17026], [-3.25076, 6.51335, -12.63055], 28)
    right.stroke([-0.06146, 0.00902, 0.12012], [0.3545, 10.28802, 15.63288], 46)
    right.stroke([0.05941, -0.00131, -0.10714], [-1.20871, -9.68857, -12.61483], 38)
    right.stroke([-0.06424, 0.04194, 0.15527], [6.28555, -7.66768, 13.17867], 37)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.34374, [0.2344, 0.06726], [12.01522, 16.94136, 20.0874], 75)
    right.stroke([0.00139, 0.03038, 0.01806], [-0.45023, -33.49772, -7.62652], 38)
    right.stroke([-0.18426, -0.05694, -0.28457], [-5.69544, 21.93695, 19.14244], 37)
    right.lower(0.07685, [-0.03211, -0.02145], [-0.59141, -5.46963, -38.09645], 74)
    right.lift(0.39996, [0.20472, 0.0782], [10.73078, -16.07848, 14.09946], 75)
    right.close_at(11)
    right.open_at(39)
    right.close_at(70)
    right.open_at(133)
    right.close_at(270)

    run_together({'right': right}, 300, step=advance_frame)
