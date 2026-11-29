from timed_hand import TimedHand, run_hands


def phase_1_use_tool_brush(right):
    # 0–0.9 s · picks up brush and begins to apply makeup to doll's face
    right.begin(frame=0, position=[0.41028, -0.02573, 0.2485], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=12)
    right.approach_grasp(start=0, at=13, locate=lambda: sample_grasp_pose('brush'))
    right.close_at(frame=13)
    right.lower(meters=0.05795, drift_xy=[0.00358, 0.01624], turn_deg=[-38.31472, -7.34052, -3.22126], frames=14)

def phase_2_use_tool_brush(right):
    # 0.9–22 s · continues applying makeup to doll's face with brush
    right.begin(frame=27, position=[0.40692, -0.00303, 0.18696], xyzw=[0.93373, -0.00771, 0.07721, 0.34948])
    right.translate([-0.01928, 0.00424, 0.0087], turn_deg=[-24.50247, -24.94508, 10.88565], frames=13)
    right.lift(meters=0.04304, drift_xy=[-0.02043, 0.01699], turn_deg=[38.53729, 33.09715, 7.71738], frames=9)
    right.lower(meters=0.01771, drift_xy=[-0.00329, 0.00349], turn_deg=[-6.64931, 5.22657, 2.69077], frames=34)
    right.lift(meters=0.10893, drift_xy=[0.08634, -0.03545], turn_deg=[16.26649, -20.90886, -19.19639], frames=10)
    right.lower(meters=0.03246, drift_xy=[0.02224, 0.01371], turn_deg=[-8.36839, -0.08557, -2.0594], frames=9)
    right.translate([0.00462, -0.00835, 0.00148], turn_deg=[8.44848, 3.04216, -0.85352], frames=32)
    right.open_at(frame=141)
    right.turn(rotvec_deg=[10.39613, 32.74512, 18.29917], drift_m=[-0.00057, -0.00686, 0.00145], frames=12)
    right.translate([-0.00054, 0.02142, -0.00279], turn_deg=[-33.57853, -60.53018, -22.44617], frames=11)
    right.translate([0.01852, 0.02815, -0.03059], turn_deg=[-18.40986, -2.13471, -6.52709], frames=36)
    right.translate([-0.01493, -0.02488, 0.02542], turn_deg=[17.06355, 4.03649, 2.67037], frames=29)
    right.lower(meters=0.04134, drift_xy=[-0.0085, -0.01451], turn_deg=[-9.6108, 13.88887, 0.05561], frames=8)
    right.translate([-0.05039, -0.06382, 0.01282], turn_deg=[-5.34261, -1.40137, -0.35692], frames=12)
    right.lift(meters=0.04885, drift_xy=[-0.00995, -0.02002], turn_deg=[14.00412, -9.36119, 4.08783], frames=6)
    right.translate([0.06029, 0.09795, 0.00718], turn_deg=[4.6901, 5.48298, 3.39803], frames=13)
    right.turn(rotvec_deg=[-11.983, -16.933, -2.74237], drift_m=[0.00453, -0.00068, -0.00904], frames=19)
    right.translate([0.01902, -0.02417, 0.00512], turn_deg=[11.88276, 12.82319, -4.24327], frames=8)
    right.translate([0.02309, -0.02681, -0.01188], turn_deg=[35.52841, 44.8564, 2.85722], frames=8)
    right.lift(meters=0.0761, drift_xy=[0.03056, -0.05244], turn_deg=[9.53172, -4.87369, -11.32916], frames=15)
    right.translate([0.05744, 0.00683, -0.04019], turn_deg=[13.5349, 18.94853, 6.82204], frames=8)
    right.lower(meters=0.05771, drift_xy=[0.02135, -0.04125], turn_deg=[48.11479, 30.29858, 0.25881], frames=7)
    right.lower(meters=0.02954, drift_xy=[-0.01429, -0.01352], turn_deg=[-3.5419, 6.9472, -0.86041], frames=4)
    right.translate([-0.04113, -0.00528, 0.00449], turn_deg=[-33.77824, -9.66102, -2.26611], frames=4)
    right.translate([-0.08514, 0.0604, 0.06785], turn_deg=[-49.19116, -32.73148, 9.57077], frames=6)
    right.translate([-0.03338, 0.0666, 0.008], turn_deg=[-17.69593, -22.54845, 22.74286], frames=4)
    right.translate([0.02424, 0.02756, -0.03037], turn_deg=[-17.92538, -20.82939, 4.23872], frames=6)
    right.translate([0.00397, -0.00331, 0.00054], turn_deg=[-0.47595, -6.10182, 1.94871], frames=8)
    right.lower(meters=0.02843, drift_xy=[0.00225, 0.00359], turn_deg=[2.21873, 16.51825, -3.56056], frames=46)
    right.translate([-0.03396, 0.0139, 0.01572], turn_deg=[3.47967, -10.6777, 9.87096], frames=7)
    right.translate([0.0322, -0.00115, 0.00592], turn_deg=[-2.40584, -2.42062, -11.72349], frames=36)
    right.turn(rotvec_deg=[23.21444, 18.11606, 3.63083], drift_m=[-0.00195, -0.01369, 0.00044], frames=21)
    right.translate([0.00589, -0.01013, -0.0018], turn_deg=[3.55924, 1.26487, 0.18783], frames=36)
    right.translate([0.03607, -0.03889, 0.00646], turn_deg=[35.67253, 32.31133, 0.20532], frames=17)
    right.open_at(frame=549)
    right.approach_grasp(start=550, at=559, locate=lambda: sample_grasp_pose('brush'))
    right.close_at(frame=559)
    right.lift(meters=0.01643, drift_xy=[-0.0124, 0.00373], turn_deg=[8.40641, -3.07231, 8.99501], frames=39)
    right.translate([-0.03859, 0.06092, -0.02308], turn_deg=[-48.26331, -35.12897, -13.53668], frames=18)
    right.lower(meters=0.01395, drift_xy=[-9e-05, 0.00877], turn_deg=[-7.00043, -2.51939, -2.58136], frames=15)
    right.translate([0.05748, -0.07825, 0.01857], turn_deg=[59.81301, 48.16067, -4.06685], frames=33)
    right.turn(rotvec_deg=[7.6231, 8.07694, 5.32135], drift_m=[0.00107, 0.00582, -0.01064], frames=11)
    right.translate([-0.02627, 0.01704, 0.00755], turn_deg=[-20.1593, 2.20927, 11.04009], frames=5)
    right.translate([-0.07594, 0.02359, -0.05972], turn_deg=[-49.05223, -41.16005, 9.9311], frames=9)
    right.lower(meters=0.03462, drift_xy=[-0.03152, 0.00545], turn_deg=[-0.80882, -0.73571, 8.05473], frames=8)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_use_tool_brush(right)
    phase_2_use_tool_brush(right)
    run_hands({'right': right}, frame_count=665, step=advance_frame)


perform()
