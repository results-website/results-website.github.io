from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(18)
    left.hold(17)
    left.hold(18)
    left.hold(17)
    left.hold(18)
    left.translate([0.00037, -6e-05, 0.00026], [9.24353, 2.57521, 7.20693], 18)
    left.hold(17)
    left.hold(18)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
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

def variant_2(start):
    """Pool B using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.00133, 0.00115, 0.00011], [-1.06969, 0.48497, -6.25417], 79)
    left.translate([-0.0006, 0.00193, -0.00075], [-0.20482, -2.96653, -5.87718], 79)
    left.translate([-9e-05, -0.00036, -0.00019], [10.7115, -6.1493, 3.46122], 80)
    left.translate([0.00039, 0.00135, 0.00119], [-11.71173, 13.69966, -6.37768], 79)
    left.close_at(301)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([23.45598, 15.8612, 17.1115], [-0.00264, 0.00623, -0.00197], 79)
    right.turn([20.91021, 17.41348, 14.08178], [0.00755, -0.01306, 0.00412], 79)
    right.turn([-49.10958, -40.60065, -18.09811], [-0.00602, 0.01575, -0.00986], 80)
    right.translate([0.0057, -0.01832, 0.01534], [-15.45143, 6.57898, 15.15313], 79)
    right.close_at(0)
    right.open_at(249)
    right.close_at(292)

    run_together({'left': left, 'right': right}, 318, step=advance_frame)

def variant_3(start):
    """Pool C using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(16)
    left.translate([0.00069, 0.00083, 0.01368], [2.44912, 1.2808, -0.14932], 16)
    left.turn([23.57158, -29.69171, -3.9767], [-0.00787, -0.03891, 0.05275], 16)
    left.translate([0.03638, 0.1027, -0.07486], [-53.04034, 32.59106, 22.96466], 16)
    left.open_at(31)
    left.close_at(44)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.06165, [-0.00431, 0.01678], [8.5081, 0.37326, 10.24348], 16)
    right.lower(0.0894, [-0.09661, 0.00286], [-53.10782, -62.30109, 30.96193], 16)
    right.translate([-0.00278, 0.00071, 0.00197], [-7.02529, -3.32908, 9.94628], 16)
    right.hold(16)
    right.close_at(17)

    run_together({'left': left, 'right': right}, 65, step=advance_frame)
