from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([27.07688, -14.47475, -10.18326], [0.00696, -0.05412, 0.03577], 203)
    left.stroke([0.06714, 0.01051, 0.00641], [7.28036, -3.82482, -5.95784], 127)
    left.stroke([-0.07189, -0.0108, -0.02076], [-9.64192, 1.00178, -1.29935], 76)
    left.stroke([0.0113, -0.09039, 0.04335], [3.67945, 9.28459, -6.30506], 152)
    left.stroke([-0.02525, 0.08508, -0.04438], [-23.15566, 8.89879, 1.79371], 50)
    left.translate([-0.00271, 0.04975, -0.01702], [2.30776, 3.93076, 21.06037], 203)
    left.close_at(0)
    left.open_at(614)
    left.close_at(746)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.11571, 0.06776, 0.0375], [11.01266, 14.96717, -7.16741], 51)
    right.stroke([-0.09253, -0.02422, -0.01352], [-35.45991, -24.89198, 29.61564], 152)
    right.translate([0.02846, 0.09877, 0.02643], [-11.06326, 15.45016, 0.51925], 203)
    right.stroke([-0.02024, -0.1113, 0.00186], [38.65805, 25.60893, -13.32801], 152)
    right.stroke([-0.03314, 0.07408, 0.00786], [-6.90175, -19.82908, 2.56606], 50)
    right.translate([-0.01258, -0.07997, -0.05917], [1.9033, -10.1279, -18.81358], 203)
    right.close_at(0)
    right.open_at(104)
    right.close_at(136)

    run_together({'left': left, 'right': right}, 812, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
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
