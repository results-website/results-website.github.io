from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.0952, 0.06562, 0.00641], [-2.40952, 14.26084, -45.28067], 29)
    right.stroke([-0.08672, -0.08032, -0.00383], [3.03129, -23.77338, 17.21147], 18)
    right.stroke([0.015, -0.06387, -0.01018], [-2.28617, 40.42234, -9.19445], 18)
    right.stroke([0.0852, 0.15293, 0.02368], [8.57425, -5.81104, 10.59793], 29)
    right.stroke([-0.1089, -0.02758, -0.012], [17.80906, -8.97222, 2.98405], 18)
    right.stroke([0.07371, 0.05946, 0.00206], [-32.38852, -6.9553, -2.02578], 30)
    right.stroke([0.04038, -0.02053, 0.00019], [21.9911, 13.64033, -0.97492], 24)
    right.stroke([-0.13837, -0.07407, -0.01054], [-32.88762, 19.90786, 13.17017], 23)
    right.open_at(0)
    right.close_at(39)
    right.open_at(152)

    run_together({'right': right}, 190, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.04784, 0.14647, 0.01878], [-28.05859, -14.72618, -0.86998], 31)
    right.stroke([0.02328, 0.06887, -0.02402], [-25.60094, 1.80268, 6.44219], 12)
    right.stroke([0.02591, -0.13522, 0.00271], [66.9685, 10.15595, -39.7877], 19)
    right.stroke([-0.07946, -0.06073, -0.00809], [-29.72186, 12.11948, 6.03523], 19)
    right.stroke([0.07604, 0.05916, 0.03179], [8.97943, 8.84675, -0.76264], 12)
    right.turn([-28.97676, -14.52334, 20.30699], [-0.06034, -0.01011, -0.03816], 31)
    right.open_at(0)

    run_together({'right': right}, 125, step=advance_frame)
