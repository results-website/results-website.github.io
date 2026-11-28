from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'tupperware'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48784, 0.18257, 0.32365], [1, 0, 0, 0])
left.hold(56)
left.translate([-0.00042, 0.0017, -0.0006], [-3.37022, -1.73326, -5.08487], 56)
left.translate([0.00019, -0.00088, -0.00045], [15.66495, -2.05645, 8.38613], 55)
left.translate([-0.00017, 1e-05, 0.00025], [-8.71037, 6.07742, -2.95078], 56)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47216, -0.18257, 0.31635], [1, 0, 0, 0])
right.turn([34.28401, 16.99203, 15.04999], [-0.00802, 0.01494, 0.00961], 56)
right.turn([-28.89792, -13.71828, 1.93706], [-5e-05, -0.00226, 0.00361], 56)
right.translate([0.0033, -0.00728, -0.01165], [-9.53926, -9.2163, -1.07868], 55)
right.translate([0.00922, -0.01444, -0.00065], [-4.99667, -10.83789, -8.29282], 56)

run_together({'left': left, 'right': right}, 224, step=advance_frame)
