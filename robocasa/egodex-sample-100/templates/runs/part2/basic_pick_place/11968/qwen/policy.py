from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'baguette'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41472, -0.15054, 0.37807], [1, 0, 0, 0])
right.lift(0.34374, [0.2344, 0.06726], [12.01522, 16.94136, 20.0874], 75)
right.stroke([0.00139, 0.03038, 0.01806], [-0.45023, -33.49772, -7.62652], 38)
right.stroke([-0.18426, -0.05694, -0.28457], [-5.69544, 21.93695, 19.14244], 37)
right.lower(0.07685, [-0.03211, -0.02145], [-0.59141, -5.46963, -38.09645], 74)
right.lift(0.39996, [0.20472, 0.0782], [10.73078, -16.07848, 14.09946], 75)
right.close_at(11)
right.open_at(39)
right.close_at(70)
right.open_at(133)
right.close_at(270)

run_together({'right': right}, 300, step=advance_frame)
