from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'square table'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.57118, 0.11809, 0.33403], [1, 0, 0, 0])
left.hold(16)
left.hold(16)
left.hold(17)
left.hold(16)
left.open_at(17)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.38882, -0.11809, 0.30597], [1, 0, 0, 0])
right.stroke([-0.00045, 0.06841, 0.0081], [-68.29305, 39.75128, 2.97132], 10)
right.stroke([-0.0024, -0.04591, 0.01306], [34.34664, -19.52303, 4.55294], 6)
right.turn([7.54636, -27.33709, -10.82981], [0.01269, 0.02294, -0.0438], 16)
right.translate([-0.00661, -0.00238, 0.01424], [-11.5772, -2.55328, -1.4753], 17)
right.translate([0.00352, -0.0027, -0.00585], [9.46493, 6.29374, 0.33479], 16)
right.close_at(0)
right.open_at(55)

run_together({'left': left, 'right': right}, 66, step=advance_frame)
