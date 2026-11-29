from timed_hand import TimedHand, run_hands


def phase_1_other_lego_block(left, right):
    # 0–0.5 s · hands reach towards stack of lego blocks
    left.begin(frame=0, position=[0.49281, 0.0917, 0.24636], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=12)
    left.translate([-0.04954, -0.08347, 0.06195], turn_deg=[-15.77959, -7.88808, -10.55476], frames=14)
    right.begin(frame=0, position=[0.47301, -0.05092, 0.32616], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=14)

def phase_2_other_lego_block(left, right):
    # 0.5–1.2 s · hands pull apart top two lego blocks
    left.begin(frame=15, position=[0.44486, 0.00983, 0.31417], xyzw=[0.98219, -0.09063, 0.06934, 0.14928])
    left.translate([0.02014, 0.03995, 0.04591], turn_deg=[-17.07315, -3.91001, 10.30006], frames=12)
    left.translate([0.06773, 0.05933, -0.06355], turn_deg=[17.8078, 11.83344, 25.53823], frames=8)
    right.begin(frame=15, position=[0.47132, -0.04818, 0.32807], xyzw=[0.99996, 0.00022, 0.00539, -0.00744])
    right.translate([-0.00229, 0.00795, -0.00862], turn_deg=[-1.87752, 2.92456, 2.05451], frames=6)
    right.open_at(frame=23)
    right.translate([-0.03207, 0.05676, -0.05171], turn_deg=[-12.73882, 18.44687, 12.53813], frames=9)
    right.close_at(frame=32)
    right.lift(meters=0.01592, drift_xy=[0.00805, 0.0005], turn_deg=[7.07682, 0.12569, -4.56975], frames=5)

def phase_3_other_lego_block(left, right):
    # 1.2–1.6 s · hands place green lego block on table
    left.begin(frame=36, position=[0.54176, 0.12173, 0.27969], xyzw=[-0.96505, -0.23737, -0.08378, -0.07286])
    left.lower(meters=0.05421, drift_xy=[0.00978, 0.03543], turn_deg=[19.93703, 7.93279, 6.31417], frames=11)
    right.begin(frame=36, position=[0.45242, 0.00597, 0.29617], xyzw=[0.98098, 0.08553, -0.17124, 0.03229])
    right.translate([0.07419, -0.13178, 0.02878], turn_deg=[12.14218, 0.40159, -26.11455], frames=11)

def phase_4_other_lego_block(left, right):
    # 1.6–2 s · hands place yellow lego block on table
    left.begin(frame=48, position=[0.55251, 0.16024, 0.21965], xyzw=[-0.94857, -0.28039, -0.0578, 0.1351])
    left.translate([-0.00391, -0.02128, 0.00277], turn_deg=[12.29661, -6.00492, -3.42577], frames=4)
    left.open_at(frame=55)
    left.translate([-0.05715, -0.13378, 0.01004], turn_deg=[3.67238, -10.04962, -25.96582], frames=7)
    right.begin(frame=48, position=[0.53731, -0.14286, 0.31331], xyzw=[0.96631, -0.14172, -0.18777, -0.10446])
    right.translate([0.01872, -0.08455, -0.05792], turn_deg=[12.85196, 25.41688, -14.04981], frames=11)

def phase_5_other_lego_block(left, right):
    # 2–2.5 s · hands disassemble blue and white lego blocks
    left.begin(frame=60, position=[0.47498, -0.01812, 0.22193], xyzw=[0.94, 0.01885, 0.2765, -0.19896])
    left.lower(meters=0.02196, drift_xy=[-0.00656, -0.00895], turn_deg=[9.99982, 1.01301, -0.97102], frames=4)
    left.close_at(frame=69)
    left.lift(meters=0.02783, drift_xy=[0.01065, 0.00497], turn_deg=[-25.11613, 11.99634, 8.59692], frames=10)
    right.begin(frame=60, position=[0.55253, -0.24073, 0.25616], xyzw=[-0.86411, 0.30933, 0.37076, 0.14202])
    right.lift(meters=0.01699, drift_xy=[-0.00216, -0.0067], turn_deg=[-18.0855, -1.84978, -7.52104], frames=4)
    right.translate([-0.00306, 0.05605, 0.00091], turn_deg=[33.60455, 2.85322, 21.72988], frames=5)
    right.lower(meters=0.03124, drift_xy=[0.00881, -0.01088], turn_deg=[-0.74745, 7.09691, -4.19686], frames=5)

def phase_6_other_lego_block(left, right):
    # 2.5–3 s · hands place blue lego block on table
    left.begin(frame=75, position=[0.4782, -0.02252, 0.22747], xyzw=[0.98648, 0.08197, 0.12342, -0.07011])
    left.open_at(frame=77)
    left.translate([0.02882, 0.08797, 0.03547], turn_deg=[-6.56395, 9.07679, 0.04242], frames=14)
    right.begin(frame=75, position=[0.55848, -0.21628, 0.24201], xyzw=[-0.84381, 0.2256, 0.44548, 0.19656])
    right.translate([0.0024, -0.03519, 0.03304], turn_deg=[-24.50795, -13.35724, -15.62691], frames=8)
    right.translate([-0.01846, 0.05746, 0.03171], turn_deg=[0.14113, -5.78983, 14.80507], frames=3)
    right.translate([-0.05197, 0.09587, 0.00564], turn_deg=[-1.00982, 4.58533, 38.98108], frames=3)

def phase_7_other_lego_block(left, right):
    # 3–3.5 s · hands place green lego block on table
    left.begin(frame=90, position=[0.49978, 0.07387, 0.2595], xyzw=[0.99782, 0.05904, 0.02417, -0.01674])
    left.close_at(frame=103)
    left.translate([-0.02422, 0.03065, -0.00635], turn_deg=[-4.75824, 15.90347, -9.21556], frames=15)
    right.begin(frame=90, position=[0.4446, -0.04826, 0.29659], xyzw=[0.94536, 0.11165, -0.29943, 0.06453])
    right.translate([-0.1025, 0.09538, -0.06953], turn_deg=[-16.74946, 9.76841, 29.57755], frames=7)
    right.open_at(frame=101)
    right.translate([0.02605, -0.00861, 0.0084], turn_deg=[3.38188, -11.67362, -7.9205], frames=8)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_lego_block(left, right)
    phase_2_other_lego_block(left, right)
    phase_3_other_lego_block(left, right)
    phase_4_other_lego_block(left, right)
    phase_5_other_lego_block(left, right)
    phase_6_other_lego_block(left, right)
    phase_7_other_lego_block(left, right)
    run_hands({'left': left, 'right': right}, frame_count=106, step=advance_frame)


perform()
