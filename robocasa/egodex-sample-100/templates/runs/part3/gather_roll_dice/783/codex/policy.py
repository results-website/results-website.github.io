from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'dice'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48869, -0.16699, 0.31875], [1, 0, 0, 0])
right.translate([0.13661, 0.05882, 0.03546], [-21.72109, 14.28694, -2.39541], 26)
right.translate([0.04052, 0.04655, 0.00682], [-16.72337, 15.63068, -2.42676], 27)
right.turn([53.4981, 6.5817, 0.10459], [-0.0201, -0.02277, 0.03594], 26)
right.turn([-49.69868, -14.58848, 16.82594], [0.00057, 0.03134, -0.01348], 27)
right.turn([134.41266, -2.5993, -34.40315], [-0.05332, 0.00485, 0.03558], 26)
right.turn([-51.18548, 6.65035, 3.72236], [0.0106, 0.0215, -0.0522], 26)
right.turn([-19.79783, 5.20378, 16.24702], [-0.0014, 0.0167, -0.00576], 27)
right.translate([-0.09194, -0.11527, -0.03688], [-16.88624, -15.70894, 3.80213], 26)
right.close_at(0)

run_together({'right': right}, 212, step=advance_frame)
