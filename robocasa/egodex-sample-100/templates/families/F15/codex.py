from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([42.96794, -17.39808, -9.0737], [-0.0133, -0.00846, 0.00124], 12)
    left.turn([-20.8548, -1.18582, -21.40418], [-0.02963, -0.02464, 0.00936], 12)
    left.hold(11)
    left.translate([0.01445, 0.00418, 0.00628], [11.32258, 3.29545, 2.74153], 12)
    left.close_at(15)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00875, 0.01241, 0.0131], [-12.82576, 9.68527, 6.8045], 12)
    right.turn([48.60831, 3.13754, 6.1695], [-5e-05, 0.01455, -0.00386], 12)
    right.translate([-0.00179, 0.00244, 0.00981], [-6.52502, -1.60747, 0.22031], 11)
    right.translate([0.00209, -0.00445, 0.00174], [-20.15579, -0.58486, -1.81508], 12)

    run_together({'left': left, 'right': right}, 48, step=advance_frame)

def variant_2(start):
    """Pool C using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00883, -0.00305, 0.00918], [7.12567, -0.61422, -15.65117], 10)
    left.translate([-0.00786, -0.00069, 0.01325], [-5.80743, 0.0302, -6.08192], 10)
    left.translate([0.04555, 0.04446, 0.00098], [-8.77969, -5.36146, 14.41681], 9)
    left.translate([0.00857, -0.00455, -0.01909], [8.53645, 5.65522, 17.83914], 10)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-17.94682, 2.01958, 23.34048], [-0.00215, 0.0127, 0.00131], 10)
    right.turn([32.80894, 3.65971, -2.3572], [-0.00147, 0.00283, -0.00393], 10)
    right.translate([0.00364, -0.0544, 0.03222], [2.55711, 3.28092, -15.84675], 9)
    right.translate([0.00387, 0.00264, -0.00802], [-15.65294, 10.99309, -7.97653], 10)
    right.open_at(4)

    run_together({'left': left, 'right': right}, 40, step=advance_frame)

def variant_3(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00219, 0.00178, 0.00816], [13.34991, 3.15531, -13.05867], 18)
    left.translate([-0.01892, -0.01587, 0.00115], [-17.6648, 0.11418, -12.40306], 18)
    left.translate([-0.00793, -0.00186, 0.00458], [-3.88625, 9.24778, -2.81375], 19)
    left.turn([17.3978, -5.67484, 16.30128], [0.00765, -0.00581, -0.00511], 18)
    left.close_at(22)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-72.60611, -19.48637, 7.72597], [-0.0067, 0.01599, 0.00426], 18)
    right.turn([13.28903, -20.27416, 10.85181], [-0.02825, 0.05402, 0.00134], 18)
    right.hold(19)
    right.turn([-13.96067, 20.58293, -10.23867], [0.00642, -0.00367, 0.00328], 18)
    right.close_at(0)
    right.open_at(6)
    right.close_at(31)
    right.open_at(71)

    run_together({'left': left, 'right': right}, 74, step=advance_frame)
