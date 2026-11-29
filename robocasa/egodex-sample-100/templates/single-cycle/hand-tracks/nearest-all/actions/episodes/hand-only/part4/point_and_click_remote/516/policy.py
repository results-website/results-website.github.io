from timed_hand import TimedHand, run_hands


def phase_1_carry_remote_control(left):
    # 0–0.4 s · Hand picks up the remote control from the table.
    left.begin(frame=0, position=[0.47629, 0.01966, 0.24527], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.turn(rotvec_deg=[-12.9681, 9.3386, -3.05601], drift_m=[0.00482, -0.00155, -0.00646], frames=11)

def phase_2_operate_fixture_remote_control(left):
    # 0.4–1.1 s · Hand presses buttons on the remote control.
    left.begin(frame=12, position=[0.48388, 0.01387, 0.24748], xyzw=[0.98372, -0.02979, -0.08216, 0.15706])
    left.lift(meters=0.0527, drift_xy=[-0.00397, -0.01514], turn_deg=[-38.04424, 2.39607, -7.65749], frames=20)

def phase_3_operate_fixture_remote_control(left):
    # 1.1–1.8 s · Hand continues pressing buttons on the remote control.
    left.begin(frame=33, position=[0.47997, -0.0012, 0.30015], xyzw=[0.87283, -0.11604, -0.09805, 0.46377])
    left.close_at(frame=48)
    left.hold(frames=20)

def phase_4_operate_fixture_remote_control(left):
    # 1.8–2.5 s · Hand keeps pressing buttons on the remote control.
    left.begin(frame=54, position=[0.48021, -0.0018, 0.29811], xyzw=[0.87736, -0.11777, -0.09494, 0.45537])
    left.hold(frames=20)

def phase_5_operate_fixture_remote_control(left):
    # 2.5–3.2 s · Hand continues pressing buttons on the remote control.
    left.begin(frame=75, position=[0.4774, -0.00428, 0.29686], xyzw=[0.88764, -0.13024, -0.08015, 0.4344])
    left.translate([-0.01278, -0.00832, 0.00253], turn_deg=[-0.5962, -1.92609, -6.41882], frames=20)

def phase_6_operate_fixture_remote_control(left):
    # 3.2–3.9 s · Hand keeps pressing buttons on the remote control.
    left.begin(frame=96, position=[0.46416, -0.0129, 0.29937], xyzw=[0.87821, -0.18858, -0.08807, 0.43062])
    left.open_at(frame=103)
    left.translate([0.00466, 0.00471, 0.00564], turn_deg=[-2.21356, -1.27089, 2.7044], frames=20)

def phase_7_carry_remote_control(left):
    # 3.9–4.6 s · Hand puts down the remote control on the table.
    left.begin(frame=117, position=[0.4715, -0.00742, 0.29785], xyzw=[0.87696, -0.16547, -0.07651, 0.44463])
    left.lower(meters=0.04114, drift_xy=[0.02034, 0.02211], turn_deg=[29.09383, -0.60637, 16.99202], frames=6)
    left.translate([0.01131, 0.03684, -0.02307], turn_deg=[18.43967, 3.5022, 9.47726], frames=14)

def phase_8_operate_fixture_remote_control(left):
    # 4.6–5.3 s · Hand picks up the remote control again and presses buttons.
    left.begin(frame=138, position=[0.51598, 0.06583, 0.2372], xyzw=[-0.99372, -0.08597, 0.04452, -0.05605])
    left.translate([0.02307, 0.02632, -0.00977], turn_deg=[3.77525, -1.96225, -0.44986], frames=6)
    left.translate([-0.00524, -0.00458, -0.00732], turn_deg=[3.24225, 1.81399, -1.92837], frames=14)

def phase_9_operate_fixture_remote_control(left):
    # 5.3–6 s · Hand continues pressing buttons on the remote control.
    left.begin(frame=159, position=[0.53375, 0.08745, 0.22009], xyzw=[-0.99701, -0.06664, 0.03862, 0.00535])
    left.hold(frames=20)

def phase_10_operate_fixture_remote_control(left):
    # 6–6.7 s · Hand keeps pressing buttons on the remote control.
    left.begin(frame=180, position=[0.53393, 0.08565, 0.22256], xyzw=[-0.99721, -0.06556, 0.03567, -0.00245])
    left.open_at(frame=185)
    left.translate([-0.02411, -0.04022, 0.03522], turn_deg=[-7.7186, -9.36911, -8.58755], frames=10)
    left.close_at(frame=196)
    left.translate([-0.03281, -0.03462, -0.01453], turn_deg=[-10.06993, 15.6593, -10.31712], frames=10)

def phase_11_operate_fixture_remote_control(left):
    # 6.7–7.4 s · Hand continues pressing buttons on the remote control.
    left.begin(frame=201, position=[0.47552, 0.0007, 0.25504], xyzw=[0.96294, -0.09875, -0.10747, 0.22682])
    left.open_at(frame=216)
    left.lift(meters=0.05964, drift_xy=[-0.00154, 0.00028], turn_deg=[-54.40081, 21.51881, -7.51699], frames=20)

def phase_12_operate_fixture_remote_control(left):
    # 7.4–8.1 s · Hand keeps pressing buttons on the remote control.
    left.begin(frame=222, position=[0.47133, 0.00046, 0.3177], xyzw=[0.70687, -0.16142, -0.23616, 0.64692])
    left.turn(rotvec_deg=[12.55921, -13.72722, 1.66601], drift_m=[-0.00517, -0.00548, -0.00821], frames=20)

def phase_13_operate_fixture_remote_control(left):
    # 8.1–8.8 s · Hand continues pressing buttons on the remote control.
    left.begin(frame=243, position=[0.46635, -0.00466, 0.31029], xyzw=[0.79885, -0.20072, -0.15431, 0.54566])
    left.translate([0.0297, 0.02056, -0.01131], turn_deg=[6.09367, 0.81491, 15.71938], frames=20)

def phase_14_carry_remote_control(left):
    # 8.8–9.5 s · Hand puts down the remote control on the table.
    left.begin(frame=264, position=[0.49693, 0.01608, 0.29682], xyzw=[0.85124, -0.0751, -0.09108, 0.51133])
    left.hold(frames=20)


def perform():
    left = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_remote_control(left)
    phase_2_operate_fixture_remote_control(left)
    phase_3_operate_fixture_remote_control(left)
    phase_4_operate_fixture_remote_control(left)
    phase_5_operate_fixture_remote_control(left)
    phase_6_operate_fixture_remote_control(left)
    phase_7_carry_remote_control(left)
    phase_8_operate_fixture_remote_control(left)
    phase_9_operate_fixture_remote_control(left)
    phase_10_operate_fixture_remote_control(left)
    phase_11_operate_fixture_remote_control(left)
    phase_12_operate_fixture_remote_control(left)
    phase_13_operate_fixture_remote_control(left)
    phase_14_carry_remote_control(left)
    run_hands({'left': left}, frame_count=300, step=advance_frame)


perform()
