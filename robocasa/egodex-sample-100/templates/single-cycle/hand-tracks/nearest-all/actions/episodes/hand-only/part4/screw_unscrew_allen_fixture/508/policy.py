from timed_hand import TimedHand, run_hands


def phase_1_use_tool_screwdriver(right):
    # 0–1 s · picks up the screwdriver
    right.begin(frame=0, position=[0.39348, -0.07266, 0.26645], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.02223, drift_xy=[-0.00672, 0.00879], turn_deg=[-5.93139, 6.03801, 4.47924], frames=12)
    right.open_at(frame=17)
    right.approach_grasp(start=18, at=24, locate=lambda: sample_grasp_pose('screwdriver'))
    right.close_at(frame=24)
    right.translate([-0.01622, 0.07498, -0.05224], turn_deg=[-33.96421, 27.47732, -2.93725], frames=17)

def phase_2_use_tool_screwdriver(right):
    # 1–12 s · uses the screwdriver to unscrew the bolt
    right.begin(frame=30, position=[0.36764, 0.00939, 0.1901], xyzw=[0.89392, 0.00635, -0.29551, 0.33695])
    right.lift(meters=0.01462, drift_xy=[-0.00085, 0.00801], turn_deg=[3.88527, -4.63977, 3.96697], frames=7)
    right.lift(meters=0.11901, drift_xy=[0.05301, 0.00915], turn_deg=[46.90058, 8.13031, -3.31721], frames=7)
    right.translate([0.04163, -0.01873, 0.02302], turn_deg=[19.07849, 7.02064, -6.71669], frames=5)
    right.translate([0.02241, -0.03171, -0.01529], turn_deg=[13.83506, -1.99737, -12.49115], frames=62)
    right.translate([-0.02119, 0.02056, -0.00421], turn_deg=[-5.22, -5.70484, 12.98138], frames=15)
    right.open_at(frame=141)
    right.approach_grasp(start=142, at=150, locate=lambda: sample_grasp_pose('screwdriver'))
    right.close_at(frame=150)
    right.open_at(frame=302)
    right.translate([0.01505, -0.01165, 0.00202], turn_deg=[5.73375, 8.24069, -3.16914], frames=217)
    right.lift(meters=0.02312, drift_xy=[-0.01269, 0.00283], turn_deg=[-12.96177, -18.21148, -10.35681], frames=6)
    right.lower(meters=0.04742, drift_xy=[0.02169, 0.00165], turn_deg=[-44.56992, -9.1879, -23.20791], frames=4)
    right.lower(meters=0.06057, drift_xy=[0.01806, -0.02194], turn_deg=[-22.45772, 2.70105, -13.34415], frames=6)

def phase_3_carry_bolt(right):
    # 12–13 s · removes the bolt from the device
    right.begin(frame=360, position=[0.50774, -0.03943, 0.23227], xyzw=[0.92063, -0.26801, -0.03504, 0.28175])
    right.approach_grasp(start=360, at=365, locate=lambda: sample_grasp_pose('bolt'))
    right.close_at(frame=365)
    right.lift(meters=0.02007, drift_xy=[-0.01513, 0.00888], turn_deg=[-1.02418, 1.40719, 2.45694], frames=9)
    right.translate([-0.07529, 0.03846, -0.00427], turn_deg=[8.86731, 32.33513, 20.94942], frames=6)
    right.lower(meters=0.0279, drift_xy=[0.00146, -0.00821], turn_deg=[-7.76715, 0.31904, -0.53944], frames=14)

def phase_4_carry_bolt(right):
    # 13–24 s · places the bolt on the table
    right.begin(frame=390, position=[0.4156, 0.0016, 0.2305], xyzw=[0.90732, 0.00353, -0.26268, 0.32827])
    right.lift(meters=0.0726, drift_xy=[-0.00274, 0.03766], turn_deg=[26.86231, 2.67038, 4.81975], frames=9)
    right.translate([0.05937, 0.02464, 0.04308], turn_deg=[28.50409, -2.05521, -13.07618], frames=10)
    right.translate([0.02111, -0.01151, -0.0215], turn_deg=[-1.11701, -6.6095, -8.86191], frames=27)
    right.turn(rotvec_deg=[28.2316, 11.66476, 15.0208], drift_m=[-0.00537, -0.00715, 0.00945], frames=17)
    right.translate([-0.00719, 0.01296, -0.00731], turn_deg=[-3.35457, 4.42607, 3.77365], frames=160)
    right.open_at(frame=624)
    right.lift(meters=0.04198, drift_xy=[-0.00998, -0.01145], turn_deg=[-5.24996, -19.36046, -12.48052], frames=15)
    right.lower(meters=0.08135, drift_xy=[0.02555, 0.00218], turn_deg=[-47.56062, -0.9994, -23.47431], frames=6)
    right.lower(meters=0.04173, drift_xy=[0.00638, -0.00559], turn_deg=[-13.94919, 0.44535, -3.6304], frames=6)
    right.lift(meters=0.01594, drift_xy=[0.00169, -0.00216], turn_deg=[0.96588, -2.15553, 2.16803], frames=25)
    right.approach_grasp(start=651, at=666, locate=lambda: sample_grasp_pose('bolt'))
    right.close_at(frame=666)
    right.lift(meters=0.05608, drift_xy=[-0.0354, 0.01035], turn_deg=[8.84821, 6.18263, 12.84384], frames=6)
    right.translate([-0.06044, -0.00026, -0.0334], turn_deg=[-16.46315, 21.02055, 14.75494], frames=4)
    right.lower(meters=0.05532, drift_xy=[0.00262, -0.00667], turn_deg=[-8.94858, 10.04856, -2.68538], frames=5)
    right.translate([0.01825, -0.01347, -0.0114], turn_deg=[-5.44617, -4.13128, -4.76262], frames=7)
    right.translate([-0.04564, 0.02527, 0.00274], turn_deg=[-3.2276, -4.89853, 5.82259], frames=18)
    right.lift(meters=0.01699, drift_xy=[0.0128, 0.00698], turn_deg=[5.23848, -5.46831, -0.59174], frames=8)
    right.lift(meters=0.09953, drift_xy=[0.04796, -0.01452], turn_deg=[24.28039, -21.57996, -8.23811], frames=6)

def phase_5_carry_device(right):
    # 24–25 s · lifts the device off the table
    right.begin(frame=720, position=[0.46653, 0.03092, 0.36123], xyzw=[0.98459, -0.1099, -0.05204, 0.12567])
    right.open_at(frame=722)
    right.translate([0.03549, -0.03402, -0.0061], turn_deg=[0.3174, -1.321, -11.11422], frames=4)
    right.lower(meters=0.05766, drift_xy=[0.03244, -0.00438], turn_deg=[-2.32973, 8.74537, 0.01257], frames=6)
    right.approach_grasp(start=723, at=734, locate=lambda: sample_grasp_pose('device'))
    right.close_at(frame=734)
    right.lift(meters=0.05133, drift_xy=[-0.01996, -0.00892], turn_deg=[-2.12893, -6.429, 1.39491], frames=6)
    right.translate([-0.05931, -0.03398, -0.00409], turn_deg=[-13.96587, 21.70412, 2.7892], frames=6)
    right.translate([-0.01868, -0.01061, -0.01396], turn_deg=[-0.75505, 10.09351, -3.35561], frames=7)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_use_tool_screwdriver(right)
    phase_2_use_tool_screwdriver(right)
    phase_3_carry_bolt(right)
    phase_4_carry_bolt(right)
    phase_5_carry_device(right)
    run_hands({'right': right}, frame_count=774, step=advance_frame)


perform()
