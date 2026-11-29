from timed_hand import TimedHand, run_hands


def phase_1_other_power_strip(left, right):
    # 0–0.8 s · person moves hands toward power strip
    left.begin(frame=0, position=[0.31608, 0.10062, 0.28939], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=13)
    left.translate([0.08559, -0.05173, 0.04558], turn_deg=[5.18534, -5.09234, 3.91353], frames=10)
    right.begin(frame=0, position=[0.26873, -0.08148, 0.2627], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.01695, drift_xy=[0.00799, 0.00709], turn_deg=[-2.56556, -2.82544, 1.08218], frames=15)
    right.translate([0.05184, 0.04732, -0.00026], turn_deg=[-46.08485, -35.48664, 5.11245], frames=8)

def phase_2_other_power_strip(left, right):
    # 0.8–1.3 s · person holds power strip
    left.begin(frame=24, position=[0.42426, 0.03181, 0.32754], xyzw=[0.99564, 0.03403, 0.06276, -0.06003])
    left.open_at(frame=27)
    left.lower(meters=0.07018, drift_xy=[0.05211, -0.03522], turn_deg=[18.44305, -7.89462, 2.75355], frames=7)
    left.lower(meters=0.02501, drift_xy=[0.00602, 0.00077], turn_deg=[8.32011, -6.77169, 2.4848], frames=7)
    right.begin(frame=24, position=[0.34743, -0.01544, 0.26585], xyzw=[0.82716, 0.05568, 0.34385, 0.441])
    right.translate([0.04173, 0.02296, -0.04582], turn_deg=[-12.98268, -2.50367, -3.48247], frames=6)
    right.hold(frames=8)

def phase_3_other_white_plug(left, right):
    # 1.3–2 s · person plugs white plug into power strip
    left.begin(frame=39, position=[0.48326, -0.00151, 0.23188], xyzw=[0.93521, 0.07778, 0.19162, -0.28744])
    left.hold(frames=20)
    right.begin(frame=39, position=[0.38917, 0.01491, 0.21828], xyzw=[0.76731, 0.05416, 0.35811, 0.5292])
    right.lift(meters=0.04984, drift_xy=[0.01782, -0.00273], turn_deg=[14.63276, -6.063, 0.81689], frames=9)
    right.translate([0.06457, -0.01395, 0.0203], turn_deg=[40.40284, 30.42844, -10.84992], frames=11)

def phase_4_other_white_plug(left, right):
    # 2–3.9 s · person adjusts white plug on power strip
    left.begin(frame=60, position=[0.48338, -9e-05, 0.23158], xyzw=[0.92027, 0.07669, 0.23049, -0.30676])
    left.lift(meters=0.01557, drift_xy=[-0.00993, 0.00326], turn_deg=[-6.08911, 9.40522, -2.58099], frames=56)
    right.begin(frame=60, position=[0.47931, -0.00214, 0.28566], xyzw=[0.97747, -0.12006, 0.10486, 0.13837])
    right.turn(rotvec_deg=[-14.0744, -0.43131, 1.53601], drift_m=[-0.01368, -0.00542, -0.00567], frames=56)

def phase_5_other_power_strip(left, right):
    # 3.9–4.1 s · person lets go of power strip
    left.begin(frame=117, position=[0.46833, 0.01284, 0.26748], xyzw=[0.95575, 0.0572, 0.15531, -0.2432])
    left.close_at(frame=120)
    left.translate([-0.03924, 0.02944, 0.03624], turn_deg=[-7.32791, -3.45659, 2.78744], frames=5)
    right.begin(frame=117, position=[0.44823, -0.01787, 0.293], xyzw=[0.95423, -0.09064, 0.13044, 0.2534])
    right.open_at(frame=121)
    right.translate([-0.06518, -0.02914, 0.02858], turn_deg=[6.96528, -4.3724, 5.35594], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_power_strip(left, right)
    phase_2_other_power_strip(left, right)
    phase_3_other_white_plug(left, right)
    phase_4_other_white_plug(left, right)
    phase_5_other_power_strip(left, right)
    run_hands({'left': left, 'right': right}, frame_count=126, step=advance_frame)


perform()
