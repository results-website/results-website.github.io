from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'white USB'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.44444, -0.21321, 0.3127], [1, 0, 0, 0])
right.translate([0.10696, 0.1497, 0.02592], [-26.96152, -9.71837, 10.00429], 54)
right.translate([-0.04074, -0.0369, 0.02954], [-8.30136, -7.60522, 8.54556], 54)
right.translate([0.05309, 0.00335, -0.02481], [3.2279, 11.40697, -11.76262], 53)
right.translate([-0.11522, -0.09408, -0.03377], [20.18618, 9.02723, -3.69982], 54)
right.close_at(0)

run_together({'right': right}, 216, step=advance_frame)
