from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'knickknack'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.4084, 0.20039, 0.28476], [1, 0, 0, 0])
left.translate([0.03545, -0.14851, 0.03484], [-2.51841, -15.4174, -24.1986], 126)
left.translate([0.04752, 0.10794, -0.03669], [-14.38671, 11.68963, 32.22878], 126)
left.translate([0.00063, -0.00735, 0.00303], [5.50522, 1.05494, -4.36823], 127)
left.stroke([-0.06786, -0.07124, 0.04787], [10.46236, -6.05543, -27.91621], 47)
left.stroke([-0.00263, 0.16795, -0.06141], [-6.97531, 3.74423, 37.68146], 79)
left.open_at(66)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.5516, -0.20039, 0.35524], [1, 0, 0, 0])
right.translate([0.14947, 0.11294, 0.12484], [-28.75976, 8.66563, 20.33707], 126)
right.stroke([0.04023, -0.02941, -0.07459], [4.96459, 6.06751, -18.40649], 32)
right.stroke([-0.04153, 0.08902, 0.07735], [16.78919, -3.33508, 16.9917], 94)
right.stroke([-0.13528, -0.08722, 0.01089], [-6.97254, -42.10174, 4.35305], 48)
right.stroke([0.04288, 0.00852, -0.0621], [-5.61304, 34.42993, -5.54429], 79)
right.stroke([0.1013, 0.10933, 0.02721], [-12.00156, 21.93853, 3.08908], 16)
right.stroke([-0.1503, -0.25399, -0.11768], [50.58798, -28.27604, -51.06053], 110)
right.open_at(27)
right.close_at(91)
right.open_at(143)
right.close_at(263)
right.open_at(433)
right.close_at(481)

run_together({'left': left, 'right': right}, 506, step=advance_frame)
