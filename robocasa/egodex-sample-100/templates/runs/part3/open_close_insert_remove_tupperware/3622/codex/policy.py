from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'tupperware'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48784, 0.18257, 0.32365], [1, 0, 0, 0])
left.hold(18)
left.hold(17)
left.hold(18)
left.hold(17)
left.hold(18)
left.translate([0.00037, -6e-05, 0.00026], [9.24353, 2.57521, 7.20693], 18)
left.hold(17)
left.hold(18)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47216, -0.18257, 0.31635], [1, 0, 0, 0])
right.turn([13.00859, 26.61129, 9.8861], [-0.00657, 0.01136, 0.00737], 18)
right.translate([0.01731, 0.00852, 0.01183], [-0.2328, -16.28503, 7.30825], 17)
right.turn([-43.46978, -6.96934, -26.13446], [0.01251, -0.03862, -0.00214], 18)
right.translate([-0.01113, 0.02944, 0.00517], [3.98885, 4.35932, 4.65881], 17)
right.translate([0.00098, 0.00098, -0.00146], [19.89786, -5.77091, 2.53322], 18)
right.translate([0.00304, -0.00063, -0.01254], [-7.58901, -8.283, 21.18523], 18)
right.translate([0.00657, -0.00484, -0.00793], [9.12862, 2.50983, -15.04228], 17)
right.hold(18)
right.close_at(35)

run_together({'left': left, 'right': right}, 142, step=advance_frame)
