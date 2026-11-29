from timed_hand import TimedHand, run_hands


def phase_1_other_plastic_fork(right):
    # 0–1 s · picks up yellow plastic fork
    right.begin(frame=0, position=[0.37756, -0.45107, 0.31391], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=5)
    right.lower(meters=0.01941, drift_xy=[0.01562, 0.00867], turn_deg=[5.09452, 6.8693, 6.07147], frames=5)
    right.translate([0.02569, 0.07299, -0.04793], turn_deg=[-13.61527, 49.45179, 16.17666], frames=8)
    right.approach_grasp(start=11, at=26, locate=lambda: sample_grasp_pose('plastic fork'))
    right.close_at(frame=26)
    right.translate([0.01207, 0.03203, -0.02836], turn_deg=[-11.78975, 22.96046, 6.58805], frames=16)

def phase_2_other_plastic_spoon(right):
    # 1–2 s · picks up blue plastic spoon
    right.begin(frame=30, position=[0.43059, -0.33322, 0.21628], xyzw=[0.72837, 0.17537, -0.64886, 0.13307])
    right.translate([0.00902, 0.00862, 0.00898], turn_deg=[-0.36436, -3.32744, 1.59987], frames=8)
    right.lift(meters=0.0663, drift_xy=[0.02988, 0.0361], turn_deg=[13.00241, -42.17495, 11.45135], frames=4)
    right.lift(meters=0.06154, drift_xy=[-0.01567, 0.01435], turn_deg=[-3.6919, -30.44639, 4.77117], frames=4)
    right.close_at(frame=55)
    right.turn(rotvec_deg=[14.01774, 1.36132, 4.08395], drift_m=[0.00202, -0.00619, -0.00392], frames=10)
    right.lower(meters=0.02771, drift_xy=[0.01311, 0.00964], turn_deg=[0.55942, 25.93309, 1.82581], frames=3)

def phase_3_other_plastic_knife(right):
    # 2–3 s · picks up green plastic knife
    right.begin(frame=60, position=[0.47006, -0.25954, 0.2818], xyzw=[0.89557, 0.3177, -0.29777, 0.09139])
    right.lower(meters=0.04104, drift_xy=[-0.01199, 0.02173], turn_deg=[-14.66818, 24.3479, 3.4486], frames=4)
    right.translate([-0.00602, 0.01598, -0.00741], turn_deg=[-11.58715, 3.9866, 2.84292], frames=8)
    right.lift(meters=0.06927, drift_xy=[0.02443, 0.0252], turn_deg=[15.93163, -34.6199, 5.64058], frames=9)
    right.open_at(frame=86)
    right.lower(meters=0.05578, drift_xy=[-0.00842, 0.0212], turn_deg=[-16.1266, 23.83929, 3.20447], frames=8)

def phase_4_other_plastic_fork(right):
    # 3–4 s · picks up red plastic fork
    right.begin(frame=90, position=[0.4641, -0.17032, 0.24292], xyzw=[0.75217, 0.34618, -0.48775, 0.27657])
    right.approach_grasp(start=90, at=91, locate=lambda: sample_grasp_pose('plastic fork'))
    right.close_at(frame=91)
    right.translate([-0.0075, 0.02094, 0.01937], turn_deg=[13.2973, 3.19697, 5.62794], frames=6)
    right.open_at(frame=99)
    right.lift(meters=0.09364, drift_xy=[0.00801, -0.02093], turn_deg=[12.50929, -46.26974, -5.62866], frames=5)
    right.translate([-0.01681, -0.02074, 0.02456], turn_deg=[3.55324, -17.41313, -5.70242], frames=4)
    right.translate([-0.00549, -0.01036, -0.00047], turn_deg=[3.31415, -5.61775, -0.85421], frames=5)
    right.approach_grasp(start=100, at=114, locate=lambda: sample_grasp_pose('plastic fork'))
    right.close_at(frame=114)
    right.lower(meters=0.06807, drift_xy=[0.03575, -0.01053], turn_deg=[0.32859, 30.98945, -0.91954], frames=5)
    right.turn(rotvec_deg=[7.62183, 7.64364, -1.92569], drift_m=[0.00344, -0.00506, -0.00505], frames=4)

def phase_5_other_plastic_spoon(right):
    # 4–5 s · picks up blue plastic spoon
    right.begin(frame=120, position=[0.4843, -0.22461, 0.30187], xyzw=[0.92821, 0.28055, -0.22785, 0.08828])
    right.close_at(frame=129)
    right.lower(meters=0.06965, drift_xy=[0.02594, -0.03459], turn_deg=[-13.86032, 34.71461, -3.7703], frames=9)
    right.translate([-0.0319, 0.07266, 0.00581], turn_deg=[8.67389, 3.04209, 13.6132], frames=11)
    right.open_at(frame=145)
    right.lift(meters=0.06954, drift_xy=[0.01528, 0.01881], turn_deg=[19.62167, -24.00851, -0.79078], frames=9)

def phase_6_other_plastic_knife(right):
    # 5–6 s · picks up green plastic knife
    right.begin(frame=150, position=[0.48486, -0.16412, 0.28817], xyzw=[0.83915, 0.40474, -0.35726, 0.0661])
    right.lower(meters=0.06155, drift_xy=[-0.02469, 0.03333], turn_deg=[-23.54911, 25.54398, 7.34167], frames=7)
    right.translate([0.05533, 0.03446, -0.0164], turn_deg=[-17.40345, 8.73613, 0.70516], frames=11)
    right.approach_grasp(start=157, at=172, locate=lambda: sample_grasp_pose('plastic knife'))
    right.close_at(frame=172)
    right.translate([0.00528, 0.0169, 0.01555], turn_deg=[13.67104, -5.33268, -1.44056], frames=11)

def phase_7_other_plastic_fork(right):
    # 6–7 s · picks up red plastic fork
    right.begin(frame=180, position=[0.52246, -0.06718, 0.23189], xyzw=[0.68724, 0.39742, -0.59328, 0.13336])
    right.turn(rotvec_deg=[13.85287, -7.00438, 1.43566], drift_m=[-0.00392, 0.01018, 0.00703], frames=4)
    right.translate([-0.02987, 0.01544, -0.01438], turn_deg=[-27.3252, 0.21123, 8.032], frames=15)
    right.translate([0.0125, 0.02068, 0.0197], turn_deg=[16.18427, -15.13433, 3.89174], frames=10)

def phase_8_other_plastic_spoon(right):
    # 7–8 s · picks up blue plastic spoon
    right.begin(frame=210, position=[0.50463, -0.0151, 0.27506], xyzw=[-0.7751, -0.47116, 0.3542, -0.22753])
    right.close_at(frame=214)
    right.lift(meters=0.09347, drift_xy=[-0.01195, -0.009], turn_deg=[26.43045, -31.27631, 7.19645], frames=4)
    right.lift(meters=0.0407, drift_xy=[-0.0223, -0.02659], turn_deg=[1.94002, -21.75891, -13.43804], frames=5)
    right.lower(meters=0.02901, drift_xy=[0.00129, -0.00591], turn_deg=[1.46167, 1.58632, -1.70617], frames=8)
    right.turn(rotvec_deg=[25.03722, 3.16761, 18.34011], drift_m=[0.00609, -0.00994, -0.00413], frames=5)
    right.translate([0.01846, 0.02528, -0.02675], turn_deg=[-29.06867, 6.81787, -8.25857], frames=7)

def phase_9_other_plastic_knife(right):
    # 8–9 s · picks up green plastic knife
    right.begin(frame=240, position=[0.49876, -0.04042, 0.34659], xyzw=[-0.87188, -0.42624, -0.02311, -0.24001])
    right.lift(meters=0.05089, drift_xy=[-0.00963, -0.03185], turn_deg=[24.57284, 0.49049, 4.98396], frames=6)
    right.lower(meters=0.04365, drift_xy=[0.01465, 0.02048], turn_deg=[-9.04301, 5.41076, 1.52002], frames=13)
    right.translate([-0.01249, 0.05192, -0.01462], turn_deg=[-23.86763, 13.23887, 11.11916], frames=4)
    right.lower(meters=0.08907, drift_xy=[-0.01524, 0.02793], turn_deg=[-27.73878, 24.23873, -4.51315], frames=6)

def phase_10_other_plastic_fork(right):
    # 9–10 s · picks up red plastic fork
    right.begin(frame=270, position=[0.47105, 0.03898, 0.24401], xyzw=[-0.68271, -0.50941, 0.44875, -0.27024])
    right.close_at(frame=274)
    right.translate([-0.01916, 0.03873, -0.00194], turn_deg=[1.68694, 4.61961, 8.50438], frames=9)
    right.open_at(frame=283)
    right.lift(meters=0.11307, drift_xy=[0.03468, -0.05148], turn_deg=[47.54023, -34.55041, -12.06197], frames=9)
    right.lift(meters=0.01515, drift_xy=[-0.01046, -0.00886], turn_deg=[5.65584, -10.19446, 0.65379], frames=6)
    right.lower(meters=0.02331, drift_xy=[0.00466, 0.01901], turn_deg=[-12.60346, 5.3818, 2.26273], frames=5)

def phase_11_other_plastic_spoon(right):
    # 10–11 s · picks up blue plastic spoon
    right.begin(frame=300, position=[0.48242, 0.04327, 0.33473], xyzw=[-0.80333, -0.56723, 0.01848, -0.18048])
    right.translate([0.00913, 0.00066, -0.00975], turn_deg=[-2.84887, 7.25713, -1.0954], frames=5)
    right.approach_grasp(start=300, at=307, locate=lambda: sample_grasp_pose('plastic spoon'))
    right.close_at(frame=307)
    right.lift(meters=0.06443, drift_xy=[0.033, 0.02117], turn_deg=[37.12617, 32.34394, 8.36753], frames=6)
    right.translate([0.01222, 0.07895, 0.00816], turn_deg=[-20.28927, 1.85476, 13.87461], frames=6)
    right.lower(meters=0.02885, drift_xy=[0.01726, 0.01538], turn_deg=[-18.32474, -2.97906, 2.90808], frames=12)

def phase_12_other_plastic_knife(right):
    # 11–12 s · picks up green plastic knife
    right.begin(frame=330, position=[0.55472, 0.16132, 0.37281], xyzw=[-0.66471, -0.66571, 0.33903, 0.0076])
    right.turn(rotvec_deg=[3.12719, -5.35898, -9.48604], drift_m=[0.00843, 0.00505, -0.00598], frames=16)
    right.translate([-0.04424, 0.03302, -0.01955], turn_deg=[-20.09123, -10.87968, 14.16383], frames=13)

def phase_13_other_plastic_fork(right):
    # 12–13 s · picks up red plastic fork
    right.begin(frame=360, position=[0.51848, 0.19998, 0.34723], xyzw=[-0.6673, -0.64014, 0.31898, -0.2078])
    right.close_at(frame=365)
    right.translate([0.01435, -0.00762, 0.01501], turn_deg=[4.24729, -6.94515, -3.37626], frames=6)
    right.translate([0.04796, -0.04707, 0.01301], turn_deg=[5.6288, -3.04738, -8.68584], frames=5)
    right.lower(meters=0.04472, drift_xy=[0.02529, -0.01807], turn_deg=[-12.39469, 6.46653, 9.57053], frames=6)
    right.translate([-0.00376, 0.00878, 0.00268], turn_deg=[7.43584, -2.24766, 3.39706], frames=5)
    right.lift(meters=0.06129, drift_xy=[0.00659, -0.01788], turn_deg=[28.14154, -11.25856, -6.12765], frames=7)

def phase_14_other_plastic_spoon(right):
    # 13–14 s · picks up blue plastic spoon
    right.begin(frame=390, position=[0.60567, 0.10659, 0.417], xyzw=[-0.7906, -0.60388, -0.00932, -0.10098])
    right.lift(meters=0.03928, drift_xy=[-0.01367, -0.02298], turn_deg=[10.12822, -4.96328, -11.29884], frames=6)
    right.lower(meters=0.08129, drift_xy=[-0.02053, 0.05229], turn_deg=[-22.31018, 19.91107, 9.28578], frames=9)
    right.open_at(frame=413)
    right.lower(meters=0.03818, drift_xy=[0.00339, 0.0285], turn_deg=[-27.94689, -5.84277, 19.77881], frames=14)

def phase_15_other_plastic_knife(right):
    # 14–15 s · picks up green plastic knife
    right.begin(frame=420, position=[0.58058, 0.16089, 0.35259], xyzw=[-0.65182, -0.63265, 0.19765, -0.36853])
    right.approach_grasp(start=420, at=421, locate=lambda: sample_grasp_pose('plastic knife'))
    right.close_at(frame=421)
    right.lift(meters=0.03742, drift_xy=[-0.02052, -0.0018], turn_deg=[17.78027, -8.00735, 3.37211], frames=8)
    right.open_at(frame=434)
    right.translate([-0.09735, -0.00787, 0.02954], turn_deg=[9.98299, -18.57557, 8.6174], frames=6)
    right.approach_grasp(start=435, at=439, locate=lambda: sample_grasp_pose('plastic knife'))
    right.close_at(frame=439)
    right.translate([-0.06092, 0.01298, -0.03448], turn_deg=[-18.03393, -27.71684, -4.86024], frames=5)
    right.turn(rotvec_deg=[-2.69464, -10.73094, -4.22246], drift_m=[0.00079, 0.00752, -0.00184], frames=5)
    right.translate([0.04729, -0.01261, 0.00521], turn_deg=[5.38475, 17.83741, -13.86245], frames=5)

def phase_16_other_plastic_fork(right):
    # 15–16 s · picks up red plastic fork
    right.begin(frame=450, position=[0.46382, 0.15681, 0.38243], xyzw=[-0.67235, -0.48351, -0.02, -0.56014])
    right.lift(meters=0.03688, drift_xy=[0.00389, -0.01626], turn_deg=[14.2597, 5.7995, -3.1869], frames=11)
    right.lower(meters=0.03669, drift_xy=[-0.00892, 0.03283], turn_deg=[-17.45821, 10.39201, 3.24899], frames=7)
    right.turn(rotvec_deg=[-16.31198, 7.85623, -2.48978], drift_m=[-0.00259, -0.00259, -0.01596], frames=11)

def phase_17_other_plastic_spoon(right):
    # 16–17 s · picks up blue plastic spoon
    right.begin(frame=480, position=[0.45877, 0.1704, 0.36611], xyzw=[-0.5812, -0.54558, 0.23099, -0.55785])
    right.lift(meters=0.02327, drift_xy=[-0.01318, -0.00245], turn_deg=[7.93995, -17.03508, 6.53132], frames=11)
    right.lift(meters=0.06195, drift_xy=[-0.00971, -0.04477], turn_deg=[6.57093, -10.25842, -1.28099], frames=8)
    right.lower(meters=0.09863, drift_xy=[0.01898, -0.055], turn_deg=[-11.53866, 9.17943, -8.59787], frames=10)

def phase_18_other_plastic_knife(right):
    # 17–18 s · picks up green plastic knife
    right.begin(frame=510, position=[0.44982, 0.0699, 0.33579], xyzw=[-0.6175, -0.44325, 0.14436, -0.63354])
    right.translate([-0.0271, 0.00073, -0.0183], turn_deg=[7.70832, 10.01213, 2.14016], frames=13)
    right.lift(meters=0.04431, drift_xy=[-0.00596, -0.03285], turn_deg=[17.1893, -0.82939, -1.08909], frames=4)
    right.translate([0.03562, -0.08556, 0.01061], turn_deg=[14.1672, -1.277, -14.96922], frames=4)

def phase_19_other_plastic_fork():
    # 18–19 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_20_other_plastic_spoon():
    # 19–20 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_21_other_plastic_knife():
    # 20–21 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_22_other_plastic_fork():
    # 21–22 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_23_other_plastic_spoon():
    # 22–23 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_24_other_plastic_knife():
    # 23–24 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_25_other_plastic_fork():
    # 24–25 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_26_other_plastic_spoon():
    # 25–26 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_27_other_plastic_knife():
    # 26–27 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_28_other_plastic_fork():
    # 27–28 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_29_other_plastic_spoon():
    # 28–29 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_30_other_plastic_knife():
    # 29–30 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_31_other_plastic_fork():
    # 30–31 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_32_other_plastic_spoon():
    # 31–32 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_33_other_plastic_knife():
    # 32–33 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_34_other_plastic_fork():
    # 33–34 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.

def phase_35_other_plastic_spoon():
    # 34–35 s · picks up blue plastic spoon
    pass  # No continuous hand pose in this window.

def phase_36_other_plastic_knife():
    # 35–36 s · picks up green plastic knife
    pass  # No continuous hand pose in this window.

def phase_37_other_plastic_fork():
    # 36–37 s · picks up red plastic fork
    pass  # No continuous hand pose in this window.


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_plastic_fork(right)
    phase_2_other_plastic_spoon(right)
    phase_3_other_plastic_knife(right)
    phase_4_other_plastic_fork(right)
    phase_5_other_plastic_spoon(right)
    phase_6_other_plastic_knife(right)
    phase_7_other_plastic_fork(right)
    phase_8_other_plastic_spoon(right)
    phase_9_other_plastic_knife(right)
    phase_10_other_plastic_fork(right)
    phase_11_other_plastic_spoon(right)
    phase_12_other_plastic_knife(right)
    phase_13_other_plastic_fork(right)
    phase_14_other_plastic_spoon(right)
    phase_15_other_plastic_knife(right)
    phase_16_other_plastic_fork(right)
    phase_17_other_plastic_spoon(right)
    phase_18_other_plastic_knife(right)
    phase_19_other_plastic_fork()
    phase_20_other_plastic_spoon()
    phase_21_other_plastic_knife()
    phase_22_other_plastic_fork()
    phase_23_other_plastic_spoon()
    phase_24_other_plastic_knife()
    phase_25_other_plastic_fork()
    phase_26_other_plastic_spoon()
    phase_27_other_plastic_knife()
    phase_28_other_plastic_fork()
    phase_29_other_plastic_spoon()
    phase_30_other_plastic_knife()
    phase_31_other_plastic_fork()
    phase_32_other_plastic_spoon()
    phase_33_other_plastic_knife()
    phase_34_other_plastic_fork()
    phase_35_other_plastic_spoon()
    phase_36_other_plastic_knife()
    phase_37_other_plastic_fork()
    run_hands({'right': right}, frame_count=532, step=advance_frame)


perform()
