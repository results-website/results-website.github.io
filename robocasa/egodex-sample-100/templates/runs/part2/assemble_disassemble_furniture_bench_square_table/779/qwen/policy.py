from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'square table'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.54073, 0.11093, 0.32475], [1, 0, 0, 0])
left.turn([17.67981, -14.00609, -8.69205], [-0.02746, -0.03469, 0.04294], 19)
left.translate([-0.00656, -0.01253, -0.00925], [-1.47129, -1.08278, 3.41183], 19)
left.hold(18)
left.hold(19)

run_together({'left': left}, 76, step=advance_frame)
