from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'tshirt'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.53277, 0.18182, 0.32047], [1, 0, 0, 0])
left.lift(0.25109, [-0.01737, 0.07505], [-8.12493, -34.94071, 20.45583], 64)
left.lower(0.22951, [-0.12918, 0.11833], [-61.67154, 29.50739, -13.10732], 64)
left.stroke([0.16816, -0.18761, 0.08538], [33.90575, 28.45253, -11.28651], 32)
left.stroke([-0.18942, 0.0915, -0.09668], [8.39501, -16.57126, -22.45047], 31)
left.translate([0.11328, -0.13584, 0.04218], [16.06691, -3.29821, -3.92573], 64)
left.close_at(26)
left.open_at(162)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.42723, -0.18182, 0.31953], [1, 0, 0, 0])
right.lift(0.27309, [-0.07464, -0.09312], [-27.91288, -9.97855, -14.13698], 64)
right.lower(0.22061, [0.0311, -0.05223], [31.15875, 37.68914, 21.96225], 64)
right.stroke([0.07768, 0.02629, -0.02852], [-21.15848, 1.81526, -15.23203], 32)
right.stroke([-0.12772, 0.10392, 0.04189], [-0.63681, 17.97513, 13.0021], 31)
right.stroke([0.0105, 0.15253, -0.0451], [-10.72534, -50.71517, 13.87202], 32)
right.stroke([-0.02111, -0.13322, 0.00479], [29.3941, 8.57443, -19.52048], 32)
right.close_at(22)
right.open_at(217)

run_together({'left': left, 'right': right}, 256, step=advance_frame)
