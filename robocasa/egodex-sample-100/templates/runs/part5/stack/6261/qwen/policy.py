from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.38911, -0.14191, 0.37207], [1, 0, 0, 0])
right.lift(0.08025, [0.02592, 0.02626], [-20.82494, -1.68846, 6.52467], 14)
right.translate([0.04598, 0.07793, -0.01288], [-30.09117, 10.66139, 9.61186], 14)
right.translate([0.04989, -0.01742, 0.02592], [4.82843, -7.72217, -13.90434], 13)
right.translate([-0.08832, -0.05942, -0.01426], [9.81001, -3.72094, 3.43181], 14)
right.open_at(2)
right.close_at(23)

run_together({'right': right}, 56, step=advance_frame)
