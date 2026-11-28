from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.45134, 0.00435, 0.24324], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.03682, 0.03459, -0.00567], turn_deg=[-0.98672, 1.05518, 14.37559], frames=4)
    left.translate([-0.04873, -0.006, -0.0075], turn_deg=[-0.42022, -3.05029, -14.49947], frames=7)
    left.translate([0.06504, 0.11328, 0.04014], turn_deg=[-17.25198, -18.9476, 30.15895], frames=12)
    left.translate([0.00406, 0.00674, -0.00421], turn_deg=[2.04792, 1.84169, 2.15768], frames=21)
    left.translate([-0.00893, -0.01483, 0.00229], turn_deg=[-1.75213, 0.30934, -4.8149], frames=4)
    left.translate([-0.07045, -0.10627, -0.0111], turn_deg=[4.47078, 4.10101, -28.75106], frames=5)
    left.translate([-0.00394, -0.01679, -0.01309], turn_deg=[4.46502, 2.56945, -1.37749], frames=2)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.09931, 0.08426, -0.00903], [2.31303, 2.30301, 27.18638], 7),
        ([-0.0679, -0.06681, 0.00924], [1.35892, -2.92529, -20.93148], 7),
        ([0.05631, 0.07808, -0.01212], [2.81998, -1.20002, 19.5341], 7),
        ([-0.07928, -0.08764, 0.00973], [-3.3736, -1.00087, -24.12507], 6),
        ([0.05475, 0.04245, -0.00061], [2.01794, -1.43387, 17.22661], 6),
        ([-0.06946, -0.05094, 0.00107], [0.92419, -2.17524, -21.98134], 6),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.10302, 0.15513, 0.02666], turn_deg=[-6.43404, -9.82727, 34.20906], frames=7)
    left.lift(meters=0.05647, drift_xy=[0.00117, 0.05055], turn_deg=[-24.6274, -13.97856, 9.58398], frames=6)
    left.translate([0.00127, -0.01643, -0.01506], turn_deg=[5.45106, 2.85162, -0.53657], frames=35)
    left.translate([-0.09969, -0.16839, -0.06125], turn_deg=[23.02492, 15.43714, -40.54549], frames=13)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.07516, 0.09928, -0.00632], [3.70966, 1.35114, 27.56952], 8),
        ([-0.06438, -0.09175, 0.00723], [-0.939, -3.34908, -23.11573], 8),
        ([0.07152, 0.09899, -0.00325], [4.45275, 0.12636, 24.79737], 8),
        ([-0.06194, -0.08839, 0.00184], [-5.73422, 0.61456, -19.78644], 9),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.08045, 0.17711, 0.07088], turn_deg=[-28.52012, -13.18143, 39.94995], frames=11)
    left.translate([0.00336, 0.00768, -0.00653], turn_deg=[-1.95498, 1.69169, 1.49048], frames=24)
    left.close_at(frame=226)
    left.translate([-0.00575, -0.03143, -0.01162], turn_deg=[5.65992, 3.24626, -10.05269], frames=6)
    left.translate([-0.10955, -0.1682, -0.04769], turn_deg=[17.73534, 6.44998, -44.01434], frames=11)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.0857, 0.10607, -0.00456], [0.44762, 4.30269, 30.12543], 9),
        ([-0.04821, -0.07363, 0.00383], [2.26793, -3.47991, -19.7914], 6),
        ([0.05927, 0.08151, -0.00435], [0.65503, 1.25005, 21.45887], 6),
        ([-0.0692, -0.09182, 0.00065], [2.08475, -0.23432, -23.61126], 7),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.06156, 0.12429, 0.00326], turn_deg=[1.54493, 2.64643, 24.60471], frames=8)
    left.lift(meters=0.0896, drift_xy=[-0.0055, 0.03441], turn_deg=[-72.33453, -7.41749, 7.04244], frames=13)
    left.translate([-0.01267, -0.02906, 0.00242], turn_deg=[36.08852, -14.75609, 7.11855], frames=10)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.46788, -0.07429, 0.39456], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=15)
    right.lower(meters=0.07463, drift_xy=[0.01132, 0.04883], turn_deg=[-28.63876, 18.55754, 6.80266], frames=35)
    right.lift(meters=0.03455, drift_xy=[-0.0075, -0.00885], turn_deg=[13.55288, -5.77454, 0.74042], frames=41)
    right.turn(rotvec_deg=[-11.39497, -1.04163, -5.89813], drift_m=[0.00638, 0.00032, -0.0158], frames=28)
    right.turn(rotvec_deg=[18.62647, 14.37868, 11.20284], drift_m=[-0.00518, 0.00818, -0.00192], frames=7)
    right.lower(meters=0.02109, drift_xy=[-0.00118, 0.01402], turn_deg=[-21.79923, -9.88744, -4.13201], frames=8)
    right.translate([-0.00598, 0.00286, 0.01059], turn_deg=[4.73511, -0.94961, 3.17021], frames=20)
    right.translate([0.02637, -0.06376, 0.02706], turn_deg=[43.34786, 10.73175, -4.56885], frames=15)
    right.turn(rotvec_deg=[-11.88589, -8.23749, -2.02935], drift_m=[-0.00866, 0.0125, 0.00573], frames=36)
    right.translate([-0.01863, 0.05854, -0.04219], turn_deg=[-35.27213, -0.97131, 8.37475], frames=12)
    right.hold(frames=20)
    right.lift(meters=0.05046, drift_xy=[0.00062, -0.03627], turn_deg=[40.35021, 2.76861, 2.61456], frames=8)
    right.translate([0.01838, -0.0209, -0.01581], turn_deg=[4.85745, 4.47768, -4.04353], frames=35)
    right.hold(frames=9)
    right.close_at(frame=276)
    right.translate([-0.00746, 0.02441, -0.00889], turn_deg=[-30.8844, -12.94741, -9.76071], frames=7)
    right.lower(meters=0.02351, drift_xy=[0.00284, 0.0164], turn_deg=[-10.89714, 6.82406, 3.08533], frames=18)

    run_together({'left': left, 'right': right}, frame_count=300, step=advance_frame)

perform()
