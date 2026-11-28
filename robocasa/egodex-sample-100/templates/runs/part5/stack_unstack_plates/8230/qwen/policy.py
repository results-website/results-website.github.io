from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plates'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48, 0.0, 0.32], [1, 0, 0, 0])
right.translate([0.02914, -0.03201, 0.0194], [9.27027, 21.75254, 0.02579], 20)
right.turn([-35.63827, 4.08195, 29.37435], [0.00191, 0.05816, 0.01745], 20)
right.turn([-15.00392, -8.10437, -24.89297], [0.00766, 0.0264, -0.00799], 21)
right.turn([40.21851, -0.52534, 12.24452], [0.00182, -0.01428, -0.00276], 20)
right.open_at(41)

run_together({'right': right}, 82, step=advance_frame)
