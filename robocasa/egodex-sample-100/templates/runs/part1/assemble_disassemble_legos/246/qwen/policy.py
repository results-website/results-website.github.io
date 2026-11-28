from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'legos'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.49749, 0.18862, 0.31668], [1, 0, 0, 0])
left.translate([0.16918, -0.05003, 0.04454], [-1.0351, 12.65864, 46.6976], 67)
left.turn([-36.31727, 25.50994, 0.65588], [-0.02552, -0.00587, -4e-05], 67)
left.turn([51.31943, -23.43923, 7.64226], [0.01884, 0.04793, 0.02778], 66)
left.translate([-0.15097, 0.04423, -0.0498], [-6.55637, 3.84211, -42.47126], 67)
left.close_at(36)
left.open_at(61)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.46251, -0.18862, 0.32332], [1, 0, 0, 0])
right.stroke([0.16746, -0.03298, 0.0611], [-33.03669, -4.15966, -36.06528], 34)
right.stroke([-0.02647, 0.02998, -0.00457], [12.29705, 18.19301, 30.34542], 33)
right.translate([-0.00343, 0.02408, 0.00564], [14.78613, 3.93195, -3.2851], 67)
right.turn([-26.96907, -26.76634, -18.92931], [0.03601, 0.00623, -0.03782], 66)
right.translate([-0.18058, -0.05356, -0.00769], [23.28312, 14.76281, 13.43939], 67)
right.close_at(188)
right.open_at(255)

run_together({'left': left, 'right': right}, 268, step=advance_frame)
