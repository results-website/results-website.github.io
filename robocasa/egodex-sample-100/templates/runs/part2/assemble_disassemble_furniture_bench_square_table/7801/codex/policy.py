from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'square table'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48313, 0.14565, 0.32062], [1, 0, 0, 0])
left.translate([0.04966, -0.07982, -0.00034], [21.68522, -8.13872, 3.64609], 35)
left.translate([0.01701, -0.0013, 0.00139], [3.63718, 6.34401, -1.0802], 35)
left.hold(36)
left.translate([-0.05762, 0.09814, -0.00119], [-39.40982, 10.82923, 10.58941], 35)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47687, -0.14565, 0.31938], [1, 0, 0, 0])
right.lift(0.11585, [0.06646, 0.0128], [-38.60854, 0.0006, -13.78711], 35)
right.lift(0.07133, [0.04208, 0.05276], [-26.64746, 33.13521, 5.91772], 35)
right.translate([0.00979, -0.00068, 0.0032], [-0.55793, 0.71042, -4.19551], 36)
right.lower(0.14293, [-0.14743, -0.01643], [33.75714, -27.80065, 10.11066], 35)
right.open_at(35)
right.close_at(125)

run_together({'left': left, 'right': right}, 142, step=advance_frame)
