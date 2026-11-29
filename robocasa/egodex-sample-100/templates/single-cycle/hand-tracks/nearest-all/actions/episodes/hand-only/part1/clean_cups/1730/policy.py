from timed_hand import TimedHand, run_hands


def phase_1_carry_blue_cup(left, right):
    # 0–0.4 s · picks up blue cup
    left.begin(frame=0, position=[0.50064, 0.03315, 0.23579], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=11)
    right.begin(frame=0, position=[0.39913, 0.03148, 0.18473], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.10054, drift_xy=[0.0118, -0.03137], turn_deg=[42.56229, -17.88138, -9.57182], frames=11)

def phase_2_operate_fixture_blue_cup(left, right):
    # 0.4–1.8 s · twists blue cup
    left.begin(frame=12, position=[0.49914, 0.03251, 0.23662], xyzw=[0.99999, -0.00406, 0.0015, 0.00206])
    left.translate([-0.02362, -0.05013, -0.01238], turn_deg=[9.19091, -9.36258, -2.50237], frames=22)
    left.translate([0.00937, -0.00143, -0.00036], turn_deg=[-1.04059, 1.36463, 1.73545], frames=19)
    right.begin(frame=12, position=[0.41395, -0.00262, 0.28446], xyzw=[0.915, -0.08741, 0.16177, -0.3591])
    right.lower(meters=0.01784, drift_xy=[0.01538, 0.0038], turn_deg=[-8.96555, -1.04813, -7.50572], frames=14)
    right.open_at(frame=27)
    right.translate([0.03641, -0.01443, -0.0099], turn_deg=[8.38087, 19.64287, -9.03433], frames=6)
    right.close_at(frame=34)
    right.turn(rotvec_deg=[-4.74764, -8.80492, 2.041], drift_m=[-0.00809, 0.00777, 0.00582], frames=9)
    right.translate([0.02839, -0.01319, -0.00114], turn_deg=[13.97944, 21.46451, -5.53047], frames=5)
    right.translate([-0.03989, 0.02703, 0.00166], turn_deg=[-16.8062, -28.11936, 10.84486], frames=7)

def phase_3_operate_fixture_blue_cup(left, right):
    # 1.8–2.8 s · twists blue cup again
    left.begin(frame=54, position=[0.48412, -0.01928, 0.224], xyzw=[0.99492, -0.0119, 0.07081, -0.07051])
    left.hold(frames=29)
    right.begin(frame=54, position=[0.44858, 0.00322, 0.26781], xyzw=[0.93061, -0.16322, 0.15776, -0.28713])
    right.translate([0.02434, -0.02473, 0.00535], turn_deg=[19.63462, 18.62284, -3.79633], frames=7)
    right.translate([-0.01964, 0.01642, 0.00259], turn_deg=[-6.39575, -8.9121, 5.77575], frames=7)
    right.translate([0.02013, -0.00451, -0.01989], turn_deg=[-2.32096, 11.80193, -5.84525], frames=8)
    right.translate([-0.02635, 0.02056, -0.00278], turn_deg=[-17.821, -20.58638, 5.31274], frames=7)

def phase_4_operate_fixture_blue_cup(left, right):
    # 2.8–4.5 s · twists blue cup again
    left.begin(frame=84, position=[0.48064, -0.0146, 0.22868], xyzw=[0.9927, -0.00846, 0.09885, -0.06859])
    left.translate([-0.00203, -0.00121, -0.00944], turn_deg=[6.38809, -1.56315, -0.27202], frames=41)
    left.translate([0.02527, 0.0264, 0.01952], turn_deg=[-36.12608, 40.29725, -7.50632], frames=9)
    right.begin(frame=84, position=[0.45112, 0.00762, 0.25234], xyzw=[0.94511, -0.171, 0.15566, -0.23086])
    right.open_at(frame=103)
    right.close_at(frame=120)
    right.translate([-0.01166, -0.00068, 0.00847], turn_deg=[2.4139, -3.01092, 4.38611], frames=37)
    right.translate([0.01845, -0.03496, 0.02676], turn_deg=[23.04031, 10.03731, -4.52444], frames=13)

def phase_5_operate_fixture_blue_cup(left, right):
    # 4.5–5.8 s · twists blue cup again
    left.begin(frame=135, position=[0.50363, 0.00959, 0.23721], xyzw=[0.92977, -0.11281, -0.26757, 0.2263])
    left.open_at(frame=142)
    left.lower(meters=0.01607, drift_xy=[-0.00907, -0.01219], turn_deg=[-0.88622, 13.15839, -11.80734], frames=38)
    right.begin(frame=135, position=[0.45912, -0.02544, 0.28386], xyzw=[0.87912, -0.2179, 0.04794, -0.42115])
    right.open_at(frame=153)
    right.lower(meters=0.048, drift_xy=[0.02404, 0.00692], turn_deg=[-13.91357, 17.91578, -5.28965], frames=20)
    right.translate([-0.02793, 0.02521, -0.00017], turn_deg=[-12.06439, -12.73611, 10.71952], frames=18)

def phase_6_carry_blue_cup(left, right):
    # 5.8–7.8 s · carries blue cup to left side
    left.begin(frame=174, position=[0.4946, -0.00246, 0.2212], xyzw=[0.87477, -0.18312, -0.39296, 0.21639])
    left.translate([0.01983, 0.02967, 0.0197], turn_deg=[-8.85997, -3.08424, 13.72084], frames=21)
    left.lift(meters=0.02078, drift_xy=[-0.0054, 0.01478], turn_deg=[-29.2438, 11.64804, -15.86602], frames=14)
    left.hold(frames=19)
    left.lift(meters=0.01973, drift_xy=[-0.00459, 0.0045], turn_deg=[15.37741, -15.49553, 11.41362], frames=5)
    right.begin(frame=174, position=[0.46266, 0.00235, 0.23135], xyzw=[0.95452, -0.2177, 0.05466, -0.19624])
    right.translate([-0.00354, 0.00214, -0.00741], turn_deg=[-6.57521, 0.02848, 0.42447], frames=22)
    right.lift(meters=0.05252, drift_xy=[-0.00829, -0.01956], turn_deg=[17.73328, -16.54766, -1.58701], frames=8)
    right.lower(meters=0.05274, drift_xy=[-0.00231, 0.02517], turn_deg=[-22.02583, 11.10234, 6.24906], frames=7)
    right.lift(meters=0.01843, drift_xy=[0.00412, -0.00664], turn_deg=[7.10603, -6.85783, -4.15559], frames=15)
    right.lower(meters=0.0424, drift_xy=[-0.00517, 0.00969], turn_deg=[-13.53247, 15.87637, 5.37066], frames=7)

def phase_7_carry_blue_cup(left):
    # 7.8–9.9 s · places blue cup on table
    left.begin(frame=234, position=[0.50876, 0.0718, 0.31343], xyzw=[0.85537, -0.19893, -0.26004, 0.40143])
    left.translate([0.02843, 0.06942, 0.02175], turn_deg=[-0.17673, -7.16206, 18.26384], frames=4)
    left.translate([0.07235, 0.08533, -0.09324], turn_deg=[3.24983, 21.20931, 2.65034], frames=9)
    left.lower(meters=0.02553, drift_xy=[0.00276, -0.0073], turn_deg=[7.67537, 8.72826, -6.07199], frames=15)
    left.open_at(frame=264)
    left.lift(meters=0.03271, drift_xy=[-0.01133, 0.00127], turn_deg=[-4.06135, -14.25807, 4.06648], frames=6)
    left.approach_grasp(start=265, at=271, locate=lambda: sample_grasp_pose('blue cup'))
    left.close_at(frame=271)
    left.translate([-0.04712, -0.05307, 0.04807], turn_deg=[17.04686, -29.7903, 24.58891], frames=5)
    left.translate([-0.06303, -0.1711, -0.01875], turn_deg=[37.44764, -0.18752, -14.96536], frames=7)
    left.open_at(frame=286)
    left.translate([0.03917, -0.08436, -0.04833], turn_deg=[30.66518, 6.66898, 5.67453], frames=8)
    left.translate([0.02159, -0.01218, -0.00322], turn_deg=[-5.50871, 0.29791, 2.91453], frames=8)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_blue_cup(left, right)
    phase_2_operate_fixture_blue_cup(left, right)
    phase_3_operate_fixture_blue_cup(left, right)
    phase_4_operate_fixture_blue_cup(left, right)
    phase_5_operate_fixture_blue_cup(left, right)
    phase_6_carry_blue_cup(left, right)
    phase_7_carry_blue_cup(left)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
