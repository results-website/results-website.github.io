from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'magnetic rings'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.5053, 0.25428, 0.32303], [1, 0, 0, 0])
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
right.begin(0, [0.4547, -0.25428, 0.31697], [1, 0, 0, 0])
right.translate([0.01474, 0.0864, 0.00144], [1.02603, 20.53493, 44.91358], 202)
right.translate([0.00146, 0.00053, 0.0021], [-4.02128, 1.82867, -10.33363], 202)
right.translate([-0.02752, -0.01363, -0.00017], [-1.15638, 1.94814, 8.05821], 202)
right.hold(202)
right.translate([-0.00123, -0.00053, -0.00258], [1.87098, -10.1091, -9.48314], 201)
right.translate([3e-05, -0.00072, 0.00085], [1.88395, 5.7012, 5.55279], 202)
right.translate([-0.0003, 0.00093, 0.00117], [-4.24873, -4.98694, 1.88147], 202)
right.translate([-0.00534, -0.07227, -0.0015], [8.94372, 10.98302, -9.87883], 202)

run_together({'left': left, 'right': right}, 1616, step=advance_frame)
