from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'scrub'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.49017, 0.12203, 0.32341], [1, 0, 0, 0])
left.stroke([-0.00166, 0.06252, -0.05381], [12.46332, -4.11256, 19.59288], 38)
left.stroke([0.03051, -0.0175, 0.04306], [-1.36164, 0.37728, -3.08856], 37)
left.stroke([0.0601, -0.143, -0.03232], [-11.42789, -15.3498, -10.62948], 28)
left.stroke([-0.0931, 0.15091, -0.01209], [5.9988, 3.27188, 4.61252], 47)
left.stroke([0.0267, 0.048, 0.07413], [1.39938, 0.14279, 27.14457], 65)
left.stroke([0.02074, -0.06468, -0.03187], [10.80897, 1.52478, -9.9224], 9)
left.turn([17.53151, 10.97704, -20.12192], [-0.03029, -0.03093, -0.02512], 75)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.46983, -0.12203, 0.31659], [1, 0, 0, 0])
right.translate([0.02342, -0.00656, 0.00247], [-13.82865, -6.26061, -9.49389], 75)
right.stroke([-0.02676, -0.04438, 0.02252], [11.95447, -10.09736, -5.70145], 19)
right.stroke([0.01826, 0.04884, -0.02443], [-13.19934, 8.14659, 2.24131], 56)
right.turn([33.2857, 7.49824, 2.20959], [-0.00022, -0.04614, 0.0009], 74)
right.hold(75)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
