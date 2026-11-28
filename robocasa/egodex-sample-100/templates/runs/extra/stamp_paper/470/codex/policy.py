from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'stamp'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48, 0.0, 0.32], [1, 0, 0, 0])
right.turn([-31.01506, 35.86061, 16.24412], [-0.00533, 0.02766, 0.02052], 60)
right.translate([8e-05, 0.02831, -0.01191], [-21.83933, -8.74378, -2.04557], 60)
right.hold(59)
right.turn([28.31769, 7.39486, 10.7924], [-0.00053, 0.02055, -0.02441], 60)
right.translate([-0.0016, 0.00797, -0.00927], [-0.15457, -6.68427, 0.99658], 60)
right.turn([-24.94581, -0.30446, -2.64781], [-9e-05, 0.04489, 0.04113], 59)
right.translate([0.00437, -0.16978, -0.00084], [34.88487, 19.00783, -12.36444], 60)
right.stroke([0.00047, 0.04765, 0.00611], [-22.07985, 1.15884, 3.53222], 30)
right.stroke([-0.01532, -0.02669, 0.01712], [23.42715, -32.2787, -3.86971], 30)
right.close_at(0)
right.open_at(418)

run_together({'right': right}, 479, step=advance_frame)
