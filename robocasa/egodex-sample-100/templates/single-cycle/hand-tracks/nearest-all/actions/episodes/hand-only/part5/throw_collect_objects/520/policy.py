from timed_hand import TimedHand, run_hands


def phase_1_carry_rubber_duck(right):
    # 0–0.6 s · picks up rubber duck
    right.begin(frame=0, position=[0.53774, -0.20201, 0.29253], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=6)
    right.hold(frames=6)
    right.approach_grasp(start=7, at=12, locate=lambda: sample_grasp_pose('rubber duck'))
    right.close_at(frame=12)
    right.translate([-0.01697, 0.07587, -0.05366], turn_deg=[-4.23267, 19.76771, 17.909], frames=11)

def phase_2_other_rubber_duck(left, right):
    # 0.6–1.6 s · turns rubber duck
    left.begin(frame=18, position=[0.33008, 0.02591, 0.19571], xyzw=[0.99999, -0.00309, 0.00197, -0.00112])
    left.hold(frames=16)
    left.lift(meters=0.02875, drift_xy=[0.00866, 0.00209], turn_deg=[-1.59848, 9.26912, -3.53233], frames=3)
    left.close_at(frame=38)
    left.translate([0.08057, 0.00744, 0.06529], turn_deg=[-6.48513, 12.01275, 5.48945], frames=5)
    left.open_at(frame=46)
    left.translate([0.10585, 0.0094, -0.05335], turn_deg=[19.02312, 4.51057, 11.97462], frames=5)
    right.begin(frame=18, position=[0.51071, -0.10581, 0.24045], xyzw=[0.96636, 0.18144, -0.17945, 0.03211])
    right.translate([-0.08035, 0.07897, 0.01659], turn_deg=[-0.06276, 2.16328, 25.09475], frames=7)
    right.translate([-0.01966, 0.01824, -0.00786], turn_deg=[-5.46369, 0.64065, 2.5292], frames=4)
    right.lift(meters=0.0301, drift_xy=[0.02241, -0.01835], turn_deg=[23.26006, 11.29652, -3.65763], frames=10)
    right.translate([0.04221, -0.03798, -0.01808], turn_deg=[-15.74578, -13.44146, -14.86583], frames=8)

def phase_3_carry_marker(left):
    # 1.6–2.5 s · picks up marker
    left.begin(frame=48, position=[0.54364, 0.04788, 0.21919], xyzw=[0.96532, 0.15154, -0.19334, -0.08834])
    left.translate([-0.08834, -0.01903, 0.02785], turn_deg=[-14.68211, 1.84524, -12.70746], frames=13)
    left.translate([0.17419, 0.03602, 0.02029], turn_deg=[7.6028, -21.30506, 22.75109], frames=13)

def phase_4_carry_blue_ice_cube_tray(left, right):
    # 2.5–3.5 s · picks up blue ice cube tray
    left.begin(frame=75, position=[0.65156, 0.06705, 0.26081], xyzw=[0.9739, 0.22619, -0.00956, -0.01643])
    left.translate([0.03922, -0.01691, -0.0212], turn_deg=[5.69069, -0.00807, -6.78948], frames=8)
    left.translate([-0.12836, -0.05076, 0.05967], turn_deg=[-7.84543, -4.36828, -27.01394], frames=7)
    left.translate([-0.06409, 0.00258, -0.01033], turn_deg=[2.20135, 13.92145, -13.44896], frames=7)
    left.lift(meters=0.01829, drift_xy=[0.00359, 0.01345], turn_deg=[-10.56194, 17.23951, -1.96123], frames=4)
    left.approach_grasp(start=89, at=104, locate=lambda: sample_grasp_pose('blue ice cube tray'))
    left.close_at(frame=104)
    left.translate([0.05453, 0.02867, 0.02127], turn_deg=[-11.83238, 1.24788, 15.0441], frames=3)
    right.begin(frame=75, position=[0.47336, -0.06542, 0.26265], xyzw=[0.95128, 0.2726, -0.14125, 0.02833])
    right.translate([0.00866, -0.02682, 0.01071], turn_deg=[1.36291, 0.09771, -1.90355], frames=18)
    right.translate([0.03497, -0.07506, 0.00729], turn_deg=[11.53411, 0.34082, -16.96377], frames=11)

def phase_5_carry_lemon(left):
    # 3.5–4.5 s · picks up lemon
    left.begin(frame=105, position=[0.61524, 0.08143, 0.33081], xyzw=[0.95553, -0.00763, -0.1376, 0.26072])
    left.translate([0.09909, 0.12426, -0.0185], turn_deg=[7.40634, -4.64992, 44.29974], frames=6)
    left.lower(meters=0.0572, drift_xy=[0.01205, -0.01147], turn_deg=[5.53553, 20.33864, -4.98078], frames=6)
    left.translate([-0.03553, -0.03818, 0.00739], turn_deg=[0.96517, 2.46995, -9.60031], frames=4)
    left.open_at(frame=127)
    left.translate([-0.20555, -0.07217, 0.00316], turn_deg=[-7.18191, 14.51088, -34.56811], frames=8)
    left.translate([-0.04637, -0.00704, -0.00841], turn_deg=[-3.4254, -1.44985, 0.77716], frames=5)

def phase_6_other_rubber_duck(left, right):
    # 4.5–5.5 s · turns rubber duck
    left.begin(frame=135, position=[0.43884, 0.07767, 0.25899], xyzw=[0.94504, -0.02064, -0.30609, 0.11309])
    left.close_at(frame=143)
    left.translate([-0.06625, 0.04162, 0.01423], turn_deg=[-13.36614, -17.1712, 8.17139], frames=9)
    left.translate([-0.14149, -0.06857, 0.02851], turn_deg=[-4.40924, -30.06551, -25.45936], frames=7)
    left.open_at(frame=160)
    left.lower(meters=0.10847, drift_xy=[0.05625, -0.02171], turn_deg=[26.95029, 11.93894, 13.36404], frames=13)
    right.begin(frame=135, position=[0.52077, -0.17646, 0.2765], xyzw=[0.98069, 0.10982, -0.11864, -0.11004])
    right.lift(meters=0.01342, drift_xy=[-0.0018, 0.0045], turn_deg=[-1.38787, -6.29631, -0.83761], frames=5)
    right.translate([-0.01993, 0.06282, 0.02987], turn_deg=[-4.21383, -15.17562, 8.34025], frames=6)
    right.translate([0.03506, 0.00058, -0.03363], turn_deg=[-8.36433, 3.60247, -6.71175], frames=7)
    right.open_at(frame=154)
    right.translate([-0.02751, 0.06444, 0.00357], turn_deg=[4.69271, 14.71242, 13.98653], frames=5)
    right.lower(meters=0.03442, drift_xy=[-0.01164, 0.01817], turn_deg=[-7.11798, 14.71457, 3.53387], frames=6)

def phase_7_other_rubber_duck(right):
    # 5.5–6.5 s · turns rubber duck
    right.begin(frame=165, position=[0.49336, -0.02656, 0.252], xyzw=[0.92973, 0.27034, -0.24996, 0.00514])
    right.approach_grasp(start=166, at=181, locate=lambda: sample_grasp_pose('rubber duck'))
    right.close_at(frame=181)
    right.hold(frames=24)
    right.lift(meters=0.06733, drift_xy=[-0.01113, 0.01437], turn_deg=[25.72364, -7.55545, 2.06263], frames=5)

def phase_8_other_rubber_duck(right):
    # 6.5–7.5 s · turns rubber duck
    right.begin(frame=195, position=[0.45677, 0.00095, 0.37297], xyzw=[0.90664, 0.3591, -0.06481, -0.21179])
    right.translate([-0.1111, 0.00142, 0.10578], turn_deg=[25.14612, -16.98733, 22.13257], frames=4)
    right.translate([-0.13163, -0.02689, 0.0574], turn_deg=[16.31426, -20.29136, 18.66804], frames=4)
    right.translate([-0.05868, -0.0099, -0.00327], turn_deg=[0.52074, -6.68179, 7.01802], frames=5)
    right.translate([0.03521, 0.00818, 0.00177], turn_deg=[0.31155, 1.13947, -3.01763], frames=2)
    right.open_at(frame=213)
    right.translate([0.26545, 0.01166, -0.04727], turn_deg=[-6.58559, 51.96628, -48.49161], frames=5)
    right.approach_grasp(start=214, at=222, locate=lambda: sample_grasp_pose('rubber duck'))
    right.close_at(frame=222)
    right.lower(meters=0.06513, drift_xy=[0.04267, -0.01104], turn_deg=[-12.13193, 1.91876, -12.55264], frames=9)

def phase_9_carry_lemon(right):
    # 7.5–8.5 s · picks up lemon
    right.begin(frame=225, position=[0.49468, -0.0025, 0.4095], xyzw=[0.93124, 0.20048, 0.08339, -0.29265])
    right.translate([-0.02334, 0.0641, -0.05391], turn_deg=[-29.50695, 0.51094, 12.5598], frames=6)
    right.lower(meters=0.01474, drift_xy=[-0.00247, 0.00896], turn_deg=[-6.07669, -0.71213, -0.52187], frames=9)
    right.open_at(frame=245)
    right.lower(meters=0.07803, drift_xy=[-0.03771, 0.03323], turn_deg=[-19.83646, 22.10754, 12.65521], frames=14)

def phase_10_other_lemon(right):
    # 8.5–9.5 s · turns lemon
    right.begin(frame=255, position=[0.42919, 0.10609, 0.26218], xyzw=[0.87761, 0.39566, -0.24969, 0.10441])
    right.translate([-0.02965, 0.0163, 0.02257], turn_deg=[6.89227, -2.82368, 7.02225], frames=5)
    right.translate([-0.19627, 0.02174, 0.07883], turn_deg=[11.05923, 11.29276, 39.73162], frames=8)
    right.translate([-0.02297, -0.00965, 0.02221], turn_deg=[-1.30604, 3.35404, 0.26351], frames=4)
    right.begin(frame=280, position=[0.29409, 0.10909, 0.39395], xyzw=[0.71635, 0.65292, -0.22667, -0.09568])
    right.translate([0.19044, -0.10193, -0.0398], turn_deg=[1.83515, -0.62088, -58.78376], frames=4)

def phase_11_carry_tube(right):
    # 9.5–10.5 s · picks up tube
    right.begin(frame=285, position=[0.5386, -0.05121, 0.33411], xyzw=[0.96613, 0.13059, -0.11346, -0.19146])
    right.translate([0.0196, -0.03177, -0.01608], turn_deg=[-8.58734, -3.88454, -9.49992], frames=4)
    right.approach_grasp(start=285, at=296, locate=lambda: sample_grasp_pose('tube'))
    right.close_at(frame=296)
    right.translate([-0.07394, 0.07187, -0.0483], turn_deg=[3.83777, 31.71526, 38.10772], frames=10)
    right.translate([-0.0021, 0.01825, -0.01736], turn_deg=[-7.85134, -5.93358, 0.01938], frames=15)

def phase_12_use_tool_tube(right):
    # 10.5–11.5 s · squeezes tube
    right.begin(frame=315, position=[0.48351, 0.01127, 0.26475], xyzw=[0.88676, 0.32494, -0.32204, -0.06604])
    right.lift(meters=0.07748, drift_xy=[-0.04, 0.04406], turn_deg=[9.54485, -19.2034, 4.91273], frames=8)
    right.translate([-0.19205, 0.0574, 0.0581], turn_deg=[-4.6147, 12.83691, 42.81447], frames=11)
    right.open_at(frame=339)
    right.translate([0.18538, -0.07663, 0.05429], turn_deg=[38.75271, 19.20298, -33.57621], frames=5)
    right.translate([0.11302, -0.08892, -0.12061], turn_deg=[-35.73684, 6.67202, -42.20497], frames=5)

def phase_13_other_rubber_duck(right):
    # 11.5–12.5 s · turns rubber duck
    right.begin(frame=345, position=[0.56019, -0.08399, 0.31505], xyzw=[0.96646, 0.06962, -0.15061, -0.19605])
    right.translate([0.00716, -0.03958, -0.01455], turn_deg=[-8.59279, -0.4502, -8.08827], frames=5)
    right.translate([-0.14384, 0.10948, -0.03609], turn_deg=[1.34863, 30.56146, 50.04597], frames=12)
    right.translate([-0.00961, 0.01294, -0.0116], turn_deg=[-1.1376, -3.67429, 3.08216], frames=12)

def phase_14_carry_rubber_duck(right):
    # 12.5–13.5 s · picks up rubber duck
    right.begin(frame=375, position=[0.4125, 0.00067, 0.2521], xyzw=[0.82969, 0.39053, -0.39804, -0.0257])
    right.translate([-0.02678, 0.02397, 0.01129], turn_deg=[1.58871, -5.10313, 6.39906], frames=5)
    right.translate([-0.17133, 0.06502, 0.08162], turn_deg=[7.95458, -6.73558, 30.09904], frames=8)
    right.lift(meters=0.03079, drift_xy=[-0.02807, 0.00434], turn_deg=[1.03758, 3.01469, 0.55594], frames=5)
    right.begin(frame=401, position=[0.30664, 0.07046, 0.36316], xyzw=[0.76706, 0.57612, -0.28, -0.03614])
    right.translate([0.14448, -0.07025, -0.05319], turn_deg=[1.64432, -2.51562, -40.52842], frames=3)

def phase_15_other_none(right):
    # 13.5–14.2 s · lets go of rubber duck
    right.begin(frame=405, position=[0.52625, -0.06371, 0.28569], xyzw=[0.95397, 0.18708, -0.18985, -0.13745])
    right.translate([0.03907, -0.04994, -0.00399], turn_deg=[-2.82053, -8.74735, -18.06465], frames=4)
    right.translate([-0.00811, 0.018, -0.01548], turn_deg=[-10.62687, 2.09868, 7.34795], frames=16)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_rubber_duck(right)
    phase_2_other_rubber_duck(left, right)
    phase_3_carry_marker(left)
    phase_4_carry_blue_ice_cube_tray(left, right)
    phase_5_carry_lemon(left)
    phase_6_other_rubber_duck(left, right)
    phase_7_other_rubber_duck(right)
    phase_8_other_rubber_duck(right)
    phase_9_carry_lemon(right)
    phase_10_other_lemon(right)
    phase_11_carry_tube(right)
    phase_12_use_tool_tube(right)
    phase_13_other_rubber_duck(right)
    phase_14_carry_rubber_duck(right)
    phase_15_other_none(right)
    run_hands({'left': left, 'right': right}, frame_count=426, step=advance_frame)


perform()
