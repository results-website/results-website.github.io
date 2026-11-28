from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plates'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.60019, -0.12066, 0.34032], [1, 0, 0, 0])
right.turn([-28.94051, 17.0462, -1.95358], [-0.00803, 0.01205, 0.00634], 24)
right.translate([-0.0036, 0.00888, -0.00132], [7.76404, -4.17387, 5.46966], 24)
right.translate([0.00813, -0.01682, 0.00487], [8.2894, 12.25729, 6.57438], 25)
right.turn([12.58395, 3.72262, -28.55197], [0.0018, -0.01303, 0.00241], 24)
right.close_at(3)

run_together({'right': right}, 98, step=advance_frame)
