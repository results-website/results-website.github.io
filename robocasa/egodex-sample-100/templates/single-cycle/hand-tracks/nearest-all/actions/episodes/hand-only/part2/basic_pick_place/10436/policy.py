from timed_hand import TimedHand, run_hands


def phase_1_other_tray(left, right):
    # 0–0.8 s · hands hover over tray
    left.begin(frame=0, position=[0.47424, 0.05836, 0.23195], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=23)
    right.begin(frame=0, position=[0.45968, -0.09679, 0.24324], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=23)

def phase_2_other_bowl(right):
    # 0.8–2.2 s · right hand reaches for bowl
    right.begin(frame=24, position=[0.45604, -0.09325, 0.23712], xyzw=[0.9996, 0.01511, -0.00415, 0.02356])
    right.hold(frames=23)
    right.lift(meters=0.10326, drift_xy=[0.03742, -0.01211], turn_deg=[1.01151, -8.35401, -3.01532], frames=10)
    right.translate([0.00232, 0.03037, -0.01347], turn_deg=[-28.35474, 0.85205, 3.17321], frames=8)

def phase_3_other_marker(right):
    # 2.2–3.5 s · right hand picks up marker from tray
    right.begin(frame=66, position=[0.49573, -0.05962, 0.31879], xyzw=[0.95075, 0.05314, 0.05524, 0.30032])
    right.translate([0.04301, 0.07709, -0.01949], turn_deg=[-13.15332, 2.93136, 6.40592], frames=8)
    right.translate([0.10506, 0.08818, -0.03617], turn_deg=[-4.53873, 5.80279, -4.66516], frames=9)
    right.open_at(frame=85)
    right.translate([0.02716, 0.01939, -0.02558], turn_deg=[-10.23327, -3.69536, -2.53607], frames=21)

def phase_4_other_marker(right):
    # 3.5–5.7 s · right hand moves marker to bowl
    right.begin(frame=105, position=[0.67073, 0.12513, 0.23777], xyzw=[0.85523, 0.06774, -0.01582, 0.51356])
    right.close_at(frame=110)
    right.open_at(frame=129)
    right.lower(meters=0.02095, drift_xy=[0.00282, 0.01585], turn_deg=[0.60231, -3.65349, -1.14592], frames=35)
    right.lift(meters=0.06486, drift_xy=[2e-05, -0.01322], turn_deg=[5.23659, -1.94198, 2.52537], frames=9)
    right.translate([-0.0661, -0.05776, 0.04676], turn_deg=[5.11331, -6.99324, 9.23345], frames=8)
    right.translate([-0.07878, -0.14186, 0.00258], turn_deg=[1.28022, 1.73635, -6.30997], frames=13)

def phase_5_other_marker(right):
    # 5.7–6.8 s · right hand drops marker into bowl
    right.begin(frame=171, position=[0.52778, -0.08549, 0.33031], xyzw=[0.89967, 0.04206, 0.08955, 0.42521])
    right.translate([0.06347, -0.05517, -0.01945], turn_deg=[-0.18434, 1.96404, -5.64563], frames=13)
    right.lower(meters=0.07953, drift_xy=[0.03393, 0.00606], turn_deg=[-10.42833, 4.58507, -2.16636], frames=11)
    right.translate([0.00278, 0.00381, -0.01112], turn_deg=[-1.00327, -1.29633, 0.79857], frames=8)

def phase_6_other_none(left, right):
    # 6.8–9.9 s · hands rest on table
    left.begin(frame=204, position=[0.47694, 0.06119, 0.23274], xyzw=[1.0, -0.00094, 0.00035, 0.00128])
    left.hold(frames=92)
    right.begin(frame=204, position=[0.62757, -0.13067, 0.22013], xyzw=[0.85501, 0.01048, 0.02118, 0.51807])
    right.lift(meters=0.02681, drift_xy=[-0.00843, -0.00544], turn_deg=[3.57647, 3.72579, -0.34746], frames=16)
    right.lift(meters=0.06218, drift_xy=[-0.00572, 0.01624], turn_deg=[22.12009, -12.989, -0.09075], frames=9)
    right.translate([-0.04046, 0.00719, 0.04079], turn_deg=[19.56471, -6.68144, 3.3548], frames=4)
    right.translate([-0.08479, 0.01744, 0.00109], turn_deg=[15.62079, -0.70855, 5.46501], frames=5)
    right.lower(meters=0.10098, drift_xy=[-0.03313, 0.01889], turn_deg=[1.71624, 17.00204, 3.90214], frames=12)
    right.lower(meters=0.01419, drift_xy=[0.0027, 0.00047], turn_deg=[-4.68012, 0.64756, 0.32972], frames=46)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_tray(left, right)
    phase_2_other_bowl(right)
    phase_3_other_marker(right)
    phase_4_other_marker(right)
    phase_5_other_marker(right)
    phase_6_other_none(left, right)
    run_hands({'left': left, 'right': right}, frame_count=311, step=advance_frame)


perform()
