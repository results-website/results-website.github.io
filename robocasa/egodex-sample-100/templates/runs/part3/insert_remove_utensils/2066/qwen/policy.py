from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'utensils'

left = ArmPlan(goto_pose, open_gripper, close_gripper)
left.begin(0, [0.46965, 0.2135, 0.32596], [1, 0, 0, 0])
left.translate([0.00878, -0.06037, 0.01873], [-15.64831, 11.80231, 0.57832], 82)
left.translate([-0.05266, -0.06808, -0.00475], [36.07185, -5.4944, 0.0898], 81)
left.stroke([0.05748, 0.06466, -0.00673], [-35.64501, 43.70525, 34.31119], 40)
left.stroke([-0.04178, -0.03473, 0.01156], [-20.51158, -28.57386, -17.37832], 41)
left.stroke([0.03926, 0.06441, 0.0132], [80.24313, -53.92419, -149.72621], 62)
left.stroke([-0.01902, -0.03808, -0.02627], [-68.35068, 52.18507, 136.44534], 20)
left.open_at(21)

run_together({'left': left}, 327, step=advance_frame)
