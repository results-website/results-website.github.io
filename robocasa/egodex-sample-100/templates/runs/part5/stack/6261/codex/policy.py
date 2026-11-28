from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.38911, -0.14191, 0.37207], [1, 0, 0, 0])
right.hold(7)
right.lift(0.0769, [0.02449, 0.02568], [-17.74651, -3.13591, 3.98175], 7)
right.translate([0.02808, 0.05553, 0.01858], [-19.6363, 5.05898, 8.25079], 7)
right.lower(0.03146, [0.0179, 0.0224], [-10.78772, 5.00333, 0.96163], 7)
right.lift(0.03798, [0.03183, 0.00743], [4.64339, -4.62565, -5.25702], 6)
right.translate([0.01806, -0.02485, -0.01206], [0.41462, -2.76402, -8.7481], 7)
right.translate([-0.02627, -0.03514, -0.00261], [5.4118, -0.67856, -0.77965], 7)
right.translate([-0.06206, -0.02427, -0.01165], [4.35589, -3.26604, 4.08326], 7)
right.open_at(2)
right.close_at(23)

run_together({'right': right}, 56, step=advance_frame)
