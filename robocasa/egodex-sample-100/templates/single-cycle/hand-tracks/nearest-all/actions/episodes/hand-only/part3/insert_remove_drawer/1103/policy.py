from timed_hand import TimedHand, run_hands


def phase_1_operate_fixture_drawer(right):
    # 0–0.4 s · right hand pulls out bottom drawer
    right.begin(frame=0, position=[0.44348, -0.05209, 0.26787], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.02718, 0.01723, -0.0083], turn_deg=[-7.67259, 1.3333, -0.90506], frames=11)

def phase_2_operate_fixture_drawer(right):
    # 0.4–0.8 s · right hand pushes drawer back in
    right.begin(frame=12, position=[0.48284, -0.02514, 0.24855], xyzw=[-0.98972, 0.02763, -0.02099, -0.13872])
    right.translate([0.02737, 0.02163, -0.004], turn_deg=[-45.23921, -44.03798, -9.08758], frames=5)
    right.translate([0.02507, 0.00689, -0.00717], turn_deg=[-15.18943, -8.36429, -3.67454], frames=6)

def phase_3_operate_fixture_drawer(right):
    # 0.8–1.2 s · right hand pulls out middle drawer
    right.begin(frame=24, position=[0.53622, 0.0037, 0.23876], xyzw=[-0.66838, 0.15239, -0.43941, -0.58049])
    right.translate([-0.01441, 0.00089, 0.01184], turn_deg=[-0.23827, -6.46883, -0.93072], frames=11)

def phase_4_operate_fixture_drawer(right):
    # 1.2–1.6 s · right hand pushes drawer back in
    right.begin(frame=36, position=[0.50045, 0.00698, 0.25231], xyzw=[-0.64025, 0.18438, -0.48087, -0.56995])
    right.translate([-0.03791, 0.00063, -0.00314], turn_deg=[-1.15931, 1.1401, 4.74956], frames=5)
    right.open_at(frame=45)
    right.turn(rotvec_deg=[7.88925, 6.67284, -1.15096], drift_m=[0.01071, -0.01021, 0.0013], frames=6)

def phase_5_operate_fixture_drawer(right):
    # 1.6–2 s · right hand pulls out top drawer
    right.begin(frame=48, position=[0.4784, -0.00607, 0.24499], xyzw=[-0.72311, 0.14663, -0.42475, -0.52459])
    right.lower(meters=0.01656, drift_xy=[0.00773, -0.00305], turn_deg=[-1.22179, 9.82238, -1.00336], frames=11)

def phase_6_operate_fixture_drawer(right):
    # 2–2.4 s · right hand pushes drawer back in
    right.begin(frame=60, position=[0.48777, -0.01052, 0.22422], xyzw=[-0.74823, 0.10073, -0.35171, -0.55345])
    right.close_at(frame=71)
    right.hold(frames=11)

def phase_7_operate_fixture_drawer(right):
    # 2.4–2.8 s · right hand pulls out bottom drawer
    right.begin(frame=72, position=[0.48322, -0.00787, 0.24573], xyzw=[-0.72059, 0.15163, -0.40262, -0.54374])
    right.translate([-0.07164, 0.03376, 0.01657], turn_deg=[6.58503, 0.76524, 12.54802], frames=5)
    right.lower(meters=0.02894, drift_xy=[-0.0122, 0.00394], turn_deg=[-2.71949, 12.21503, 0.43623], frames=6)

def phase_8_operate_fixture_drawer(right):
    # 2.8–3.2 s · right hand pushes drawer back in
    right.begin(frame=84, position=[0.40528, 0.0258, 0.24539], xyzw=[-0.80135, 0.05212, -0.37508, -0.46308])
    right.translate([0.04016, -0.02299, -0.01651], turn_deg=[-0.6262, 7.62633, -10.50166], frames=11)

def phase_9_operate_fixture_drawer(right):
    # 3.2–3.6 s · right hand pulls out middle drawer
    right.begin(frame=96, position=[0.45151, 0.00555, 0.22699], xyzw=[-0.8143, 0.09294, -0.27475, -0.50278])
    right.translate([0.0572, -0.01115, -0.00546], turn_deg=[-1.39865, 4.165, -2.30938], frames=11)

def phase_10_operate_fixture_drawer(right):
    # 3.6–4 s · right hand pushes drawer back in
    right.begin(frame=108, position=[0.50089, -0.0079, 0.22183], xyzw=[-0.82668, 0.06237, -0.23051, -0.50948])
    right.translate([-0.01166, -0.00205, 0.00313], turn_deg=[5.04755, 4.31322, 6.08848], frames=2)

def phase_11_operate_fixture_drawer():
    # 4–4.4 s · right hand pulls out top drawer
    pass  # No continuous hand pose in this window.

def phase_12_operate_fixture_drawer():
    # 4.4–4.8 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_13_operate_fixture_drawer():
    # 4.8–5.2 s · right hand pulls out bottom drawer
    pass  # No continuous hand pose in this window.

def phase_14_operate_fixture_drawer():
    # 5.2–5.6 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_15_operate_fixture_drawer():
    # 5.6–6 s · right hand pulls out middle drawer
    pass  # No continuous hand pose in this window.

def phase_16_operate_fixture_drawer():
    # 6–6.4 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_17_operate_fixture_drawer():
    # 6.4–6.8 s · right hand pulls out top drawer
    pass  # No continuous hand pose in this window.

def phase_18_operate_fixture_drawer():
    # 6.8–7.2 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_19_operate_fixture_drawer():
    # 7.2–7.6 s · right hand pulls out bottom drawer
    pass  # No continuous hand pose in this window.

def phase_20_operate_fixture_drawer():
    # 7.6–8 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_21_operate_fixture_drawer():
    # 8–8.4 s · right hand pulls out middle drawer
    pass  # No continuous hand pose in this window.

def phase_22_operate_fixture_drawer():
    # 8.4–8.8 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_23_operate_fixture_drawer():
    # 8.8–9.2 s · right hand pulls out top drawer
    pass  # No continuous hand pose in this window.

def phase_24_operate_fixture_drawer():
    # 9.2–9.6 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_25_operate_fixture_drawer():
    # 9.6–10 s · right hand pulls out bottom drawer
    pass  # No continuous hand pose in this window.

def phase_26_operate_fixture_drawer():
    # 10–10.4 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_27_operate_fixture_drawer():
    # 10.4–10.8 s · right hand pulls out middle drawer
    pass  # No continuous hand pose in this window.

def phase_28_operate_fixture_drawer():
    # 10.8–11.2 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_29_operate_fixture_drawer():
    # 11.2–11.6 s · right hand pulls out top drawer
    pass  # No continuous hand pose in this window.

def phase_30_operate_fixture_drawer():
    # 11.6–12 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_31_operate_fixture_drawer():
    # 12–12.4 s · right hand pulls out bottom drawer
    pass  # No continuous hand pose in this window.

def phase_32_operate_fixture_drawer():
    # 12.4–12.8 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_33_operate_fixture_drawer():
    # 12.8–13.2 s · right hand pulls out middle drawer
    pass  # No continuous hand pose in this window.

def phase_34_operate_fixture_drawer():
    # 13.2–13.6 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_35_operate_fixture_drawer():
    # 13.6–14 s · right hand pulls out top drawer
    pass  # No continuous hand pose in this window.

def phase_36_operate_fixture_drawer():
    # 14–14.4 s · right hand pushes drawer back in
    pass  # No continuous hand pose in this window.

def phase_37_operate_fixture_drawer():
    # 14.4–14.8 s · right hand pulls out bottom drawer
    pass  # No continuous hand pose in this window.


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_operate_fixture_drawer(right)
    phase_2_operate_fixture_drawer(right)
    phase_3_operate_fixture_drawer(right)
    phase_4_operate_fixture_drawer(right)
    phase_5_operate_fixture_drawer(right)
    phase_6_operate_fixture_drawer(right)
    phase_7_operate_fixture_drawer(right)
    phase_8_operate_fixture_drawer(right)
    phase_9_operate_fixture_drawer(right)
    phase_10_operate_fixture_drawer(right)
    phase_11_operate_fixture_drawer()
    phase_12_operate_fixture_drawer()
    phase_13_operate_fixture_drawer()
    phase_14_operate_fixture_drawer()
    phase_15_operate_fixture_drawer()
    phase_16_operate_fixture_drawer()
    phase_17_operate_fixture_drawer()
    phase_18_operate_fixture_drawer()
    phase_19_operate_fixture_drawer()
    phase_20_operate_fixture_drawer()
    phase_21_operate_fixture_drawer()
    phase_22_operate_fixture_drawer()
    phase_23_operate_fixture_drawer()
    phase_24_operate_fixture_drawer()
    phase_25_operate_fixture_drawer()
    phase_26_operate_fixture_drawer()
    phase_27_operate_fixture_drawer()
    phase_28_operate_fixture_drawer()
    phase_29_operate_fixture_drawer()
    phase_30_operate_fixture_drawer()
    phase_31_operate_fixture_drawer()
    phase_32_operate_fixture_drawer()
    phase_33_operate_fixture_drawer()
    phase_34_operate_fixture_drawer()
    phase_35_operate_fixture_drawer()
    phase_36_operate_fixture_drawer()
    phase_37_operate_fixture_drawer()
    run_hands({'right': right}, frame_count=111, step=advance_frame)


perform()
