from timed_hand import TimedHand, run_hands


def phase_1_carry_remote_control(left):
    # 0–0.4 s · Hand picks up the remote control.
    left.begin(frame=0, position=[0.48417, 0.01421, 0.2204], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=6)
    left.translate([-0.02734, -0.02607, 0.00649], turn_deg=[10.72142, -11.7957, 2.27924], frames=11)

def phase_2_operate_fixture_remote_control(left):
    # 0.4–1.1 s · Hand presses buttons on the remote control.
    left.begin(frame=12, position=[0.44681, -0.02023, 0.22704], xyzw=[0.98844, 0.01567, 0.11095, -0.10216])
    left.translate([-0.0075, -0.01, -0.00826], turn_deg=[6.39531, 2.43782, 4.20881], frames=8)
    left.translate([0.04658, 0.03037, 0.05103], turn_deg=[-55.36379, 12.36733, 0.36313], frames=12)

def phase_3_carry_remote_control(left):
    # 1.1–1.8 s · Hand puts down the remote control.
    left.begin(frame=33, position=[0.48612, 0.00136, 0.27375], xyzw=[0.94718, 0.06379, -0.04515, 0.31104])
    left.open_at(frame=47)
    left.lift(meters=0.01426, drift_xy=[0.00341, 0.00737], turn_deg=[-9.3266, 1.52216, 1.29062], frames=20)

def phase_4_operate_fixture_remote_control(left):
    # 1.8–2.5 s · Hand presses buttons on the remote control.
    left.begin(frame=54, position=[0.48914, 0.00852, 0.28818], xyzw=[0.91862, 0.07391, -0.05392, 0.38441])
    left.translate([-0.06107, -0.05429, -0.03833], turn_deg=[34.37817, -7.11307, -10.59408], frames=20)

def phase_5_carry_remote_control(left):
    # 2.5–3.2 s · Hand puts down the remote control.
    left.begin(frame=75, position=[0.42985, -0.04544, 0.24811], xyzw=[0.99569, -0.01991, -0.00147, 0.09059])
    left.turn(rotvec_deg=[10.7583, -9.32327, -2.86106], drift_m=[-0.00446, -0.00191, -0.00894], frames=15)
    left.translate([0.0249, 0.02306, -0.00314], turn_deg=[0.52795, 1.09587, 2.81194], frames=5)

def phase_6_operate_fixture_remote_control(left):
    # 3.2–3.9 s · Hand presses buttons on the remote control.
    left.begin(frame=96, position=[0.46767, -0.00814, 0.23334], xyzw=[0.99819, -0.01324, 0.05798, -0.00889])
    left.translate([0.02192, 0.02266, -0.00713], turn_deg=[-1.44809, 2.83687, 2.47837], frames=4)
    left.close_at(frame=108)
    left.translate([-0.01513, -0.01053, -0.00483], turn_deg=[0.99174, 2.67356, -4.26525], frames=16)

def phase_7_carry_remote_control(left):
    # 3.9–4.6 s · Hand puts down the remote control.
    left.begin(frame=117, position=[0.4744, 0.00394, 0.22136], xyzw=[0.99953, -0.02856, 0.00984, -0.00507])
    left.lift(meters=0.07179, drift_xy=[-0.03192, -0.03295], turn_deg=[-16.40725, -25.61279, -2.57753], frames=12)
    left.open_at(frame=131)
    left.lower(meters=0.05921, drift_xy=[-0.01917, -0.00166], turn_deg=[30.07757, 14.3752, 1.2509], frames=8)

def phase_8_operate_fixture_remote_control(left):
    # 4.6–5.3 s · Hand presses buttons on the remote control.
    left.begin(frame=138, position=[0.42332, -0.02961, 0.23271], xyzw=[0.9846, -0.07962, 0.09393, -0.12408])
    left.close_at(frame=148)
    left.lower(meters=0.01451, drift_xy=[-0.01154, 0.00236], turn_deg=[4.77035, 9.15451, -2.45956], frames=12)
    left.translate([0.05796, 0.01645, 0.04339], turn_deg=[-42.50072, 7.45984, 17.1291], frames=8)

def phase_9_carry_remote_control(left):
    # 5.3–6 s · Hand puts down the remote control.
    left.begin(frame=159, position=[0.47704, -0.00515, 0.26485], xyzw=[0.97279, 0.03884, -0.03122, 0.22626])
    left.translate([0.00049, 0.00127, -0.00493], turn_deg=[-3.38541, 6.74809, -3.17644], frames=20)

def phase_10_operate_fixture_remote_control(left):
    # 6–6.7 s · Hand presses buttons on the remote control.
    left.begin(frame=180, position=[0.47939, -0.00248, 0.26014], xyzw=[0.96309, 0.02994, -0.09311, 0.25078])
    left.hold(frames=20)

def phase_11_carry_remote_control(left):
    # 6.7–7.4 s · Hand puts down the remote control.
    left.begin(frame=201, position=[0.47988, -0.00143, 0.26139], xyzw=[0.97023, 0.03214, -0.05522, 0.23359])
    left.lift(meters=0.01349, drift_xy=[0.00233, 0.00258], turn_deg=[-4.30123, -4.83517, 2.26174], frames=20)

def phase_12_operate_fixture_remote_control(left):
    # 7.4–8.1 s · Hand presses buttons on the remote control.
    left.begin(frame=222, position=[0.48201, 0.00114, 0.27579], xyzw=[0.96088, 0.03899, -0.01091, 0.274])
    left.open_at(frame=234)
    left.translate([0.00538, 0.00559, 0.00226], turn_deg=[-0.67748, -0.18433, 4.18314], frames=20)

def phase_13_carry_remote_control(left):
    # 8.1–8.8 s · Hand puts down the remote control.
    left.begin(frame=243, position=[0.48804, 0.00732, 0.278], xyzw=[0.95651, 0.07526, -0.00195, 0.28183])
    left.translate([0.0116, 0.01452, -0.01753], turn_deg=[13.10333, 2.25045, 9.99469], frames=20)

def phase_14_operate_fixture_remote_control(left):
    # 8.8–9.5 s · Hand presses buttons on the remote control.
    left.begin(frame=264, position=[0.4992, 0.02156, 0.26073], xyzw=[-0.97213, -0.16277, -0.01236, -0.16827])
    left.translate([-0.01938, -0.01712, 0.02404], turn_deg=[-14.34456, -0.51956, -10.78007], frames=10)
    left.lower(meters=0.04865, drift_xy=[0.00173, 0.00547], turn_deg=[9.81981, 18.84477, -7.2823], frames=10)

def phase_15_carry_remote_control(left):
    # 9.5–9.9 s · Hand puts down the remote control.
    left.begin(frame=285, position=[0.48838, 0.01683, 0.2274], xyzw=[0.97626, 0.0723, -0.15039, 0.1381])
    left.approach_grasp(start=285, at=293, locate=lambda: sample_grasp_pose('remote control'))
    left.close_at(frame=293)
    left.translate([0.05749, 0.07807, -0.01711], turn_deg=[22.29695, -13.94201, 11.96969], frames=8)
    left.turn(rotvec_deg=[-10.30033, -1.6995, -5.08604], drift_m=[0.00048, -0.00313, 0.0105], frames=3)


def perform():
    left = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_remote_control(left)
    phase_2_operate_fixture_remote_control(left)
    phase_3_carry_remote_control(left)
    phase_4_operate_fixture_remote_control(left)
    phase_5_carry_remote_control(left)
    phase_6_operate_fixture_remote_control(left)
    phase_7_carry_remote_control(left)
    phase_8_operate_fixture_remote_control(left)
    phase_9_carry_remote_control(left)
    phase_10_operate_fixture_remote_control(left)
    phase_11_carry_remote_control(left)
    phase_12_operate_fixture_remote_control(left)
    phase_13_carry_remote_control(left)
    phase_14_operate_fixture_remote_control(left)
    phase_15_carry_remote_control(left)
    run_hands({'left': left}, frame_count=300, step=advance_frame)


perform()
