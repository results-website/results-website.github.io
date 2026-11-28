from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'remote'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.34229, -0.13771, 0.25449], [1, 0, 0, 0])
right.stroke([0.00904, 0.12046, 0.04429], [-12.49, 28.47636, 15.25666], 30)
right.stroke([0.01602, -0.05521, 0.02549], [75.14663, -7.59741, -14.85322], 29)
right.translate([-0.00983, -0.0103, 0.01602], [10.62398, 0.90837, 7.97137], 59)
right.turn([-62.44816, -4.59086, -4.59656], [-0.02051, 0.04712, 0.02344], 58)
right.lower(0.0487, [0.01008, -0.02698], [19.03406, -7.46316, 2.24291], 59)
right.close_at(8)
right.open_at(21)

run_together({'right': right}, 236, step=advance_frame)
