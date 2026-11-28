from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'coins'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51961, 0.22297, 0.31885], [1, 0, 0, 0])
left.translate([0.11222, -0.08778, 0.03821], [38.42345, 17.85568, 7.87303], 27)
left.translate([0.00315, -0.00393, 0.00224], [10.56202, -0.5713, -3.59353], 27)
left.hold(28)
left.turn([-35.23841, -1.34862, -0.05812], [-0.04668, 0.05542, 0.0101], 27)
left.close_at(0)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44039, -0.22297, 0.32115], [1, 0, 0, 0])
right.translate([0.15247, 0.14303, 0.03576], [47.44961, 28.95515, 13.30217], 27)
right.translate([0.00091, 0.00419, 0.00566], [9.02038, -1.53416, -16.04675], 27)
right.hold(28)
right.translate([-0.10391, -0.0852, -0.02378], [-40.03955, -22.45725, 13.47154], 27)
right.close_at(0)

run_together({'left': left, 'right': right}, 110, step=advance_frame)
