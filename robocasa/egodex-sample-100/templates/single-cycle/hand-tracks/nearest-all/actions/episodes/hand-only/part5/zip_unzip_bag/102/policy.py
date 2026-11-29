from timed_hand import TimedHand, run_hands


def phase_1_carry_rubber_duck(right):
    # 0–0.8 s · picks up rubber duck
    right.begin(frame=0, position=[0.44208, -0.05965, 0.33527], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=1)
    right.translate([0.01711, -0.02396, 0.00848], turn_deg=[-1.82089, 2.47801, -5.62017], frames=5)
    right.approach_grasp(start=2, at=8, locate=lambda: sample_grasp_pose('rubber duck'))
    right.close_at(frame=8)
    right.translate([0.0934, -0.09043, 0.02661], turn_deg=[6.62082, 16.63729, -22.86467], frames=6)
    right.lower(meters=0.08537, drift_xy=[0.07308, -0.01656], turn_deg=[-3.03678, 21.18496, -2.87537], frames=6)
    right.lower(meters=0.06238, drift_xy=[0.02823, 0.01084], turn_deg=[-5.91445, 3.20789, -1.5564], frames=6)

def phase_2_carry_rubber_duck(left, right):
    # 0.8–1.4 s · moves rubber duck toward plastic bag
    left.begin(frame=24, position=[0.50336, 0.0513, 0.22159], xyzw=[0.99697, 0.05647, -0.04299, -0.03182])
    left.close_at(frame=29)
    left.lift(meters=0.05652, drift_xy=[0.00527, 0.01037], turn_deg=[-13.91349, -19.57973, 4.7503], frames=17)
    right.begin(frame=24, position=[0.6549, -0.18094, 0.23103], xyzw=[-0.89046, 0.30761, 0.32793, -0.07016])
    right.lift(meters=0.0496, drift_xy=[-0.01356, 0.00213], turn_deg=[6.40781, -10.15979, 1.15818], frames=4)
    right.lift(meters=0.09771, drift_xy=[-0.07711, 0.04588], turn_deg=[4.62561, -10.35235, 8.78299], frames=5)
    right.translate([-0.12282, 0.15423, -0.03061], turn_deg=[-5.91867, 5.83345, 44.78004], frames=5)
    right.lower(meters=0.05749, drift_xy=[-0.00983, 0.03777], turn_deg=[-7.58517, 6.00327, -2.5162], frames=3)

def phase_3_carry_rubber_duck(right):
    # 1.4–2 s · places rubber duck inside plastic bag
    right.begin(frame=42, position=[0.45581, 0.06092, 0.26391], xyzw=[0.93559, 0.10515, -0.30999, 0.13236])
    right.translate([0.17821, -0.07312, -0.0503], turn_deg=[-16.97542, 0.28974, -37.07844], frames=10)
    right.lift(meters=0.01442, drift_xy=[0.00183, -0.00588], turn_deg=[-2.17555, -7.51621, 0.89174], frames=7)

def phase_4_carry_small_box(right):
    # 2–2.5 s · picks up small box
    right.begin(frame=60, position=[0.60923, -0.00763, 0.23344], xyzw=[-0.91196, 0.22962, 0.29814, -0.16345])
    right.open_at(frame=60)
    right.translate([-0.21633, 0.06493, -0.00167], turn_deg=[-5.82222, 12.24377, 39.66329], frames=9)
    right.lower(meters=0.01621, drift_xy=[-0.00781, 0.01305], turn_deg=[3.1952, -4.30376, 3.6399], frames=5)

def phase_5_carry_small_box(right):
    # 2.5–3.3 s · places small box inside plastic bag
    right.begin(frame=75, position=[0.39203, 0.07309, 0.22412], xyzw=[0.91795, 0.12325, -0.25321, 0.27939])
    right.approach_grasp(start=75, at=77, locate=lambda: sample_grasp_pose('small box'))
    right.close_at(frame=77)
    right.translate([0.04555, -0.02551, 0.03833], turn_deg=[20.87246, -0.22745, -13.75804], frames=7)
    right.translate([0.18144, -0.0095, -0.04128], turn_deg=[-3.26425, 13.25275, -24.91105], frames=11)
    right.translate([0.00772, 0.00592, 0.00537], turn_deg=[0.31473, -4.87596, 1.6406], frames=5)

def phase_6_carry_plastic_bag(right):
    # 3.3–4 s · picks up plastic bag
    right.begin(frame=99, position=[0.61086, 0.04814, 0.23015], xyzw=[0.93252, -0.12085, -0.33605, 0.05365])
    right.translate([-0.13807, -0.00854, 0.01491], turn_deg=[-13.57636, -0.57623, 25.55357], frames=6)
    right.translate([-0.03881, -0.02639, 0.02671], turn_deg=[-1.43963, -18.72663, 8.1133], frames=3)
    right.open_at(frame=112)
    right.translate([0.03768, -0.09324, 0.00103], turn_deg=[-11.28943, -15.2918, -17.22342], frames=6)
    right.approach_grasp(start=113, at=116, locate=lambda: sample_grasp_pose('plastic bag'))
    right.close_at(frame=116)
    right.turn(rotvec_deg=[12.31305, -0.16581, 2.84797], drift_m=[0.01191, -0.00758, 0.00186], frames=5)

def phase_7_carry_plastic_bag(left, right):
    # 4–5.4 s · holds plastic bag with both hands, adjusts position
    left.begin(frame=120, position=[0.51806, 0.06772, 0.27594], xyzw=[0.9808, 0.13086, 0.08786, 0.11482])
    left.open_at(frame=123)
    left.translate([-0.00308, -0.00568, -0.0099], turn_deg=[5.27684, 2.60138, -0.24621], frames=4)
    left.close_at(frame=130)
    left.translate([-0.0903, -0.0707, 0.00333], turn_deg=[14.04864, -13.8291, -25.75911], frames=7)
    left.lower(meters=0.01766, drift_xy=[-0.00217, 0.00436], turn_deg=[7.34549, 5.51061, -1.96527], frames=15)
    left.translate([0.05283, 0.02432, 0.00098], turn_deg=[3.52018, -14.88471, 10.21191], frames=5)
    left.translate([0.09893, 0.13629, -0.01037], turn_deg=[-7.09452, 10.44303, 28.53945], frames=6)
    left.translate([0.00991, 0.02591, -0.0078], turn_deg=[-2.54285, 4.41477, 5.85383], frames=4)
    right.begin(frame=120, position=[0.47962, -0.08038, 0.27901], xyzw=[0.96629, -0.08229, -0.03719, 0.24109])
    right.translate([-0.05363, 0.0813, 0.01602], turn_deg=[15.52069, 8.75473, 14.41573], frames=12)
    right.translate([0.01733, -0.0315, -0.00864], turn_deg=[-19.05386, -10.58392, -8.05425], frames=29)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_rubber_duck(right)
    phase_2_carry_rubber_duck(left, right)
    phase_3_carry_rubber_duck(right)
    phase_4_carry_small_box(right)
    phase_5_carry_small_box(right)
    phase_6_carry_plastic_bag(right)
    phase_7_carry_plastic_bag(left, right)
    run_hands({'left': left, 'right': right}, frame_count=164, step=advance_frame)


perform()
