from timed_hand import TimedHand, run_hands


def phase_1_carry_sponge(right):
    # 0–0.4 s · holds sponge with right hand, moves it slightly to adjust grip
    right.begin(frame=0, position=[0.48924, -0.00196, 0.22454], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=11)

def phase_2_other_sponge(left, right):
    # 0.4–1.1 s · rotates sponge slightly while holding it
    left.begin(frame=12, position=[0.49739, 0.05622, 0.17908], xyzw=[0.99986, 0.00511, 0.00723, -0.01418])
    left.open_at(frame=19)
    left.lift(meters=0.04834, drift_xy=[-0.0325, -0.01957], turn_deg=[-19.35712, -14.06596, -18.12189], frames=20)
    right.begin(frame=12, position=[0.48935, -0.0024, 0.22485], xyzw=[1.0, -0.00073, -0.00121, -0.00267])
    right.translate([0.00238, -0.01391, 0.01402], turn_deg=[4.38101, -3.72398, -4.23849], frames=20)

def phase_3_other_sponge(right):
    # 1.1–2.1 s · continues rotating sponge slowly
    right.begin(frame=33, position=[0.49143, -0.01547, 0.23859], xyzw=[0.99796, -0.03769, 0.03126, -0.04087])
    right.translate([-0.01477, 0.02513, -0.00156], turn_deg=[-4.90333, -2.17269, 9.81953], frames=11)
    right.translate([0.00223, -0.03236, 0.03052], turn_deg=[11.59035, -7.91966, -9.27637], frames=9)
    right.translate([-0.01498, 0.03466, -0.01192], turn_deg=[-7.89746, 0.48779, 12.26857], frames=9)

def phase_4_other_sponge(right):
    # 2.1–3.1 s · keeps rotating sponge gently
    right.begin(frame=63, position=[0.46637, 0.00862, 0.25602], xyzw=[0.99066, 0.07261, 0.10754, -0.04197])
    right.translate([0.02019, -0.03729, 0.00346], turn_deg=[8.22701, 3.03249, -13.63446], frames=8)
    right.translate([-0.01555, 0.043, -0.01908], turn_deg=[-10.59524, 2.28458, 14.61977], frames=9)
    right.translate([0.02151, -0.03776, 0.00442], turn_deg=[10.08335, 4.28494, -11.93643], frames=12)

def phase_5_other_sponge(right):
    # 3.1–4.1 s · maintains slow rotation of sponge
    right.begin(frame=93, position=[0.48851, -0.01426, 0.24364], xyzw=[0.99524, -0.01731, 0.03669, -0.0886])
    right.translate([-0.01855, 0.02982, -0.0031], turn_deg=[-5.72807, -2.24791, 12.43451], frames=8)
    right.translate([0.02536, -0.04785, 0.0067], turn_deg=[7.69386, 1.60172, -18.18004], frames=14)
    right.translate([-0.01257, 0.03002, -0.00559], turn_deg=[-4.76377, 0.13495, 12.49226], frames=7)

def phase_6_other_sponge(right):
    # 4.1–5.1 s · continues gentle rotation of sponge
    right.begin(frame=123, position=[0.47678, 0.00795, 0.23947], xyzw=[0.99581, 0.06227, 0.03552, -0.05685])
    right.translate([-0.00445, 0.00059, 0.00764], turn_deg=[-2.28827, -5.47897, -0.48486], frames=29)

def phase_7_other_sponge(right):
    # 5.1–6.1 s · keeps rotating sponge at steady pace
    right.begin(frame=153, position=[0.47229, 0.00856, 0.24711], xyzw=[0.99415, 0.06149, 0.08209, -0.03388])
    right.translate([0.01775, -0.02384, -0.00405], turn_deg=[5.85165, 5.45164, -8.1445], frames=20)
    right.translate([-0.01969, 0.03561, -0.01098], turn_deg=[-9.50626, -1.38819, 13.14355], frames=9)

def phase_8_other_sponge(right):
    # 6.1–7.1 s · continues slow rotation of sponge
    right.begin(frame=183, position=[0.46516, 0.02553, 0.2326], xyzw=[0.9922, 0.11521, 0.0476, -0.00123])
    right.translate([0.02909, -0.04668, 0.00804], turn_deg=[12.7411, 4.95525, -15.57303], frames=13)
    right.translate([-0.03527, 0.04888, -0.00106], turn_deg=[-13.64564, -9.60067, 16.87445], frames=10)
    right.translate([0.02074, -0.02576, 0.00341], turn_deg=[8.3079, 5.34974, -10.38486], frames=6)

def phase_9_other_sponge(right):
    # 7.1–8.1 s · maintains consistent rotation of sponge
    right.begin(frame=213, position=[0.48692, -0.01091, 0.24469], xyzw=[0.99523, 0.01502, 0.03982, -0.08773])
    right.translate([0.00496, -0.01174, 0.00187], turn_deg=[5.5944, 1.62363, -3.80708], frames=5)
    right.translate([-0.03568, 0.04536, 0.0052], turn_deg=[-11.31935, -10.54868, 16.07558], frames=11)
    right.translate([0.03952, -0.05579, -0.00432], turn_deg=[19.93767, 15.33584, -13.86892], frames=13)

def phase_10_other_sponge(right):
    # 8.1–9 s · finishes rotating sponge, holds steady position
    right.begin(frame=243, position=[0.48921, -0.01928, 0.24846], xyzw=[0.98531, -0.00022, 0.01818, -0.16979])
    right.translate([-0.02127, 0.03901, -0.00999], turn_deg=[-15.37358, -5.50727, 11.58791], frames=8)
    right.translate([0.02178, -0.03186, 0.00243], turn_deg=[7.1537, 4.43275, -11.49866], frames=18)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_sponge(right)
    phase_2_other_sponge(left, right)
    phase_3_other_sponge(right)
    phase_4_other_sponge(right)
    phase_5_other_sponge(right)
    phase_6_other_sponge(right)
    phase_7_other_sponge(right)
    phase_8_other_sponge(right)
    phase_9_other_sponge(right)
    phase_10_other_sponge(right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
