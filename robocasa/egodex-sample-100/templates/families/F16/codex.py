from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lower(0.07516, [-0.01583, -0.00844], [-3.19431, 3.68278, -2.67687], 37)
    right.lower(0.12251, [-0.02306, -0.06172], [2.78904, 37.15236, -6.31532], 38)
    right.translate([0.02461, 0.06862, -0.03202], [7.25341, 6.52398, 8.69897], 37)
    right.lift(0.18125, [-0.05058, -0.02434], [0.72484, -27.74148, -1.45491], 38)
    right.lower(0.15935, [0.07326, -0.03639], [-4.39929, -3.88907, -9.70006], 37)
    right.lift(0.10921, [-0.05921, 0.01106], [0.76864, 20.6145, 12.18116], 37)
    right.lower(0.10714, [0.05941, -0.00131], [-1.20871, -9.68857, -12.61483], 38)
    right.lift(0.15527, [-0.06424, 0.04194], [6.28555, -7.66768, 13.17867], 37)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.04962, [0.04919, 0.02058], [-8.61589, -13.66908, -14.5586], 37)
    right.lift(0.29412, [0.18521, 0.04668], [20.3852, 30.58837, 34.81025], 38)
    right.stroke([-0.01671, 0.02081, 0.07834], [-0.16066, -28.94709, -14.47895], 18)
    right.stroke([0.0181, 0.00957, -0.06028], [-2.51809, -4.35986, 6.37516], 19)
    right.lower(0.28457, [-0.18426, -0.05694], [-5.69544, 21.93695, 19.14244], 38)
    right.lower(0.09087, [-0.04216, -0.00613], [-1.37106, -6.53622, -22.78457], 37)
    right.translate([0.01004, -0.01532, 0.01402], [1.78013, 0.54643, -15.24152], 37)
    right.lift(0.31946, [0.21218, 0.10538], [-25.01705, -0.17112, 12.18754], 38)
    right.lift(0.0805, [-0.00745, -0.02719], [36.94482, -11.39916, 5.34968], 37)
    right.close_at(11)
    right.open_at(39)
    right.close_at(70)
    right.open_at(133)
    right.close_at(270)

    run_together({'right': right}, 300, step=advance_frame)
