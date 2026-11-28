from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: None

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.46313, -0.18087, 0.31491], [1, 0, 0, 0])
right.lift(0.13617, [0.06532, 0.087], [-16.95433, 19.75891, 19.56649], 97)
right.stroke([0.0415, -0.03194, -0.07706], [-31.2888, 15.8246, -25.44138], 48)
right.stroke([-0.04554, 0.10126, 0.03877], [3.82439, -7.85297, 42.80569], 49)
right.stroke([-0.08136, 0.03163, -0.04315], [-18.5976, -16.4571, 10.05029], 12)
right.stroke([0.12709, -0.00813, 0.02514], [32.36189, 28.53941, -23.61954], 84)
right.translate([-0.10972, -0.11492, -0.01755], [7.42958, -20.12425, 0.41843], 97)
right.open_at(79)
right.close_at(222)
right.open_at(259)

run_together({'right': right}, 388, step=advance_frame)
