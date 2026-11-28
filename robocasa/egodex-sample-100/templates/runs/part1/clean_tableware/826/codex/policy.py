from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plates'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50284, 0.10853, 0.32194], [1, 0, 0, 0])
left.hold(75)
left.turn([-32.33165, 5.77551, -17.60266], [0.0029, 0.00338, -0.00212], 75)
left.turn([19.07135, 2.60045, 15.67921], [0.00078, 0.00046, 0.00142], 74)
left.translate([-0.00508, -0.00503, -0.00105], [11.51192, -6.01913, -1.54086], 75)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45716, -0.10853, 0.31806], [1, 0, 0, 0])
right.turn([22.78146, 14.10264, 4.38163], [0.00665, -0.00526, -0.00101], 75)
right.turn([18.46973, 21.82214, 14.99725], [-0.00908, 0.01176, 0.00388], 75)
right.translate([-0.00078, 0.00412, 0.001], [-19.85003, -12.17575, -1.15023], 74)
right.stroke([0.2229, 0.10887, 0.04566], [-50.80904, -12.90027, -8.69263], 28)
right.stroke([-0.20214, -0.21893, 0.01731], [-18.55743, -8.74776, -15.6512], 47)
right.close_at(21)
right.open_at(138)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
