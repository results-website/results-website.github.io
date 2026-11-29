from timed_hand import TimedHand, run_hands


def phase_1_strokes_sponge(left, right):
    # 0–9.5 s · left hand rubs sponge on table surface while right hand holds spray bottle
    left.begin(frame=0, position=[0.44717, 0.05323, 0.22519], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.00612, 0.00211, -0.00274], turn_deg=[0.88688, -0.17928, 8.95387], frames=5)
    left.translate([-0.07135, -0.01928, -0.00357], turn_deg=[4.22831, 2.46041, -20.6456], frames=8)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.06905, 0.02413, -0.00408], [0.20004, -5.19632, 17.5084], 7),
        ([-0.06827, -0.02577, 0.00115], [0.70246, 0.23069, -19.23862], 7),
        ([0.06165, 0.02124, 0.00022], [-0.79606, -1.79493, 18.57447], 8),
        ([-0.0551, -0.01958, 0.00649], [-1.92504, 5.48057, -18.53746], 7),
        ([0.06463, 0.0217, 0.00167], [-1.4692, -2.55427, 23.55675], 7),
        ([-0.04493, -0.01509, 0.00235], [-0.4771, 2.95606, -18.96851], 6),
        ([0.03953, 0.01098, 0.00111], [-1.19753, -0.28931, 18.91967], 8),
        ([-0.03557, -0.01054, -0.00669], [2.60569, -0.93575, -16.11261], 7),
        ([0.04159, 0.01529, 0.00092], [-0.91553, -0.99817, 12.08798], 7),
        ([-0.04957, -0.01651, 0.00201], [-0.48491, 1.00897, -18.15567], 6),
        ([0.06953, 0.02811, -0.00128], [1.29361, -0.42438, 21.49412], 8),
        ([-0.05932, -0.0258, 0.00465], [0.53866, 0.77761, -16.39702], 7),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    for _ in range(2):
        left.stroke([0.05696, 0.02872, -0.0003], turn_deg=[-0.54605, 0.57819, -0.73014], frames=7.5)
        left.stroke([-0.06281, -0.03101, 0.00178], turn_deg=[-0.54605, 0.57819, -0.73014], frames=7.5)
    left.translate([0.05083, 0.02388, -0.00338], turn_deg=[1.54315, 0.20449, 13.76282], frames=7)
    left.translate([-0.07357, -0.03411, 0.00127], turn_deg=[-1.65046, -4.59646, -18.41442], frames=7)
    left.approach_grasp(start=133, at=148, locate=lambda: sample_grasp_pose('sponge'))
    left.close_at(frame=148)
    left.translate([0.04244, 0.0198, -0.00176], turn_deg=[-0.70827, 3.11183, 5.46967], frames=6)
    left.translate([-0.02211, -0.01612, -0.00028], turn_deg=[0.31198, -1.67603, -1.30129], frames=8)
    left.translate([0.06223, 0.03018, 0.00107], turn_deg=[-2.01497, 3.93084, 9.40709], frames=9)
    left.hold(frames=20)
    left.lift(meters=0.07902, drift_xy=[-0.03027, 0.00751], turn_deg=[-33.78128, -28.68712, -5.72634], frames=23)
    left.hold(frames=25)
    left.lower(meters=0.06404, drift_xy=[-0.02983, -0.02254], turn_deg=[31.00213, 18.61563, -14.34948], frames=15)
    left.translate([0.05426, 0.01545, -0.00467], turn_deg=[3.91316, 5.22654, 20.50646], frames=20)
    left.translate([-0.03683, -0.0151, -0.00086], turn_deg=[1.71656, -2.44958, -9.87862], frames=7)
    left.translate([0.04645, 0.02375, 6e-05], turn_deg=[-0.76235, 5.75655, 12.37256], frames=5)
    left.hold(frames=4)
    right.begin(frame=0, position=[0.51045, -0.07203, 0.33042], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=178)
    right.approach_grasp(start=179, at=188, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=188)
    right.hold(frames=191)
    right.open_at(frame=199)
    right.approach_grasp(start=200, at=213, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=213)
    right.translate([-0.01179, 0.04026, -0.0346], turn_deg=[-36.62731, -9.71787, -2.34841], frames=27)
    right.open_at(frame=220)
    right.approach_grasp(start=221, at=230, locate=lambda: sample_grasp_pose('spray bottle'))
    right.close_at(frame=230)
    right.lift(meters=0.0408, drift_xy=[-0.01602, -0.01136], turn_deg=[21.24922, -2.54438, 7.69812], frames=31)
    right.translate([0.0233, -0.02951, 0.00132], turn_deg=[16.07308, 11.53599, -3.63943], frames=10)
    right.hold(frames=25)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_strokes_sponge(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
