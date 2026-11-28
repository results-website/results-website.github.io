from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'stamp'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48, 0.0, 0.32], [1, 0, 0, 0])
right.turn([-44.59813, 31.14229, -3.33213], [0.01263, 0.03472, -0.01972], 82)
right.translate([0.00279, 0.03581, -0.00569], [16.73223, 8.39681, 10.46788], 82)
right.turn([-26.5433, -16.88642, 0.32328], [-0.02278, 0.0408, -0.00411], 81)
right.translate([0.01, -0.11608, 0.01662], [28.5838, -4.54753, -4.75005], 82)
right.close_at(11)

run_together({'right': right}, 328, step=advance_frame)
