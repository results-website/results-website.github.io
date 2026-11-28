from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.00451, 0.0481, -0.01528], [-20.72767, -6.14857, -0.06022], 16)
    right.turn([-22.13401, -21.6113, -12.1555], [0.02844, 0.03152, 0.00053], 16)
    right.translate([-0.05786, -0.00736, 0.02238], [-10.44349, -0.35656, 10.85121], 16)
    right.turn([7.32734, 34.72336, 6.45047], [0.00141, -0.00406, -0.01188], 16)
    right.translate([0.01516, -0.01934, 0.00319], [13.58405, -11.89349, -5.61761], 17)
    right.translate([-0.00185, -0.0498, 0.01701], [0.14326, -17.76606, -5.4697], 16)
    right.translate([-0.00546, 0.04946, -0.02144], [-2.43122, 17.52557, 9.32], 16)
    right.translate([0.00953, -0.02768, 0.00378], [9.88619, 13.09528, -4.81215], 16)
    right.close_at(4)

    run_together({'right': right}, 130, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01776, 0.09675, -0.00193], [-8.16798, 18.32152, 20.14614], 17)
    right.turn([34.93603, 32.32989, -2.5522], [0.00428, 0.02332, -0.00535], 17)
    right.lift(0.05514, [-0.04772, -0.02176], [-18.59523, -42.81285, -12.10203], 17)
    right.turn([-68.70344, 14.64574, -12.8449], [0.04747, 0.01296, 0.0333], 17)
    right.translate([-0.00457, -0.10536, -0.04107], [-5.38615, 5.24312, -21.43518], 18)
    right.translate([-0.07523, 0.0994, -0.00319], [3.14764, -24.92995, 33.72964], 17)
    right.translate([0.08458, 0.01247, -0.00882], [-0.38814, -0.18664, -3.27558], 17)
    right.translate([-0.003, -0.11758, -0.00697], [45.03329, -14.72295, -2.64849], 17)
    right.close_at(0)

    run_together({'right': right}, 138, step=advance_frame)

def variant_3(start):
    """Pool C using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.0631, 0.04209, -0.00917], [-26.78374, -15.18906, -8.81646], 25)
    right.translate([-0.07296, -0.0083, 0.01581], [7.37354, 7.69878, 1.24127], 25)
    right.turn([-8.99145, 1.04767, 22.68934], [-0.03975, 0.04021, 0.00715], 26)
    right.translate([0.06096, -0.05919, -0.01619], [22.1426, 24.01514, -27.91029], 25)
    right.close_at(0)
    right.open_at(51)
    right.close_at(68)

    run_together({'right': right}, 102, step=advance_frame)
