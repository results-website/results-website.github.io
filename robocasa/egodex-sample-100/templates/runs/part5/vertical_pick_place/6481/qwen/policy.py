from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'duck'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.46217, -0.19495, 0.32454], [1, 0, 0, 0])
right.lift(0.0863, [0.03164, 0.04077], [-31.76945, 7.11298, 17.95381], 19)
right.stroke([-0.00892, 0.05315, -0.00287], [-31.22904, 0.30497, 9.80164], 12)
right.stroke([0.01165, -0.05008, 0.05854], [10.97794, -5.09015, -3.89745], 7)
right.translate([0.04352, -0.08851, 0.07648], [-11.88569, -2.2161, -28.34023], 20)
right.lower(0.2026, [-0.07148, 0.0753], [40.22462, -17.61607, 30.33754], 19)
right.close_at(0)

run_together({'right': right}, 78, step=advance_frame)
