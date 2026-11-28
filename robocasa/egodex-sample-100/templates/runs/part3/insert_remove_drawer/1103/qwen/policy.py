from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plushie'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41313, -0.14357, 0.29679], [1, 0, 0, 0])
right.translate([0.00781, 0.11653, -0.01336], [-18.15486, 11.70181, 11.21953], 32)
right.turn([-40.402, -11.18369, 1.38966], [-0.02556, -0.01757, 0.04742], 33)
right.translate([-0.03601, -0.05662, -0.00583], [8.68118, -16.14998, -0.76438], 33)
right.stroke([0.03942, 0.05396, -0.02454], [-5.30251, 8.40467, 9.90236], 20)
right.stroke([0.00159, -0.08297, 0.00872], [32.78376, -0.39694, -9.59681], 12)
right.close_at(4)

run_together({'right': right}, 131, step=advance_frame)
