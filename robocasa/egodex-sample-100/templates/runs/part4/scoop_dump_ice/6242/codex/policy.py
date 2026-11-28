from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cup'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.52011, 0.20679, 0.31816], [1, 0, 0, 0])
left.turn([3.41489, 1.61856, 39.78815], [-0.02387, 0.03236, -0.00576], 10)
left.translate([0.09793, 0.00792, -0.00187], [-2.39379, -4.29512, -3.90784], 10)
left.lift(0.0891, [0.03306, -0.01656], [29.01257, -8.27112, -7.37363], 10)
left.translate([0.01881, -0.03032, 0.02539], [17.07358, -0.3116, -1.95526], 10)
left.translate([0.00726, -0.00164, 0.00122], [17.52902, -6.95305, -3.70773], 11)
left.turn([-35.63234, 4.40193, 6.14218], [-0.02453, 0.02803, -0.01344], 10)
left.lower(0.09125, [-0.07726, 0.04257], [-33.62066, 15.0243, -2.69751], 10)
left.translate([-0.10609, -0.00665, 0.00158], [14.2727, 10.51031, 5.15776], 10)
left.close_at(0)
left.open_at(10)

run_together({'left': left}, 82, step=advance_frame)
