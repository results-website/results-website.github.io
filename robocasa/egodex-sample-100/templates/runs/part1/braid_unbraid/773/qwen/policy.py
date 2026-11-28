from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'fishtail'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.52684, 0.17803, 0.31513], [1, 0, 0, 0])
left.stroke([-0.04025, -0.06554, 0.00838], [4.85644, -4.22346, -25.08874], 66)
left.stroke([0.04801, 0.01425, -0.00435], [-0.42613, -4.14107, 16.68035], 22)
left.stroke([-0.03514, 0.01735, 0.00188], [-5.41872, 1.79693, -12.19421], 78)
left.stroke([0.03658, -0.01818, -0.00083], [9.93944, -1.92604, 13.75674], 11)
left.stroke([-0.05195, 0.02882, 0.00229], [-1.83553, 2.53051, -9.29355], 78)
left.stroke([0.03909, -0.0298, 0.0008], [-5.15544, 11.72228, 3.2454], 11)
left.translate([-0.0188, 0.07861, -0.00939], [-9.80672, -11.11219, 1.47764], 88)
left.close_at(12)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.43316, -0.17803, 0.32487], [1, 0, 0, 0])
right.stroke([0.03802, 0.09008, 0.01988], [-6.60417, 15.31253, 20.15116], 33)
right.stroke([0.01267, -0.03444, 0.01823], [5.9024, 1.77739, -5.44466], 55)
right.stroke([-0.06162, -0.0045, -0.02404], [-12.7304, 1.203, 21.01835], 33)
right.stroke([0.0444, 0.01383, -0.0015], [-1.82467, -5.32896, -5.41551], 56)
right.stroke([-0.07498, -0.0155, 0.00412], [2.22361, 0.88087, 4.07681], 22)
right.stroke([0.0662, 0.00624, -0.00423], [-8.54678, -1.92406, -0.82108], 67)
right.translate([-0.05578, -0.05512, -0.00605], [19.08067, -11.02748, -16.51515], 88)
right.open_at(4)
right.close_at(18)

run_together({'left': left, 'right': right}, 355, step=advance_frame)
