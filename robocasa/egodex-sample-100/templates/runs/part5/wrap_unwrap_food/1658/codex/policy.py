from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'foil'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48818, -0.17485, 0.31083], [1, 0, 0, 0])
right.translate([0.07857, 0.08018, 0.06526], [-16.81684, 20.75558, -5.15332], 16)
right.translate([0.02954, 0.01734, -0.00962], [1.99123, -5.30542, 1.20123], 17)
right.translate([-0.09406, 0.05458, -0.02397], [-6.5276, 9.41376, 24.59639], 17)
right.translate([-0.0144, -0.01937, 0.01786], [-6.10018, -3.57338, -3.29713], 16)
right.open_at(5)

run_together({'right': right}, 67, step=advance_frame)
