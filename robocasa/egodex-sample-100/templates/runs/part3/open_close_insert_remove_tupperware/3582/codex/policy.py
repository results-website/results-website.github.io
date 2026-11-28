from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plush'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.52315, 0.13884, 0.32161], [1, 0, 0, 0])
left.hold(16)
left.translate([0.00069, 0.00083, 0.01368], [2.44912, 1.2808, -0.14932], 16)
left.turn([23.57158, -29.69171, -3.9767], [-0.00787, -0.03891, 0.05275], 16)
left.translate([0.03638, 0.1027, -0.07486], [-53.04034, 32.59106, 22.96466], 16)
left.open_at(31)
left.close_at(44)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.43685, -0.13884, 0.31839], [1, 0, 0, 0])
right.lift(0.06165, [-0.00431, 0.01678], [8.5081, 0.37326, 10.24348], 16)
right.lower(0.0894, [-0.09661, 0.00286], [-53.10782, -62.30109, 30.96193], 16)
right.translate([-0.00278, 0.00071, 0.00197], [-7.02529, -3.32908, 9.94628], 16)
right.hold(16)
right.close_at(17)

run_together({'left': left, 'right': right}, 65, step=advance_frame)
