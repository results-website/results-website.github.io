from timed_hand import TimedHand, run_hands


def phase_1_carry_key(right):
    # 0–0.5 s · right hand picks up the key from the bedsheet
    right.begin(frame=0, position=[0.5601, -0.10365, 0.24231], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.04204, 0.05724, 0.03234], turn_deg=[0.16408, -9.44338, 9.98876], frames=8)
    right.open_at(frame=9)
    right.translate([-0.02539, 0.03585, -0.03717], turn_deg=[-7.0859, 7.97916, 2.1799], frames=6)

def phase_2_carry_padlock(right):
    # 0.5–1.2 s · right hand picks up the padlock from the bedsheet
    right.begin(frame=15, position=[0.49191, -0.00738, 0.2234], xyzw=[0.99194, 0.1097, -0.00769, 0.06302])
    right.approach_grasp(start=15, at=26, locate=lambda: sample_grasp_pose('padlock'))
    right.close_at(frame=26)
    right.translate([-0.01228, 0.00967, 0.00064], turn_deg=[4.10834, 7.0124, 4.69171], frames=13)
    right.lift(meters=0.04472, drift_xy=[0.0075, -0.01247], turn_deg=[22.60831, 10.65397, 0.8128], frames=7)

def phase_3_operate_fixture_padlock(left, right):
    # 1.2–2.8 s · both hands hold the padlock and try to open it
    left.begin(frame=36, position=[0.49566, 0.03346, 0.26034], xyzw=[0.95611, -0.20817, 0.1818, -0.09726])
    left.approach_grasp(start=36, at=41, locate=lambda: sample_grasp_pose('padlock'))
    left.close_at(frame=41)
    left.translate([-0.02366, -0.00678, 0.00986], turn_deg=[-6.52042, 12.37938, -10.89024], frames=10)
    left.lower(meters=0.0175, drift_xy=[0.00638, -0.00357], turn_deg=[10.08361, 0.38742, 12.48827], frames=37)
    right.begin(frame=36, position=[0.48356, -0.01071, 0.27346], xyzw=[0.9538, 0.18046, -0.13475, -0.19887])
    right.translate([-0.01284, 0.01426, -0.00733], turn_deg=[-2.40577, -3.96716, 3.10168], frames=47)

def phase_4_carry_key(left, right):
    # 2.8–3.6 s · right hand picks up the key from the bedsheet
    left.begin(frame=84, position=[0.47938, 0.02343, 0.2556], xyzw=[0.97402, -0.1951, 0.07179, -0.08985])
    left.translate([-0.01674, -0.00383, -0.01123], turn_deg=[0.05161, 17.22441, -7.35917], frames=12)
    left.translate([0.02511, 0.01396, -0.02344], turn_deg=[22.95792, -35.89065, 4.07643], frames=6)
    left.translate([0.02221, 0.01293, 0.00784], turn_deg=[-2.41515, -3.79585, 6.11906], frames=6)
    right.begin(frame=84, position=[0.46941, 0.00402, 0.26707], xyzw=[0.9535, 0.21248, -0.12029, -0.17672])
    right.open_at(frame=90)
    right.approach_grasp(start=91, at=106, locate=lambda: sample_grasp_pose('key'))
    right.close_at(frame=106)
    right.translate([0.07953, -0.067, -0.00935], turn_deg=[-7.89099, -10.39712, -26.73849], frames=24)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_key(right)
    phase_2_carry_padlock(right)
    phase_3_operate_fixture_padlock(left, right)
    phase_4_carry_key(left, right)
    run_hands({'left': left, 'right': right}, frame_count=109, step=advance_frame)


perform()
