from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'big plastic bag'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51862, 0.14935, 0.30407], [1, 0, 0, 0])
left.hold(26)
left.lift(0.07134, [0.01042, -0.04014], [1.0789, 2.83545, 1.49648], 25)
left.stroke([0.07071, -0.05014, -0.01725], [30.76088, 21.34714, 22.13107], 12)
left.stroke([-0.09823, 0.09574, -0.0057], [-15.71786, -34.68527, -15.87321], 13)
left.stroke([0.08143, 0.05998, -0.01894], [-3.69561, 34.57366, 16.12356], 13)
left.stroke([-0.07584, -0.08204, 0.05323], [-23.82138, 14.62173, -33.80505], 13)
left.stroke([0.03984, -0.0891, -0.01945], [25.9925, -16.00123, 9.88481], 13)
left.stroke([-0.024, 0.02589, -0.00819], [-0.65823, -30.49223, -6.63954], 13)
left.turn([-11.58391, -36.5064, -13.18705], [-0.00681, -0.01774, 0.00155], 25)
left.translate([0.00094, 0.00664, 0.00591], [8.3099, -5.46707, 4.66783], 25)
left.translate([0.06976, 0.14243, -0.05285], [-8.91225, 12.333, 22.91126], 26)
left.open_at(32)
left.close_at(39)
left.open_at(121)
left.close_at(145)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44138, -0.14935, 0.33593], [1, 0, 0, 0])
right.translate([0.14499, 0.08359, -0.00959], [-53.28671, 8.34547, -29.01618], 26)
right.lift(0.07007, [-0.06011, 0.00122], [9.05213, -25.69615, 12.9597], 25)
right.lower(0.04002, [-0.02614, 0.00091], [7.6665, 2.08642, 8.78703], 25)
right.hold(26)
right.turn([7.81283, 24.7037, 4.62024], [-0.01415, -0.03466, 0.05284], 26)
right.translate([-0.02078, -0.04349, -0.03706], [-4.438, -12.00014, 14.56503], 25)
right.translate([0.00481, 0.00822, -0.01304], [2.56524, -9.71427, -2.06659], 25)
right.translate([0.01395, -0.03444, -0.0161], [-2.82578, 6.25496, -7.19567], 26)
right.open_at(1)
right.close_at(29)
right.open_at(127)
right.close_at(135)

run_together({'left': left, 'right': right}, 205, step=advance_frame)
