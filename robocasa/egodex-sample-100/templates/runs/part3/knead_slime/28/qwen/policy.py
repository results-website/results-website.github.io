from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cloud slime'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.46873, 0.15998, 0.32496], [1, 0, 0, 0])
left.translate([0.05356, -0.00544, -0.00991], [-7.71566, 11.91281, 5.09532], 92)
left.translate([-0.01163, 0.00643, 0.00808], [18.07721, -3.5322, -11.34863], 91)
left.turn([-35.30105, 50.38632, 9.10616], [-0.02418, -0.03268, -0.00023], 91)
left.turn([39.64526, -53.85682, 2.7796], [0.0207, 0.00929, -0.00816], 92)
left.close_at(297)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.49127, -0.15998, 0.31504], [1, 0, 0, 0])
right.translate([-0.0067, 0.00504, 0.00264], [13.45931, 2.86621, -13.94597], 92)
right.turn([-22.69091, -1.17361, 14.89508], [-0.00308, -0.00904, 0.01128], 91)
right.turn([27.92581, 6.23858, 2.59325], [-0.00079, -0.00385, -0.00126], 91)
right.translate([0.00609, -0.00197, -0.009], [-15.8269, 6.74076, -13.19736], 92)
right.close_at(0)

run_together({'left': left, 'right': right}, 367, step=advance_frame)
