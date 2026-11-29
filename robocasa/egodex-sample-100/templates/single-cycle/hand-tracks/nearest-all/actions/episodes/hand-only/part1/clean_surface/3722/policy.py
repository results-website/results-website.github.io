from timed_hand import TimedHand, run_hands


def phase_1_strokes_sponge(left, right):
    # 0–9.9 s · left hand rubs the table surface with the sponge while right hand holds spray bottle
    left.begin(frame=0, position=[0.45025, 0.00351, 0.22347], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.03982, 0.03685, -0.00607], turn_deg=[-0.98672, 1.05518, 14.37559], frames=4)
    left.translate([-0.05487, -0.01539, -0.00641], turn_deg=[0.37785, -1.88137, -15.55884], frames=6)
    left.translate([0.06942, 0.12146, 0.03936], turn_deg=[-18.10298, -20.08533, 31.20768], frames=13)
    left.translate([0.00394, 0.00658, -0.00434], turn_deg=[2.04792, 1.84169, 2.15768], frames=21)
    left.translate([-0.00816, -0.01346, 0.00226], turn_deg=[-1.75213, 0.30934, -4.8149], frames=4)
    left.translate([-0.07296, -0.10939, -0.01089], turn_deg=[4.47078, 4.10101, -28.75106], frames=5)
    left.translate([-0.00416, -0.01685, -0.01397], turn_deg=[4.46502, 2.56945, -1.37749], frames=2)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.10242, 0.08759, -0.00831], [2.31303, 2.30301, 27.18638], 7),
        ([-0.07079, -0.07003, 0.00939], [1.35892, -2.92529, -20.93148], 7),
        ([0.05971, 0.08208, -0.01273], [2.81998, -1.20002, 19.5341], 7),
        ([-0.08295, -0.09165, 0.01014], [-3.3736, -1.00087, -24.12507], 6),
        ([0.05852, 0.04583, -0.00074], [2.01794, -1.43387, 17.22661], 6),
        ([-0.0737, -0.05464, 0.00126], [0.92419, -2.17524, -21.98134], 6),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.10645, 0.15817, 0.02602], turn_deg=[-6.43404, -9.82727, 34.20906], frames=7)
    left.lift(meters=0.05749, drift_xy=[5e-05, 0.04978], turn_deg=[-24.6274, -13.97856, 9.58398], frames=6)
    left.translate([0.00153, -0.01609, -0.01496], turn_deg=[5.45106, 2.85162, -0.53657], frames=35)
    left.translate([-0.10122, -0.17034, -0.06204], turn_deg=[23.02492, 15.43714, -40.54549], frames=13)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.07731, 0.10205, -0.00614], [3.70966, 1.35114, 27.56952], 8),
        ([-0.06684, -0.09491, 0.00734], [-0.939, -3.34908, -23.11573], 8),
        ([0.07376, 0.1017, -0.0031], [4.45275, 0.12636, 24.79737], 8),
        ([-0.06361, -0.09088, 0.00168], [-5.73422, 0.61456, -19.78644], 9),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.08161, 0.17927, 0.07119], turn_deg=[-28.52012, -13.18143, 39.94995], frames=11)
    left.translate([0.00338, 0.00663, -0.00706], turn_deg=[-1.91021, 1.75553, 1.43909], frames=25)
    left.translate([-0.01038, -0.04484, -0.01456], turn_deg=[7.04884, 3.63051, -14.34911], frames=6)
    left.translate([-0.10639, -0.15565, -0.0448], turn_deg=[16.3909, 5.75343, -39.6698], frames=10)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.08796, 0.10878, -0.00425], [0.44762, 4.30269, 30.12543], 9),
        ([-0.05087, -0.07726, 0.00403], [2.26793, -3.47991, -19.7914], 6),
        ([0.06254, 0.08603, -0.00473], [0.65503, 1.25005, 21.45887], 6),
        ([-0.07248, -0.09638, 0.0007], [2.08475, -0.23432, -23.61126], 7),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.06353, 0.12749, 0.00316], turn_deg=[1.54493, 2.64643, 24.60471], frames=8)
    left.lift(meters=0.08909, drift_xy=[-0.00512, 0.03298], turn_deg=[-70.42945, -8.11608, 7.52196], frames=12)
    left.translate([-0.01038, -0.01652, 0.0077], turn_deg=[17.29409, -9.4707, 1.58476], frames=8)
    right.begin(frame=0, position=[0.46787, -0.0744, 0.37465], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=23)
    right.approach_grasp(start=24, at=30, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=30)
    right.lower(meters=0.07473, drift_xy=[0.01131, 0.04897], turn_deg=[-28.63876, 18.55754, 6.80266], frames=35)
    right.open_at(frame=36)
    right.approach_grasp(start=37, at=43, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=43)
    right.lift(meters=0.03461, drift_xy=[-0.00748, -0.00888], turn_deg=[13.55288, -5.77454, 0.74042], frames=41)
    right.open_at(frame=87)
    right.turn(rotvec_deg=[-11.39497, -1.04163, -5.89813], drift_m=[0.00648, 0.00025, -0.01596], frames=28)
    right.turn(rotvec_deg=[18.62647, 14.37868, 11.20284], drift_m=[-0.00531, 0.00814, -0.00158], frames=7)
    right.lower(meters=0.02139, drift_xy=[-0.00112, 0.01415], turn_deg=[-21.79923, -9.88744, -4.13201], frames=8)
    right.translate([-0.00598, 0.00299, 0.01036], turn_deg=[4.73511, -0.94961, 3.17021], frames=20)
    right.approach_grasp(start=134, at=149, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=149)
    right.translate([0.02641, -0.06404, 0.02734], turn_deg=[43.34786, 10.73175, -4.56885], frames=15)
    right.open_at(frame=191)
    right.translate([-0.01091, 0.01489, 0.00694], turn_deg=[-11.60252, -9.2744, -1.3367], frames=37)
    right.translate([-0.01648, 0.05638, -0.04342], turn_deg=[-35.53641, -0.30773, 7.29216], frames=11)
    right.hold(frames=20)
    right.lift(meters=0.05169, drift_xy=[0.00022, -0.03653], turn_deg=[40.35021, 2.76861, 2.61456], frames=8)
    right.approach_grasp(start=250, at=265, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=265)
    right.translate([0.01841, -0.02064, -0.01623], turn_deg=[4.85745, 4.47768, -4.04353], frames=35)
    right.hold(frames=9)
    right.translate([-0.00753, 0.02488, -0.00914], turn_deg=[-30.8844, -12.94741, -9.76071], frames=7)
    right.open_at(frame=285)
    right.lower(meters=0.02332, drift_xy=[0.00276, 0.01592], turn_deg=[-10.8484, 6.7303, 2.95538], frames=15)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_strokes_sponge(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
