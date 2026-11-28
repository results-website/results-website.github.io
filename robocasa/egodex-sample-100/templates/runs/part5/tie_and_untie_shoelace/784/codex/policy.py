from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'shoelace'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50237, 0.15215, 0.31883], [1, 0, 0, 0])
left.translate([0.0761, -0.05023, -0.0662], [34.08485, 60.4787, -43.36489], 44)
left.turn([-35.87706, -14.62975, -2.48934], [0.02642, -0.00213, 0.01677], 44)
left.translate([0.00756, 0.00075, -0.01377], [1.62331, -7.7982, 14.00085], 44)
left.turn([1.22919, 18.76812, 27.27117], [0.00099, 0.03853, -0.00204], 44)
left.turn([29.08032, 11.4059, -37.61374], [0.00412, -0.0185, -0.00802], 43)
left.turn([-14.93728, -19.36931, -0.6813], [0.00528, -0.0271, -0.01914], 44)
left.translate([-0.00131, 0.0414, 0.00794], [1.33358, 11.13083, 5.9257], 44)
left.translate([-0.00279, 0.0212, -0.00242], [-5.80678, -5.51774, 9.90504], 44)
left.close_at(1)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45763, -0.15215, 0.32117], [1, 0, 0, 0])
right.translate([0.08144, 0.12083, 0.04032], [31.58998, 40.05381, 53.48179], 44)
right.lift(0.1015, [0.07296, 0.0064], [-16.96228, -13.0076, 15.17048], 44)
right.hold(44)
right.translate([0.00612, -0.044, -0.00928], [1.13589, -1.06245, -22.07214], 44)
right.turn([-30.82478, 15.27155, 20.65168], [0.01503, 0.01976, -0.02007], 43)
right.turn([26.30664, -8.26529, 1.36347], [-0.00067, 0.01148, -0.00419], 44)
right.translate([-0.00415, -0.03876, -0.00185], [-1.67484, 8.18721, -2.92844], 44)
right.turn([-4.9117, -22.4953, -40.43595], [0.01343, -0.00942, -0.01525], 44)
right.close_at(0)

run_together({'left': left, 'right': right}, 352, step=advance_frame)
