from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'airpods'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.47965, 0.13281, 0.32451], [1, 0, 0, 0])
left.hold(7)
left.translate([-0.00323, -0.00034, 0.00563], [7.99687, 0.65574, -10.9255], 7)
left.translate([-0.00075, -0.00088, 0.0009], [-4.02961, -2.63499, -8.09223], 7)
left.translate([-0.01264, -0.0074, 0.00629], [-7.42719, 3.1519, -1.5082], 7)
left.translate([0.00279, 0.01366, 0.01032], [-4.61858, 2.79528, 1.16645], 7)
left.translate([0.01602, 0.00763, -0.00754], [-1.66567, -0.42262, 4.88544], 7)
left.translate([0.00139, -0.0041, -0.00746], [5.61365, 2.75549, 8.17233], 7)
left.translate([0.00672, -0.00108, -0.00464], [8.29956, -2.19034, 8.86169], 7)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.48035, -0.13281, 0.31549], [1, 0, 0, 0])
right.turn([-46.95987, -2.78223, 17.26122], [-0.00344, 0.00734, 0.00551], 7)
right.hold(7)
right.translate([-0.00392, 0.00966, -0.00312], [10.49499, -14.45689, 4.0528], 7)
right.translate([-0.01094, 0.01876, 0.00183], [14.46126, 4.17331, 1.30243], 7)
right.translate([-0.00225, -0.00923, 0.00906], [6.16609, -0.18539, -4.5389], 7)
right.translate([0.00231, -0.01716, 0.00654], [-5.44119, -0.12994, -3.96384], 7)
right.translate([-0.00362, 0.00584, 5e-05], [-2.38684, 5.04758, -3.35482], 7)
right.translate([0.00876, -0.00635, -0.00242], [-12.29889, 11.43147, -3.80734], 7)
right.open_at(5)

run_together({'left': left, 'right': right}, 57, step=advance_frame)
