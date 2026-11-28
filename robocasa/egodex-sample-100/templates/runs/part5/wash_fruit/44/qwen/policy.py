from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'fruit'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.47431, -0.06978, 0.32422], [1, 0, 0, 0])
right.turn([-22.1337, -8.73166, -7.87546], [-0.02928, -0.0038, 0.00535], 75)
right.translate([0.0095, -0.07239, 0.0537], [9.10613, -23.52646, 3.04762], 75)
right.lower(0.11189, [-0.00992, 0.0471], [-16.64762, -0.38665, -5.44776], 74)
right.stroke([0.07086, 0.0408, -0.02546], [20.38489, 30.38951, 7.12136], 47)
right.stroke([-0.10564, -0.01132, 0.03582], [-1.08428, -4.02985, -5.18716], 28)
right.close_at(177)
right.open_at(244)

run_together({'right': right}, 300, step=advance_frame)
