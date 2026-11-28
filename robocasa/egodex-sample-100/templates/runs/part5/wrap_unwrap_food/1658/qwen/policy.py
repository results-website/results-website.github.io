from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'chickenburger'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.48818, -0.17485, 0.31083], [1, 0, 0, 0])
right.stroke([0.0772, 0.07937, 0.01583], [-9.51199, 6.98278, -7.29358], 37)
right.stroke([-0.04492, -0.0793, -0.00758], [-8.30073, -6.85701, 8.96303], 37)
right.translate([0.06407, 0.07982, 0.03327], [-10.96399, 19.84801, -8.37435], 74)
right.stroke([0.05769, 0.0152, 0.0251], [3.15193, 3.44987, 6.69428], 38)
right.stroke([-0.07292, -0.00464, -0.0459], [-9.39497, -12.73975, -0.83658], 37)
right.turn([26.40392, -3.47009, 5.94278], [0.02062, -0.01419, 0.00862], 74)
right.translate([-0.03058, 0.06879, 0.00822], [-23.67427, -6.73744, 5.44151], 74)
right.lower(0.02253, [0.01743, -0.007], [0.70987, -1.02721, 0.2823], 75)
right.turn([27.16994, 22.62815, 6.93477], [-0.01243, -0.03895, -0.00199], 74)
right.translate([-0.06445, -0.02565, 0.01402], [-12.70546, -4.10355, -12.29954], 74)
right.open_at(51)

run_together({'right': right}, 595, step=advance_frame)
