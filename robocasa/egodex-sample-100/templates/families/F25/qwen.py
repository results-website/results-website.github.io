from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([20.41781, 53.78544, 22.09788], [-0.00247, -0.03042, -0.01206], 498)
    right.translate([0.0021, -0.00455, 0.00073], [-4.9907, -11.52609, -12.1261], 498)
    right.translate([0.00216, -0.00375, -0.00137], [6.31947, 5.95373, 4.42934], 497)
    right.turn([-54.03599, -16.00701, -15.97945], [0.04614, -0.02675, 0.01172], 498)
    right.close_at(0)
    right.open_at(552)
    right.close_at(676)

    run_together({'right': right}, 1992, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.00392, -0.0647, -0.00294], [3.06442, -8.13646, -15.89], 202)
    left.translate([-0.01218, -0.0256, 0.00095], [2.05279, -2.1982, 2.13895], 202)
    left.translate([-0.00637, -0.00177, -0.00029], [3.54808, -11.64883, -9.38894], 202)
    left.turn([23.42606, -20.19328, 9.99469], [-0.00152, -0.00132, -0.00612], 202)
    left.hold(201)
    left.turn([-29.13948, 30.99515, -26.41685], [0.00865, 0.00057, 0.00447], 202)
    left.translate([-0.00023, -0.00063, 0.00085], [1.24646, -5.19055, 7.8937], 202)
    left.translate([0.00675, 0.07772, 8e-05], [22.66094, -21.74511, 21.6235], 202)
    left.close_at(42)
    left.open_at(1235)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01474, 0.0864, 0.00144], [1.02603, 20.53493, 44.91358], 202)
    right.translate([0.00146, 0.00053, 0.0021], [-4.02128, 1.82867, -10.33363], 202)
    right.translate([-0.02752, -0.01363, -0.00017], [-1.15638, 1.94814, 8.05821], 202)
    right.hold(202)
    right.translate([-0.00123, -0.00053, -0.00258], [1.87098, -10.1091, -9.48314], 201)
    right.translate([3e-05, -0.00072, 0.00085], [1.88395, 5.7012, 5.55279], 202)
    right.translate([-0.0003, 0.00093, 0.00117], [-4.24873, -4.98694, 1.88147], 202)
    right.translate([-0.00534, -0.07227, -0.0015], [8.94372, 10.98302, -9.87883], 202)

    run_together({'left': left, 'right': right}, 1616, step=advance_frame)
