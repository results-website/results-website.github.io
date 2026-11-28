from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'beads'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.44427, -0.14751, 0.37836], [1, 0, 0, 0])
right.turn([24.24325, 1.6894, 1.54871], [-0.02106, -0.01432, 0.01392], 75)
right.translate([-0.13171, -0.03948, -0.06198], [-3.76653, 7.34211, -7.73065], 75)
right.lift(0.10122, [0.04159, 0.04222], [-2.2778, -15.88999, 18.72468], 74)
right.lower(0.03414, [0.00989, 0.00423], [-4.43451, 16.5011, -15.52459], 75)
right.close_at(0)

run_together({'right': right}, 300, step=advance_frame)
