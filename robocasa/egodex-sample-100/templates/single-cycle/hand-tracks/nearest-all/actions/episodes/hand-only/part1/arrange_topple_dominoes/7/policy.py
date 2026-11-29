from timed_hand import TimedHand, run_hands


def phase_1_other_dominoes(left, right):
    # 0–0.7 s · arranging dominoes on table
    left.begin(frame=0, position=[0.49358, 0.08445, 0.23475], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=20)
    right.begin(frame=0, position=[0.41041, -0.28415, 0.32059], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00393, -0.00017, -0.00867], turn_deg=[-3.02288, 3.04919, -4.3709], frames=9)
    right.translate([0.05758, 0.06608, -0.03654], turn_deg=[-16.75819, 10.58791, 7.3871], frames=11)

def phase_2_other_dominoes(left, right):
    # 0.7–1.6 s · gathering dominoes together
    left.begin(frame=21, position=[0.49644, 0.08498, 0.23409], xyzw=[0.99993, -5e-05, -0.00049, 0.01172])
    left.translate([0.00359, -0.01671, 0.00731], turn_deg=[-2.90733, -2.71049, -2.65015], frames=6)
    left.open_at(frame=34)
    left.translate([-0.05422, -0.10962, 0.01237], turn_deg=[0.45207, -6.53001, -25.76444], frames=8)
    left.lower(meters=0.03747, drift_xy=[-0.01839, -0.00215], turn_deg=[12.05329, 7.19267, -0.53587], frames=12)
    right.begin(frame=21, position=[0.48089, -0.21275, 0.27006], xyzw=[0.9748, 0.02805, -0.11961, 0.18621])
    right.open_at(frame=25)
    right.translate([0.01245, 0.02442, -0.0218], turn_deg=[-8.13515, 9.25094, 5.53432], frames=6)
    right.translate([-0.05087, 0.08405, 0.00955], turn_deg=[19.09544, 3.80626, 13.08358], frames=13)
    right.close_at(frame=45)
    right.translate([-0.00373, 0.04616, -0.02261], turn_deg=[-22.75866, -2.14492, 3.96068], frames=7)

def phase_3_other_dominoes(left, right):
    # 1.6–2.7 s · spreading dominoes out
    left.begin(frame=48, position=[0.42815, -0.04231, 0.21617], xyzw=[0.96538, -0.25544, -0.01724, -0.04996])
    left.translate([0.0504, 0.04898, 0.03394], turn_deg=[-12.05224, -6.04162, -3.49503], frames=13)
    left.translate([0.01139, -0.04421, 0.00871], turn_deg=[-1.12984, -6.404, -9.94862], frames=9)
    left.close_at(frame=73)
    left.translate([-0.00977, 0.03529, -0.03143], turn_deg=[14.33387, 5.53825, 11.57359], frames=10)
    right.begin(frame=48, position=[0.44262, -0.04954, 0.23444], xyzw=[-0.9035, -0.21601, 0.19619, -0.3139])
    right.translate([0.02271, 0.04255, 0.01306], turn_deg=[2.43924, -3.02671, 5.93167], frames=12)
    right.open_at(frame=64)
    right.translate([-0.07271, -0.03922, 0.01817], turn_deg=[-1.90207, -4.54072, 7.05718], frames=9)
    right.lower(meters=0.03524, drift_xy=[-0.01764, 0.02837], turn_deg=[-15.25697, 2.31233, 17.47664], frames=5)
    right.translate([0.0223, 0.01251, -0.00697], turn_deg=[-1.75924, 1.62742, -3.29473], frames=6)

def phase_4_other_dominoes(left, right):
    # 2.7–4 s · picking up dominoes
    left.begin(frame=81, position=[0.4738, 0.00409, 0.22529], xyzw=[0.9605, -0.26854, 0.0214, -0.06979])
    left.translate([0.00777, 0.07567, 0.04858], turn_deg=[-27.50904, -2.09541, 11.83121], frames=20)
    left.translate([-0.0012, 0.00425, -0.00741], turn_deg=[1.93641, 0.15846, 0.28954], frames=18)
    right.begin(frame=81, position=[0.40064, -0.00573, 0.22357], xyzw=[-0.78058, -0.39426, 0.13993, -0.4644])
    right.close_at(frame=94)
    right.translate([0.03343, 0.01591, 0.03339], turn_deg=[17.40821, -6.58333, -1.17162], frames=14)
    right.translate([0.03867, -0.03791, 0.00998], turn_deg=[6.44313, -0.814, -6.74497], frames=6)
    right.translate([0.02598, -0.03865, 0.00649], turn_deg=[7.53429, 3.17548, -13.18513], frames=18)

def phase_5_other_domino(left):
    # 4–6.3 s · placing domino down
    left.begin(frame=120, position=[0.48064, 0.08432, 0.26636], xyzw=[0.97438, -0.15356, 0.09094, 0.13689])
    left.open_at(frame=147)
    left.close_at(frame=167)
    left.translate([0.01602, 0.03372, 0.02349], turn_deg=[-4.7438, -8.57298, 12.44365], frames=68)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_dominoes(left, right)
    phase_2_other_dominoes(left, right)
    phase_3_other_dominoes(left, right)
    phase_4_other_dominoes(left, right)
    phase_5_other_domino(left)
    run_hands({'left': left, 'right': right}, frame_count=193, step=advance_frame)


perform()
