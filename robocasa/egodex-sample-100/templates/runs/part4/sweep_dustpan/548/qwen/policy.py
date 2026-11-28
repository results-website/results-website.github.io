from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'beads'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.44302, -0.25865, 0.29657], [1, 0, 0, 0])
right.translate([-0.00813, -0.10224, 0.02662], [-3.69277, 12.16129, -3.42579], 75)
right.translate([-0.00208, 0.07835, -0.00883], [-18.84722, -6.86078, -8.63087], 75)
right.stroke([0.04856, -0.04504, 0.0163], [-8.49084, 2.61613, -0.48562], 18)
right.stroke([-0.03785, 0.00955, -0.03643], [7.96464, -11.69005, -9.70096], 56)
right.turn([8.78232, -2.04739, 27.64554], [-0.04457, 0.04484, -0.00057], 75)
right.close_at(0)

run_together({'right': right}, 300, step=advance_frame)
