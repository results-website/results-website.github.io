from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'screw'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41353, -0.17238, 0.30206], [1, 0, 0, 0])
right.translate([-0.02465, 0.11173, 0.06582], [-52.10534, -19.40179, -35.73235], 75)
right.stroke([0.02765, -0.18304, -0.08517], [-4.98214, 49.45285, -17.46355], 18)
right.stroke([-0.04554, 0.23757, 0.04552], [-49.84276, -25.11255, 65.45909], 56)
right.lower(0.06188, [0.01518, -0.06687], [80.37801, 38.79474, -11.67633], 75)
right.turn([21.49303, 13.24209, 7.90912], [0.0069, 1e-05, -0.00513], 74)
right.translate([0.03645, -0.13703, 0.01457], [-42.72389, 19.80417, -35.14], 75)
right.translate([-0.04292, 0.19878, 0.03982], [37.69672, -11.00618, 45.72166], 75)
right.lower(0.04293, [0.01778, 0.01823], [-1.53556, -6.13706, -12.3219], 74)
right.lift(0.07966, [-0.02514, -0.06002], [15.28238, -25.50355, -9.38992], 75)
right.open_at(5)
right.close_at(79)

run_together({'right': right}, 598, step=advance_frame)
