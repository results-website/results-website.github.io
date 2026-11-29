from timed_hand import TimedHand, run_hands


def phase_1_other_bead(left, right):
    # 0–0.4 s · picks up a bead from the pile
    left.begin(frame=0, position=[0.47887, 0.00467, 0.24868], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=11)
    right.begin(frame=0, position=[0.48061, -0.00712, 0.22413], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.02946, -0.02681, -0.00362], turn_deg=[-6.36673, -3.01802, -4.44044], frames=11)

def phase_2_other_bead(left, right):
    # 0.4–1.1 s · places the bead on the string
    left.begin(frame=12, position=[0.47794, 0.00458, 0.24795], xyzw=[0.99999, -0.00505, -0.0008, -0.00113])
    left.open_at(frame=23)
    left.lower(meters=0.04168, drift_xy=[0.00953, 0.00651], turn_deg=[29.67964, -5.62429, 6.35165], frames=15)
    left.lower(meters=0.02048, drift_xy=[-0.01273, -0.00452], turn_deg=[2.36787, 17.67496, -2.26302], frames=5)
    right.begin(frame=12, position=[0.50897, -0.0345, 0.22035], xyzw=[0.99739, -0.03893, 0.01718, 0.05839])
    right.open_at(frame=14)
    right.lift(meters=0.05013, drift_xy=[-0.03043, 0.03401], turn_deg=[-6.09478, 3.07111, 9.06871], frames=8)
    right.translate([-0.01137, 0.10857, -0.03398], turn_deg=[-9.9586, 23.87178, 14.23302], frames=12)

def phase_3_other_bead(left, right):
    # 1.1–1.5 s · picks up a bead from the pile
    left.begin(frame=33, position=[0.46844, 0.00496, 0.1799], xyzw=[0.94808, -0.0304, -0.08388, -0.30527])
    left.turn(rotvec_deg=[8.9495, -4.03141, -6.01335], drift_m=[-0.00197, -0.00056, -0.00633], frames=2)
    right.begin(frame=33, position=[0.46517, 0.11518, 0.23212], xyzw=[0.93799, 0.19098, -0.21561, 0.19289])
    right.hold(frames=2)

def phase_4_other_bead():
    # 1.5–2.1 s · places the bead on the string
    pass  # No continuous hand pose in this window.

def phase_5_other_bead(right):
    # 2.1–2.5 s · picks up a bead from the pile
    right.begin(frame=73, position=[0.51908, 0.10868, 0.23853], xyzw=[0.97152, 0.07448, -0.1361, 0.17913])
    right.hold(frames=1)

def phase_6_other_bead(left, right):
    # 2.5–3.1 s · places the bead on the string
    left.begin(frame=78, position=[0.47987, -0.0028, 0.21987], xyzw=[0.98687, 0.01286, 0.00167, -0.161])
    left.hold(frames=14)
    right.begin(frame=75, position=[0.53734, 0.09974, 0.26172], xyzw=[0.98456, 0.04155, -0.11407, 0.12609])
    right.translate([0.04594, -0.03106, 0.0025], turn_deg=[0.00721, 2.53061, -10.63216], frames=7)
    right.lower(meters=0.03216, drift_xy=[-0.00747, -0.0164], turn_deg=[-14.76058, 10.80447, 3.11947], frames=10)

def phase_7_other_bead(left, right):
    # 3.1–3.5 s · picks up a bead from the pile
    left.begin(frame=93, position=[0.47943, -0.00119, 0.2248], xyzw=[0.99007, 0.01534, 0.01987, -0.1383])
    left.hold(frames=11)
    right.begin(frame=93, position=[0.57396, 0.05314, 0.2314], xyzw=[0.94107, -0.02421, -0.2299, 0.24688])
    right.translate([-0.00636, 0.00605, -0.00093], turn_deg=[2.98077, 3.20818, 1.43477], frames=11)

def phase_8_other_bead(left, right):
    # 3.5–4.2 s · places the bead on the string
    left.begin(frame=105, position=[0.47934, -0.001, 0.22403], xyzw=[0.98861, 0.0154, 0.02662, -0.14733])
    left.hold(frames=20)
    right.begin(frame=105, position=[0.56737, 0.05936, 0.23022], xyzw=[0.94067, 0.00091, -0.25339, 0.22569])
    right.translate([-0.008, 0.01107, 0.00071], turn_deg=[6.27602, -0.36764, 3.49265], frames=13)
    right.lift(meters=0.08228, drift_xy=[-0.02136, -0.03402], turn_deg=[40.81575, -30.26637, -2.04708], frames=7)

def phase_9_other_bead(left, right):
    # 4.2–4.5 s · picks up a bead from the pile
    left.begin(frame=126, position=[0.47871, -0.00084, 0.22373], xyzw=[0.98723, 0.0138, 0.03791, -0.15412])
    left.hold(frames=8)
    right.begin(frame=126, position=[0.52367, 0.01695, 0.31662], xyzw=[0.97952, 0.04434, 0.05829, -0.18757])
    right.translate([-0.05476, -0.03672, -0.05771], turn_deg=[2.12432, 5.9695, -5.78866], frames=8)

def phase_10_other_bead(left, right):
    # 4.5–5.2 s · places the bead on the string
    left.begin(frame=135, position=[0.4787, -0.00076, 0.22444], xyzw=[0.98731, 0.01404, 0.0424, -0.1524])
    left.hold(frames=20)
    right.begin(frame=135, position=[0.46577, -0.01656, 0.25899], xyzw=[0.98026, -0.01346, 0.01816, -0.19642])
    right.hold(frames=20)

def phase_11_other_bead(left, right):
    # 5.2–5.5 s · picks up a bead from the pile
    left.begin(frame=156, position=[0.47863, -0.00017, 0.22786], xyzw=[0.98925, 0.01351, 0.04496, -0.13851])
    left.hold(frames=8)
    right.begin(frame=156, position=[0.46643, -0.0119, 0.25856], xyzw=[0.98203, 0.00397, 0.01291, -0.18826])
    right.hold(frames=8)

def phase_12_other_bead(left, right):
    # 5.5–6.2 s · places the bead on the string
    left.begin(frame=165, position=[0.47837, -8e-05, 0.2291], xyzw=[0.98979, 0.01291, 0.04721, -0.13384])
    left.lift(meters=0.01597, drift_xy=[-0.00566, -0.0016], turn_deg=[-8.8215, -0.65247, -3.33765], frames=20)
    right.begin(frame=165, position=[0.46706, -0.01152, 0.25726], xyzw=[0.98295, 0.00364, 0.00722, -0.18369])
    right.hold(frames=20)

def phase_13_other_bead(left, right):
    # 6.2–6.5 s · picks up a bead from the pile
    left.begin(frame=186, position=[0.4753, -0.00021, 0.24453], xyzw=[0.99721, -0.00539, 0.04995, -0.05523])
    left.translate([0.01288, 0.00855, -0.00041], turn_deg=[-1.7461, 3.29295, 7.90868], frames=8)
    right.begin(frame=186, position=[0.46354, -0.00735, 0.25737], xyzw=[0.98672, 0.02035, 0.04288, -0.15536])
    right.open_at(frame=189)
    right.lower(meters=0.03163, drift_xy=[0.01818, 0.00621], turn_deg=[-18.15111, 4.24334, -1.58322], frames=8)

def phase_14_other_bead(left, right):
    # 6.5–7.2 s · places the bead on the string
    left.begin(frame=195, position=[0.48826, 0.00854, 0.24423], xyzw=[0.99693, 0.063, 0.01761, -0.0431])
    left.hold(frames=20)
    right.begin(frame=195, position=[0.4872, -0.00061, 0.2226], xyzw=[0.99971, 0.00479, 0.01116, 0.02074])
    right.translate([0.02342, -0.02774, -0.00311], turn_deg=[-4.27034, 0.09654, -2.31292], frames=15)
    right.lift(meters=0.02691, drift_xy=[-0.01392, -0.00079], turn_deg=[-3.49124, 15.78319, 4.90339], frames=5)

def phase_15_other_bead(left, right):
    # 7.2–7.5 s · picks up a bead from the pile
    left.begin(frame=216, position=[0.48693, 0.00796, 0.23344], xyzw=[0.99294, 0.05996, 0.02149, -0.10005])
    left.translate([-0.00077, -0.00041, -0.00776], turn_deg=[6.11964, -1.02622, -0.46801], frames=8)
    right.begin(frame=216, position=[0.49227, -0.02523, 0.2597], xyzw=[0.98485, 0.03564, -0.13368, 0.10456])
    right.translate([0.00675, 0.07804, 0.01574], turn_deg=[-0.94791, -3.9523, 6.15397], frames=8)

def phase_16_other_bead(left, right):
    # 7.5–8.2 s · places the bead on the string
    left.begin(frame=225, position=[0.48642, 0.00807, 0.22406], xyzw=[0.98547, 0.05686, 0.03358, -0.15648])
    left.hold(frames=20)
    right.begin(frame=225, position=[0.50343, 0.0712, 0.26228], xyzw=[0.98123, 0.08761, -0.09916, 0.14031])
    right.lower(meters=0.02927, drift_xy=[0.01547, 0.01874], turn_deg=[-10.22391, -1.40095, 0.93277], frames=5)
    right.close_at(frame=233)
    right.turn(rotvec_deg=[10.95975, 8.05098, 2.32862], drift_m=[0.00605, 0.00806, -0.00045], frames=15)

def phase_17_other_bead(left, right):
    # 8.2–8.5 s · picks up a bead from the pile
    left.begin(frame=246, position=[0.48791, 0.0087, 0.21998], xyzw=[0.98145, 0.06415, 0.03198, -0.17779])
    left.hold(frames=8)
    right.begin(frame=246, position=[0.52476, 0.09598, 0.24872], xyzw=[0.97703, 0.13119, -0.13298, 0.10257])
    right.translate([-0.02967, -0.06556, 0.04973], turn_deg=[25.71286, -22.28567, -8.07], frames=8)

def phase_18_other_bead(left, right):
    # 8.5–9.2 s · places the bead on the string
    left.begin(frame=255, position=[0.48728, 0.00806, 0.22054], xyzw=[0.98223, 0.06064, 0.0332, -0.1745])
    left.hold(frames=20)
    right.begin(frame=255, position=[0.48492, 0.01354, 0.28567], xyzw=[0.98793, 0.05094, 0.09672, -0.10978])
    right.translate([-0.02057, -0.02339, -0.02765], turn_deg=[1.50872, 1.50024, -4.21747], frames=5)
    right.hold(frames=15)

def phase_19_other_bead(left, right):
    # 9.2–9.9 s · picks up a bead from the pile
    left.begin(frame=276, position=[0.48631, 0.00746, 0.22292], xyzw=[0.98423, 0.05705, 0.03076, -0.16457])
    left.hold(frames=20)
    right.begin(frame=276, position=[0.46614, -0.00982, 0.25826], xyzw=[0.98888, 0.00943, 0.07735, -0.12665])
    right.hold(frames=20)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_bead(left, right)
    phase_2_other_bead(left, right)
    phase_3_other_bead(left, right)
    phase_4_other_bead()
    phase_5_other_bead(right)
    phase_6_other_bead(left, right)
    phase_7_other_bead(left, right)
    phase_8_other_bead(left, right)
    phase_9_other_bead(left, right)
    phase_10_other_bead(left, right)
    phase_11_other_bead(left, right)
    phase_12_other_bead(left, right)
    phase_13_other_bead(left, right)
    phase_14_other_bead(left, right)
    phase_15_other_bead(left, right)
    phase_16_other_bead(left, right)
    phase_17_other_bead(left, right)
    phase_18_other_bead(left, right)
    phase_19_other_bead(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
