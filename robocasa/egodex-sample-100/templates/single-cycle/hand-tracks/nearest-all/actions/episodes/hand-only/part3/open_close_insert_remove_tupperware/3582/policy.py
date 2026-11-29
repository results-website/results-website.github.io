from timed_hand import TimedHand, run_hands


def phase_1_other_watch_case(left, right):
    # 0–0.6 s · person opens the watch case
    left.begin(frame=0, position=[0.58355, 0.12474, 0.27185], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([-0.01113, -0.01842, -0.00092], turn_deg=[16.31658, -7.77828, -1.88516], frames=4)
    left.close_at(frame=8)
    left.translate([-0.0684, -0.06175, 0.05322], turn_deg=[23.46007, -27.95944, -12.02834], frames=6)
    left.lower(meters=0.06887, drift_xy=[-0.0405, -0.03132], turn_deg=[50.20044, -46.77979, -3.94688], frames=7)
    right.begin(frame=0, position=[0.47698, -0.0002, 0.22982], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=17)

def phase_2_other_watch_glass(left, right):
    # 0.6–1.6 s · person removes the watch glass from the watch case
    left.begin(frame=18, position=[0.4635, 0.01436, 0.25297], xyzw=[0.42651, -0.08768, 0.59639, -0.67433])
    left.lower(meters=0.03344, drift_xy=[0.00455, -0.00016], turn_deg=[18.76407, -36.40107, 1.11295], frames=16)
    left.lift(meters=0.02043, drift_xy=[-0.00259, 0.00217], turn_deg=[-4.60444, 8.58742, 2.31934], frames=6)
    left.lift(meters=0.05434, drift_xy=[0.02631, -2e-05], turn_deg=[-33.99966, 44.76916, 16.75485], frames=7)
    right.begin(frame=18, position=[0.47703, -0.0006, 0.22971], xyzw=[1.0, -0.00175, 0.00072, 0.0008])
    right.translate([0.00332, -0.00102, -0.00966], turn_deg=[-7.4096, -0.96408, -1.47005], frames=29)

def phase_3_other_watch_glass(left, right):
    # 1.6–2.5 s · person holds the watch glass
    left.begin(frame=48, position=[0.5186, 0.02372, 0.30901], xyzw=[0.67097, -0.04411, 0.34323, -0.65578])
    left.translate([0.0654, 0.05229, -0.02215], turn_deg=[-19.81011, 25.53286, 21.85268], frames=5)
    left.lower(meters=0.08044, drift_xy=[-0.01058, 0.04566], turn_deg=[6.26112, 17.60526, -6.24687], frames=10)
    left.lift(meters=0.02797, drift_xy=[-0.00724, -0.01626], turn_deg=[0.25994, -15.15974, -2.77881], frames=4)
    left.translate([-0.07619, -0.08777, 0.06422], turn_deg=[-2.78259, -5.17381, -16.49818], frames=7)
    right.begin(frame=48, position=[0.48028, -0.00145, 0.22012], xyzw=[0.99772, -0.01418, 0.00939, 0.06535])
    right.hold(frames=26)

def phase_4_other_watch_glass(left, right):
    # 2.5–3.5 s · person puts the watch glass on the table
    left.begin(frame=75, position=[0.48441, 0.00221, 0.29593], xyzw=[0.77325, -0.16641, 0.2054, -0.57637])
    left.lower(meters=0.03552, drift_xy=[-0.00275, -0.01337], turn_deg=[18.2446, -3.54251, -3.21314], frames=10)
    left.translate([0.00107, 0.0565, 0.05345], turn_deg=[-9.58077, -5.89338, 6.51962], frames=7)
    left.lower(meters=0.0678, drift_xy=[-0.01246, 0.02753], turn_deg=[12.74536, 22.17817, -1.37302], frames=6)
    left.turn(rotvec_deg=[-1.3639, 13.23854, -3.35352], drift_m=[-0.01065, 0.0088, -0.0025], frames=6)
    right.begin(frame=75, position=[0.48046, -0.00038, 0.22129], xyzw=[0.99799, -0.01344, 0.00981, 0.06122])
    right.hold(frames=29)

def phase_5_other_watch_glass(left, right):
    # 3.5–4 s · person moves the watch glass to the side
    left.begin(frame=105, position=[0.47285, 0.08721, 0.25657], xyzw=[0.69371, -0.34991, 0.02821, -0.62892])
    left.translate([0.08304, 0.04319, 0.03365], turn_deg=[-38.23396, -12.66612, 26.75944], frames=5)
    left.translate([0.03616, 0.05169, -0.02429], turn_deg=[-26.36337, 0.71179, 19.0748], frames=3)
    left.open_at(frame=115)
    left.translate([0.00801, 0.01905, -0.01113], turn_deg=[-2.51544, 1.64451, 4.20209], frames=6)
    right.begin(frame=105, position=[0.48007, -0.00022, 0.22134], xyzw=[0.99785, -0.01713, 0.00707, 0.0629])
    right.hold(frames=14)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_watch_case(left, right)
    phase_2_other_watch_glass(left, right)
    phase_3_other_watch_glass(left, right)
    phase_4_other_watch_glass(left, right)
    phase_5_other_watch_glass(left, right)
    run_hands({'left': left, 'right': right}, frame_count=124, step=advance_frame)


perform()
