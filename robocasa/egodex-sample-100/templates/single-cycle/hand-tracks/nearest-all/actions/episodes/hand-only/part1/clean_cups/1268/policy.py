from timed_hand import TimedHand, run_hands


def phase_1_other_cup(left, right):
    # 0–2.8 s · rotating yellow cup while holding blue cup inside
    left.begin(frame=0, position=[0.47485, -0.0121, 0.22722], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=5)
    left.turn(rotvec_deg=[8.8167, -15.56081, 0.06837], drift_m=[0.00277, 0.00593, -0.00465], frames=6)
    left.turn(rotvec_deg=[-12.0787, 28.92155, 0.0076], drift_m=[-0.00295, -0.00476, 0.00192], frames=6)
    left.open_at(frame=17)
    left.turn(rotvec_deg=[7.66189, -24.17191, 0.19642], drift_m=[-0.00918, -0.00164, 0.00024], frames=11)
    left.close_at(frame=24)
    left.turn(rotvec_deg=[-8.68915, 20.7884, 1.58567], drift_m=[0.01399, 0.0054, 0.00291], frames=11)
    left.open_at(frame=35)
    left.turn(rotvec_deg=[13.95637, -25.41734, -0.14508], drift_m=[-0.0128, -0.00698, -0.00894], frames=14)
    left.close_at(frame=50)
    left.turn(rotvec_deg=[-17.11949, 37.42478, -0.70634], drift_m=[0.01351, 0.00656, 0.0074], frames=12)
    left.open_at(frame=66)
    left.lower(meters=0.01435, drift_xy=[-0.01073, 0.00383], turn_deg=[28.96606, -52.55181, -2.94952], frames=13)
    left.close_at(frame=81)
    left.lift(meters=0.02618, drift_xy=[-0.01289, 0.00495], turn_deg=[-13.31429, 8.16232, -8.55477], frames=10)
    right.begin(frame=0, position=[0.49403, -0.01905, 0.25548], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.0118, 0.02452, -0.01978], turn_deg=[-5.7239, 5.70567, 7.08856], frames=73)
    right.close_at(frame=82)
    right.lift(meters=0.02298, drift_xy=[-0.00867, -0.00548], turn_deg=[42.15279, 29.2065, 20.23357], frames=10)

def phase_2_other_cup(left, right):
    # 2.8–3.5 s · lifting yellow cup slightly while holding blue cup inside
    left.begin(frame=84, position=[0.44976, 0.00188, 0.24907], xyzw=[0.9794, -0.06936, 0.18853, -0.02054])
    left.translate([0.03024, 0.01067, 0.01093], turn_deg=[-15.07179, 37.04878, 0.71685], frames=14)
    left.open_at(frame=104)
    left.translate([-0.02446, -0.0097, -0.01058], turn_deg=[11.48172, -26.63986, -1.0195], frames=6)
    right.begin(frame=84, position=[0.47576, -0.00297, 0.2599], xyzw=[0.84818, 0.26912, -0.28796, -0.3539])
    right.turn(rotvec_deg=[10.19328, 16.37447, 10.60477], drift_m=[0.00469, -0.00278, -0.00879], frames=6)
    right.translate([0.01015, -0.00574, -0.0085], turn_deg=[-3.64788, 1.75107, -5.32377], frames=14)

def phase_3_other_cup(left, right):
    # 3.5–9.9 s · rotating yellow cup while holding blue cup inside
    left.begin(frame=105, position=[0.4544, 0.00286, 0.24985], xyzw=[0.99149, -0.06384, 0.1125, 0.0146])
    left.translate([0.02067, 0.00711, 0.00736], turn_deg=[-9.09718, 25.9943, 0.02372], frames=15)
    left.close_at(frame=126)
    left.translate([0.02482, 0.02751, 0.0252], turn_deg=[-11.07016, -6.5163, 18.4524], frames=6)
    left.translate([-0.03277, -0.03388, -0.02667], turn_deg=[21.85315, -13.16637, -3.34672], frames=11)
    left.open_at(frame=144)
    left.translate([0.02966, 0.01237, -0.00764], turn_deg=[-3.46899, 9.89748, 5.12235], frames=136)
    left.translate([-0.04583, -0.01833, 0.00097], turn_deg=[4.41953, -11.72031, -15.20473], frames=14)
    left.lower(meters=0.06197, drift_xy=[-0.02056, -0.00869], turn_deg=[30.27598, -7.75441, -5.84015], frames=9)
    right.begin(frame=105, position=[0.49058, -0.01032, 0.2402], xyzw=[-0.76393, -0.25865, 0.41189, 0.42409])
    right.open_at(frame=117)
    right.translate([-0.02689, 0.02253, -0.01287], turn_deg=[-28.98039, -27.10742, 5.13951], frames=15)
    right.translate([0.0203, -0.0245, 0.02589], turn_deg=[14.59004, 1.06986, -12.79443], frames=7)
    right.lift(meters=0.0236, drift_xy=[-0.00681, -0.00637], turn_deg=[12.76052, -1.5233, -4.68365], frames=20)
    right.close_at(frame=214)
    right.lower(meters=0.03028, drift_xy=[-0.00096, 0.02009], turn_deg=[-18.71065, 2.20209, 4.4928], frames=77)
    right.translate([0.00791, -0.02356, 0.02366], turn_deg=[19.51305, 2.41172, -3.73928], frames=9)
    right.open_at(frame=243)
    right.translate([0.0027, 0.0054, -0.00568], turn_deg=[-0.20084, 4.36106, 3.34894], frames=46)
    right.translate([0.02445, -0.02279, -0.01146], turn_deg=[-7.49533, -2.2075, -11.16793], frames=17)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_cup(left, right)
    phase_2_other_cup(left, right)
    phase_3_other_cup(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
