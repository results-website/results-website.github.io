from timed_hand import TimedHand, run_hands


def phase_1_carry_container(left, right):
    # 0–0.5 s · picks up the container
    left.begin(frame=0, position=[0.48951, 0.10961, 0.25761], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=7)
    left.translate([-0.00506, -0.07072, -0.02833], turn_deg=[38.4163, 16.28057, -24.74164], frames=14)
    right.begin(frame=0, position=[0.49349, -0.14231, 0.28675], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=8)
    right.translate([-0.01564, 0.07789, -0.06928], turn_deg=[-62.23265, 26.66487, 32.44757], frames=14)

def phase_2_operate_fixture_container(left, right):
    # 0.5–1.2 s · opens the lid of the container
    left.begin(frame=15, position=[0.48673, 0.03569, 0.22867], xyzw=[-0.91127, 0.21557, 0.14481, 0.31962])
    left.turn(rotvec_deg=[-18.85068, 4.81476, 7.31325], drift_m=[0.00837, 0.00222, 0.01028], frames=9)
    left.translate([-0.01108, 0.0171, -0.01191], turn_deg=[29.80679, -3.5886, -2.1817], frames=7)
    left.translate([-0.04328, -0.00536, -0.00863], turn_deg=[4.04944, 10.10023, -18.11346], frames=4)
    right.begin(frame=15, position=[0.47379, -0.0584, 0.21883], xyzw=[0.79103, 0.27915, -0.20642, 0.50372])
    right.lift(meters=0.0274, drift_xy=[0.02196, -0.01094], turn_deg=[-33.22552, -11.51095, -3.0205], frames=20)

def phase_3_carry_lid(left, right):
    # 1.2–2.2 s · removes the lid from the container
    left.begin(frame=36, position=[0.41664, 0.02922, 0.21371], xyzw=[-0.80392, 0.37382, 0.18688, 0.42315])
    left.close_at(frame=39)
    left.translate([-0.01179, -0.03986, 0.01589], turn_deg=[-27.5233, 13.38047, 2.37902], frames=4)
    left.translate([0.02834, 0.00742, 0.01589], turn_deg=[-19.36432, 5.87596, 25.34075], frames=5)
    left.lift(meters=0.01593, drift_xy=[0.00238, 0.00607], turn_deg=[-2.32778, -1.48182, 6.32896], frames=15)
    left.lift(meters=0.05164, drift_xy=[-0.0025, -0.00144], turn_deg=[3.23714, -11.8442, 0.896], frames=5)
    right.begin(frame=36, position=[0.50083, -0.05275, 0.2423], xyzw=[0.64505, 0.16265, -0.21511, 0.71497])
    right.translate([-0.00242, 0.03236, -0.01619], turn_deg=[13.83561, 18.98115, 7.94979], frames=7)
    right.hold(frames=14)
    right.lift(meters=0.09486, drift_xy=[0.01544, 0.00019], turn_deg=[11.67837, -39.70694, -11.26332], frames=8)

def phase_4_other_container(left, right):
    # 2.2–3.5 s · places the lid on the green cloth
    left.begin(frame=66, position=[0.43447, 0.01219, 0.33883], xyzw=[0.98152, -0.18199, -0.05464, -0.02264])
    left.translate([0.00527, 0.09386, 0.06416], turn_deg=[32.13506, -40.42852, 37.33707], frames=8)
    left.lower(meters=0.15057, drift_xy=[0.04147, -0.01435], turn_deg=[49.80344, 7.7745, 3.36937], frames=10)
    left.lower(meters=0.03107, drift_xy=[-0.00957, -0.00465], turn_deg=[-2.68358, 25.98021, -6.78698], frames=9)
    left.translate([0.00883, 0.0622, 0.05057], turn_deg=[-31.5352, -12.59937, 21.12034], frames=6)
    left.translate([-0.00034, 0.06168, -0.02203], turn_deg=[-26.77896, 6.18864, 19.60621], frames=6)
    right.begin(frame=66, position=[0.49881, -0.02082, 0.36583], xyzw=[-0.81, -0.06321, 0.00924, -0.58294])
    right.lift(meters=0.03318, drift_xy=[-0.02759, -0.00141], turn_deg=[16.78504, -4.60326, 10.21076], frames=4)
    right.lower(meters=0.13808, drift_xy=[-0.01767, 0.02263], turn_deg=[-51.47095, 7.66063, 11.18093], frames=10)
    right.lower(meters=0.02604, drift_xy=[0.00601, 1e-05], turn_deg=[-14.01552, 5.48912, -0.36215], frames=12)
    right.open_at(frame=94)
    right.lift(meters=0.08514, drift_xy=[0.00978, -0.0444], turn_deg=[36.95884, -14.97012, -10.2937], frames=8)
    right.translate([0.02817, -0.06899, -0.06994], turn_deg=[-3.30849, 11.38022, -19.91241], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_container(left, right)
    phase_2_operate_fixture_container(left, right)
    phase_3_carry_lid(left, right)
    phase_4_other_container(left, right)
    run_hands({'left': left, 'right': right}, frame_count=106, step=advance_frame)


perform()
