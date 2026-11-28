from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'crayon'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48125, -0.1207, 0.31476], [1, 0, 0, 0])
right.lower(0.07516, [-0.01583, -0.00844], [-3.19431, 3.68278, -2.67687], 37)
right.lower(0.12251, [-0.02306, -0.06172], [2.78904, 37.15236, -6.31532], 38)
right.translate([0.02461, 0.06862, -0.03202], [7.25341, 6.52398, 8.69897], 37)
right.lift(0.18125, [-0.05058, -0.02434], [0.72484, -27.74148, -1.45491], 38)
right.lower(0.15935, [0.07326, -0.03639], [-4.39929, -3.88907, -9.70006], 37)
right.lift(0.10921, [-0.05921, 0.01106], [0.76864, 20.6145, 12.18116], 37)
right.lower(0.10714, [0.05941, -0.00131], [-1.20871, -9.68857, -12.61483], 38)
right.lift(0.15527, [-0.06424, 0.04194], [6.28555, -7.66768, 13.17867], 37)

run_together({'right': right}, 300, step=advance_frame)
