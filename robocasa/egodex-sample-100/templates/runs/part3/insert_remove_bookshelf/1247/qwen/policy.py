from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'book'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41975, -0.2007, 0.3439], [1, 0, 0, 0])
right.stroke([0.0952, 0.06562, 0.00641], [-2.40952, 14.26084, -45.28067], 29)
right.stroke([-0.08672, -0.08032, -0.00383], [3.03129, -23.77338, 17.21147], 18)
right.stroke([0.015, -0.06387, -0.01018], [-2.28617, 40.42234, -9.19445], 18)
right.stroke([0.0852, 0.15293, 0.02368], [8.57425, -5.81104, 10.59793], 29)
right.stroke([-0.1089, -0.02758, -0.012], [17.80906, -8.97222, 2.98405], 18)
right.stroke([0.07371, 0.05946, 0.00206], [-32.38852, -6.9553, -2.02578], 30)
right.stroke([0.04038, -0.02053, 0.00019], [21.9911, 13.64033, -0.97492], 24)
right.stroke([-0.13837, -0.07407, -0.01054], [-32.88762, 19.90786, 13.17017], 23)
right.open_at(0)
right.close_at(39)
right.open_at(152)

run_together({'right': right}, 190, step=advance_frame)
