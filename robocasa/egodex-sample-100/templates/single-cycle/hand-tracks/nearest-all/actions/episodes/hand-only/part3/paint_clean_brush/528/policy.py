from timed_hand import TimedHand, run_hands


def phase_1_carry_paintbrush(left, right):
    # 0–2 s · picks up paintbrush from cup
    left.begin(frame=0, position=[0.42297, 0.0719, 0.28818], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=4)
    left.lower(meters=0.06434, drift_xy=[0.00765, -0.01629], turn_deg=[24.01148, 11.94679, -0.3578], frames=59)
    right.begin(frame=0, position=[0.48121, -0.35736, 0.31371], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=23)
    right.translate([0.06222, 0.02371, 0.04154], turn_deg=[-17.32925, -8.39967, -3.55112], frames=14)
    right.approach_grasp(start=23, at=38, locate=lambda: sample_grasp_pose('paintbrush'))
    right.close_at(frame=38)
    right.translate([-0.05277, -0.1109, 0.00343], turn_deg=[13.31851, -7.37743, -5.00652], frames=13)
    right.lower(meters=0.05456, drift_xy=[0.02816, -0.02095], turn_deg=[-12.04205, 26.03267, 0.57458], frames=9)

def phase_2_use_tool_paintbrush(right):
    # 2–3 s · dips brush into yellow paint
    right.begin(frame=60, position=[0.52579, -0.46285, 0.29886], xyzw=[0.97765, -0.06478, -0.10755, 0.16865])
    right.lower(meters=0.02969, drift_xy=[0.01303, 0.01042], turn_deg=[-13.44389, 17.97709, 3.13423], frames=29)

def phase_3_strokes_paintbrush(left, right):
    # 3–27 s · paints on paper
    left.begin(frame=90, position=[0.43053, 0.05497, 0.22432], xyzw=[0.97168, -0.00731, -0.09428, -0.21655])
    left.translate([-0.02934, -0.02391, -0.00449], turn_deg=[-0.2497, 2.41545, -11.04104], frames=682)
    left.translate([0.02275, 0.01276, 0.00693], turn_deg=[-2.1178, -0.36784, 9.88416], frames=23)
    left.close_at(frame=806)
    left.lift(meters=0.04573, drift_xy=[0.02175, 0.03311], turn_deg=[-19.85058, -5.10782, 13.49706], frames=14)
    right.begin(frame=90, position=[0.53898, -0.45241, 0.26875], xyzw=[0.92352, -0.02311, -0.24631, 0.2931])
    right.translate([-0.0004, -0.00542, -0.00669], turn_deg=[-4.40459, 1.56137, -2.7033], frames=109)
    right.lift(meters=0.05391, drift_xy=[-0.03554, 0.00059], turn_deg=[24.8372, -36.76592, -9.68517], frames=13)
    right.translate([0.00078, 0.14746, 0.0165], turn_deg=[3.49528, -7.13028, 29.52878], frames=12)
    right.open_at(frame=228)
    right.translate([-0.02637, 0.10672, 0.00877], turn_deg=[13.03388, -7.00481, 11.9184], frames=15)
    right.translate([0.01596, 0.14718, 0.01845], turn_deg=[-29.47681, 2.10455, 25.67291], frames=10)
    right.lower(meters=0.0492, drift_xy=[0.00622, 0.03198], turn_deg=[-28.29459, -4.67742, 0.42351], frames=5)
    right.lower(meters=0.02541, drift_xy=[-0.00267, 0.00741], turn_deg=[-12.75455, 0.6705, 1.1794], frames=9)
    right.lower(meters=0.02194, drift_xy=[0.00016, 0.00587], turn_deg=[-6.36672, 2.01124, 1.90861], frames=178)
    right.lift(meters=0.03154, drift_xy=[0.00674, -0.01783], turn_deg=[11.56864, -9.9141, -7.30236], frames=63)
    right.translate([-0.01996, 0.02793, -0.02584], turn_deg=[-11.25354, 6.60109, 15.21753], frames=39)
    right.translate([0.01122, -0.01112, -0.0054], turn_deg=[-2.81303, -0.97107, -6.30831], frames=216)
    right.translate([0.01214, -0.0243, 0.02591], turn_deg=[13.8904, -2.22453, -9.34277], frames=7)
    right.translate([0.00257, -0.15642, 0.06093], turn_deg=[55.73891, -4.91011, -20.3172], frames=16)
    right.translate([-0.00499, -0.00855, -0.00049], turn_deg=[2.45226, 1.0615, 0.14034], frames=27)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_paintbrush(left, right)
    phase_2_use_tool_paintbrush(right)
    phase_3_strokes_paintbrush(left, right)
    run_hands({'left': left, 'right': right}, frame_count=816, step=advance_frame)


perform()
