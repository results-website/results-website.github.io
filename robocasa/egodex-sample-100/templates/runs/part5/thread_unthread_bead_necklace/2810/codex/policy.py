from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'beads'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48676, 0.1432, 0.31995], [1, 0, 0, 0])
left.translate([-0.00917, -0.11455, 0.0003], [-2.69846, -0.18396, -16.00453], 44)
left.hold(43)
left.translate([0.00145, 5e-05, 0.00152], [7.52474, 0.67539, -1.95939], 44)
left.translate([-0.00602, -0.00914, 0.00382], [-10.34405, 7.60657, 1.4306], 43)
left.turn([24.40983, -17.36339, 2.93176], [0.03566, 0.03891, -0.00109], 44)
left.turn([-19.81601, 21.71553, -5.18367], [-0.05342, -0.03714, 0.00363], 44)
left.hold(43)
left.translate([0.03374, 0.1093, -0.00358], [4.47194, -5.76434, 17.92258], 44)
left.close_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47324, -0.1432, 0.32005], [1, 0, 0, 0])
right.stroke([0.0081, 0.05964, 0.00568], [0.23247, 6.13865, 17.34106], 22)
right.stroke([0.04251, -0.07849, 0.03359], [-16.93439, 19.15823, -26.65488], 22)
right.translate([-0.03509, 0.07483, -0.0344], [69.33257, -4.76315, 5.94317], 43)
right.translate([-0.00518, 0.00031, 0.00947], [12.3871, 2.51189, 3.15697], 44)
right.translate([0.00229, -0.00712, 0.00695], [-13.49963, -8.83177, -4.48783], 43)
right.translate([-0.003, -0.00349, 0.00181], [-11.67162, -9.74774, -4.54701], 44)
right.turn([-51.911, 14.4837, -15.09092], [0.06306, -0.03281, 0.00048], 44)
right.turn([41.99409, 5.999, 22.3389], [-0.06573, 0.02538, 0.00197], 43)
right.turn([-5.35359, -14.28593, -18.78498], [-0.00471, -0.06384, -0.03377], 44)
right.close_at(0)

run_together({'left': left, 'right': right}, 350, step=advance_frame)
