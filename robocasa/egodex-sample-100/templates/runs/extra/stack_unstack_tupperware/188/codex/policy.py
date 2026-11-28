from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'clear tupperware'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.46567, -0.20271, 0.30888], [1, 0, 0, 0])
right.translate([0.0788, -0.05776, 0.00579], [-10.44335, 22.87046, 3.74107], 17)
right.translate([-0.06319, 0.09425, 0.08087], [7.29814, -29.20626, -5.11972], 17)
right.translate([0.07758, 0.27472, 0.1532], [-8.68759, 13.16667, -15.9799], 17)
right.translate([-0.01227, -0.16875, -0.12552], [-5.86957, -11.79624, 40.5443], 17)
right.lower(0.09095, [-0.00392, -0.04385], [-18.18108, 26.87221, 12.58294], 17)
right.lift(0.19647, [-0.04963, 0.12161], [27.72721, -24.75778, -36.15267], 17)
right.translate([0.07971, 0.08821, 0.05281], [-5.31159, 10.22879, -21.56195], 17)
right.lower(0.21577, [-0.07861, -0.15517], [-5.89615, -5.80302, 14.37472], 17)
right.open_at(5)

run_together({'right': right}, 137, step=advance_frame)
