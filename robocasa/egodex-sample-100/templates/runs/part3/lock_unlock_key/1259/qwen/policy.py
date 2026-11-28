from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'key'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48676, 0.17863, 0.31107], [1, 0, 0, 0])
left.turn([23.10696, -27.25389, -24.69561], [-0.01014, -0.01104, 0.00424], 45)
left.translate([-0.00435, 0.001, -0.00015], [-6.4983, 2.67878, 0.10454], 45)
left.translate([-0.00354, -0.00338, -0.00021], [-6.88381, -2.62492, -2.01279], 44)
left.turn([9.38445, 17.47103, 17.53579], [0.00774, 0.00642, -0.00021], 45)
left.open_at(11)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47324, -0.17863, 0.32893], [1, 0, 0, 0])
right.translate([-0.02374, 0.03983, 0.02314], [4.87727, 13.14419, 13.3761], 45)
right.translate([-0.006, 0.00741, -0.00697], [1.96183, -11.57944, 3.50326], 45)
right.turn([16.32437, 26.54587, -1.30979], [-0.00131, -0.00252, 0.00632], 44)
right.turn([-14.62137, -18.61776, -17.03914], [0.01857, -0.03035, -0.01558], 45)

run_together({'left': left, 'right': right}, 180, step=advance_frame)
