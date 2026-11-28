from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'own USB'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50533, 0.21783, 0.32708], [1, 0, 0, 0])
left.translate([0.08416, -0.11889, 0.00306], [20.21083, -35.72364, 26.39256], 38)
left.hold(37)
left.hold(37)
left.hold(38)
left.hold(38)
left.hold(37)
left.translate([-0.00217, 0.00168, 0.0029], [13.41923, -11.53831, -4.21381], 37)
left.translate([-0.08819, 0.08246, -0.00016], [-17.19753, 38.50716, -21.46758], 38)
left.close_at(0)
left.open_at(21)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45467, -0.21783, 0.31292], [1, 0, 0, 0])
right.translate([0.16994, 0.11087, 0.04235], [-66.57048, -30.40261, -0.44811], 38)
right.turn([40.10841, 7.5098, 9.07657], [-0.01193, 0.02991, -0.02394], 37)
right.translate([-0.00632, 0.00567, 0.00238], [-7.84799, -4.18051, -2.4866], 37)
right.translate([-0.09093, -0.04342, 0.0163], [-44.69907, -7.52938, 12.35974], 38)
right.translate([0.071, -0.07445, 0.00775], [40.2791, 15.68888, -20.15849], 38)
right.hold(37)
right.translate([0.00063, -0.00259, -0.00564], [4.88596, 8.9705, -1.21093], 37)
right.translate([-0.14194, -0.0143, -0.0441], [22.56521, 4.4517, 2.97817], 38)
right.close_at(0)

run_together({'left': left, 'right': right}, 301, step=advance_frame)
