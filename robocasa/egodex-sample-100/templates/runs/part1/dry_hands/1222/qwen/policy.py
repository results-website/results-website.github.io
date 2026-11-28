from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cloth'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50194, 0.11505, 0.29075], [1, 0, 0, 0])
left.hold(98)
left.translate([-0.11285, 0.0938, 0.02268], [22.87383, 9.47068, -5.13453], 98)
left.close_at(8)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45806, -0.11505, 0.34925], [1, 0, 0, 0])
right.translate([0.01426, -0.01706, 0.00162], [3.61539, 0.08179, 9.21737], 98)
right.translate([-0.04722, -0.07774, -0.03209], [43.37892, 3.99259, 8.55713], 98)
right.close_at(176)

run_together({'left': left, 'right': right}, 197, step=advance_frame)
