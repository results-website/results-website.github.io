from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'remote'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.34229, -0.13771, 0.25449], [1, 0, 0, 0])
right.translate([0.01041, 0.13979, 0.03248], [0.90667, 20.38963, 26.5608], 37)
right.translate([0.00263, -0.12726, 0.01319], [67.58416, -9.43475, -21.77374], 38)
right.lift(0.02685, [-0.01287, -0.00075], [-4.01776, -7.72425, 15.51765], 37)
right.translate([0.00349, -0.00122, -0.00388], [10.82484, 5.66563, -1.81119], 38)
right.turn([-65.43848, 11.62561, 14.42471], [-0.02164, 0.03344, -0.03072], 37)
right.stroke([0.01444, -0.01793, -0.03724], [-0.00725, -27.36343, -29.22603], 28)
right.stroke([-0.03269, 0.07993, 0.11445], [-36.99894, 6.34521, 15.25246], 9)
right.turn([104.18578, 8.23571, -16.05447], [0.04762, 0.00591, -0.03608], 38)
right.turn([-9.6589, -22.11457, 25.12109], [-0.00585, -0.01889, 0.01889], 37)
right.close_at(0)
right.open_at(23)
right.close_at(175)
right.open_at(227)
right.close_at(253)

run_together({'right': right}, 300, step=advance_frame)
