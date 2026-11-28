from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'beads'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.47324, -0.1432, 0.32005], [1, 0, 0, 0])
right.turn([56.08787, 14.73483, 25.23847], [0.00764, 0.02389, 0.00533], 81)
right.translate([-0.00146, -0.00735, 0.01026], [-6.5572, -2.60268, -9.25084], 81)
right.turn([-54.57051, 5.70073, -12.26404], [0.03382, -0.01976, -0.00391], 81)
right.stroke([-0.04781, 0.04684, 0.00701], [68.50171, 14.34605, 27.43255], 40)
right.stroke([-0.00259, -0.03053, -0.01847], [-3.5967, -2.88424, -8.99162], 41)

run_together({'right': right}, 325, step=advance_frame)
