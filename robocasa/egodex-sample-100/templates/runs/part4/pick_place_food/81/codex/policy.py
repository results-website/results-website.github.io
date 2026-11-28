from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'food'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.37494, 0.12953, 0.32178], [1, 0, 0, 0])
left.turn([47.74908, -16.81595, -18.96858], [-0.0363, -0.03491, 0.02062], 15)
left.lower(0.02426, [0.01572, -0.00622], [10.76844, 7.51655, 5.21345], 15)
left.lift(0.08452, [0.00704, 0.0792], [-35.39906, -23.54435, 24.28821], 14)
left.translate([0.00942, 0.02357, 0.0006], [-5.34938, 3.33297, -1.85513], 15)
left.close_at(0)

run_together({'left': left}, 60, step=advance_frame)
