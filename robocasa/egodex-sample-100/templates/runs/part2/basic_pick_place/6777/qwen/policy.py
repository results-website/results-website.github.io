from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'wooden piece'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.60122, -0.16321, 0.3333], [1, 0, 0, 0])
right.lift(0.1077, [0.01839, 0.0572], [-12.28678, 2.69433, 15.19941], 21)
right.translate([0.04267, 0.12446, -0.0338], [-33.92329, 19.75023, 6.58046], 21)
right.stroke([0.01542, 0.10724, 0.01178], [12.36937, -3.52656, 10.44819], 12)
right.stroke([-0.02718, -0.02416, 0.00905], [3.21487, -2.16516, 4.48629], 8)
right.translate([-0.06197, -0.20901, -0.08771], [26.54489, -5.75059, -28.24287], 21)
right.close_at(0)

run_together({'right': right}, 84, step=advance_frame)
