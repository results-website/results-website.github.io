from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'scooper'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.52011, 0.20679, 0.31816], [1, 0, 0, 0])
left.stroke([-0.04338, -0.00605, 0.00127], [2.17807, 8.00508, 9.84632], 20)
left.stroke([0.05392, -0.00147, 0.00082], [-5.99808, -9.05646, -0.29894], 19)
left.lift(0.08512, [0.01892, -0.03894], [22.63773, -10.14111, -7.90333], 39)
left.stroke([0.07329, 0.04036, -0.03075], [2.7492, -1.27167, 12.56808], 30)
left.stroke([-0.04622, -0.01831, 0.02416], [-14.35636, 1.20469, -3.97023], 10)
left.translate([-0.07578, 0.05687, -0.07346], [-9.07819, 24.32829, 11.33717], 39)
left.close_at(0)
left.open_at(15)

run_together({'left': left}, 158, step=advance_frame)
