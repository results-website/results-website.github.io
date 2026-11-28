from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.01066, -0.0348, -0.02166], [-1.2435, -18.23714, 9.22115], 74)
    left.turn([16.65803, -26.13321, -5.94857], [-0.00804, -0.00051, -0.01336], 74)
    left.translate([0.00094, -0.0022, -0.00155], [-7.63036, 9.41833, 3.00589], 75)
    left.turn([4.3237, 23.00506, 6.06215], [0.00634, 0.01066, 0.00186], 74)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00205, 0.01969, -0.00742], [-9.67836, -6.5045, 7.46738], 74)
    right.translate([-0.00333, 0.00898, -0.00431], [-12.73506, 9.37174, 6.0856], 74)
    right.translate([-0.00085, -0.00187, 0.00601], [18.18771, -5.40249, 6.73596], 75)
    right.turn([14.44114, 4.16389, -29.30433], [0.00388, -0.0272, 0.00502], 74)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 298, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.10252, -0.05236, -0.04942], [9.53694, 30.11348, -55.2743], 88)
    left.turn([6.98982, 11.36899, 40.59406], [0.00855, 0.03928, -0.01581], 88)
    left.turn([20.70022, -11.82749, -33.69322], [0.0094, -0.04561, -0.02716], 87)
    left.translate([-0.0041, 0.06261, 0.00552], [-5.70087, 6.00365, 15.26186], 88)
    left.close_at(1)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.1544, 0.12723, 0.14182], [5.08341, 40.00128, 62.74079], 88)
    right.translate([0.00745, -0.0515, -0.01037], [5.31231, 1.76289, -18.84586], 88)
    right.translate([0.01436, 0.03124, -0.02426], [-6.52094, 1.89772, 22.31444], 87)
    right.turn([-3.01519, -14.23118, -43.73427], [0.00928, -0.04817, -0.0171], 88)
    right.close_at(0)

    run_together({'left': left, 'right': right}, 352, step=advance_frame)
