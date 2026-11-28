from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'scrub'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.49017, 0.12203, 0.32341], [1, 0, 0, 0])
left.translate([0.03172, 0.04213, -0.00034], [3.76417, -1.58321, 23.07431], 37)
left.translate([-0.01106, -0.01202, -0.00234], [-3.05769, 0.2512, -11.40765], 38)
left.turn([-31.32946, -44.15007, 4.73096], [0.00321, -0.00518, -0.00415], 37)
left.stroke([-0.01808, -0.04828, -0.00215], [26.61058, 15.30055, -20.08757], 28)
left.stroke([0.03181, 0.02627, 0.00263], [-1.45415, 18.98487, 20.34273], 10)
left.translate([-0.02712, -0.0113, 0.00581], [5.93926, 1.87574, -17.5088], 37)
left.translate([0.02765, 0.0631, 0.01287], [-0.13031, 5.694, 19.48132], 37)
left.turn([-27.63063, -51.8835, 0.0103], [-0.00803, -0.01849, -0.00341], 38)
left.stroke([-0.03974, -0.04634, -0.00541], [42.7073, 45.80303, -10.38024], 28)
left.stroke([0.04368, 0.05208, 0.00112], [-1.10593, -0.14585, 10.1479], 9)
left.open_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.46983, -0.12203, 0.31659], [1, 0, 0, 0])
right.hold(37)
right.hold(38)
right.translate([-0.00441, 0.00633, 0.00064], [-17.20942, -2.59155, 6.55439], 37)
right.translate([0.0012, -0.00409, 0.00335], [8.2599, -2.58836, -9.03645], 38)
right.translate([0.0022, -0.01019, 0.00437], [2.62149, 2.28699, -0.10829], 37)
right.hold(37)
right.translate([-0.00664, 0.0153, -0.00139], [-11.74869, -5.52511, 6.20857], 38)
right.translate([0.00269, -0.0066, 0.00042], [13.84661, 2.15162, -10.31089], 37)
right.open_at(87)
right.close_at(162)
right.open_at(237)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
