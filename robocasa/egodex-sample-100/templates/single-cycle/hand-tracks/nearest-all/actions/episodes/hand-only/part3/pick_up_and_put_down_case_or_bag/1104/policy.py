from timed_hand import TimedHand, run_hands


def phase_1_carry_briefcase(right):
    # 0–1 s · picks up briefcase from corner
    right.begin(frame=0, position=[0.508, -0.02274, 0.22261], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=13)
    right.translate([-0.06183, 0.01527, 0.04022], turn_deg=[11.98213, -6.01102, 9.8864], frames=9)
    right.lower(meters=0.03444, drift_xy=[-0.01928, -0.0026], turn_deg=[-2.99915, 12.14055, 1.57433], frames=7)

def phase_2_carry_briefcase(right):
    # 1–2 s · puts briefcase down on table
    right.begin(frame=30, position=[0.42917, -0.00732, 0.22514], xyzw=[0.98913, 0.10567, -0.05468, -0.08636])
    right.lift(meters=0.02122, drift_xy=[0.01715, -0.00341], turn_deg=[0.27534, -11.72498, -4.48386], frames=29)

def phase_3_carry_briefcase(right):
    # 2–3 s · picks up briefcase from table
    right.begin(frame=60, position=[0.46133, -0.01216, 0.25581], xyzw=[0.99271, 0.06333, 0.06936, -0.0756])
    right.translate([0.05653, 0.00706, -0.01406], turn_deg=[-4.56237, 5.17364, -7.81481], frames=14)
    right.open_at(frame=83)
    right.lift(meters=0.10656, drift_xy=[0.00754, -0.02469], turn_deg=[1.78038, -33.15522, -3.94252], frames=15)

def phase_4_carry_briefcase(right):
    # 3–4 s · puts briefcase down on table
    right.begin(frame=90, position=[0.5255, -0.0289, 0.36993], xyzw=[0.93719, -0.02338, 0.34531, -0.04346])
    right.lift(meters=0.20742, drift_xy=[-0.05866, 0.03285], turn_deg=[-0.6124, -29.57743, 5.61532], frames=18)
    right.lift(meters=0.02458, drift_xy=[-0.01755, 0.0017], turn_deg=[-0.20153, -2.90466, -0.2455], frames=11)

def phase_5_carry_briefcase(right):
    # 4–5 s · picks up briefcase from table
    right.begin(frame=120, position=[0.44902, 0.00547, 0.60194], xyzw=[0.80377, 0.03663, 0.59114, -0.05623])
    right.lower(meters=0.01701, drift_xy=[0.00561, -0.00478], turn_deg=[-0.1306, 0.60347, 0.05589], frames=14)
    right.lower(meters=0.16347, drift_xy=[0.05533, 0.02299], turn_deg=[-3.96878, 20.6827, 3.11109], frames=15)

def phase_6_carry_briefcase(right):
    # 5–6 s · puts briefcase down on table
    right.begin(frame=150, position=[0.51046, 0.0248, 0.4154], xyzw=[0.9004, 0.06778, 0.4268, -0.05039])
    right.translate([-0.06629, -0.00069, -0.04084], turn_deg=[0.48479, -0.65699, -0.90046], frames=29)

def phase_7_carry_briefcase(right):
    # 6–7 s · picks up briefcase from table
    right.begin(frame=180, position=[0.44122, 0.0228, 0.3713], xyzw=[0.8989, 0.05773, 0.4315, -0.04946])
    right.approach_grasp(start=180, at=195, locate=lambda: sample_grasp_pose('briefcase'))
    right.close_at(frame=195)
    right.lower(meters=0.14484, drift_xy=[0.07178, -0.00618], turn_deg=[-11.09981, 46.79436, 0.32454], frames=16)
    right.translate([-0.05489, -0.01038, 0.03826], turn_deg=[14.8728, -3.40025, 4.02095], frames=13)

def phase_8_carry_briefcase(right):
    # 7–8 s · puts briefcase down on table
    right.begin(frame=210, position=[0.4496, 0.00397, 0.25104], xyzw=[0.98689, 0.10716, 0.04343, -0.11262])
    right.open_at(frame=212)
    right.lower(meters=0.02996, drift_xy=[-0.00796, -0.00477], turn_deg=[-6.15038, 12.2263, -1.17321], frames=5)
    right.lift(meters=0.01239, drift_xy=[0.00582, -0.00022], turn_deg=[1.42225, -7.6884, -1.93309], frames=24)

def phase_9_carry_briefcase(right):
    # 8–9 s · picks up briefcase from table
    right.begin(frame=240, position=[0.456, -0.00075, 0.24432], xyzw=[0.99406, 0.07061, 0.02882, -0.07767])
    right.translate([0.07446, 0.02545, 0.00129], turn_deg=[-2.04365, -4.38244, -3.09432], frames=16)
    right.approach_grasp(start=247, at=262, locate=lambda: sample_grasp_pose('briefcase'))
    right.close_at(frame=262)
    right.lift(meters=0.09437, drift_xy=[0.01034, -0.01011], turn_deg=[0.41352, -23.37294, -4.47353], frames=13)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_briefcase(right)
    phase_2_carry_briefcase(right)
    phase_3_carry_briefcase(right)
    phase_4_carry_briefcase(right)
    phase_5_carry_briefcase(right)
    phase_6_carry_briefcase(right)
    phase_7_carry_briefcase(right)
    phase_8_carry_briefcase(right)
    phase_9_carry_briefcase(right)
    run_hands({'right': right}, frame_count=300, step=advance_frame)


perform()
