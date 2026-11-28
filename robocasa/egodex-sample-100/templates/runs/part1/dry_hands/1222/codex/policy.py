from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cloth'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50194, 0.11505, 0.29075], [1, 0, 0, 0])
left.hold(23)
left.hold(23)
left.translate([-0.07249, 0.0674, 0.08213], [16.68485, -10.70226, 1.21059], 24)
left.translate([-0.15313, 0.12009, -0.03633], [30.08836, 30.19256, -5.7462], 23)
left.close_at(8)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45806, -0.11505, 0.34925], [1, 0, 0, 0])
right.hold(23)
right.translate([0.01947, -0.02509, -0.00154], [12.80228, 0.49554, 8.89445], 23)
right.translate([-0.00762, -0.05571, -0.03686], [8.33607, 5.78238, -14.31455], 24)
right.translate([-0.13299, -0.04853, -0.00691], [72.71827, 4.18262, 4.36799], 23)
right.close_at(39)
right.open_at(82)
right.close_at(87)

run_together({'left': left, 'right': right}, 94, step=advance_frame)
