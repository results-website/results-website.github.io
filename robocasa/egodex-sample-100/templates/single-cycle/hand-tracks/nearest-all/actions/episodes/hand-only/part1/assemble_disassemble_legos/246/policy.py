from timed_hand import TimedHand, run_hands


def phase_1_carry_green_block(left, right):
    # 0–0.6 s · picks up green block
    left.begin(frame=0, position=[0.28955, 0.12441, 0.21993], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lift(meters=0.01906, drift_xy=[0.01449, -0.01023], turn_deg=[4.74465, -3.3732, -1.12351], frames=17)
    right.begin(frame=0, position=[0.34895, -0.00502, 0.25104], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=10)
    right.lift(meters=0.0521, drift_xy=[0.03942, -0.01163], turn_deg=[-9.14802, -10.15282, -7.45614], frames=7)

def phase_2_other_green_block(left, right):
    # 0.6–2.2 s · holds green block
    left.begin(frame=18, position=[0.31839, 0.10783, 0.2494], xyzw=[0.99833, -0.00249, 0.03967, -0.042])
    left.translate([0.1312, -0.05984, 0.07649], turn_deg=[-0.36755, -12.25399, 16.42833], frames=11)
    left.translate([0.06527, -0.00645, -0.01497], turn_deg=[5.29063, 1.78933, 12.59946], frames=6)
    left.translate([0.02087, -0.01311, -0.01184], turn_deg=[-14.8358, 9.93336, 6.32813], frames=11)
    left.open_at(frame=49)
    left.translate([-0.01187, -0.00839, 0.01482], turn_deg=[-26.07217, 35.21956, -4.17515], frames=8)
    left.translate([-0.01145, -0.00669, -0.00279], turn_deg=[1.34468, 1.71932, -0.60081], frames=11)
    right.begin(frame=18, position=[0.4095, -0.02127, 0.31764], xyzw=[0.98473, -0.07591, 0.10794, 0.11351])
    right.translate([0.16229, -0.02629, -0.03452], turn_deg=[-33.64865, 3.52861, -20.36425], frames=11)
    right.lower(meters=0.0684, drift_xy=[0.04248, -0.01545], turn_deg=[7.0157, 9.70603, -7.02292], frames=9)
    right.lift(meters=0.0556, drift_xy=[-0.00525, 0.01057], turn_deg=[30.95403, -5.77547, 1.37984], frames=7)
    right.translate([-0.08021, 0.06135, 0.05112], turn_deg=[23.79662, 18.09016, 29.932], frames=8)
    right.translate([-0.01111, 0.01677, -0.01191], turn_deg=[-7.98214, -2.66787, 2.96203], frames=12)

def phase_3_carry_green_block(left, right):
    # 2.2–3.3 s · places green block on white block
    left.begin(frame=66, position=[0.5118, 0.01335, 0.30829], xyzw=[0.89641, 0.24978, -0.35493, 0.08992])
    left.turn(rotvec_deg=[14.51369, -11.7144, 3.47123], drift_m=[-0.00335, -0.00288, -0.01169], frames=8)
    left.translate([-0.03498, -0.00443, 0.01694], turn_deg=[-15.06378, 25.4563, -19.14132], frames=17)
    left.lower(meters=0.02788, drift_xy=[0.00996, -0.00044], turn_deg=[18.28529, -27.12981, 4.87791], frames=7)
    right.begin(frame=66, position=[0.51745, 0.02555, 0.30866], xyzw=[0.97704, 0.08135, -0.19439, 0.03138])
    right.lower(meters=0.02407, drift_xy=[7e-05, -0.0051], turn_deg=[-16.54392, -3.87985, 0.40415], frames=11)
    right.open_at(frame=78)
    right.translate([0.05226, -0.06637, 0.00247], turn_deg=[-15.33167, -20.65676, -24.1007], frames=5)
    right.translate([0.02348, -0.0831, -0.04702], turn_deg=[-19.32663, 5.41268, -14.55949], frames=5)
    right.lower(meters=0.02491, drift_xy=[-0.00195, -0.01962], turn_deg=[7.93813, 3.71915, 2.4688], frames=11)

def phase_4_carry_yellow_block(left, right):
    # 3.3–4.5 s · places yellow block on blue block
    left.begin(frame=99, position=[0.48065, 0.00311, 0.27973], xyzw=[0.95686, 0.21942, -0.17147, -0.08293])
    left.lower(meters=0.03534, drift_xy=[-0.00159, -0.00779], turn_deg=[13.30751, -13.96666, 1.85647], frames=35)
    right.begin(frame=99, position=[0.59131, -0.14755, 0.21767], xyzw=[-0.87912, 0.27032, 0.11501, -0.37531])
    right.lift(meters=0.03015, drift_xy=[-0.00513, 0.01268], turn_deg=[5.99681, -2.9581, 0.98934], frames=5)
    right.translate([-0.05294, 0.06474, 0.06277], turn_deg=[44.87416, 11.56732, 20.99471], frames=6)
    right.close_at(frame=115)
    right.translate([-0.02485, 0.02176, 0.0191], turn_deg=[9.37848, 1.31248, 10.82953], frames=5)
    right.lower(meters=0.03426, drift_xy=[0.00592, 0.02819], turn_deg=[-34.16902, -18.69142, -4.99999], frames=10)
    right.translate([-0.03615, 0.01156, -0.03161], turn_deg=[-9.81724, 6.74566, 8.79412], frames=9)

def phase_5_carry_blue_block(left, right):
    # 4.5–5.5 s · picks up blue block
    left.begin(frame=135, position=[0.47935, -0.00415, 0.24353], xyzw=[0.95038, 0.26266, -0.02961, -0.16405])
    left.translate([0.00477, 0.01835, 0.00074], turn_deg=[2.28666, 8.57093, -0.92087], frames=20)
    left.close_at(frame=164)
    left.lift(meters=0.05812, drift_xy=[0.01165, -0.00835], turn_deg=[-30.36124, 11.69911, 8.89014], frames=9)
    right.begin(frame=135, position=[0.47707, -0.00779, 0.25701], xyzw=[0.93049, 0.07819, -0.13086, 0.3331])
    right.translate([0.01024, -0.00334, 0.00061], turn_deg=[-0.27807, -1.39376, -2.19664], frames=10)
    right.translate([0.03768, -0.03532, 0.00303], turn_deg=[0.50499, -10.8064, -10.71143], frames=4)
    right.lower(meters=0.03859, drift_xy=[0.01355, -0.02199], turn_deg=[-10.91155, 5.09981, -3.54073], frames=5)
    right.lift(meters=0.08377, drift_xy=[-0.04918, 0.04833], turn_deg=[38.29171, 12.20426, 11.27993], frames=10)

def phase_6_carry_blue_block(left, right):
    # 5.5–7.6 s · places blue block on top of other blocks
    left.begin(frame=165, position=[0.49108, 0.00425, 0.31042], xyzw=[0.91683, 0.24474, -0.31074, 0.05439])
    left.lift(meters=0.01618, drift_xy=[-0.01122, -0.00134], turn_deg=[-10.86468, 17.03435, -6.60104], frames=11)
    left.open_at(frame=181)
    left.lower(meters=0.03298, drift_xy=[-0.00739, 0.0021], turn_deg=[21.30662, -27.68729, -5.75437], frames=11)
    left.lower(meters=0.02163, drift_xy=[0.00201, 0.0001], turn_deg=[10.29669, -7.86108, 0.63353], frames=29)
    left.close_at(frame=222)
    left.translate([-0.0304, 0.03586, 0.00468], turn_deg=[4.07843, -21.65611, 0.09876], frames=6)
    left.translate([-0.07527, 0.04101, -0.01938], turn_deg=[-11.12375, 10.07473, -12.19828], frames=5)
    right.begin(frame=165, position=[0.47802, -0.01214, 0.31104], xyzw=[0.97123, 0.10418, -0.18599, 0.10612])
    right.lower(meters=0.03782, drift_xy=[0.00048, 0.00493], turn_deg=[-32.68348, -16.77616, 0.83399], frames=51)
    right.translate([-0.01825, -0.02291, 0.02971], turn_deg=[0.61816, -17.77638, -3.72899], frames=6)
    right.translate([-0.05619, -0.0025, -0.00493], turn_deg=[26.45708, -3.22684, 2.23998], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_green_block(left, right)
    phase_2_other_green_block(left, right)
    phase_3_carry_green_block(left, right)
    phase_4_carry_yellow_block(left, right)
    phase_5_carry_blue_block(left, right)
    phase_6_carry_blue_block(left, right)
    run_hands({'left': left, 'right': right}, frame_count=230, step=advance_frame)


perform()
