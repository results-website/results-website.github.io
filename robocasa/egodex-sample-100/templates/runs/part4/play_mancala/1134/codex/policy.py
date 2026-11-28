from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'board'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48, 0.0, 0.32], [1, 0, 0, 0])
right.translate([0.01121, 0.07931, -0.0336], [1.22504, 9.1228, 29.66303], 63)
right.translate([-0.01472, -0.05688, 0.04522], [-6.42279, 13.40611, -11.36125], 63)
right.lower(0.02857, [-0.00326, 0.0207], [11.32067, -8.3504, 10.12653], 63)
right.lift(0.02692, [-0.00399, -0.01967], [-12.51164, 10.45558, -10.60812], 63)
right.translate([-0.06585, 0.06381, -0.02463], [-12.45718, -25.6047, -16.23313], 63)
right.translate([0.00586, -0.0086, 0.00746], [4.78122, 5.60062, 2.12751], 63)
right.translate([0.08173, -0.06437, -0.02208], [18.79445, -1.62703, 13.5406], 63)
right.translate([0.00482, -0.01391, -0.00319], [9.06357, -15.4987, 1.07268], 63)
right.close_at(0)

run_together({'right': right}, 505, step=advance_frame)
