from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.03709, -0.00635, -0.06342], [-6.07107, 43.4554, 3.01553], 118)
    left.stroke([-0.01118, 0.00055, 0.04312], [7.61677, 4.75898, -23.04907], 17)
    left.stroke([0.02631, 0.01162, -0.05392], [-11.34093, -9.78285, 12.48486], 101)
    left.stroke([-0.02763, -0.02782, 0.06004], [5.38212, 3.99313, -28.88169], 34)
    left.lower(0.05885, [0.02984, 0.01281], [15.70119, -9.45743, 13.88081], 135)
    left.turn([-31.92425, -11.42154, 16.44973], [-0.02068, -0.00725, 0.04948], 135)
    left.close_at(0)
    left.open_at(323)
    left.close_at(493)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-34.29723, -26.02411, 3.49921], [-0.01298, 0.01086, 0.03574], 135)
    right.turn([48.56183, 13.33457, -16.4149], [0.01944, -0.0477, -0.03604], 135)
    right.stroke([0.08934, 0.05399, 0.04112], [-12.34156, 24.5458, 30.29019], 68)
    right.stroke([-0.08516, -0.03017, 0.02271], [12.79732, -14.28076, -15.88624], 67)
    right.turn([-20.7614, -19.74011, -9.08626], [-0.02037, 0.01667, -0.06677], 135)
    right.open_at(5)

    run_together({'left': left, 'right': right}, 541, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-19.74891, 15.96311, 2.6891], [0.01018, 0.01354, -0.00163], 74)
    right.stroke([0.04372, -0.02196, -0.02376], [-10.00365, -1.26406, -18.31721], 66)
    right.stroke([-0.0192, -0.00058, 0.0344], [-0.82537, -1.43443, 4.38003], 9)
    right.translate([0.01021, 0.08675, -0.01335], [5.34928, 13.02243, 25.74458], 75)
    right.translate([-0.00519, -0.05035, -0.02529], [-21.18602, -8.72943, -0.00763], 74)
    right.close_at(0)
    right.open_at(14)
    right.close_at(54)

    run_together({'right': right}, 299, step=advance_frame)
