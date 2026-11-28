from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.00166, 0.06252, -0.05381], [12.46332, -4.11256, 19.59288], 38)
    left.stroke([0.03051, -0.0175, 0.04306], [-1.36164, 0.37728, -3.08856], 37)
    left.stroke([0.0601, -0.143, -0.03232], [-11.42789, -15.3498, -10.62948], 28)
    left.stroke([-0.0931, 0.15091, -0.01209], [5.9988, 3.27188, 4.61252], 47)
    left.stroke([0.0267, 0.048, 0.07413], [1.39938, 0.14279, 27.14457], 65)
    left.stroke([0.02074, -0.06468, -0.03187], [10.80897, 1.52478, -9.9224], 9)
    left.turn([17.53151, 10.97704, -20.12192], [-0.03029, -0.03093, -0.02512], 75)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.02342, -0.00656, 0.00247], [-13.82865, -6.26061, -9.49389], 75)
    right.stroke([-0.02676, -0.04438, 0.02252], [11.95447, -10.09736, -5.70145], 19)
    right.stroke([0.01826, 0.04884, -0.02443], [-13.19934, 8.14659, 2.24131], 56)
    right.turn([33.2857, 7.49824, 2.20959], [-0.00022, -0.04614, 0.0009], 74)
    right.hold(75)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.01449, -0.14386, -0.01839], [-19.05034, 0.57066, -24.33611], 47)
    right.stroke([-0.08518, 0.26453, 0.01096], [29.27217, 6.60494, 49.0209], 28)
    right.stroke([0.11309, -0.17664, -1e-05], [-9.08523, -1.9508, -42.91811], 47)
    right.stroke([-0.12479, 0.13929, -9e-05], [6.49719, 2.43135, 40.92116], 28)
    right.stroke([0.10015, -0.1732, -0.00674], [-11.56264, 3.16674, -31.96389], 37)
    right.stroke([0.03206, 0.10958, 0.02716], [-20.85308, -18.6607, 20.61945], 37)
    right.stroke([-0.04648, -0.11305, -0.02542], [10.95443, 20.87902, -11.54549], 28)
    right.stroke([0.0671, 0.07094, 0.00268], [-13.35174, -8.57069, 6.73708], 47)
    right.close_at(48)

    run_together({'right': right}, 300, step=advance_frame)
