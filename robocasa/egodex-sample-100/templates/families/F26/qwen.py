from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.04534, -0.10412, 0.06965], [-32.30009, 36.31548, -0.30709], 93)
    left.stroke([-0.01912, 0.12486, 0.19457], [-2.74593, -25.77344, 33.64853], 35)
    left.stroke([-0.0957, -0.0125, -0.19602], [65.16394, 18.48809, -38.66608], 58)
    left.translate([0.04594, -0.18162, -0.04117], [-37.62323, 2.45087, 10.93212], 94)
    left.stroke([-0.1748, 0.14414, 0.10294], [5.35248, -39.34174, -32.95464], 46)
    left.stroke([0.18763, 0.00744, -0.09073], [-29.2769, 64.20741, 35.00739], 47)
    left.close_at(1)
    left.open_at(345)
    left.close_at(363)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.18414, [0.09044, 0.05811], [-37.0554, 4.01409, 7.74368], 93)
    right.translate([-0.2841, -0.07658, -0.15702], [39.95603, 25.17348, 0.33665], 93)
    right.stroke([0.18331, 0.11198, 0.0262], [-43.55031, -9.90478, 7.20678], 47)
    right.stroke([-0.05813, -0.03749, -0.03819], [36.36044, -4.43739, -7.26703], 47)
    right.stroke([-0.1797, -0.05436, 0.11777], [-35.61309, -33.12878, 29.74934], 46)
    right.stroke([0.22508, 0.00345, -0.07398], [24.21827, 34.20603, -29.85289], 47)
    right.close_at(4)
    right.open_at(18)
    right.close_at(32)
    right.open_at(349)

    run_together({'left': left, 'right': right}, 374, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lift(0.25109, [-0.01737, 0.07505], [-8.12493, -34.94071, 20.45583], 64)
    left.lower(0.22951, [-0.12918, 0.11833], [-61.67154, 29.50739, -13.10732], 64)
    left.stroke([0.16816, -0.18761, 0.08538], [33.90575, 28.45253, -11.28651], 32)
    left.stroke([-0.18942, 0.0915, -0.09668], [8.39501, -16.57126, -22.45047], 31)
    left.translate([0.11328, -0.13584, 0.04218], [16.06691, -3.29821, -3.92573], 64)
    left.close_at(26)
    left.open_at(162)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.27309, [-0.07464, -0.09312], [-27.91288, -9.97855, -14.13698], 64)
    right.lower(0.22061, [0.0311, -0.05223], [31.15875, 37.68914, 21.96225], 64)
    right.stroke([0.07768, 0.02629, -0.02852], [-21.15848, 1.81526, -15.23203], 32)
    right.stroke([-0.12772, 0.10392, 0.04189], [-0.63681, 17.97513, 13.0021], 31)
    right.stroke([0.0105, 0.15253, -0.0451], [-10.72534, -50.71517, 13.87202], 32)
    right.stroke([-0.02111, -0.13322, 0.00479], [29.3941, 8.57443, -19.52048], 32)
    right.close_at(22)
    right.open_at(217)

    run_together({'left': left, 'right': right}, 256, step=advance_frame)
