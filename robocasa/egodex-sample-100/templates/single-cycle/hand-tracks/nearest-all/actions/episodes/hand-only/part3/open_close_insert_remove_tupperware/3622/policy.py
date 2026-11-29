from timed_hand import TimedHand, run_hands


def phase_1_carry_container(left, right):
    # 0–0.8 s · picks up container and rotates it slightly
    left.begin(frame=0, position=[0.50013, 0.13878, 0.25115], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([-0.00821, -0.01876, 0.00784], turn_deg=[1.88671, -2.14991, -2.52623], frames=6)
    left.translate([-0.05318, -0.06006, 0.04261], turn_deg=[14.72506, -20.63409, -4.7853], frames=6)
    left.open_at(frame=13)
    left.translate([-0.05116, -0.03849, -0.0479], turn_deg=[-8.6123, 51.36179, -14.16747], frames=6)
    left.close_at(frame=21)
    left.turn(rotvec_deg=[-24.21918, 19.69854, 8.46585], drift_m=[-0.00081, -0.01633, 0.00227], frames=5)
    right.begin(frame=0, position=[0.49985, -0.13732, 0.28315], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00559, 0.03461, -0.01406], turn_deg=[12.22435, 23.79282, 9.99696], frames=8)
    right.translate([0.02024, 0.02421, 0.00854], turn_deg=[-14.26917, 2.81157, -1.22562], frames=5)
    right.open_at(frame=14)
    right.lower(meters=0.04533, drift_xy=[0.03474, 0.01785], turn_deg=[-5.45737, 26.47841, 3.0986], frames=10)

def phase_2_operate_fixture_container(left, right):
    # 0.8–3.4 s · opens the container lid
    left.begin(frame=24, position=[0.39059, 0.00353, 0.25867], xyzw=[-0.88108, 0.17537, 0.33584, -0.28309])
    left.translate([0.01371, 0.01439, 0.0141], turn_deg=[-11.77824, 0.56892, 15.5481], frames=15)
    left.turn(rotvec_deg=[27.84769, -17.65879, -12.31839], drift_m=[-0.00866, -0.00209, -0.00146], frames=4)
    left.translate([0.06157, 0.05677, 0.01338], turn_deg=[15.00383, -7.76033, 10.65013], frames=6)
    left.close_at(frame=53)
    left.lower(meters=0.03005, drift_xy=[0.0219, -0.01584], turn_deg=[-11.65577, 16.21777, -5.65284], frames=5)
    left.turn(rotvec_deg=[-16.98674, 7.60093, -4.49176], drift_m=[-5e-05, -0.01464, 0.00902], frames=8)
    left.translate([0.01495, 0.01765, 0.0077], turn_deg=[15.91395, -19.68218, 14.72339], frames=18)
    left.lift(meters=0.03838, drift_xy=[-0.02705, -0.00917], turn_deg=[12.18411, -21.06475, -2.35251], frames=5)
    left.lift(meters=0.03233, drift_xy=[-0.01579, 0.01165], turn_deg=[-40.01104, 20.70386, -17.28642], frames=9)
    left.translate([0.00171, 0.08115, 0.05745], turn_deg=[2.41105, -16.5823, 25.33656], frames=7)
    right.begin(frame=24, position=[0.55973, -0.04784, 0.23245], xyzw=[0.88196, 0.09182, -0.46154, 0.02648])
    right.lift(meters=0.02515, drift_xy=[0.01114, 0.01369], turn_deg=[34.12597, 6.52881, -5.75874], frames=8)
    right.translate([0.01071, -0.0332, 0.00198], turn_deg=[-21.44807, -10.19998, -11.76368], frames=10)
    right.translate([-0.0412, -0.02097, 0.01627], turn_deg=[2.28644, -0.54875, 2.97284], frames=5)
    right.translate([-0.05889, 0.01613, -0.02244], turn_deg=[17.29625, 17.35839, 17.44251], frames=6)
    right.lift(meters=0.02159, drift_xy=[-0.01055, 0.01562], turn_deg=[27.00379, -0.92779, 2.10574], frames=11)
    right.turn(rotvec_deg=[-22.85464, -16.20694, -11.7796], drift_m=[0.00901, -0.00161, 0.01281], frames=18)
    right.lift(meters=0.11853, drift_xy=[-0.08775, 0.05886], turn_deg=[24.53331, -27.108, 17.59767], frames=12)
    right.lower(meters=0.05088, drift_xy=[0.03209, 0.00056], turn_deg=[-26.34578, -0.92805, -18.50114], frames=7)

def phase_3_other_rubber_duck(left, right):
    # 3.4–4.3 s · removes yellow rubber duck from container
    left.begin(frame=102, position=[0.45435, 0.16178, 0.40513], xyzw=[-0.94599, 0.01803, -0.13391, -0.29469])
    left.lower(meters=0.03714, drift_xy=[0.00442, -0.02276], turn_deg=[62.4173, -29.74751, 39.00652], frames=6)
    left.close_at(frame=110)
    left.lower(meters=0.12194, drift_xy=[0.03707, -0.03405], turn_deg=[39.91786, 20.8338, 5.78708], frames=6)
    left.open_at(frame=116)
    left.lower(meters=0.031, drift_xy=[-0.00719, 0.00651], turn_deg=[-12.32701, 28.36465, 4.41537], frames=7)
    left.close_at(frame=123)
    left.translate([0.01916, 0.05068, 0.04832], turn_deg=[-30.55603, -13.46009, 15.90507], frames=7)
    right.begin(frame=102, position=[0.43367, -0.00155, 0.33787], xyzw=[0.93865, 0.29059, -0.17492, -0.06244])
    right.lower(meters=0.05673, drift_xy=[0.00901, -0.00276], turn_deg=[-30.66264, -4.00468, -3.0364], frames=21)
    right.lift(meters=0.04605, drift_xy=[0.0114, -0.02514], turn_deg=[17.44954, -6.78093, -5.41803], frames=5)

def phase_4_other_rubber_duck(left, right):
    # 4.3–5.7 s · moves yellow rubber duck on table
    left.begin(frame=129, position=[0.51626, 0.19192, 0.25722], xyzw=[0.95453, 0.13876, 0.07207, -0.2538])
    left.translate([0.00739, 0.03466, -0.01841], turn_deg=[-10.25176, 6.41368, 15.63011], frames=4)
    left.lower(meters=0.01898, drift_xy=[0.00046, -0.00799], turn_deg=[15.71051, 10.42357, -5.07209], frames=37)
    right.begin(frame=129, position=[0.46136, -0.05396, 0.34812], xyzw=[0.9803, 0.16046, -0.11145, 0.02913])
    right.translate([0.02039, -0.04427, -0.0126], turn_deg=[-7.32717, -0.04845, -10.65676], frames=4)
    right.close_at(frame=136)
    right.lower(meters=0.07856, drift_xy=[0.01625, -0.02325], turn_deg=[-15.63947, 15.56254, -0.9316], frames=6)
    right.translate([-0.00347, 0.04728, 0.04379], turn_deg=[0.7903, -12.17209, 6.13466], frames=9)
    right.lower(meters=0.0502, drift_xy=[0.01297, 0.04163], turn_deg=[-21.31488, 14.06211, 5.1869], frames=8)
    right.open_at(frame=161)
    right.lift(meters=0.08862, drift_xy=[-0.0107, -0.07221], turn_deg=[23.62285, -11.87427, -9.4455], frames=8)
    right.translate([-0.011, -0.07621, -0.05782], turn_deg=[-10.17786, 12.42075, -8.47131], frames=6)

def phase_5_other_rubber_duck(right):
    # 5.7–6.8 s · removes pink rubber duck from container
    right.begin(frame=171, position=[0.48167, -0.19076, 0.25465], xyzw=[0.91055, -0.00885, -0.32516, 0.25512])
    right.lift(meters=0.02092, drift_xy=[-0.00296, 0.01774], turn_deg=[0.23592, -1.01439, 2.40627], frames=6)
    right.translate([-0.0029, 0.11394, 0.04571], turn_deg=[5.38768, -12.865, 16.75166], frames=5)
    right.translate([-0.00787, 0.06239, -0.02447], turn_deg=[-7.64724, 5.89909, 10.00335], frames=3)
    right.lower(meters=0.05057, drift_xy=[0.00677, 0.01973], turn_deg=[-13.98309, 5.3018, 0.29825], frames=5)
    right.translate([0.00206, -0.00914, 0.01099], turn_deg=[1.61582, -3.24318, -0.05798], frames=4)
    right.lift(meters=0.08792, drift_xy=[-0.02069, -0.06403], turn_deg=[16.07568, -9.78415, -3.85149], frames=5)
    right.translate([-0.02218, -0.05259, -0.01445], turn_deg=[-2.42961, 5.30738, -2.82083], frames=4)

def phase_6_other_rubber_duck(right):
    # 6.8–7 s · moves pink rubber duck on table
    right.begin(frame=204, position=[0.42829, -0.1186, 0.30225], xyzw=[0.91051, 0.14417, -0.22054, 0.31867])
    right.lower(meters=0.06603, drift_xy=[-0.00807, -0.01935], turn_deg=[-0.52582, 4.38974, -1.89636], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_container(left, right)
    phase_2_operate_fixture_container(left, right)
    phase_3_other_rubber_duck(left, right)
    phase_4_other_rubber_duck(left, right)
    phase_5_other_rubber_duck(right)
    phase_6_other_rubber_duck(right)
    run_hands({'left': left, 'right': right}, frame_count=214, step=advance_frame)


perform()
