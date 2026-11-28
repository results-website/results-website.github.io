from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'rubiks cube'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.50146, 0.1004, 0.32312], [1, 0, 0, 0])
left.turn([32.5924, -11.53056, -21.6235], [0.0008, 0.0001, 0.00341], 18)
left.translate([-0.00017, -0.0001, 0.00043], [-10.2989, 5.15876, -2.53783], 19)
left.hold(19)
left.translate([0.00065, -0.00017, 0.00011], [7.79346, -2.29651, 1.35014], 18)
left.open_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.45854, -0.1004, 0.31688], [1, 0, 0, 0])
right.turn([-30.48108, 0.37282, 27.68776], [0.00054, -0.00045, 0.00041], 18)
right.translate([-0.00049, 0.00085, 0.00032], [4.66302, -13.51433, -5.93567], 19)
right.translate([0.00081, 0.00053, -7e-05], [1.04675, 12.45215, 4.30383], 19)
right.hold(18)
right.open_at(4)

run_together({'left': left, 'right': right}, 75, step=advance_frame)
