from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'stool'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.45001, -0.20138, 0.31567], [1, 0, 0, 0])
right.translate([0.08133, 0.02038, 0.06264], [-4.29887, 6.90007, -10.80765], 32)
right.turn([-23.91359, -0.88826, 4.3858], [0.01266, 0.03236, 0.01896], 32)
right.translate([0.00696, -0.03, 0.01494], [-4.40395, -3.53268, -9.54024], 31)
right.translate([-0.07065, -0.04016, -0.05901], [17.33929, 2.29503, 7.33523], 32)
right.close_at(102)

run_together({'right': right}, 128, step=advance_frame)
