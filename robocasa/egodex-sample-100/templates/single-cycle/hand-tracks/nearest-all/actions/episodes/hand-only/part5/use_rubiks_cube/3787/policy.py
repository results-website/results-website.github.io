from timed_hand import TimedHand, run_hands


def phase_1_carry_rubik_s_cube(left, right):
    # 0–0.2 s · Person picks up the Rubik's cube.
    left.begin(frame=0, position=[0.52747, 0.03226, 0.23776], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=4)
    left.translate([-0.01964, -0.01414, 0.00111], turn_deg=[0.53924, 1.20032, -15.36975], frames=5)
    right.begin(frame=0, position=[0.49479, -0.07347, 0.2738], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.00022, 0.02661, -0.0227], turn_deg=[2.65303, 12.99493, 19.15336], frames=5)

def phase_2_other_rubik_s_cube(left, right):
    # 0.2–5.3 s · Person manipulates the Rubik's cube with both hands.
    left.begin(frame=6, position=[0.49, 0.00996, 0.22588], xyzw=[0.98085, -0.18445, -0.01163, -0.06147])
    left.lower(meters=0.01848, drift_xy=[-0.01007, -0.00365], turn_deg=[15.72513, -3.40341, -7.56588], frames=3)
    left.close_at(frame=31)
    left.lift(meters=0.05202, drift_xy=[0.00207, 0.00085], turn_deg=[-35.74161, 8.06624, 2.60752], frames=26)
    left.translate([0.00483, 0.00435, 0.00618], turn_deg=[-5.03637, -0.19341, 2.34084], frames=60)
    left.turn(rotvec_deg=[13.09204, -26.06751, 21.95599], drift_m=[0.00874, 0.01003, 0.01006], frames=17)
    left.open_at(frame=114)
    left.translate([-0.03064, -0.03015, -0.03377], turn_deg=[14.26211, 12.87375, -22.34116], frames=7)
    left.close_at(frame=133)
    left.translate([0.02181, 0.0134, -0.01903], turn_deg=[10.51405, -4.60141, 11.64924], frames=38)
    right.begin(frame=6, position=[0.48752, -0.03551, 0.24401], xyzw=[-0.96703, -0.21322, 0.1362, 0.02892])
    right.translate([-0.01424, 0.01427, 0.00885], turn_deg=[13.69319, 5.83905, 16.81014], frames=26)
    right.open_at(frame=55)
    right.turn(rotvec_deg=[-11.27616, -9.11727, -3.41845], drift_m=[-0.00234, 0.01152, 0.00115], frames=46)
    right.lift(meters=0.01714, drift_xy=[-0.00723, -0.0019], turn_deg=[18.9685, 6.14914, 9.28119], frames=5)
    right.close_at(frame=104)
    right.translate([0.02683, -0.01729, -0.02682], turn_deg=[-22.87754, -2.03226, -21.24277], frames=25)
    right.turn(rotvec_deg=[13.7608, 0.88809, 2.38241], drift_m=[-0.00139, -0.00384, 0.0129], frames=10)
    right.translate([-0.01711, 0.02266, 0.00041], turn_deg=[2.11006, 0.98453, 13.9798], frames=11)
    right.lower(meters=0.04284, drift_xy=[0.00436, 0.00672], turn_deg=[-33.99112, -5.67518, -4.03625], frames=15)
    right.turn(rotvec_deg=[9.15547, 5.4104, 4.07006], drift_m=[-0.00587, 0.0047, 0.00655], frames=13)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_rubik_s_cube(left, right)
    phase_2_other_rubik_s_cube(left, right)
    run_hands({'left': left, 'right': right}, frame_count=158, step=advance_frame)


perform()
