from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'fishtail'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.52684, 0.17803, 0.31513], [1, 0, 0, 0])
left.translate([0.02301, -0.07568, 0.00154], [-6.92945, -8.83643, -11.58099], 76)
left.translate([0.03306, -0.02037, 0.0003], [9.54354, -0.16583, 16.20371], 76)
left.stroke([-0.08156, 0.02978, 0.00282], [-8.77847, 3.44186, -21.26109], 19)
left.stroke([0.0404, 0.00545, 0.0039], [22.21817, 1.5879, 8.06048], 58)
left.translate([-0.02798, 0.07998, -0.01037], [-27.09481, -2.33274, 0.95562], 76)
left.close_at(18)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.43316, -0.17803, 0.32487], [1, 0, 0, 0])
right.translate([0.04557, 0.05797, 0.00401], [-5.3551, 7.61084, 18.42133], 76)
right.lift(0.05119, [0.01222, -0.02035], [1.2538, 16.41094, 6.07997], 76)
right.stroke([-0.06112, 0.01538, -0.0507], [-11.69326, -18.54921, 0.07398], 19)
right.stroke([0.03333, -0.01146, 0.00235], [-5.35765, -0.34512, 0.1377], 58)
right.translate([-0.0802, -0.0622, -0.00238], [14.56423, -1.4522, -9.65979], 76)
right.close_at(10)

run_together({'left': left, 'right': right}, 306, step=advance_frame)
