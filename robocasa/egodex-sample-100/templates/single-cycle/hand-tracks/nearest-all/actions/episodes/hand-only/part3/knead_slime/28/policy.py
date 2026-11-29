from timed_hand import TimedHand, run_hands


def phase_1_other_tissue(left, right):
    # 0–0.3 s · left hand picks up a piece of tissue from the table
    left.begin(frame=0, position=[0.45284, 0.13846, 0.3148], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=4)
    left.lower(meters=0.02272, drift_xy=[-0.01812, 0.00208], turn_deg=[7.61803, 5.77774, -8.03642], frames=8)
    right.begin(frame=0, position=[0.48062, -0.09596, 0.30736], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=8)

def phase_2_other_tissue(left, right):
    # 0.3–0.7 s · left hand places the tissue on the table
    left.begin(frame=9, position=[0.42969, 0.14782, 0.28669], xyzw=[0.99284, -0.07781, -0.05293, -0.07362])
    left.close_at(frame=12)
    left.turn(rotvec_deg=[12.34194, -9.96414, -4.24673], drift_m=[-0.00117, -0.00776, 0.00425], frames=11)
    right.begin(frame=9, position=[0.48064, -0.09608, 0.30698], xyzw=[1.0, -0.00149, -0.00235, -0.00104])
    right.hold(frames=11)

def phase_3_other_tissue(left, right):
    # 0.7–1.1 s · left hand picks up a piece of tissue from the table
    left.begin(frame=21, position=[0.4308, 0.13601, 0.29248], xyzw=[0.97441, -0.10017, 0.03639, -0.1979])
    left.translate([0.04252, -0.00253, 0.00474], turn_deg=[1.79183, 3.2323, 10.23147], frames=11)
    right.begin(frame=21, position=[0.4807, -0.09587, 0.30628], xyzw=[0.99998, -0.00299, -0.0057, -0.00136])
    right.hold(frames=11)

def phase_4_other_tissue(left, right):
    # 1.1–1.5 s · left hand places the tissue on the table
    left.begin(frame=33, position=[0.4773, 0.13421, 0.29616], xyzw=[0.97799, -0.01551, -0.01081, -0.20779])
    left.open_at(frame=42)
    left.translate([0.0001, 0.02199, 0.00435], turn_deg=[-30.07442, 6.34386, 2.78897], frames=11)
    right.begin(frame=33, position=[0.48068, -0.09599, 0.3056], xyzw=[0.99994, -0.00502, -0.00939, -0.00196])
    right.hold(frames=11)

def phase_5_other_tissue(left, right):
    # 1.5–2 s · left hand picks up a piece of tissue from the table
    left.begin(frame=45, position=[0.47744, 0.1563, 0.30121], xyzw=[0.99607, -0.00597, -0.06562, 0.05915])
    left.approach_grasp(start=45, at=59, locate=lambda: sample_grasp_pose('tissue'))
    left.close_at(frame=59)
    left.lower(meters=0.01539, drift_xy=[-0.00139, -0.01246], turn_deg=[27.51654, -5.69593, -0.86414], frames=14)
    right.begin(frame=45, position=[0.48065, -0.09566, 0.3053], xyzw=[0.99993, -0.00403, -0.01111, -0.00245])
    right.hold(frames=14)

def phase_6_other_tissue(left, right):
    # 2–2.4 s · left hand places the tissue on the table
    left.begin(frame=60, position=[0.47565, 0.14051, 0.28786], xyzw=[0.98152, 0.00149, -0.00918, -0.19111])
    left.translate([0.00016, -0.00291, 0.00855], turn_deg=[-0.51692, -2.86331, 1.42273], frames=11)
    right.begin(frame=60, position=[0.48065, -0.09545, 0.3047], xyzw=[0.99987, -0.004, -0.01522, -0.00459])
    right.hold(frames=11)

def phase_7_other_tissue(left, right):
    # 2.4–2.8 s · left hand picks up a piece of tissue from the table
    left.begin(frame=72, position=[0.47607, 0.13831, 0.29723], xyzw=[0.9858, 0.01921, 0.00448, -0.16678])
    left.turn(rotvec_deg=[-31.41874, 13.76388, -4.035], drift_m=[-0.00465, 0.00059, 0.00023], frames=11)
    right.begin(frame=72, position=[0.48081, -0.0955, 0.30422], xyzw=[0.99983, -0.00439, -0.01701, -0.00506])
    right.hold(frames=11)

def phase_8_other_tissue(left, right):
    # 2.8–3.2 s · left hand places the tissue on the table
    left.begin(frame=84, position=[0.4706, 0.13775, 0.29948], xyzw=[0.98615, -0.0389, -0.11277, 0.11524])
    left.translate([-0.00386, -0.00559, 0.00417], turn_deg=[-7.0485, 1.40951, -3.47971], frames=7)
    left.open_at(frame=93)
    left.turn(rotvec_deg=[20.18811, -7.07527, 2.38026], drift_m=[0.00318, 0.00065, -0.00831], frames=4)
    right.begin(frame=84, position=[0.48089, -0.09523, 0.30379], xyzw=[0.99981, -0.00341, -0.0181, -0.00602])
    right.hold(frames=11)

def phase_9_other_tissue(left, right):
    # 3.2–3.6 s · left hand picks up a piece of tissue from the table
    left.begin(frame=96, position=[0.47398, 0.1292, 0.29241], xyzw=[0.9964, -0.03542, -0.05351, -0.0554])
    left.approach_grasp(start=96, at=103, locate=lambda: sample_grasp_pose('tissue'))
    left.close_at(frame=103)
    left.translate([0.0099, -0.01934, 6e-05], turn_deg=[19.0075, -10.77866, 1.56436], frames=11)
    right.begin(frame=96, position=[0.48096, -0.09463, 0.30339], xyzw=[0.99981, -0.00104, -0.01905, -0.00496])
    right.hold(frames=11)

def phase_10_other_tissue(left, right):
    # 3.6–4 s · left hand places the tissue on the table
    left.begin(frame=108, position=[0.48378, 0.10906, 0.29359], xyzw=[0.9743, -0.0064, 0.03538, -0.22236])
    left.turn(rotvec_deg=[-23.22, 7.63965, -1.9683], drift_m=[-0.00115, 0.00021, 0.00975], frames=11)
    right.begin(frame=108, position=[0.48102, -0.09494, 0.30313], xyzw=[0.99975, -0.00213, -0.02133, -0.00614])
    right.hold(frames=11)

def phase_11_other_tissue(left, right):
    # 4–4.4 s · left hand picks up a piece of tissue from the table
    left.begin(frame=120, position=[0.48264, 0.11059, 0.3032], xyzw=[0.99898, -0.03162, -0.03158, -0.00666])
    left.turn(rotvec_deg=[-14.27147, 11.59019, -4.60232], drift_m=[-0.0049, 0.00247, -0.00663], frames=11)
    right.begin(frame=120, position=[0.48105, -0.09447, 0.30306], xyzw=[0.99974, -1e-05, -0.02161, -0.0073])
    right.hold(frames=11)

def phase_12_other_tissue(left, right):
    # 4.4–4.8 s · left hand places the tissue on the table
    left.begin(frame=132, position=[0.47712, 0.11347, 0.2975], xyzw=[0.97864, -0.07886, -0.13407, 0.1344])
    left.hold(frames=11)
    right.begin(frame=132, position=[0.48109, -0.09422, 0.30305], xyzw=[0.99974, 0.00149, -0.02124, -0.00785])
    right.hold(frames=11)

def phase_13_other_tissue(left, right):
    # 4.8–5.2 s · left hand picks up a piece of tissue from the table
    left.begin(frame=144, position=[0.47802, 0.11752, 0.30355], xyzw=[0.98318, -0.0759, -0.10935, 0.12507])
    left.turn(rotvec_deg=[5.80938, -7.4526, 3.28325], drift_m=[0.00076, 0.00776, 0.00699], frames=11)
    right.begin(frame=144, position=[0.48106, -0.09412, 0.30322], xyzw=[0.99972, 0.00172, -0.02185, -0.00875])
    right.hold(frames=11)

def phase_14_other_tissue(left, right):
    # 5.2–5.6 s · left hand places the tissue on the right side of the table
    left.begin(frame=156, position=[0.47887, 0.12573, 0.31049], xyzw=[0.99501, -0.04967, -0.04524, 0.07378])
    left.hold(frames=11)
    right.begin(frame=156, position=[0.48098, -0.09418, 0.3031], xyzw=[0.99967, 0.00147, -0.0234, -0.01035])
    right.hold(frames=11)

def phase_15_other_tissue(left, right):
    # 5.6–6 s · left hand picks up a piece of tissue from the table
    left.begin(frame=168, position=[0.47588, 0.12444, 0.31614], xyzw=[0.99159, -0.0627, -0.03749, 0.10687])
    left.open_at(frame=168)
    left.translate([-0.01559, -0.02222, -0.01633], turn_deg=[12.24369, -1.67103, -9.70085], frames=5)
    left.lower(meters=0.06476, drift_xy=[-0.03547, 0.0039], turn_deg=[40.56495, 3.33055, -9.2473], frames=6)
    right.begin(frame=168, position=[0.48085, -0.09421, 0.30321], xyzw=[0.99966, 0.00184, -0.02339, -0.01135])
    right.hold(frames=11)

def phase_16_other_tissue(left, right):
    # 6–6.4 s · left hand places the tissue on the table
    left.begin(frame=180, position=[0.42196, 0.11074, 0.22908], xyzw=[0.90386, -0.19171, -0.11597, -0.36446])
    left.translate([-0.001, 0.0149, -0.01253], turn_deg=[12.06591, -0.24809, 2.15585], frames=11)
    right.begin(frame=180, position=[0.48067, -0.09395, 0.30328], xyzw=[0.99965, 0.00323, -0.02365, -0.0114])
    right.hold(frames=11)

def phase_17_other_tissue(left, right):
    # 6.4–6.8 s · left hand picks up a piece of tissue from the table
    left.begin(frame=192, position=[0.4208, 0.12588, 0.21678], xyzw=[0.86395, -0.16028, -0.14087, -0.45614])
    left.translate([-0.01412, 0.01027, 0.0018], turn_deg=[0.26369, 1.16036, 0.32226], frames=11)
    right.begin(frame=192, position=[0.48049, -0.09409, 0.30296], xyzw=[0.99957, 0.00205, -0.02671, -0.01208])
    right.hold(frames=11)

def phase_18_other_tissue(left, right):
    # 6.8–7.2 s · left hand places the tissue on the table
    left.begin(frame=204, position=[0.40234, 0.13981, 0.21859], xyzw=[0.86156, -0.16273, -0.15161, -0.45635])
    left.translate([-0.01138, 0.00799, 0.0006], turn_deg=[0.5583, 0.57876, -0.26883], frames=11)
    right.begin(frame=204, position=[0.48013, -0.09392, 0.30272], xyzw=[0.99952, 0.00199, -0.02861, -0.01201])
    right.hold(frames=11)

def phase_19_other_tissue(left, right):
    # 7.2–7.6 s · left hand picks up a piece of tissue from the table
    left.begin(frame=216, position=[0.38903, 0.14869, 0.22016], xyzw=[0.85788, -0.1663, -0.15583, -0.46054])
    left.translate([-0.01391, 0.00523, 0.00926], turn_deg=[0.29705, 0.02057, -0.10511], frames=11)
    right.begin(frame=216, position=[0.48005, -0.09383, 0.30289], xyzw=[0.99952, 0.00201, -0.02867, -0.01199])
    right.hold(frames=11)

def phase_20_other_tissue(left, right):
    # 7.6–8 s · left hand places the tissue on the table
    left.begin(frame=228, position=[0.37313, 0.15419, 0.23032], xyzw=[0.85633, -0.16675, -0.15639, -0.46307])
    left.translate([-0.00951, 0.0001, 0.00232], turn_deg=[0.99631, -0.08583, 0.12132], frames=11)
    right.begin(frame=228, position=[0.4799, -0.09378, 0.30253], xyzw=[0.99949, 0.00235, -0.02999, -0.01064])
    right.hold(frames=11)

def phase_21_other_tissue(left, right):
    # 8–8.4 s · left hand picks up a piece of tissue from the table
    left.begin(frame=240, position=[0.36414, 0.1545, 0.23351], xyzw=[0.85221, -0.1638, -0.15786, -0.47116])
    left.lift(meters=0.04067, drift_xy=[0.03256, -0.01537], turn_deg=[-31.46331, -14.00582, 5.43629], frames=11)
    right.begin(frame=240, position=[0.47989, -0.09387, 0.30238], xyzw=[0.99945, 0.00215, -0.03101, -0.01124])
    right.hold(frames=11)

def phase_22_other_tissue(left, right):
    # 8.4–8.8 s · left hand places the tissue on the table
    left.begin(frame=252, position=[0.3982, 0.14196, 0.26833], xyzw=[0.96402, -0.09778, -0.03315, -0.24495])
    left.lower(meters=0.03067, drift_xy=[-0.01342, -0.00592], turn_deg=[11.00489, 7.88299, -6.3333], frames=11)
    right.begin(frame=252, position=[0.48007, -0.09397, 0.30232], xyzw=[0.99944, 0.00229, -0.03113, -0.01185])
    right.hold(frames=11)

def phase_23_other_tissue(left, right):
    # 8.8–9.2 s · left hand picks up a piece of tissue from the table
    left.begin(frame=264, position=[0.3815, 0.12803, 0.23875], xyzw=[0.92132, -0.18, -0.08395, -0.33425])
    left.turn(rotvec_deg=[14.17342, -3.07051, -5.40201], drift_m=[0.00275, -0.01129, -0.0105], frames=11)
    right.begin(frame=264, position=[0.48011, -0.09421, 0.30208], xyzw=[0.99943, 0.00183, -0.03151, -0.01219])
    right.hold(frames=11)

def phase_24_other_tissue(left, right):
    # 9.2–9.6 s · left hand places the tissue on the table
    left.begin(frame=276, position=[0.38425, 0.11809, 0.2274], xyzw=[0.86064, -0.20211, -0.06771, -0.46246])
    left.translate([9e-05, 0.01325, 0.00292], turn_deg=[8.88572, -1.50748, 4.22608], frames=11)
    right.begin(frame=276, position=[0.48016, -0.09402, 0.30241], xyzw=[0.99949, 0.00266, -0.02977, -0.01136])
    right.hold(frames=11)

def phase_25_other_tissue(left, right):
    # 9.6–10 s · left hand picks up a piece of tissue from the table
    left.begin(frame=288, position=[0.38371, 0.13231, 0.23061], xyzw=[0.82976, -0.15629, -0.09051, -0.52809])
    left.approach_grasp(start=288, at=292, locate=lambda: sample_grasp_pose('tissue'))
    left.close_at(frame=292)
    left.lift(meters=0.03727, drift_xy=[0.00827, -0.0064], turn_deg=[-30.85978, -10.47607, 2.9847], frames=11)
    right.begin(frame=288, position=[0.48014, -0.09385, 0.30233], xyzw=[0.99949, 0.0033, -0.03042, -0.00889])
    right.hold(frames=11)

def phase_26_other_tissue():
    # 10–10.4 s · left hand places the tissue on the table
    pass  # No continuous hand pose in this window.

def phase_27_other_tissue():
    # 10.4–10.8 s · left hand picks up a piece of tissue from the table
    pass  # No continuous hand pose in this window.

def phase_28_other_tissue():
    # 10.8–11.2 s · left hand places the tissue on the table
    pass  # No continuous hand pose in this window.

def phase_29_other_tissue():
    # 11.2–11.6 s · left hand picks up a piece of tissue from the table
    pass  # No continuous hand pose in this window.

def phase_30_other_tissue():
    # 11.6–12 s · left hand places the tissue on the table
    pass  # No continuous hand pose in this window.

def phase_31_other_tissue():
    # 12–12.4 s · left hand picks up a piece of tissue from the table
    pass  # No continuous hand pose in this window.

def phase_32_other_tissue():
    # 12.4–12.8 s · left hand places the tissue on the table
    pass  # No continuous hand pose in this window.

def phase_33_other_tissue():
    # 12.8–13.2 s · left hand picks up a piece of tissue from the table
    pass  # No continuous hand pose in this window.

def phase_34_other_tissue():
    # 13.2–13.6 s · left
    pass  # No continuous hand pose in this window.


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_tissue(left, right)
    phase_2_other_tissue(left, right)
    phase_3_other_tissue(left, right)
    phase_4_other_tissue(left, right)
    phase_5_other_tissue(left, right)
    phase_6_other_tissue(left, right)
    phase_7_other_tissue(left, right)
    phase_8_other_tissue(left, right)
    phase_9_other_tissue(left, right)
    phase_10_other_tissue(left, right)
    phase_11_other_tissue(left, right)
    phase_12_other_tissue(left, right)
    phase_13_other_tissue(left, right)
    phase_14_other_tissue(left, right)
    phase_15_other_tissue(left, right)
    phase_16_other_tissue(left, right)
    phase_17_other_tissue(left, right)
    phase_18_other_tissue(left, right)
    phase_19_other_tissue(left, right)
    phase_20_other_tissue(left, right)
    phase_21_other_tissue(left, right)
    phase_22_other_tissue(left, right)
    phase_23_other_tissue(left, right)
    phase_24_other_tissue(left, right)
    phase_25_other_tissue(left, right)
    phase_26_other_tissue()
    phase_27_other_tissue()
    phase_28_other_tissue()
    phase_29_other_tissue()
    phase_30_other_tissue()
    phase_31_other_tissue()
    phase_32_other_tissue()
    phase_33_other_tissue()
    phase_34_other_tissue()
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
