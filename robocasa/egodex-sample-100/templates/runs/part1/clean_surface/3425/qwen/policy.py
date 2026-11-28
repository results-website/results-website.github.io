from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'roller'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.442, -0.28441, 0.33349], [1, 0, 0, 0])
right.stroke([-0.01449, -0.14386, -0.01839], [-19.05034, 0.57066, -24.33611], 47)
right.stroke([-0.08518, 0.26453, 0.01096], [29.27217, 6.60494, 49.0209], 28)
right.stroke([0.11309, -0.17664, -1e-05], [-9.08523, -1.9508, -42.91811], 47)
right.stroke([-0.12479, 0.13929, -9e-05], [6.49719, 2.43135, 40.92116], 28)
right.stroke([0.10015, -0.1732, -0.00674], [-11.56264, 3.16674, -31.96389], 37)
right.stroke([0.03206, 0.10958, 0.02716], [-20.85308, -18.6607, 20.61945], 37)
right.stroke([-0.04648, -0.11305, -0.02542], [10.95443, 20.87902, -11.54549], 28)
right.stroke([0.0671, 0.07094, 0.00268], [-13.35174, -8.57069, 6.73708], 47)
right.close_at(48)

run_together({'right': right}, 300, step=advance_frame)
