from timed_hand import TimedHand, run_hands


def phase_1_carry_book(right):
    # 0–2.6 s · picks up red book and turns it to show spine
    right.begin(frame=0, position=[0.34437, -0.11126, 0.37987], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.lower(meters=0.03872, drift_xy=[0.00606, 0.02033], turn_deg=[-6.62677, 21.16503, 7.13388], frames=9)
    right.approach_grasp(start=3, at=10, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=10)
    right.translate([-0.03234, 0.08112, -0.04929], turn_deg=[-24.58396, 3.4296, 14.72926], frames=6)
    right.open_at(frame=18)
    right.lower(meters=0.04452, drift_xy=[0.01762, 0.02677], turn_deg=[-14.03805, 1.35518, 2.1311], frames=4)
    right.translate([0.02668, 0.00377, -0.02124], turn_deg=[-9.1724, 4.04632, 1.35073], frames=5)
    right.approach_grasp(start=19, at=32, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=32)
    right.translate([0.00077, 0.02801, 0.00778], turn_deg=[-12.59343, -25.17178, 16.47668], frames=12)
    right.open_at(frame=42)
    right.translate([0.02023, -0.01384, -0.01271], turn_deg=[12.68732, 34.6265, -17.03999], frames=13)
    right.approach_grasp(start=43, at=52, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=52)
    right.translate([-0.00493, 0.01866, 0.00976], turn_deg=[-9.83742, -37.30188, 19.93761], frames=8)
    right.translate([-0.01546, 0.01933, 0.02053], turn_deg=[8.92016, -5.19076, -12.74306], frames=7)
    right.lift(meters=0.12596, drift_xy=[0.01287, -0.03501], turn_deg=[56.53553, 13.808, -5.11747], frames=9)
    right.translate([0.02028, -0.02962, 0.02346], turn_deg=[23.91856, 6.95564, -6.72532], frames=4)

def phase_2_carry_book(right):
    # 2.6–5.6 s · places red book upright next to box
    right.begin(frame=78, position=[0.40873, 0.00207, 0.39417], xyzw=[0.97011, 0.00936, -0.17024, -0.17267])
    right.translate([0.05081, 0.00941, -0.0465], turn_deg=[-0.13954, 4.3246, -5.56399], frames=12)
    right.translate([0.03132, 0.01542, -0.0053], turn_deg=[0.75514, 6.97, -1.84887], frames=17)
    right.lower(meters=0.03118, drift_xy=[-0.0148, 0.0061], turn_deg=[-6.14671, 14.50622, 14.94469], frames=14)
    right.open_at(frame=125)
    right.translate([0.06629, 0.03733, -0.004], turn_deg=[0.38831, 1.35323, -0.21983], frames=23)
    right.translate([0.00211, -0.0058, -0.00757], turn_deg=[-1.32021, 1.34821, -0.65134], frames=17)
    right.approach_grasp(start=152, at=167, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=167)
    right.translate([-0.06448, -0.0339, 0.00139], turn_deg=[-20.86703, -3.27799, 12.88046], frames=6)

def phase_3_carry_book(right):
    # 5.6–9 s · picks up blue book and places it next to red book
    right.begin(frame=168, position=[0.44915, 0.01311, 0.30612], xyzw=[0.91122, 0.05846, -0.36984, 0.17169])
    right.translate([-0.04236, -0.13941, -0.01803], turn_deg=[-22.63239, 1.37896, -9.1186], frames=8)
    right.open_at(frame=180)
    right.lower(meters=0.06773, drift_xy=[-0.01415, -0.04947], turn_deg=[-13.51198, 12.38794, -5.50574], frames=8)
    right.approach_grasp(start=184, at=199, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=199)
    right.translate([0.05035, 0.01964, 0.04044], turn_deg=[-6.45084, -27.5548, 9.01954], frames=18)
    right.lift(meters=0.03938, drift_xy=[-0.01181, 0.03024], turn_deg=[0.5516, -7.11214, 4.0117], frames=5)
    right.translate([-0.00727, 0.09754, 0.06599], turn_deg=[50.18324, -8.32088, 8.29264], frames=9)
    right.translate([0.07085, 0.03132, -0.03363], turn_deg=[27.82885, 16.62832, -3.32338], frames=12)
    right.translate([0.02325, 0.00794, -0.00929], turn_deg=[-4.96937, 1.64166, -2.83099], frames=14)
    right.translate([-0.04327, 0.00566, -0.03933], turn_deg=[-15.37621, 15.59773, 21.11504], frames=13)
    right.translate([0.04866, 0.03122, -0.01236], turn_deg=[-1.64357, -0.8025, -0.38112], frames=14)

def phase_4_carry_book(right):
    # 9–11.5 s · picks up green book and places it next to blue book
    right.begin(frame=270, position=[0.52667, 0.05056, 0.26998], xyzw=[0.89561, 0.00777, -0.44377, 0.02976])
    right.open_at(frame=270)
    right.translate([0.00904, 0.00098, -0.00506], turn_deg=[0.32251, 0.08454, -0.89827], frames=13)
    right.approach_grasp(start=271, at=286, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=286)
    right.translate([-0.02636, -0.02923, 0.00866], turn_deg=[-9.94536, -2.95039, -2.84265], frames=5)
    right.open_at(frame=296)
    right.translate([0.02413, -0.1376, 0.01107], turn_deg=[-28.72959, -10.92597, -13.83473], frames=8)
    right.lower(meters=0.07341, drift_xy=[0.01179, -0.04837], turn_deg=[-28.46279, 17.53723, 5.02023], frames=8)
    right.approach_grasp(start=316, at=331, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=331)
    right.translate([0.01729, 0.03374, 0.03741], turn_deg=[27.27423, -18.86548, 5.78314], frames=32)
    right.lift(meters=0.12174, drift_xy=[-0.0687, -0.0024], turn_deg=[58.70058, -30.21609, 4.20965], frames=8)

def phase_5_carry_book(right):
    # 11.5–14.4 s · picks up green book and places it next to blue book
    right.begin(frame=345, position=[0.477, -0.12942, 0.39049], xyzw=[-0.95135, 0.07612, 0.08188, 0.28712])
    right.open_at(frame=350)
    right.translate([-0.03124, 0.05266, 0.01887], turn_deg=[6.67294, -3.8351, 7.67304], frames=6)
    right.translate([0.03222, 0.05146, -0.05194], turn_deg=[-9.09968, 6.47761, -3.12224], frames=10)
    right.approach_grasp(start=363, at=378, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=378)
    right.lower(meters=0.05003, drift_xy=[0.01706, 0.02414], turn_deg=[-14.86577, 19.1845, 1.29886], frames=32)
    right.open_at(frame=396)
    right.approach_grasp(start=397, at=401, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=401)
    right.translate([-0.0257, -0.04224, -0.02181], turn_deg=[-7.06673, 14.73335, 6.22595], frames=9)
    right.translate([0.0861, 0.01329, 0.00417], turn_deg=[-0.11868, -6.00313, -9.94333], frames=29)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_book(right)
    phase_2_carry_book(right)
    phase_3_carry_book(right)
    phase_4_carry_book(right)
    phase_5_carry_book(right)
    run_hands({'right': right}, frame_count=438, step=advance_frame)


perform()
