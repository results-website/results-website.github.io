from timed_hand import TimedHand, run_hands


def phase_1_carry_box(left, right):
    # 0–0.7 s · picks up the box from the table
    left.begin(frame=0, position=[0.17338, 0.143, 0.482], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.00698, -0.005, -0.01083], turn_deg=[3.18278, -1.63752, 0.67205], frames=12)
    left.lower(meters=0.08843, drift_xy=[0.07019, -0.01754], turn_deg=[31.64113, 17.44204, 9.29328], frames=8)
    right.begin(frame=0, position=[0.4879, -0.21205, 0.39066], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.01843, 0.01323, -0.01876], turn_deg=[-6.35496, 7.55437, 2.15195], frames=12)
    right.translate([0.0438, -0.01789, 0.01665], turn_deg=[-5.5817, 4.45532, -4.58966], frames=3)
    right.lift(meters=0.08952, drift_xy=[0.04389, -0.03279], turn_deg=[7.96861, -10.8808, 3.40523], frames=5)

def phase_2_carry_cloth(left, right):
    # 0.7–2.2 s · pulls out clothes from the box
    left.begin(frame=21, position=[0.27836, 0.12706, 0.3678], xyzw=[0.93651, 0.08636, -0.15682, -0.30149])
    left.translate([0.08398, 0.03126, -0.06147], turn_deg=[4.07992, 18.85795, 19.55552], frames=6)
    left.translate([0.07497, -0.00329, -0.03282], turn_deg=[-20.20962, 6.41999, 11.23771], frames=7)
    left.lift(meters=0.0227, drift_xy=[0.01291, 0.00199], turn_deg=[-4.35253, 0.43016, 1.54519], frames=31)
    right.begin(frame=21, position=[0.61129, -0.26338, 0.49317], xyzw=[0.9994, 0.00962, -0.01614, 0.02901])
    right.open_at(frame=23)
    right.translate([0.12851, -0.08766, -0.08326], turn_deg=[-7.82925, 40.39728, 1.52923], frames=11)
    right.lower(meters=0.0818, drift_xy=[0.03053, 0.01967], turn_deg=[-6.42414, 19.99595, 13.38089], frames=7)
    right.translate([-0.03195, 0.04602, -0.03812], turn_deg=[-0.07031, 4.62546, 18.07185], frames=7)
    right.begin(frame=62, position=[0.68589, -0.1277, 0.55037], xyzw=[-0.87494, -0.45908, 0.15167, -0.0268])
    right.translate([-0.02793, 0.081, 0.0394], turn_deg=[18.70367, -1.32995, 9.92425], frames=3)

def phase_3_carry_cloth(left, right):
    # 2.2–3.8 s · pulls out more clothes from the box
    left.begin(frame=66, position=[0.45937, 0.1554, 0.31154], xyzw=[0.86475, 0.20446, -0.45137, -0.08161])
    left.translate([0.07636, -0.0101, 0.04907], turn_deg=[-2.43469, -6.71858, 16.5708], frames=12)
    left.translate([-0.00398, -0.09762, -0.00291], turn_deg=[20.78734, -9.32087, -19.60676], frames=18)
    left.open_at(frame=102)
    left.translate([0.00572, -0.0611, 0.05706], turn_deg=[-20.34907, -5.46975, -2.2766], frames=11)
    left.close_at(frame=110)
    left.lower(meters=0.03419, drift_xy=[0.00865, 0.0204], turn_deg=[11.14624, 10.20688, 1.23085], frames=6)
    right.begin(frame=77, position=[0.61344, -0.09275, 0.43862], xyzw=[-0.74311, -0.5786, 0.3172, -0.11133])
    right.translate([0.05682, -0.13541, -0.00888], turn_deg=[-3.36828, -7.07861, -23.46109], frames=3)
    right.translate([0.02991, -0.13352, -0.06624], turn_deg=[-11.88048, 7.51111, -24.6167], frames=3)
    right.lower(meters=0.06148, drift_xy=[-0.01188, -0.03032], turn_deg=[-10.48011, 16.91307, -10.40429], frames=5)
    right.translate([-0.03271, -0.04498, 0.0066], turn_deg=[-11.57331, 5.68404, -18.547], frames=5)
    right.lift(meters=0.06478, drift_xy=[0.0209, 0.03657], turn_deg=[15.27414, -17.73459, 9.51169], frames=3)
    right.approach_grasp(start=85, at=100, locate=lambda: sample_grasp_pose('cloth'))
    right.close_at(frame=100)
    right.translate([-0.01797, 0.15077, 0.13991], turn_deg=[7.4643, -41.21272, 20.79531], frames=4)
    right.translate([-0.04986, 0.16318, -0.02934], turn_deg=[-4.25544, -6.23517, 25.2946], frames=5)
    right.translate([-0.04816, -0.00221, -0.0431], turn_deg=[-9.6887, 20.27404, 21.32372], frames=4)
    right.open_at(frame=111)
    right.translate([0.06881, -0.13026, -0.05232], turn_deg=[-25.44656, -8.20341, -42.04655], frames=4)

def phase_4_carry_box(left, right):
    # 3.8–4.5 s · puts the box on the table
    left.begin(frame=114, position=[0.53993, 0.01329, 0.35496], xyzw=[0.9062, 0.20779, -0.3302, -0.16309])
    left.translate([-0.03547, 0.01414, -0.01214], turn_deg=[7.70821, -0.9461, -8.52764], frames=14)
    left.translate([-0.10072, 0.02881, 0.0184], turn_deg=[3.24762, -5.66498, -14.42272], frames=6)
    right.begin(frame=114, position=[0.63916, -0.28376, 0.35216], xyzw=[0.87886, 0.088, -0.37652, 0.27946])
    right.translate([-0.03836, 0.01432, 0.01466], turn_deg=[-14.46201, -19.5597, 1.64675], frames=10)
    right.translate([0.02313, -0.06358, 0.01091], turn_deg=[9.9586, 9.21498, -3.04553], frames=7)
    right.translate([-0.01758, 0.03634, 0.02906], turn_deg=[1.40929, -8.31721, 5.95467], frames=3)

def phase_5_other_cloth(left, right):
    # 4.5–6.4 s · spreads the clothes on the table
    left.begin(frame=135, position=[0.38395, 0.06112, 0.36581], xyzw=[0.92854, 0.06641, -0.2083, -0.30003])
    left.translate([-0.07003, -0.02998, 0.05358], turn_deg=[-15.79046, -13.26753, -0.18458], frames=8)
    left.translate([-0.05786, 0.0293, 0.00838], turn_deg=[-6.27482, -1.35109, -5.74041], frames=5)
    left.translate([0.04535, 0.02361, -0.01792], turn_deg=[5.88112, 11.79396, 16.6023], frames=7)
    left.lower(meters=0.029, drift_xy=[-0.01557, -0.01331], turn_deg=[13.80502, -5.99821, 4.03243], frames=2)
    left.open_at(frame=162)
    left.translate([-0.13984, -0.07116, -0.09706], turn_deg=[15.97682, -2.9613, -27.78949], frames=5)
    left.lower(meters=0.0593, drift_xy=[-0.04893, -0.00351], turn_deg=[10.15443, 15.5776, -8.32247], frames=4)
    left.translate([0.05425, 0.00029, -0.00731], turn_deg=[-14.10846, 11.59586, 4.70363], frames=25)
    right.begin(frame=135, position=[0.55965, -0.21099, 0.46239], xyzw=[-0.93275, -0.11809, 0.13109, -0.31441])
    right.close_at(frame=137)
    right.translate([-0.25067, 0.18787, 0.13223], turn_deg=[12.27257, -36.85057, 57.15389], frames=5)
    right.translate([-0.12609, 0.04041, 0.02006], turn_deg=[7.92384, -7.31984, 18.29289], frames=4)
    right.begin(frame=157, position=[0.38863, 0.00565, 0.43029], xyzw=[-0.88453, -0.42394, -0.16838, -0.09765])
    right.translate([0.08885, -0.06282, -0.1044], turn_deg=[-14.64733, 28.64191, -24.98268], frames=8)
    right.open_at(frame=181)
    right.translate([-0.00253, 0.00097, 0.00743], turn_deg=[7.38193, 1.52583, 3.45505], frames=26)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_box(left, right)
    phase_2_carry_cloth(left, right)
    phase_3_carry_cloth(left, right)
    phase_4_carry_box(left, right)
    phase_5_other_cloth(left, right)
    run_hands({'left': left, 'right': right}, frame_count=195, step=advance_frame)


perform()
