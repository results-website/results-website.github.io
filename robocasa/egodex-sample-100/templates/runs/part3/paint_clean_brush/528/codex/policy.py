from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'paint brush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.50206, -0.24126, 0.34374], [1, 0, 0, 0])
right.turn([28.82607, 9.4498, 4.92786], [0.00425, -0.00879, 0.00126], 75)
right.lift(0.06187, [-0.01495, 0.05181], [-21.75634, -28.85425, -4.10268], 75)
right.stroke([0.01942, 0.0504, -0.0011], [-43.11563, -5.62434, -3.5755], 9)
right.stroke([0.01028, -0.08455, -0.0548], [38.17208, 26.45909, -11.41737], 65)
right.hold(75)
right.close_at(0)

run_together({'right': right}, 300, step=advance_frame)
