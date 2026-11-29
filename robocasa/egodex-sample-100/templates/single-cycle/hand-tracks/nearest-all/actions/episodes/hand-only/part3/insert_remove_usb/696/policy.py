from timed_hand import TimedHand, run_hands


def phase_1_other_power_strip(left, right):
    # 0–0.6 s · hands move toward power strip
    left.begin(frame=0, position=[0.37755, 0.09606, 0.25633], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.0052, -0.00414, 0.00804], turn_deg=[0.84732, -3.06844, 1.25515], frames=17)
    right.begin(frame=0, position=[0.37171, -0.08682, 0.23156], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.02516, drift_xy=[0.01209, -0.00107], turn_deg=[0.58051, -1.73529, -1.69198], frames=17)

def phase_2_other_power_strip(left, right):
    # 0.6–1.8 s · plug black cord into power strip
    left.begin(frame=18, position=[0.38962, 0.08546, 0.27087], xyzw=[0.99805, 0.02172, 0.05421, -0.02205])
    left.translate([0.07906, -0.08435, -0.03694], turn_deg=[22.54449, -39.15047, 9.21916], frames=15)
    left.translate([0.00464, -0.00497, -0.00663], turn_deg=[-1.85461, -0.90528, 1.73607], frames=20)
    right.begin(frame=18, position=[0.39806, -0.09005, 0.27354], xyzw=[0.99917, -0.02759, 0.0298, 0.00441])
    right.translate([0.07162, 0.02819, 0.0353], turn_deg=[-28.23904, -23.84493, -1.90287], frames=8)
    right.lower(meters=0.08726, drift_xy=[0.06464, 0.04316], turn_deg=[-29.02096, -1.05247, 2.6144], frames=11)
    right.translate([0.00542, 0.00438, -0.00741], turn_deg=[-2.6751, -3.73518, 1.68758], frames=10)
    right.lift(meters=0.04567, drift_xy=[-0.00079, -0.00814], turn_deg=[24.96122, 9.34667, -12.21597], frames=6)

def phase_3_other_power_strip(left, right):
    # 1.8–4 s · adjust position of power strip
    left.begin(frame=54, position=[0.47333, -0.0037, 0.22741], xyzw=[0.89278, 0.11631, 0.38672, -0.19964])
    left.translate([0.00806, 0.00481, 0.00074], turn_deg=[-2.32431, 3.97057, 3.00096], frames=65)
    right.begin(frame=54, position=[0.52889, -0.02756, 0.27126], xyzw=[0.95521, -0.05981, 0.12492, 0.26153])
    right.translate([-0.0272, -0.01052, -0.00542], turn_deg=[17.14317, 14.88941, 3.39598], frames=7)
    right.turn(rotvec_deg=[-9.316, -10.90968, 1.2635], drift_m=[-0.00186, 0.00239, -0.01245], frames=46)
    right.open_at(frame=109)
    right.close_at(frame=114)
    right.translate([-0.03806, 0.02127, 0.04409], turn_deg=[-7.4995, -28.13809, -0.80832], frames=7)
    right.translate([-0.05136, 0.03452, -0.05372], turn_deg=[-15.55988, 10.69152, 12.38395], frames=5)

def phase_4_other_white_cable(left, right):
    # 4–7.9 s · plug white cable into power strip
    left.begin(frame=120, position=[0.48135, 0.00117, 0.2283], xyzw=[0.90595, 0.14032, 0.34882, -0.19466])
    left.hold(frames=107)
    left.open_at(frame=228)
    left.lift(meters=0.04691, drift_xy=[-0.02027, 0.02863], turn_deg=[-3.95945, 1.06942, 1.03442], frames=9)
    right.begin(frame=120, position=[0.40761, 0.02283, 0.22392], xyzw=[0.8871, 0.11498, 0.26876, 0.3572])
    right.translate([0.008, -0.00523, -0.00951], turn_deg=[-3.33874, -2.40687, 0.16686], frames=12)
    right.lift(meters=0.06335, drift_xy=[0.04648, -0.01625], turn_deg=[9.37392, -6.15791, -6.92829], frames=10)
    right.lower(meters=0.02896, drift_xy=[0.01661, -0.00022], turn_deg=[-13.66177, -6.04227, -3.19361], frames=15)
    right.turn(rotvec_deg=[-12.88433, 2.51004, -12.78116], drift_m=[0.00868, -0.00051, -0.00462], frames=69)
    right.open_at(frame=231)
    right.translate([-0.04931, -0.03947, 0.03312], turn_deg=[14.07719, -7.5907, 7.53956], frames=10)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_power_strip(left, right)
    phase_2_other_power_strip(left, right)
    phase_3_other_power_strip(left, right)
    phase_4_other_white_cable(left, right)
    run_hands({'left': left, 'right': right}, frame_count=249, step=advance_frame)


perform()
