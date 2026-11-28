from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plug'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51418, 0.1914, 0.31761], [1, 0, 0, 0])
left.translate([0.13308, -0.0319, 0.00454], [19.71784, -18.25117, 12.87284], 47)
left.translate([-0.00059, 8e-05, 0.00015], [8.01503, -3.78026, -2.37339], 47)
left.hold(47)
left.translate([-0.11778, 0.03009, 0.00499], [-25.97477, 12.21461, -10.46383], 47)
left.open_at(27)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44582, -0.1914, 0.32239], [1, 0, 0, 0])
right.translate([0.12513, 0.03503, 0.03409], [-25.5131, -0.4994, -25.89833], 47)
right.translate([0.02348, 0.07236, 0.01815], [-17.25454, -21.67448, 19.82443], 47)
right.translate([-0.04278, -0.04053, -0.00589], [6.53214, -0.02151, -12.69562], 47)
right.stroke([0.04591, 0.01268, -0.02512], [10.767, 13.63228, -16.61634], 24)
right.stroke([-0.14596, -0.06779, -0.01574], [26.27702, 6.20677, 31.43905], 23)
right.close_at(0)

run_together({'left': left, 'right': right}, 189, step=advance_frame)
