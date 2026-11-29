from timed_hand import TimedHand, run_hands


def phase_1_operate_fixture_cube(left, right):
    # 0–0.6 s · Both hands press down on the cube to open it.
    left.begin(frame=0, position=[0.48119, 0.05722, 0.30203], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=9)
    left.lift(meters=0.04987, drift_xy=[0.01702, -0.00049], turn_deg=[-19.07741, 6.12802, -7.26168], frames=17)
    right.begin(frame=0, position=[0.33034, -0.12739, 0.23452], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.turn(rotvec_deg=[-16.3765, -6.28769, 0.73985], drift_m=[-0.00042, 0.01559, 0.00501], frames=8)
    right.close_at(frame=9)
    right.translate([0.07724, 0.078, 0.02085], turn_deg=[-5.53546, 6.16708, -13.45165], frames=9)

def phase_2_carry_cube(left, right):
    # 0.6–1.4 s · The right hand picks up the top part of the cube and moves it away.
    left.begin(frame=18, position=[0.49675, 0.05362, 0.34271], xyzw=[0.98143, -0.07536, -0.05515, 0.16756])
    left.translate([-0.01709, -0.02591, -0.01956], turn_deg=[17.41282, -9.27524, -5.76693], frames=23)
    right.begin(frame=18, position=[0.42683, -0.02211, 0.25854], xyzw=[0.97045, -0.12088, 0.01017, 0.2086])
    right.translate([0.05169, -0.00448, -0.01336], turn_deg=[-10.47085, -10.32626, -7.17596], frames=12)
    right.translate([-0.10863, -0.04627, 0.01917], turn_deg=[-3.3425, -12.66297, 21.80438], frames=11)

def phase_3_carry_cube(left, right):
    # 1.4–2.3 s · The right hand places the top part of the cube on the bed.
    left.begin(frame=42, position=[0.48564, 0.04467, 0.32347], xyzw=[0.99309, -0.11137, 0.00602, 0.03651])
    left.translate([0.03217, 0.06207, -0.013], turn_deg=[-18.34234, 9.73536, 17.42489], frames=8)
    left.hold(frames=18)
    right.begin(frame=42, position=[0.36983, -0.09236, 0.27782], xyzw=[0.92584, -0.06335, 0.2627, 0.26419])
    right.translate([0.10695, -0.08334, 0.00313], turn_deg=[-0.3598, 1.60028, -27.91566], frames=7)
    right.lower(meters=0.06718, drift_xy=[0.06016, -0.02022], turn_deg=[-2.05616, 9.62742, -11.44552], frames=7)
    right.open_at(frame=58)
    right.translate([-0.00439, -0.0163, 0.00084], turn_deg=[1.81315, 3.74387, -3.86002], frames=5)
    right.translate([-0.0541, -0.048, 0.04939], turn_deg=[1.59997, -0.25461, 1.63994], frames=7)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_operate_fixture_cube(left, right)
    phase_2_carry_cube(left, right)
    phase_3_carry_cube(left, right)
    run_hands({'left': left, 'right': right}, frame_count=72, step=advance_frame)


perform()
