from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'crayon'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48125, -0.1207, 0.31476], [1, 0, 0, 0])
right.lower(0.19767, [-0.03889, -0.07017], [-0.95929, 41.06441, -7.793], 75)
right.stroke([0.02461, 0.06862, -0.03202], [7.25341, 6.52398, 8.69897], 38)
right.stroke([-0.05058, -0.02434, 0.18125], [0.72484, -27.74148, -1.45491], 37)
right.stroke([0.0755, -0.03434, -0.17026], [-3.25076, 6.51335, -12.63055], 28)
right.stroke([-0.06146, 0.00902, 0.12012], [0.3545, 10.28802, 15.63288], 46)
right.stroke([0.05941, -0.00131, -0.10714], [-1.20871, -9.68857, -12.61483], 38)
right.stroke([-0.06424, 0.04194, 0.15527], [6.28555, -7.66768, 13.17867], 37)

run_together({'right': right}, 300, step=advance_frame)
