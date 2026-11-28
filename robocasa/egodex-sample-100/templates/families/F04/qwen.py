from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(56)
    left.translate([-0.00042, 0.0017, -0.0006], [-3.37022, -1.73326, -5.08487], 56)
    left.translate([0.00019, -0.00088, -0.00045], [15.66495, -2.05645, 8.38613], 55)
    left.translate([-0.00017, 1e-05, 0.00025], [-8.71037, 6.07742, -2.95078], 56)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([34.28401, 16.99203, 15.04999], [-0.00802, 0.01494, 0.00961], 56)
    right.turn([-28.89792, -13.71828, 1.93706], [-5e-05, -0.00226, 0.00361], 56)
    right.translate([0.0033, -0.00728, -0.01165], [-9.53926, -9.2163, -1.07868], 55)
    right.translate([0.00922, -0.01444, -0.00065], [-4.99667, -10.83789, -8.29282], 56)

    run_together({'left': left, 'right': right}, 224, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(13)
    left.hold(14)
    left.hold(13)
    left.hold(14)
    left.lift(0.0238, [-0.00194, -0.00833], [4.99339, -10.74368, 1.19785], 13)
    left.translate([-0.00162, -0.0105, 0.00267], [6.90053, -3.84313, -1.84826], 13)
    left.translate([0.00804, 0.02859, 0.01052], [-16.26862, 5.17331, 4.41679], 14)
    left.lower(0.04808, [0.01108, 0.02387], [-9.81665, 12.51679, 6.96446], 13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00782, 0.00404, 0.01624], [-6.2549, 15.5378, 7.69564], 13)
    right.lift(0.02319, [0.00747, 0.0124], [-0.4026, -12.91369, 9.92829], 14)
    right.turn([-20.02226, -15.40024, -4.10105], [-0.04278, -0.01165, -0.04442], 13)
    right.translate([-0.00032, -0.00037, 0.00121], [-7.68544, 4.86743, 3.89594], 14)
    right.translate([1e-05, 0.00107, -0.00047], [7.81991, -8.48904, 12.2056], 13)
    right.translate([-0.00369, 0.01478, -0.00582], [-10.81735, -14.17834, 13.11267], 13)
    right.translate([-0.0005, 0.00036, 0.00034], [-1.57197, 15.25966, -2.10187], 14)
    right.hold(13)
    right.close_at(29)

    run_together({'left': left, 'right': right}, 108, step=advance_frame)
