from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'coins'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.44039, -0.22297, 0.32115], [1, 0, 0, 0])
right.translate([0.06775, 0.08274, 0.0204], [10.88914, 2.84559, -2.28152], 49)
right.lower(0.03013, [0.03075, -0.01514], [0.04219, 21.22276, 2.74024], 49)
right.translate([-0.10664, 0.04914, -0.0216], [-19.26976, 0.74777, 8.9748], 49)
right.stroke([0.04031, 0.10138, -0.00161], [0.15692, -3.02687, 18.90156], 31)
right.stroke([-0.08006, -0.13414, -0.01604], [-16.44367, -12.78847, -7.94725], 18)

run_together({'right': right}, 197, step=advance_frame)
