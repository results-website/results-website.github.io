from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plushie'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41313, -0.14357, 0.29679], [1, 0, 0, 0])
right.translate([0.00451, 0.0481, -0.01528], [-20.72767, -6.14857, -0.06022], 16)
right.turn([-22.13401, -21.6113, -12.1555], [0.02844, 0.03152, 0.00053], 16)
right.translate([-0.05786, -0.00736, 0.02238], [-10.44349, -0.35656, 10.85121], 16)
right.turn([7.32734, 34.72336, 6.45047], [0.00141, -0.00406, -0.01188], 16)
right.translate([0.01516, -0.01934, 0.00319], [13.58405, -11.89349, -5.61761], 17)
right.translate([-0.00185, -0.0498, 0.01701], [0.14326, -17.76606, -5.4697], 16)
right.translate([-0.00546, 0.04946, -0.02144], [-2.43122, 17.52557, 9.32], 16)
right.translate([0.00953, -0.02768, 0.00378], [9.88619, 13.09528, -4.81215], 16)
right.close_at(4)

run_together({'right': right}, 130, step=advance_frame)
