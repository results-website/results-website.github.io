from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'dominoes'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.52504, 0.21054, 0.3229], [1, 0, 0, 0])
left.translate([-0.01388, -0.02506, 0.01505], [2.21815, -5.10047, -8.38083], 358)
left.translate([0.02212, -0.07689, -0.00302], [-17.26185, 3.58188, -25.39623], 358)
left.turn([-8.42634, 3.92844, 24.33552], [-0.00964, 0.02492, 0.0137], 359)
left.turn([27.82768, 4.71518, 12.30456], [0.02001, 0.05102, -0.02432], 358)
left.open_at(14)

run_together({'left': left}, 1434, step=advance_frame)
