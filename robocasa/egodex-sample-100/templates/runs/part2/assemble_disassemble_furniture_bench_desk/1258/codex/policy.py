from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'desk'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.49452, 0.15053, 0.32254], [1, 0, 0, 0])
left.turn([10.33388, -15.00216, -43.46099], [-0.00723, -0.01747, 0.00216], 34)
left.translate([-0.01017, -0.01247, -0.00191], [6.54536, -7.71535, 11.7594], 34)
left.hold(34)
left.translate([-0.00428, -0.00243, 0.00323], [8.52872, -4.88418, 3.76595], 34)
left.close_at(0)
left.open_at(46)
left.close_at(70)
left.open_at(77)
left.close_at(85)
left.open_at(92)
left.close_at(104)
left.open_at(109)

run_together({'left': left}, 137, step=advance_frame)
