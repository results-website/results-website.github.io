from timed_hand import TimedHand, run_hands


def phase_1_other_paper_towel_holder(left, right):
    # 0–0.6 s · hands move toward the paper towel holder
    left.begin(frame=0, position=[0.35399, 0.09334, 0.26443], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=5)
    left.hold(frames=11)
    left.translate([0.06257, -0.03398, 0.00341], turn_deg=[12.17877, 8.63729, 6.7463], frames=6)
    right.begin(frame=0, position=[0.3314, -0.06396, 0.24451], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=12)
    right.translate([0.04331, 0.02222, 0.01962], turn_deg=[-22.91697, -3.47145, 3.52564], frames=5)

def phase_2_other_paper_towel_holder(left, right):
    # 0.6–1.8 s · hands hold and rotate the paper towel holder
    left.begin(frame=18, position=[0.446, 0.04376, 0.26495], xyzw=[0.99019, 0.07294, -0.0816, -0.08691])
    left.translate([0.0544, -0.03281, -0.03895], turn_deg=[5.00092, -3.49731, 2.38706], frames=7)
    left.turn(rotvec_deg=[10.31154, -11.91356, 2.30293], drift_m=[0.00756, 0.00053, -0.00492], frames=28)
    right.begin(frame=18, position=[0.40774, -0.02944, 0.27775], xyzw=[0.96438, 0.01893, 0.05053, 0.25894])
    right.translate([0.09253, 0.0084, -0.01582], turn_deg=[-5.9186, -10.34781, -15.87277], frames=8)
    right.close_at(frame=35)
    right.turn(rotvec_deg=[21.93325, 10.5987, 6.85167], drift_m=[0.00211, 0.00462, 0.00107], frames=14)
    right.open_at(frame=44)
    right.close_at(frame=52)
    right.turn(rotvec_deg=[-20.38832, -10.87112, -10.01459], drift_m=[-0.00622, -0.0015, 0.00364], frames=13)

def phase_3_other_paper_towel(right):
    # 1.8–3.3 s · right hand pulls out a piece of paper towel
    right.begin(frame=54, position=[0.49403, -0.01318, 0.26946], xyzw=[0.94026, -0.1558, 0.10238, 0.28488])
    right.open_at(frame=59)
    right.translate([-0.00777, 0.02019, -0.00043], turn_deg=[7.58805, -3.72062, 10.52541], frames=13)
    right.approach_grasp(start=63, at=78, locate=lambda: sample_grasp_pose('paper towel'))
    right.close_at(frame=78)
    right.translate([-0.01625, -0.01125, -0.00973], turn_deg=[-26.14553, -2.48967, -0.78467], frames=19)
    right.lift(meters=0.05858, drift_xy=[0.00898, -0.02425], turn_deg=[9.57732, -13.40947, -4.45465], frames=8)
    right.translate([0.00795, -0.03872, 0.00232], turn_deg=[-2.57196, 6.66195, -5.69729], frames=4)

def phase_4_other_paper_towel(left, right):
    # 3.3–4.7 s · hands let go of the paper towel and spread fingers apart
    left.begin(frame=99, position=[0.51429, 0.01551, 0.21955], xyzw=[0.96358, 0.1513, 0.05398, -0.21379])
    left.open_at(frame=111)
    left.translate([-0.00332, 0.0035, 0.00896], turn_deg=[-1.82865, -1.55242, 0.70453], frames=13)
    left.close_at(frame=119)
    left.lift(meters=0.1247, drift_xy=[-0.05648, 0.06291], turn_deg=[-21.17033, -15.29463, 2.38789], frames=8)
    left.translate([-0.09704, 0.01427, -0.08814], turn_deg=[3.51311, 25.61029, -25.49053], frames=9)
    left.translate([-0.009, 0.0011, -0.01104], turn_deg=[0.8256, -3.99692, -3.99062], frames=11)
    right.begin(frame=99, position=[0.49721, -0.08904, 0.30006], xyzw=[0.88391, -0.16952, 0.16799, 0.40217])
    right.lower(meters=0.06942, drift_xy=[0.00962, -0.03422], turn_deg=[-6.59368, 17.76851, 0.08341], frames=6)
    right.open_at(frame=112)
    right.lower(meters=0.02145, drift_xy=[-0.00519, 0.00063], turn_deg=[-5.24552, 5.06902, 0.68616], frames=7)
    right.lift(meters=0.07807, drift_xy=[-0.04006, 0.01564], turn_deg=[4.24206, -14.62047, 5.81247], frames=7)
    right.translate([-0.07412, 0.04056, 0.02705], turn_deg=[23.68033, -5.39834, 13.50986], frames=5)
    right.lower(meters=0.07139, drift_xy=[-0.06369, 0.01126], turn_deg=[17.39675, 25.51397, 7.68581], frames=7)
    right.close_at(frame=138)
    right.turn(rotvec_deg=[13.8862, 3.89091, -1.31644], drift_m=[0.00462, -0.00857, 0.00201], frames=9)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_paper_towel_holder(left, right)
    phase_2_other_paper_towel_holder(left, right)
    phase_3_other_paper_towel(right)
    phase_4_other_paper_towel(left, right)
    run_hands({'left': left, 'right': right}, frame_count=143, step=advance_frame)


perform()
