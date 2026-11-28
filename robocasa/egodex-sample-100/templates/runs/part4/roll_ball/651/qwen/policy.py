from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'red ball'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51239, 0.14072, 0.32233], [1, 0, 0, 0])
left.translate([-0.00166, -0.00178, -0.00027], [12.56399, -1.86746, -10.66879], 75)
left.turn([-27.09133, 9.72763, -3.81156], [0.00085, 0.0013, 0.00013], 75)
left.translate([0.00023, -0.00015, 0.00019], [-2.33452, 2.1919, 12.96709], 74)
left.translate([-0.00106, -0.00039, 0.00016], [2.83699, -0.76439, 9.35647], 75)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44761, -0.14072, 0.31767], [1, 0, 0, 0])
right.translate([-0.00019, 0.00195, -0.00156], [-5.23459, 4.17289, -10.68048], 75)
right.translate([-0.00096, -0.00186, 0.0005], [-15.89681, 3.61351, 3.8742], 75)
right.turn([-22.39261, 4.92427, 8.02694], [0.00088, -0.00312, 0.00162], 74)
right.turn([15.53835, -6.76044, -19.32851], [9e-05, 0.001, -0.00183], 75)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
