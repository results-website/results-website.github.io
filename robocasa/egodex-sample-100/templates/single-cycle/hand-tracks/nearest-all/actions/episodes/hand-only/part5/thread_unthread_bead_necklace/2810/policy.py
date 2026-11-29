from timed_hand import TimedHand, run_hands


def phase_1_carry_string(left, right):
    # 0–0.9 s · picks up string from tape dispenser
    left.begin(frame=0, position=[0.41241, 0.05244, 0.23304], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=14)
    left.translate([0.06841, -0.02232, 0.00053], turn_deg=[1.2136, -8.40093, 20.01428], frames=12)
    right.begin(frame=0, position=[0.44179, -0.04932, 0.22796], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=15)
    right.translate([0.04152, 0.08163, -0.02072], turn_deg=[-14.84109, -3.83707, 4.63134], frames=15)
    right.lift(meters=0.02838, drift_xy=[-0.00688, 0.00645], turn_deg=[16.74783, -2.76848, 3.58945], frames=11)

def phase_2_other_string(left, right):
    # 0.9–2.5 s · stretches string taut between hands
    left.begin(frame=27, position=[0.48522, 0.03273, 0.23502], xyzw=[0.97774, 0.19085, 0.08697, -0.00575])
    left.turn(rotvec_deg=[-25.83861, 17.94798, -7.26355], drift_m=[-0.00851, 0.00232, 0.01383], frames=47)
    right.begin(frame=27, position=[0.47491, 0.03946, 0.23817], xyzw=[0.99517, 0.06795, 0.0661, -0.02558])
    right.translate([0.00578, -0.00677, -0.00011], turn_deg=[0.30787, -0.74359, -0.6723], frames=4)
    right.translate([0.08258, -0.09617, -0.01909], turn_deg=[-16.77722, -1.54341, -35.49917], frames=8)
    right.translate([0.01912, -0.00092, 0.00064], turn_deg=[-1.46579, 0.29776, -1.09184], frames=14)
    right.translate([-0.01463, 0.01761, 0.01457], turn_deg=[9.35054, -5.12186, 7.5506], frames=5)
    right.translate([-0.10181, 0.04575, 0.03329], turn_deg=[28.79807, -3.43954, 19.01406], frames=6)
    right.translate([-0.01116, -0.00082, 0.0056], turn_deg=[3.64753, -0.27251, -0.84667], frames=10)

def phase_3_other_string(left, right):
    # 2.5–3.5 s · pulls string tight again
    left.begin(frame=75, position=[0.47653, 0.03497, 0.24903], xyzw=[0.96507, 0.1398, -0.1132, 0.19048])
    left.hold(frames=29)
    right.begin(frame=75, position=[0.45508, -0.00166, 0.27323], xyzw=[0.96368, -0.06097, 0.10096, -0.2396])
    right.translate([0.00378, 0.00753, -0.00615], turn_deg=[-0.06778, 4.37927, 3.54173], frames=29)

def phase_4_other_string(left, right):
    # 3.5–4.5 s · pulls string tight again
    left.begin(frame=105, position=[0.47332, 0.03162, 0.2501], xyzw=[0.96959, 0.12844, -0.10108, 0.18214])
    left.lower(meters=0.02222, drift_xy=[-0.00805, -0.00988], turn_deg=[27.95594, -15.94287, -2.75535], frames=13)
    left.translate([0.04333, 0.08719, -0.00363], turn_deg=[21.90877, 5.70842, 30.54537], frames=16)
    right.begin(frame=105, position=[0.45897, 0.00615, 0.26691], xyzw=[0.96854, -0.03967, 0.0561, -0.23918])
    right.translate([0.01104, -0.00938, -0.00126], turn_deg=[-0.49912, 1.20923, -0.41594], frames=29)

def phase_5_other_string(left, right):
    # 4.5–5.5 s · pulls string tight again
    left.begin(frame=135, position=[0.50721, 0.10605, 0.22643], xyzw=[0.90671, 0.34295, 0.02038, -0.24464])
    left.translate([-0.03707, -0.09904, 0.01054], turn_deg=[-29.09351, -4.68969, -17.62575], frames=9)
    left.translate([0.00747, 0.00287, -0.00423], turn_deg=[1.84654, -2.21581, 1.66949], frames=20)
    right.begin(frame=135, position=[0.47048, -0.00378, 0.26558], xyzw=[0.96995, -0.04575, 0.04708, -0.2343])
    right.hold(frames=14)
    right.translate([0.10224, -0.06207, -0.03405], turn_deg=[-31.52829, 0.55831, -27.07333], frames=8)
    right.translate([0.01352, -0.0068, -0.00721], turn_deg=[-4.99431, 3.55751, -3.03706], frames=7)

def phase_6_other_string(left, right):
    # 5.5–6.5 s · pulls string tight again
    left.begin(frame=165, position=[0.4778, 0.01014, 0.23253], xyzw=[0.97541, 0.21841, 0.02945, -0.00164])
    left.hold(frames=29)
    right.begin(frame=165, position=[0.58911, -0.06878, 0.21853], xyzw=[-0.95212, 0.25794, -0.06993, -0.1485])
    right.translate([-0.00812, 0.01315, 0.00766], turn_deg=[3.12793, -2.63355, 5.62891], frames=9)
    right.translate([-0.11881, 0.04781, 0.0383], turn_deg=[37.16263, -1.26167, 22.36609], frames=8)
    right.hold(frames=12)

def phase_7_other_string(left, right):
    # 6.5–7.5 s · pulls string tight again
    left.begin(frame=195, position=[0.47892, 0.01182, 0.23252], xyzw=[0.97828, 0.20626, 0.01745, 0.01142])
    left.turn(rotvec_deg=[2.76667, -6.311, -7.40378], drift_m=[-0.00961, -0.00813, 0.00472], frames=22)
    left.translate([0.02124, 0.0355, -0.01028], turn_deg=[12.06853, 1.27513, 5.13618], frames=7)
    right.begin(frame=195, position=[0.46332, -0.00302, 0.25563], xyzw=[0.97851, -0.04221, 0.01998, -0.20082])
    right.hold(frames=29)

def phase_8_other_string(left, right):
    # 7.5–8.5 s · pulls string tight again
    left.begin(frame=225, position=[0.49887, 0.05447, 0.226], xyzw=[0.97159, 0.19005, 0.07381, -0.1202])
    left.translate([0.00917, 0.05094, 0.00304], turn_deg=[9.09784, 7.26738, 14.83755], frames=12)
    left.translate([-0.03511, -0.09898, 0.01423], turn_deg=[-25.78744, -9.80559, -15.74397], frames=8)
    left.translate([0.0088, -0.00354, -0.0042], turn_deg=[-0.44039, 1.94089, 1.54483], frames=9)
    right.begin(frame=225, position=[0.4677, -0.00918, 0.26141], xyzw=[0.97283, -0.05716, 0.02687, -0.22274])
    right.translate([0.02036, -0.00174, -0.00468], turn_deg=[-2.87995, 0.75958, 1.25547], frames=29)

def phase_9_other_string(left, right):
    # 8.5–9.5 s · pulls string tight again
    left.begin(frame=255, position=[0.48196, 0.00337, 0.23819], xyzw=[0.97961, 0.19686, 0.03176, 0.02468])
    left.hold(frames=29)
    right.begin(frame=255, position=[0.51761, -0.03061, 0.24982], xyzw=[0.98098, -0.09453, 0.03118, -0.16665])
    right.translate([0.05471, -0.04452, -0.02085], turn_deg=[-26.77838, 2.20401, -23.35021], frames=7)
    right.translate([0.0063, -0.00779, -0.00815], turn_deg=[-7.51189, 2.8115, -3.30292], frames=22)

def phase_10_other_string(left, right):
    # 9.5–10.5 s · pulls string tight again
    left.begin(frame=285, position=[0.48218, 0.00405, 0.23546], xyzw=[0.98091, 0.19192, 0.0091, 0.02985])
    left.hold(frames=29)
    right.begin(frame=285, position=[0.57857, -0.08264, 0.22113], xyzw=[-0.93987, 0.30263, -0.06022, -0.14642])
    right.translate([0.0007, 0.00796, 0.00686], turn_deg=[3.013, -3.19538, 4.67045], frames=21)
    right.translate([-0.0923, 0.06232, 0.02168], turn_deg=[14.80095, -5.92914, 25.57147], frames=8)

def phase_11_other_string(left, right):
    # 10.5–11.5 s · pulls string tight again
    left.begin(frame=315, position=[0.48177, 0.00487, 0.23423], xyzw=[0.98133, 0.18889, -0.00568, 0.03575])
    left.hold(frames=29)
    right.begin(frame=315, position=[0.47479, -0.00666, 0.25041], xyzw=[0.99026, -0.05659, 0.11466, -0.05505])
    right.turn(rotvec_deg=[11.44338, -1.0199, 3.15662], drift_m=[-0.00784, -0.00444, 0.01347], frames=29)

def phase_12_other_string(left, right):
    # 11.5–12.5 s · pulls string tight again
    left.begin(frame=345, position=[0.48288, 0.00752, 0.23505], xyzw=[0.97983, 0.1936, -0.01538, 0.04716])
    left.hold(frames=29)
    right.begin(frame=345, position=[0.45939, -0.00913, 0.26582], xyzw=[0.97927, -0.03247, 0.12996, -0.15192])
    right.lower(meters=0.01386, drift_xy=[0.00434, 0.00962], turn_deg=[-8.71907, 2.93704, 2.63454], frames=29)

def phase_13_other_string(left, right):
    # 12.5–13.5 s · pulls string tight again
    left.begin(frame=375, position=[0.47648, 0.00251, 0.23003], xyzw=[0.9882, 0.15195, 0.01911, 0.00199])
    left.translate([0.01785, 0.10422, -0.00371], turn_deg=[24.18955, 3.79913, 20.52929], frames=20)
    left.translate([-0.02789, -0.09882, 0.00725], turn_deg=[-20.48359, -0.99855, -12.3354], frames=9)
    right.begin(frame=375, position=[0.46436, 0.0001, 0.25168], xyzw=[0.99162, -0.00412, 0.10139, -0.07993])
    right.turn(rotvec_deg=[8.0791, 6.39301, -2.17022], drift_m=[0.00903, -0.00964, 0.00125], frames=29)

def phase_14_other_string(left, right):
    # 13.5–14.5 s · pulls string tight again
    left.begin(frame=405, position=[0.47283, -0.00084, 0.23176], xyzw=[0.97429, 0.22136, -0.00873, -0.04095])
    left.turn(rotvec_deg=[7.39555, -7.31157, 0.97382], drift_m=[0.00787, 0.00162, -0.01119], frames=29)
    right.begin(frame=405, position=[0.47271, -0.00885, 0.25288], xyzw=[0.98748, -0.03164, 0.04656, -0.14737])
    right.translate([0.00965, -0.01072, -0.0014], turn_deg=[-0.72504, -0.14373, -0.77101], frames=7)
    right.translate([0.06292, -0.07799, -0.01633], turn_deg=[-17.3751, 1.06407, -30.85645], frames=6)
    right.translate([0.01817, 0.00966, -0.01742], turn_deg=[-19.83154, 5.65434, 1.98726], frames=16)

def phase_15_other_string(left, right):
    # 14.5–15.5 s · pulls string tight again
    left.begin(frame=435, position=[0.48078, 0.0009, 0.22058], xyzw=[0.96571, 0.23268, 0.06972, -0.09166])
    left.hold(frames=29)
    right.begin(frame=435, position=[0.56414, -0.08767, 0.21713], xyzw=[0.94205, -0.25571, 0.08137, 0.20134])
    right.turn(rotvec_deg=[9.72673, -2.22634, -4.15316], drift_m=[-0.00631, -0.00405, 0.00867], frames=20)
    right.translate([-0.07377, 0.0557, 0.03303], turn_deg=[30.66663, -6.92674, 25.59565], frames=9)

def phase_16_other_string(left, right):
    # 15.5–16.5 s · pulls string tight again
    left.begin(frame=465, position=[0.47984, 0.00113, 0.22059], xyzw=[0.9686, 0.23252, 0.04697, -0.07446])
    left.hold(frames=29)
    right.begin(frame=465, position=[0.47843, -0.03309, 0.25844], xyzw=[0.97789, -0.09319, 0.06214, -0.17657])
    right.turn(rotvec_deg=[0.47697, 4.63993, 9.90783], drift_m=[-0.00614, 0.01546, -0.00603], frames=29)

def phase_17_other_string(left, right):
    # 16.5–17.5 s · pulls string tight again
    left.begin(frame=495, position=[0.48039, 0.00193, 0.22146], xyzw=[0.97026, 0.23437, 0.02183, -0.05657])
    left.translate([0.00444, 0.01614, 0.0032], turn_deg=[7.94207, -1.58097, -0.19661], frames=29)
    right.begin(frame=495, position=[0.47174, -0.01593, 0.25054], xyzw=[0.9842, -0.01269, 0.0041, -0.17654])
    right.hold(frames=29)

def phase_18_other_string(left, right):
    # 17.5–18.5 s · pulls string tight again
    left.begin(frame=525, position=[0.4884, 0.03058, 0.22948], xyzw=[0.95899, 0.24539, 0.05184, -0.13202])
    left.close_at(frame=529)
    left.translate([0.00839, 0.07197, 0.01075], turn_deg=[0.30121, 2.74314, 10.04828], frames=17)
    left.translate([-0.02242, -0.11133, -0.00619], turn_deg=[-14.9934, -5.80989, -14.27522], frames=12)
    right.begin(frame=525, position=[0.47778, -0.01856, 0.2485], xyzw=[0.98715, -0.03339, 0.00143, -0.15628])
    right.hold(frames=29)

def phase_19_other_string(left, right):
    # 18.5–19.5 s · pulls string tight again
    left.begin(frame=555, position=[0.4771, -0.00953, 0.23499], xyzw=[0.97612, 0.21311, 0.04205, -0.00091])
    left.translate([0.00543, 0.0054, -0.00618], turn_deg=[-0.70976, 3.83718, 1.35454], frames=29)
    right.begin(frame=555, position=[0.47842, -0.01704, 0.24903], xyzw=[0.98565, -0.02592, -0.00304, -0.16678])
    right.hold(frames=7)
    right.translate([0.11635, -0.05803, -0.01942], turn_deg=[-37.116, 5.59899, -29.34734], frames=11)
    right.translate([0.00917, -0.00191, -0.01019], turn_deg=[-2.7276, 0.32652, -0.81071], frames=11)

def phase_20_other_string(left, right):
    # 19.5–20.5 s · pulls string tight again
    left.begin(frame=585, position=[0.48255, -0.00404, 0.22865], xyzw=[0.97437, 0.22481, 0.00713, -0.00238])
    left.hold(frames=29)
    right.begin(frame=585, position=[0.60808, -0.0798, 0.22071], xyzw=[-0.93945, 0.28585, -0.01506, -0.1884])
    right.translate([-0.00165, 0.00416, 0.00696], turn_deg=[6.84667, -2.17494, 3.10944], frames=22)
    right.translate([-0.08996, 0.04458, 0.03112], turn_deg=[37.15354, -9.29541, 19.98719], frames=7)

def phase_21_other_string(left, right):
    # 20.5–21.5 s · pulls string tight again
    left.begin(frame=615, position=[0.48232, -0.00344, 0.22685], xyzw=[0.97519, 0.22119, -0.00847, 0.00288])
    left.translate([-0.00469, -0.00406, 0.00649], turn_deg=[-2.43472, -2.21044, -4.33024], frames=29)
    right.begin(frame=615, position=[0.49708, -0.02863, 0.25886], xyzw=[0.96797, -0.09129, 0.02348, -0.23268])
    right.translate([-0.0227, 0.01121, -0.01291], turn_deg=[-6.51012, 4.17484, 6.61307], frames=29)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_string(left, right)
    phase_2_other_string(left, right)
    phase_3_other_string(left, right)
    phase_4_other_string(left, right)
    phase_5_other_string(left, right)
    phase_6_other_string(left, right)
    phase_7_other_string(left, right)
    phase_8_other_string(left, right)
    phase_9_other_string(left, right)
    phase_10_other_string(left, right)
    phase_11_other_string(left, right)
    phase_12_other_string(left, right)
    phase_13_other_string(left, right)
    phase_14_other_string(left, right)
    phase_15_other_string(left, right)
    phase_16_other_string(left, right)
    phase_17_other_string(left, right)
    phase_18_other_string(left, right)
    phase_19_other_string(left, right)
    phase_20_other_string(left, right)
    phase_21_other_string(left, right)
    run_hands({'left': left, 'right': right}, frame_count=671, step=advance_frame)


perform()
