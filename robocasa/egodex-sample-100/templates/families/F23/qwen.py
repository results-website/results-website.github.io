from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.03196, -0.17806, 0.02288], [-0.1002, 6.49342, -1.34426], 250)
    left.stroke([-0.05739, 0.25329, -0.02204], [3.15948, -9.10247, 12.32381], 150)
    left.translate([-0.00071, -0.00068, 0.0059], [2.70812, -7.03679, 0.02441], 399)
    left.stroke([-0.06707, -0.21851, -0.0032], [33.03044, -6.72664, -14.43945], 299)
    left.stroke([0.03425, 0.17014, 0.00472], [7.09907, -6.42886, -2.07587], 100)
    left.stroke([0.12895, -0.04067, 0.00219], [-24.82318, 25.15633, 16.91469], 100)
    left.stroke([-0.11397, -0.00317, -0.00854], [-16.792, -4.76709, -11.32483], 300)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.04074, 0.29241, 0.02556], [-11.33879, -0.06542, 46.86352], 300)
    right.stroke([-0.05118, -0.37472, 0.07168], [-18.39946, -15.19099, -81.08438], 100)
    right.stroke([0.0859, 0.40434, -0.055], [-22.64792, 34.26971, 39.86667], 249)
    right.stroke([0.08923, -0.13878, -0.00827], [40.5468, -2.6628, -30.61921], 150)
    right.stroke([0.03624, 0.24127, 0.08565], [-5.04877, -1.18808, 42.80216], 249)
    right.stroke([-0.08339, -0.34093, -0.07103], [-28.78529, -11.75286, -11.27548], 150)
    right.stroke([0.00162, 0.15793, -0.03353], [32.86757, -6.90728, 7.02217], 300)
    right.stroke([-0.14166, -0.17502, -0.00868], [17.16696, -3.42587, -15.474], 100)
    right.close_at(0)
    right.open_at(50)
    right.close_at(107)
    right.open_at(296)
    right.close_at(370)
    right.open_at(728)
    right.close_at(845)
    right.open_at(1262)
    right.close_at(1455)

    run_together({'left': left, 'right': right}, 1599, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.03516, -0.20561, 0.02635], [-13.5131, 18.07033, 1.68531], 142)
    left.stroke([-0.0569, 0.19212, -0.01858], [6.95353, -20.90263, 9.43011], 237)
    left.translate([-0.01681, -0.00646, -0.00177], [6.19091, -7.23859, -6.95394], 379)
    left.stroke([0.01726, -0.0633, 0.01849], [23.00482, -20.33548, 11.81134], 331)
    left.stroke([-0.00577, 0.1326, -0.00762], [2.41875, 12.82579, -6.80046], 47)
    left.translate([0.09901, -0.04728, 0.00097], [-13.62243, 18.28873, 4.94399], 379)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.14583, -0.04368, 0.01353], [-12.66196, 10.5367, -12.65255], 95)
    right.stroke([0.34021, 0.10218, 0.07128], [-1.58999, 28.60451, 8.29644], 284)
    right.stroke([-0.16646, -0.05231, -0.00546], [-0.34914, 12.96566, 17.8466], 237)
    right.stroke([0.16288, 0.15807, -0.00844], [11.24451, -16.4458, -3.1209], 142)
    right.stroke([0.14229, 0.17115, 0.09798], [12.79923, 0.32865, -2.27406], 284)
    right.stroke([-0.22291, -0.28536, -0.1115], [-32.91858, -16.51489, 2.49927], 94)
    right.stroke([0.05016, 0.13868, -0.01113], [-3.19238, -15.18111, -0.20184], 47)
    right.stroke([-0.11024, -0.19463, -0.03127], [48.80295, 9.28391, -11.93831], 332)
    right.close_at(0)
    right.open_at(170)
    right.close_at(295)
    right.open_at(882)
    right.close_at(957)
    right.open_at(1265)
    right.close_at(1487)

    run_together({'left': left, 'right': right}, 1516, step=advance_frame)
