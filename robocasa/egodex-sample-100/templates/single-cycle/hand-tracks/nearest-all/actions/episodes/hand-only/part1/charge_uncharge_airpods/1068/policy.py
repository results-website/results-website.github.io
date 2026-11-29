from timed_hand import TimedHand, run_hands


def phase_1_other_earbud(left, right):
    # 0–0.4 s · picks up earbud with right hand, holds it with left hand
    left.begin(frame=0, position=[0.51612, 0.06996, 0.27565], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lower(meters=0.04514, drift_xy=[-0.00906, -0.0139], turn_deg=[30.59489, 4.21714, -6.30856], frames=11)
    right.begin(frame=0, position=[0.48023, -0.03618, 0.30274], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.lower(meters=0.03082, drift_xy=[0.01027, 0.0014], turn_deg=[-8.13894, 11.10941, -2.03464], frames=11)

def phase_2_other_earbud(left, right):
    # 0.4–0.8 s · holds earbud with both hands
    left.begin(frame=12, position=[0.50114, 0.05189, 0.21879], xyzw=[0.95622, -0.07119, -0.05044, -0.27933])
    left.open_at(frame=23)
    left.translate([-0.0202, -0.02456, 0.01049], turn_deg=[-7.94406, 2.78695, -11.07895], frames=11)
    right.begin(frame=12, position=[0.49299, -0.03398, 0.25419], xyzw=[0.98742, -0.01632, -0.12845, 0.09074])
    right.approach_grasp(start=12, at=13, locate=lambda: sample_grasp_pose('earbud'))
    right.close_at(frame=13)
    right.lower(meters=0.01441, drift_xy=[-0.00205, 0.00484], turn_deg=[-6.80992, 2.45486, 2.27076], frames=11)

def phase_3_other_earbud(left, right):
    # 0.8–1.2 s · places earbud on bed with right hand
    left.begin(frame=24, position=[0.47705, 0.02183, 0.23893], xyzw=[0.96278, -0.18355, -0.02979, -0.19613])
    left.translate([-0.03013, -0.02892, 0.02412], turn_deg=[-7.11677, -5.37609, -12.49879], frames=11)
    right.begin(frame=24, position=[0.4847, -0.02269, 0.24299], xyzw=[0.97891, 0.01686, -0.13769, 0.15001])
    right.translate([-0.03031, 0.02311, 0.00333], turn_deg=[-2.18799, -5.59174, 16.14078], frames=11)

def phase_4_other_earbud(left, right):
    # 1.2–1.6 s · picks up earbud with right hand, holds it with left hand
    left.begin(frame=36, position=[0.44627, -0.00726, 0.26519], xyzw=[0.94937, -0.28234, 0.03989, -0.13187])
    left.close_at(frame=36)
    left.translate([0.0197, 0.02059, 0.02427], turn_deg=[-16.12452, 6.43388, 6.14476], frames=11)
    right.begin(frame=36, position=[0.45359, 0.001, 0.24565], xyzw=[0.96861, 0.14535, -0.0655, 0.19075])
    right.lift(meters=0.01754, drift_xy=[0.00437, -0.00368], turn_deg=[6.84312, -2.92814, -2.24272], frames=11)

def phase_5_other_earbud(left, right):
    # 1.6–2 s · holds earbud with both hands
    left.begin(frame=48, position=[0.48004, 0.02666, 0.2945], xyzw=[0.97899, -0.19957, 0.01211, 0.04013])
    left.translate([0.02821, 0.03497, -0.0062], turn_deg=[3.95391, 0.06292, 19.90698], frames=11)
    right.begin(frame=48, position=[0.46078, -0.00651, 0.26952], xyzw=[0.98476, 0.12032, -0.03311, 0.12113])
    right.open_at(frame=51)
    right.lower(meters=0.03176, drift_xy=[0.0034, -0.00105], turn_deg=[-9.06062, 8.01651, -0.00979], frames=11)

def phase_6_other_earbud(left, right):
    # 2–2.4 s · places earbud on bed with right hand
    left.begin(frame=60, position=[0.50768, 0.05896, 0.28351], xyzw=[0.99937, -0.03094, 0.01011, -0.01396])
    left.hold(frames=2)
    right.begin(frame=60, position=[0.46349, -0.00714, 0.23652], xyzw=[0.96664, 0.12715, -0.11157, 0.19234])
    right.hold(frames=2)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_earbud(left, right)
    phase_2_other_earbud(left, right)
    phase_3_other_earbud(left, right)
    phase_4_other_earbud(left, right)
    phase_5_other_earbud(left, right)
    phase_6_other_earbud(left, right)
    run_hands({'left': left, 'right': right}, frame_count=63, step=advance_frame)


perform()
