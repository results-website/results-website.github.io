from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'book'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.41975, -0.2007, 0.3439], [1, 0, 0, 0])
right.translate([0.09493, 0.06115, 0.01952], [1.98941, 13.64891, -38.14509], 23)
right.translate([-0.07614, -0.04325, -0.00461], [4.36518, -25.75832, 11.25244], 23)
right.stroke([0.01783, -0.06592, -0.013], [-25.14354, 13.98571, 6.06173], 11)
right.stroke([-0.00491, 0.04513, 0.00545], [-7.94281, 10.86888, -0.17003], 11)
right.translate([0.07957, 0.09421, 0.01028], [30.35138, 10.17808, -12.74466], 23)
right.translate([-0.11869, -0.05286, -0.00546], [-17.72978, -17.00404, 9.85408], 23)
right.translate([0.08753, 0.04799, 0.0094], [-2.90178, 12.49849, -5.01862], 22)
right.turn([27.18529, 2.3477, -3.59011], [0.0359, 0.00589, 0.00168], 23)
right.translate([-0.15135, -0.06522, -0.03552], [-42.22284, 10.26356, 25.17192], 23)
right.open_at(0)
right.close_at(37)
right.open_at(84)
right.close_at(110)
right.open_at(146)

run_together({'right': right}, 183, step=advance_frame)
