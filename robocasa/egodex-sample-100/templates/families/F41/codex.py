from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABC using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([23.01438, -18.56429, -24.76923], [-0.01106, -0.00828, 0.00127], 52)
    left.translate([-0.00304, -0.00364, 0.00392], [-8.69241, 1.60829, -1.7975], 52)
    left.hold(52)
    left.turn([10.54923, 13.5532, 19.88399], [-0.00302, 0.00149, -0.00059], 52)
    left.open_at(5)
    left.close_at(67)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([12.03268, 15.37974, 17.55042], [-0.02073, 0.03111, 0.02313], 52)
    right.translate([-0.00919, 0.01403, 0.00548], [9.77461, 8.06934, -0.23245], 52)
    right.translate([0.00671, -0.00183, -0.01871], [7.02128, 2.02372, 0.54439], 52)
    right.turn([-20.15654, -15.85423, -17.59136], [0.01706, -0.03412, -0.00693], 52)
    right.close_at(7)

    run_together({'left': left, 'right': right}, 209, step=advance_frame)

def variant_2(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.09505, -0.01147, 0.07267], [23.66348, 10.10442, -14.01319], 18)
    left.stroke([0.03611, -0.01123, -0.07947], [-33.17569, 8.97788, -8.80446], 55)
    left.turn([-5.00459, -17.28176, 16.06078], [-0.02012, -0.00903, 0.00728], 73)
    left.turn([-20.44472, 32.58072, -15.40398], [0.00526, 0.00363, -0.00393], 72)
    left.turn([40.48505, -16.48184, 4.74863], [0.00718, 0.00895, 0.01011], 73)
    left.open_at(3)
    left.close_at(127)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.03402, -0.01516, 0.06381], [-45.21992, -14.6913, 14.56948], 18)
    right.stroke([-0.02281, 0.01788, -0.04999], [57.4147, 24.44851, -3.41387], 55)
    right.translate([0.00135, 0.00248, -0.00764], [4.0968, 0.16127, 11.74277], 73)
    right.turn([1.10315, 57.10106, 7.43886], [0.00464, -0.0096, 0.04188], 72)
    right.turn([-24.02314, -55.54325, -11.6512], [0.00725, -0.00064, -0.04317], 73)
    right.close_at(0)
    right.open_at(105)
    right.close_at(113)

    run_together({'left': left, 'right': right}, 292, step=advance_frame)
