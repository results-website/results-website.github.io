from timed_hand import TimedHand, run_hands


def phase_1_carry_dice(right):
    # 0–0.5 s · right hand picks up a die from the bed
    right.begin(frame=0, position=[0.41307, -0.0425, 0.25123], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.02309, 0.003, 0.00048], turn_deg=[-4.35543, 2.78091, -1.54295], frames=14)

def phase_2_carry_dice(right):
    # 0.5–1 s · right hand carries the die towards the brown curtain
    right.begin(frame=15, position=[0.46003, -0.03721, 0.25218], xyzw=[0.99736, -0.01644, -0.03766, 0.05981])
    right.translate([0.07756, 0.02008, -0.0113], turn_deg=[-17.27197, 13.85017, 4.02746], frames=7)
    right.translate([0.02244, 0.01028, -0.01504], turn_deg=[-12.26784, -0.63276, 0.84818], frames=7)

def phase_3_other_dice(right):
    # 1–1.5 s · right hand places the die on the brown curtain
    right.begin(frame=30, position=[0.55962, -0.00995, 0.23559], xyzw=[-0.95142, 0.00133, 0.14224, -0.27307])
    right.lift(meters=0.08651, drift_xy=[-0.0299, -0.04556], turn_deg=[96.15996, -14.82312, -3.11199], frames=7)
    right.translate([-0.01339, -0.00424, 0.0066], turn_deg=[1.11162, 0.66363, -1.31749], frames=3)
    right.translate([-0.01115, 0.03428, -0.01899], turn_deg=[-37.32263, 9.3779, 6.88099], frames=4)

def phase_4_carry_dice(right):
    # 1.5–2 s · right hand picks up the die from the brown curtain
    right.begin(frame=45, position=[0.49135, 0.00156, 0.2947], xyzw=[-0.97915, -0.0757, 0.12075, 0.14478])
    right.lower(meters=0.071, drift_xy=[-0.02818, 0.03656], turn_deg=[-44.90485, 1.95374, 16.64666], frames=8)
    right.translate([0.01333, -8e-05, 0.0133], turn_deg=[16.86729, -5.34122, -7.85989], frames=6)

def phase_5_carry_dice(right):
    # 2–2.5 s · right hand carries the die towards the bed
    right.begin(frame=60, position=[0.48251, 0.02558, 0.25668], xyzw=[0.98885, 0.08757, -0.11786, -0.02493])
    right.open_at(frame=64)
    right.lift(meters=0.0281, drift_xy=[0.00085, -0.02252], turn_deg=[51.33551, -0.62204, -1.97497], frames=4)
    right.hold(frames=3)
    right.translate([0.00032, 0.04838, -0.01844], turn_deg=[-58.00296, 1.29732, 2.90532], frames=7)

def phase_6_other_dice(right):
    # 2.5–3 s · right hand places the die on the bed
    right.begin(frame=75, position=[0.479, 0.06266, 0.25915], xyzw=[0.98272, 0.11125, -0.1256, 0.07812])
    right.lower(meters=0.03845, drift_xy=[0.00108, 0.01574], turn_deg=[-35.22121, -2.0047, 7.06301], frames=8)
    right.lift(meters=0.04875, drift_xy=[0.01401, -0.01808], turn_deg=[73.62689, 5.55501, -14.19415], frames=6)

def phase_7_carry_dice(right):
    # 3–3.5 s · right hand picks up the die from the bed
    right.begin(frame=90, position=[0.4961, 0.04618, 0.28146], xyzw=[-0.92164, -0.09051, 0.09646, 0.36481])
    right.lift(meters=0.01667, drift_xy=[0.01161, -0.00592], turn_deg=[14.74219, -1.98465, -4.88823], frames=6)
    right.translate([0.02923, 0.07501, -0.02319], turn_deg=[-66.54475, 1.62617, 8.78318], frames=8)

def phase_8_carry_dice(right):
    # 3.5–4 s · right hand carries the die towards the brown curtain
    right.begin(frame=105, position=[0.53949, 0.13305, 0.256], xyzw=[0.96957, 0.10004, -0.13142, 0.18072])
    right.lower(meters=0.0418, drift_xy=[0.01581, 0.02853], turn_deg=[-33.99586, -2.11161, 9.06601], frames=10)
    right.turn(rotvec_deg=[17.04828, 2.65851, -3.97659], drift_m=[-0.00292, 0.00089, 0.00907], frames=4)

def phase_9_other_dice(right):
    # 4–4.5 s · right hand places the die on the brown curtain
    right.begin(frame=120, position=[0.54826, 0.15566, 0.24395], xyzw=[0.96323, 0.12375, -0.15315, 0.18283])
    right.translate([-0.05499, -0.10841, 0.10643], turn_deg=[101.71543, 2.86169, -10.91994], frames=7)
    right.translate([-0.02011, -0.04361, 0.02804], turn_deg=[11.03599, -3.08271, -5.45147], frames=3)
    right.translate([0.01773, -0.03695, -0.01713], turn_deg=[2.1765, 14.27498, -9.63768], frames=4)

def phase_10_carry_dice(right):
    # 4.5–5 s · right hand picks up the die from the brown curtain
    right.begin(frame=135, position=[0.4777, -0.02875, 0.3642], xyzw=[-0.67467, 0.04644, 0.01289, 0.73654])
    right.translate([-0.02615, 0.00532, 0.01631], turn_deg=[3.35113, -4.79718, 0.18374], frames=3)
    right.translate([0.01741, 0.00777, -0.01484], turn_deg=[2.27701, 5.55524, -1.2211], frames=11)

def phase_11_carry_dice(right):
    # 5–5.5 s · right hand carries the die towards the bed
    right.begin(frame=150, position=[0.46742, -0.01371, 0.36565], xyzw=[-0.63836, 0.05248, 0.01558, 0.76779])
    right.lower(meters=0.01358, drift_xy=[0.00594, -0.00365], turn_deg=[-0.88927, -0.15529, 0.08116], frames=14)

def phase_12_other_dice(right):
    # 5.5–6 s · right hand places the die on the bed
    right.begin(frame=165, position=[0.47473, -0.0199, 0.34628], xyzw=[-0.64474, 0.05336, 0.01483, 0.76239])
    right.lower(meters=0.04335, drift_xy=[0.00566, -0.00868], turn_deg=[-0.54145, 1.27524, -0.08144], frames=6)
    right.open_at(frame=175)
    right.translate([-0.03236, 0.03313, -0.00629], turn_deg=[-12.9399, 0.19241, 3.99072], frames=8)

def phase_13_carry_dice(right):
    # 6–6.5 s · right hand picks up the die from the bed
    right.begin(frame=180, position=[0.43925, 0.01391, 0.30383], xyzw=[-0.75608, 0.03437, 0.04427, 0.65207])
    right.translate([-0.04716, 0.01973, 0.0001], turn_deg=[-15.36237, -2.28348, 12.04144], frames=7)
    right.lower(meters=0.04282, drift_xy=[0.01038, -0.03829], turn_deg=[-52.85778, -4.77972, 2.46278], frames=7)

def phase_14_carry_dice(right):
    # 6.5–7 s · right hand carries the die towards the brown curtain
    right.begin(frame=195, position=[0.4022, -0.01432, 0.24851], xyzw=[0.99704, 0.03779, -0.0634, -0.02162])
    right.translate([-0.0013, -0.00244, -0.00655], turn_deg=[-9.33065, -3.11154, 1.06042], frames=2)

def phase_15_other_dice():
    # 7–7.5 s · right hand places the die on the brown curtain
    pass  # No continuous hand pose in this window.

def phase_16_carry_dice():
    # 7.5–8 s · right hand picks up the die from the brown curtain
    pass  # No continuous hand pose in this window.

def phase_17_carry_dice():
    # 8–8.5 s · right hand carries the die towards the bed
    pass  # No continuous hand pose in this window.

def phase_18_other_dice():
    # 8.5–9 s · right hand places the die on the bed
    pass  # No continuous hand pose in this window.

def phase_19_carry_dice():
    # 9–9.5 s · right hand picks up the die from the bed
    pass  # No continuous hand pose in this window.

def phase_20_carry_dice():
    # 9.5–10 s · right hand carries the die towards the brown curtain
    pass  # No continuous hand pose in this window.

def phase_21_other_dice():
    # 10–10.5 s · right hand places the die on the brown curtain
    pass  # No continuous hand pose in this window.

def phase_22_carry_dice():
    # 10.5–11 s · right hand picks up the die from the brown curtain
    pass  # No continuous hand pose in this window.

def phase_23_carry_dice():
    # 11–11.5 s · right hand carries the die towards the bed
    pass  # No continuous hand pose in this window.

def phase_24_other_dice():
    # 11.5–12 s · right hand places the die on the bed
    pass  # No continuous hand pose in this window.

def phase_25_carry_dice():
    # 12–12.5 s · right hand picks up the die from the bed
    pass  # No continuous hand pose in this window.

def phase_26_carry_dice():
    # 12.5–13 s · right hand carries the die towards the brown curtain
    pass  # No continuous hand pose in this window.

def phase_27_other_dice():
    # 13–13.5 s · right hand places the die on the brown curtain
    pass  # No continuous hand pose in this window.

def phase_28_carry_dice():
    # 13.5–14 s · right hand picks up the die from the brown curtain
    pass  # No continuous hand pose in this window.

def phase_29_carry_dice():
    # 14–14.5 s · right hand carries the die towards the bed
    pass  # No continuous hand pose in this window.

def phase_30_other_dice():
    # 14.5–15 s · right hand places the die on the bed
    pass  # No continuous hand pose in this window.

def phase_31_carry_dice():
    # 15–15.5 s · right hand picks up the die from the bed
    pass  # No continuous hand pose in this window.

def phase_32_carry_dice():
    # 15.5–16 s · right hand carries the die towards the brown curtain
    pass  # No continuous hand pose in this window.

def phase_33_other_dice():
    # 16–16.5 s · right hand places the die on the brown curtain
    pass  # No continuous hand pose in this window.

def phase_34_carry_dice():
    # 16.5–17 s · right hand picks up the die from the brown curtain
    pass  # No continuous hand pose in this window.


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_dice(right)
    phase_2_carry_dice(right)
    phase_3_other_dice(right)
    phase_4_carry_dice(right)
    phase_5_carry_dice(right)
    phase_6_other_dice(right)
    phase_7_carry_dice(right)
    phase_8_carry_dice(right)
    phase_9_other_dice(right)
    phase_10_carry_dice(right)
    phase_11_carry_dice(right)
    phase_12_other_dice(right)
    phase_13_carry_dice(right)
    phase_14_carry_dice(right)
    phase_15_other_dice()
    phase_16_carry_dice()
    phase_17_carry_dice()
    phase_18_other_dice()
    phase_19_carry_dice()
    phase_20_carry_dice()
    phase_21_other_dice()
    phase_22_carry_dice()
    phase_23_carry_dice()
    phase_24_other_dice()
    phase_25_carry_dice()
    phase_26_carry_dice()
    phase_27_other_dice()
    phase_28_carry_dice()
    phase_29_carry_dice()
    phase_30_other_dice()
    phase_31_carry_dice()
    phase_32_carry_dice()
    phase_33_other_dice()
    phase_34_carry_dice()
    run_hands({'right': right}, frame_count=198, step=advance_frame)


perform()
