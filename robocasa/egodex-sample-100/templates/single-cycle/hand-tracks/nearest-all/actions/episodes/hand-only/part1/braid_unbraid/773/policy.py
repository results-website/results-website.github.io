from timed_hand import TimedHand, run_hands


def phase_1_other_red_string(left, right):
    # 0–1 s · adjust position of red string on table
    left.begin(frame=0, position=[0.52113, 0.06358, 0.25141], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=15)
    left.translate([-0.0388, -0.03154, 0.01048], turn_deg=[2.27346, -3.19444, -10.67115], frames=14)
    right.begin(frame=0, position=[0.47848, -0.13948, 0.26724], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=7)
    right.hold(frames=16)
    right.close_at(frame=24)
    right.translate([-0.00717, 0.11522, -0.02653], turn_deg=[-15.04292, 11.60233, 23.99782], frames=13)

def phase_2_other_red_string(left, right):
    # 1–2 s · pull apart strands of red string
    left.begin(frame=30, position=[0.4798, 0.03118, 0.2628], xyzw=[0.99453, -0.09912, 0.02646, -0.01943])
    left.hold(frames=29)
    right.begin(frame=30, position=[0.47126, -0.02248, 0.23903], xyzw=[0.96691, 0.2032, -0.10418, 0.11377])
    right.translate([-0.01634, 0.01252, -0.00316], turn_deg=[-4.69862, -5.00508, 9.73613], frames=16)
    right.translate([-0.06438, 0.02896, 0.00607], turn_deg=[-3.98347, 19.54234, 11.60401], frames=13)

def phase_3_other_red_string(left, right):
    # 2–3 s · gather strands of red string together
    left.begin(frame=60, position=[0.48147, 0.03142, 0.25834], xyzw=[0.99425, -0.10259, 0.00712, -0.02981])
    left.translate([0.01635, -0.03194, -0.0134], turn_deg=[8.78822, 1.21866, 0.10899], frames=12)
    left.open_at(frame=88)
    left.translate([-0.01882, 0.00054, -0.01078], turn_deg=[6.44474, 1.47088, -0.69508], frames=17)
    right.begin(frame=60, position=[0.37225, 0.02311, 0.24489], xyzw=[0.86606, 0.40838, -0.24281, 0.1556])
    right.translate([-0.03092, -0.00546, 0.02114], turn_deg=[1.08911, 20.73344, 8.78888], frames=6)
    right.translate([0.11965, -0.04232, 0.00777], turn_deg=[25.06774, -20.13573, -39.02835], frames=9)
    right.translate([0.00782, -0.00253, -0.00719], turn_deg=[2.70967, -1.24681, -4.19879], frames=14)

def phase_4_other_red_string(left, right):
    # 3–4 s · spread out strands of red string
    left.begin(frame=90, position=[0.47055, -0.00052, 0.23417], xyzw=[0.97941, -0.11412, -0.03004, -0.16382])
    left.translate([-0.09003, 0.00147, 0.01191], turn_deg=[5.23893, 8.9752, -17.23556], frames=13)
    left.translate([-0.03751, 0.01002, 0.02342], turn_deg=[0.46443, 40.04278, -13.9865], frames=5)
    left.translate([0.03734, -0.00208, 0.02581], turn_deg=[-8.93328, 8.48387, 8.63055], frames=3)
    left.translate([0.09496, -0.00197, 0.00024], turn_deg=[-7.79995, -23.2591, 31.62696], frames=4)
    left.close_at(frame=116)
    left.translate([0.03178, 0.01234, -0.01811], turn_deg=[2.53657, -6.83062, 12.81736], frames=4)
    right.begin(frame=90, position=[0.46885, -0.02724, 0.26666], xyzw=[0.95591, 0.22751, -0.11266, -0.14757])
    right.translate([0.03176, 0.01022, -0.03297], turn_deg=[-37.74624, -20.8849, -6.51592], frames=29)

def phase_5_other_red_string(left, right):
    # 4–5 s · gather strands of red string together
    left.begin(frame=120, position=[0.50646, 0.0205, 0.26639], xyzw=[0.98871, -0.07741, -0.10943, 0.06702])
    left.lower(meters=0.03769, drift_xy=[0.00258, -0.0252], turn_deg=[23.26412, -13.26204, -2.44724], frames=29)
    right.begin(frame=120, position=[0.49107, -0.01181, 0.23429], xyzw=[0.9671, 0.15545, 0.00433, 0.20133])
    right.translate([-0.15185, 0.03922, 0.02097], turn_deg=[7.37079, -3.52562, 27.51051], frames=17)
    right.translate([0.17555, -0.06088, -0.00088], turn_deg=[5.25022, 7.58163, -33.8453], frames=12)

def phase_6_other_red_string(left, right):
    # 5–6 s · spread out strands of red string
    left.begin(frame=150, position=[0.49431, -0.00676, 0.23155], xyzw=[0.98342, -0.09602, -0.00959, -0.15352])
    left.open_at(frame=161)
    left.translate([-0.13452, 0.01734, 0.02397], turn_deg=[-1.24983, 20.20382, -21.51795], frames=14)
    left.translate([0.11567, 0.01153, 0.03201], turn_deg=[-9.8552, -4.27236, 21.75504], frames=8)
    left.close_at(frame=173)
    left.translate([0.04877, -0.00641, -0.03958], turn_deg=[7.24454, -7.08337, 8.75589], frames=7)
    right.begin(frame=150, position=[0.52423, -0.03415, 0.25063], xyzw=[0.99035, 0.09081, -0.0044, 0.10464])
    right.translate([-0.01538, 0.01518, -0.01439], turn_deg=[-8.97157, -0.3992, 7.36856], frames=11)
    right.translate([-0.1524, 0.03153, 0.00998], turn_deg=[4.51706, 0.98353, 21.87873], frames=13)
    right.translate([0.04509, -0.01758, 0.01086], turn_deg=[10.48222, 5.76129, -10.24305], frames=5)

def phase_7_other_red_string(left, right):
    # 6–7 s · gather strands of red string together
    left.begin(frame=180, position=[0.52733, 0.01099, 0.24015], xyzw=[0.99362, -0.04304, -0.05588, -0.088])
    left.turn(rotvec_deg=[6.71614, -13.89032, -2.54838], drift_m=[0.00711, -0.00976, -0.00931], frames=19)
    left.translate([-0.02196, 0.02157, 0.00982], turn_deg=[0.55914, -0.18904, -0.2371], frames=10)
    right.begin(frame=180, position=[0.44077, -0.01823, 0.25604], xyzw=[0.974, 0.22418, -0.00351, 0.03245])
    right.translate([0.08193, -0.01187, -0.01297], turn_deg=[-8.82614, 1.2374, -11.74071], frames=7)
    right.translate([-0.01946, -0.01015, -0.00306], turn_deg=[-4.6127, -0.52151, 0.57758], frames=22)

def phase_8_other_red_string(left, right):
    # 7–8 s · spread out strands of red string
    left.begin(frame=210, position=[0.5054, 0.02936, 0.24029], xyzw=[0.98398, -0.05338, 0.0646, -0.15734])
    left.translate([-0.0679, 0.04374, -0.00044], turn_deg=[-0.67947, 2.61501, -1.9688], frames=14)
    left.translate([-0.08772, 0.02108, 0.01043], turn_deg=[6.07094, 14.12728, -9.15264], frames=9)
    left.translate([0.03854, -0.01294, 0.03856], turn_deg=[-5.52526, 14.63071, -2.56443], frames=6)
    right.begin(frame=210, position=[0.4943, -0.04445, 0.23968], xyzw=[0.98062, 0.12618, -0.03434, 0.14586])
    right.translate([-0.07017, -0.02297, 0.0007], turn_deg=[-0.42229, 0.19689, 0.20177], frames=13)
    right.translate([-0.08359, 0.01696, 0.01589], turn_deg=[2.49465, 7.49178, 13.3786], frames=10)
    right.translate([0.04202, 0.0025, 0.03667], turn_deg=[1.54433, 6.49158, 3.06513], frames=6)

def phase_9_other_red_string(left, right):
    # 8–9 s · gather strands of red string together
    left.begin(frame=240, position=[0.42858, 0.06559, 0.28905], xyzw=[0.961, -0.20028, -0.15798, -0.10684])
    left.translate([0.10122, -0.04821, -0.05229], turn_deg=[0.1402, -16.12788, 14.02349], frames=7)
    left.translate([0.00072, 0.00077, -0.00384], turn_deg=[0.31084, -7.25876, 0.00869], frames=22)
    right.begin(frame=240, position=[0.41975, -0.04788, 0.29047], xyzw=[0.95271, 0.26301, -0.11188, 0.10325])
    right.translate([0.10523, 0.01259, -0.04889], turn_deg=[0.84492, -11.74275, -12.49342], frames=7)
    right.translate([-0.0002, -0.00329, -0.00268], turn_deg=[-5.71796, -1.88293, 0.03184], frames=22)

def phase_10_other_red_string(left, right):
    # 9–10 s · spread out strands of red string
    left.begin(frame=270, position=[0.5303, 0.01813, 0.23311], xyzw=[0.99056, -0.05743, 0.02882, -0.12108])
    left.translate([-0.01573, 0.00483, 0.00594], turn_deg=[-0.18047, -0.75252, -1.38303], frames=29)
    right.begin(frame=270, position=[0.52462, -0.03858, 0.23877], xyzw=[0.97614, 0.14399, -0.01378, 0.16194])
    right.hold(frames=16)
    right.translate([-0.09176, -0.0262, 0.002], turn_deg=[-0.35766, -0.35384, 0.80627], frames=13)

def phase_11_other_red_string(left, right):
    # 10–11 s · gather strands of red string together
    left.begin(frame=300, position=[0.50444, 0.02515, 0.24118], xyzw=[0.98959, -0.07073, 0.03836, -0.11934])
    left.translate([-0.08356, 0.02382, 0.0097], turn_deg=[-3.13778, 10.68185, -8.70256], frames=14)
    left.open_at(frame=319)
    left.translate([0.06535, -0.01716, 0.00494], turn_deg=[5.2391, -9.65446, 8.82295], frames=7)
    left.lower(meters=0.04956, drift_xy=[0.00409, -7e-05], turn_deg=[17.49059, -0.42416, -4.55591], frames=8)
    right.begin(frame=300, position=[0.41246, -0.06978, 0.24182], xyzw=[0.97284, 0.15184, -0.00734, 0.17458])
    right.translate([-0.07247, -0.00938, 0.02195], turn_deg=[9.0056, 9.75769, 8.5892], frames=16)
    right.translate([0.05703, 0.00188, 0.01851], turn_deg=[2.22844, -1.82025, -3.30753], frames=4)
    right.open_at(frame=321)
    right.translate([0.0703, 0.02278, -0.03431], turn_deg=[-11.11882, -4.81878, -1.94797], frames=4)
    right.lower(meters=0.02683, drift_xy=[0.0131, 0.01213], turn_deg=[-7.83823, 1.81223, 4.52043], frames=5)

def phase_12_other_red_string(left, right):
    # 11–12 s · spread out strands of red string
    left.begin(frame=330, position=[0.48825, 0.03325, 0.20565], xyzw=[0.95174, -0.113, 0.02599, -0.28415])
    left.hold(frames=15)
    left.translate([-0.05319, 0.03379, 0.0067], turn_deg=[-5.16466, -0.60845, -3.90992], frames=14)
    right.begin(frame=330, position=[0.47778, -0.04301, 0.22016], xyzw=[0.94354, 0.22614, -0.04704, 0.23745])
    right.hold(frames=15)
    right.translate([-0.08273, -0.01073, 0.00259], turn_deg=[1.13417, -0.37483, -0.19652], frames=14)

def phase_13_other_red_string(left, right):
    # 12–13 s · gather strands of red string together
    left.begin(frame=360, position=[0.42784, 0.0705, 0.21819], xyzw=[0.96289, -0.14107, 0.05393, -0.22368])
    left.translate([-0.0369, 0.01491, 0.03431], turn_deg=[-19.104, 7.0784, -5.84789], frames=11)
    left.close_at(frame=378)
    left.translate([0.13822, -0.03247, 0.03335], turn_deg=[-12.29098, -3.7488, 24.07345], frames=9)
    left.lower(meters=0.03441, drift_xy=[0.00944, 0.00182], turn_deg=[2.78907, 7.08995, 0.51841], frames=9)
    right.begin(frame=360, position=[0.3843, -0.05797, 0.2245], xyzw=[0.95163, 0.20847, -0.05408, 0.21911])
    right.translate([-0.04908, -0.0149, 0.01698], turn_deg=[4.06015, 0.83235, -0.20803], frames=11)
    right.translate([0.06567, -0.02001, 0.0521], turn_deg=[6.3491, -7.66623, -5.00259], frames=5)
    right.translate([0.07873, -0.01008, -0.00633], turn_deg=[1.18765, -4.03263, -8.22311], frames=4)
    right.lower(meters=0.03437, drift_xy=[0.02466, 0.00356], turn_deg=[3.61263, 3.46253, -2.78042], frames=4)
    right.translate([-0.00868, -0.00239, -0.00079], turn_deg=[6.82218, 4.45495, 0.27578], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_red_string(left, right)
    phase_2_other_red_string(left, right)
    phase_3_other_red_string(left, right)
    phase_4_other_red_string(left, right)
    phase_5_other_red_string(left, right)
    phase_6_other_red_string(left, right)
    phase_7_other_red_string(left, right)
    phase_8_other_red_string(left, right)
    phase_9_other_red_string(left, right)
    phase_10_other_red_string(left, right)
    phase_11_other_red_string(left, right)
    phase_12_other_red_string(left, right)
    phase_13_other_red_string(left, right)
    run_hands({'left': left, 'right': right}, frame_count=401, step=advance_frame)


perform()
