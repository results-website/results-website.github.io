from timed_hand import TimedHand, run_hands


def phase_1_carry_power_strip(left, right):
    # 0–0.5 s · Both hands move to adjust position of power strip on bed.
    left.begin(frame=0, position=[0.29645, 0.06256, 0.25336], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=8)
    left.translate([0.04096, -0.00805, 0.02964], turn_deg=[4.55618, -13.27596, 6.43873], frames=6)
    right.begin(frame=0, position=[0.29418, -0.04107, 0.24543], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.turn(rotvec_deg=[-6.01027, -9.54251, -4.71486], drift_m=[0.01208, -0.00711, 0.00836], frames=8)
    right.open_at(frame=13)
    right.translate([0.08183, -0.06678, 0.01424], turn_deg=[-33.09033, -4.03012, -23.98942], frames=6)

def phase_2_carry_power_strip(left, right):
    # 0.5–1 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=15, position=[0.36351, 0.05049, 0.28823], xyzw=[0.98512, 0.07269, 0.14707, -0.05122])
    left.translate([0.08125, -0.01064, -0.03628], turn_deg=[9.4618, -12.33867, 11.83896], frames=7)
    left.open_at(frame=24)
    left.lower(meters=0.03236, drift_xy=[0.02808, 0.00075], turn_deg=[3.59799, -0.15092, 6.04818], frames=7)
    right.begin(frame=15, position=[0.41083, -0.13492, 0.26599], xyzw=[0.89628, -0.24127, 0.08758, 0.36167])
    right.lower(meters=0.04531, drift_xy=[0.02873, -0.02981], turn_deg=[3.68241, 20.72368, -10.30188], frames=6)
    right.turn(rotvec_deg=[19.82719, 6.96553, -4.62397], drift_m=[0.00586, 0.01627, -0.00332], frames=8)

def phase_3_carry_power_strip(left, right):
    # 1–1.5 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=30, position=[0.47665, 0.04187, 0.21901], xyzw=[0.92646, 0.21632, 0.24926, -0.18098])
    left.hold(frames=14)
    right.begin(frame=30, position=[0.44525, -0.14592, 0.2204], xyzw=[0.91733, -0.24147, -0.23019, 0.21727])
    right.translate([0.01307, 0.04332, 0.04629], turn_deg=[18.32561, -7.32034, -0.23342], frames=14)

def phase_4_carry_power_strip(left, right):
    # 1.5–2 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=45, position=[0.4801, 0.04381, 0.22034], xyzw=[0.92487, 0.23553, 0.23436, -0.18496])
    left.hold(frames=14)
    right.begin(frame=45, position=[0.46455, -0.08792, 0.28059], xyzw=[0.95832, -0.21744, -0.17878, 0.04886])
    right.translate([0.01899, 0.04572, -0.02023], turn_deg=[-24.5337, -30.69299, 8.48168], frames=14)

def phase_5_carry_power_strip(left, right):
    # 2–2.5 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=60, position=[0.48017, 0.04427, 0.22059], xyzw=[0.92419, 0.23639, 0.23575, -0.1855])
    left.hold(frames=14)
    right.begin(frame=60, position=[0.48364, -0.0447, 0.25822], xyzw=[0.95268, -0.18447, 0.1326, 0.20195])
    right.hold(frames=14)

def phase_6_carry_power_strip(left, right):
    # 2.5–3 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=75, position=[0.48043, 0.04467, 0.22123], xyzw=[0.92466, 0.23847, 0.23327, -0.18362])
    left.hold(frames=14)
    right.begin(frame=75, position=[0.48216, -0.04826, 0.25678], xyzw=[0.95629, -0.17555, 0.13088, 0.19379])
    right.hold(frames=14)

def phase_7_carry_power_strip(left, right):
    # 3–3.5 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=90, position=[0.48048, 0.04494, 0.22177], xyzw=[0.92538, 0.24, 0.23041, -0.18159])
    left.hold(frames=14)
    right.begin(frame=90, position=[0.47601, -0.04482, 0.25322], xyzw=[0.96129, -0.14476, 0.12438, 0.19874])
    right.translate([0.00559, -0.00538, -0.00466], turn_deg=[-5.58596, -3.41049, -2.33462], frames=14)

def phase_8_carry_power_strip(left, right):
    # 3.5–4 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=105, position=[0.4807, 0.04495, 0.2222], xyzw=[0.92537, 0.24241, 0.22888, -0.18038])
    left.hold(frames=14)
    right.begin(frame=105, position=[0.4809, -0.04903, 0.25052], xyzw=[0.94765, -0.16026, 0.15113, 0.23116])
    right.close_at(frame=108)
    right.hold(frames=14)

def phase_9_carry_power_strip(left, right):
    # 4–4.5 s · Hands continue adjusting position of power strip on bed.
    left.begin(frame=120, position=[0.47907, 0.04398, 0.22274], xyzw=[0.92762, 0.24215, 0.22218, -0.17755])
    left.lift(meters=0.03542, drift_xy=[-0.03129, 0.00317], turn_deg=[-4.75272, -1.97553, -7.17962], frames=8)
    left.close_at(frame=132)
    left.translate([-0.11607, 0.01128, 0.01915], turn_deg=[-11.13873, 19.68901, -17.77958], frames=7)
    right.begin(frame=120, position=[0.48068, -0.04828, 0.25015], xyzw=[0.9629, -0.15602, 0.1176, 0.18616])
    right.open_at(frame=126)
    right.lift(meters=0.0466, drift_xy=[-0.03004, -0.01705], turn_deg=[5.96825, 0.17856, -3.91676], frames=9)
    right.translate([-0.08364, 0.0083, 0.01881], turn_deg=[18.22433, 6.44337, 9.32594], frames=6)

def phase_10_carry_power_strip():
    # 4.5–5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_11_carry_power_strip():
    # 5–5.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_12_carry_power_strip():
    # 5.5–6 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_13_carry_power_strip():
    # 6–6.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_14_carry_power_strip():
    # 6.5–7 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_15_carry_power_strip():
    # 7–7.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_16_carry_power_strip():
    # 7.5–8 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_17_carry_power_strip():
    # 8–8.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_18_carry_power_strip():
    # 8.5–9 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_19_carry_power_strip():
    # 9–9.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_20_carry_power_strip():
    # 9.5–10 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_21_carry_power_strip():
    # 10–10.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_22_carry_power_strip():
    # 10.5–11 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_23_carry_power_strip():
    # 11–11.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_24_carry_power_strip():
    # 11.5–12 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_25_carry_power_strip():
    # 12–12.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_26_carry_power_strip():
    # 12.5–13 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_27_carry_power_strip():
    # 13–13.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_28_carry_power_strip():
    # 13.5–14 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_29_carry_power_strip():
    # 14–14.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_30_carry_power_strip():
    # 14.5–15 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_31_carry_power_strip():
    # 15–15.5 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_32_carry_power_strip():
    # 15.5–16 s · Hands continue adjusting position of power strip on bed.
    pass  # No continuous hand pose in this window.

def phase_33_carry_power_strip():
    # 16–16.5 s · Hands continue adjusting position of power strip
    pass  # No continuous hand pose in this window.


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_power_strip(left, right)
    phase_2_carry_power_strip(left, right)
    phase_3_carry_power_strip(left, right)
    phase_4_carry_power_strip(left, right)
    phase_5_carry_power_strip(left, right)
    phase_6_carry_power_strip(left, right)
    phase_7_carry_power_strip(left, right)
    phase_8_carry_power_strip(left, right)
    phase_9_carry_power_strip(left, right)
    phase_10_carry_power_strip()
    phase_11_carry_power_strip()
    phase_12_carry_power_strip()
    phase_13_carry_power_strip()
    phase_14_carry_power_strip()
    phase_15_carry_power_strip()
    phase_16_carry_power_strip()
    phase_17_carry_power_strip()
    phase_18_carry_power_strip()
    phase_19_carry_power_strip()
    phase_20_carry_power_strip()
    phase_21_carry_power_strip()
    phase_22_carry_power_strip()
    phase_23_carry_power_strip()
    phase_24_carry_power_strip()
    phase_25_carry_power_strip()
    phase_26_carry_power_strip()
    phase_27_carry_power_strip()
    phase_28_carry_power_strip()
    phase_29_carry_power_strip()
    phase_30_carry_power_strip()
    phase_31_carry_power_strip()
    phase_32_carry_power_strip()
    phase_33_carry_power_strip()
    run_hands({'left': left, 'right': right}, frame_count=136, step=advance_frame)


perform()
