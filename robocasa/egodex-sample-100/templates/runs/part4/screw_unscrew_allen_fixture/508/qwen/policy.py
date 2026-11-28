from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'screw'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41353, -0.17238, 0.30206], [1, 0, 0, 0])
right.stroke([0.10424, 0.09758, 0.01898], [-47.68731, 13.90895, -41.71758], 19)
right.stroke([-0.10054, -0.03478, -0.02441], [-25.93504, 3.7371, 39.87989], 136)
right.turn([81.05375, 26.88714, -3.16583], [0.02123, -0.02197, -0.04887], 155)
right.translate([0.00013, 0.05632, 0.04146], [-10.91889, -5.45939, 7.28823], 156)
right.stroke([0.01484, 0.00984, -0.03244], [4.57698, -1.79762, -2.84159], 136)
right.stroke([-0.07489, -0.06041, 0.08073], [16.70247, -14.68475, -7.58592], 19)
right.open_at(3)
right.close_at(89)

run_together({'right': right}, 622, step=advance_frame)
