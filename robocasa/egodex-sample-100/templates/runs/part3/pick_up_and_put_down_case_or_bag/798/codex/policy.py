from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'bag'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.45769, -0.14259, 0.33533], [1, 0, 0, 0])
right.lift(0.04962, [0.04919, 0.02058], [-8.61589, -13.66908, -14.5586], 37)
right.lift(0.29412, [0.18521, 0.04668], [20.3852, 30.58837, 34.81025], 38)
right.stroke([-0.01671, 0.02081, 0.07834], [-0.16066, -28.94709, -14.47895], 18)
right.stroke([0.0181, 0.00957, -0.06028], [-2.51809, -4.35986, 6.37516], 19)
right.lower(0.28457, [-0.18426, -0.05694], [-5.69544, 21.93695, 19.14244], 38)
right.lower(0.09087, [-0.04216, -0.00613], [-1.37106, -6.53622, -22.78457], 37)
right.translate([0.01004, -0.01532, 0.01402], [1.78013, 0.54643, -15.24152], 37)
right.lift(0.31946, [0.21218, 0.10538], [-25.01705, -0.17112, 12.18754], 38)
right.lift(0.0805, [-0.00745, -0.02719], [36.94482, -11.39916, 5.34968], 37)
right.close_at(11)
right.open_at(39)
right.close_at(70)
right.open_at(133)
right.close_at(270)

run_together({'right': right}, 300, step=advance_frame)
