from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'magnetic rings'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.5053, 0.25428, 0.32303], [1, 0, 0, 0])
left.translate([-0.00745, -0.17854, 7e-05], [-22.82488, 14.26016, -24.5264], 131)
left.turn([44.43729, -42.8971, 11.02905], [-0.00466, 0.0042, -0.01368], 131)
left.turn([-47.72139, 49.47738, -18.27665], [0.00483, -0.00311, 0.01197], 130)
left.translate([0.01758, 0.15696, 0.00291], [37.42284, -25.22296, 31.20853], 131)
left.close_at(27)
left.open_at(408)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.4547, -0.25428, 0.31697], [1, 0, 0, 0])
right.translate([0.03702, 0.12684, 0.00579], [-21.01298, -4.00791, 7.16464], 131)
right.translate([-0.00364, -0.00022, -0.00092], [-8.85219, 6.62103, 8.80274], 131)
right.translate([0.00055, -0.00354, 0.00013], [7.7091, -2.16074, 1.0397], 130)
right.translate([-0.01755, -0.13133, -0.00185], [20.61794, 3.14475, -22.11807], 131)
right.open_at(14)

run_together({'left': left, 'right': right}, 524, step=advance_frame)
