from timed_hand import TimedHand, run_hands


def phase_1_carry_lego_block(left, right):
    # 0–0.6 s · Person picks up the Lego block with both hands.
    left.begin(frame=0, position=[0.56034, 0.07773, 0.27179], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=3)
    left.translate([-0.06551, -0.06326, -0.02411], turn_deg=[26.44475, -6.7379, -25.65914], frames=10)
    left.approach_grasp(start=4, at=12, locate=lambda: sample_grasp_pose('Lego block'))
    left.close_at(frame=12)
    left.lower(meters=0.01687, drift_xy=[0.01322, 0.00169], turn_deg=[6.35608, 2.61203, 7.72027], frames=7)
    right.begin(frame=0, position=[0.50812, -0.09042, 0.29295], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.02511, drift_xy=[-0.00461, 0.02181], turn_deg=[-9.78058, 6.40896, 7.15267], frames=17)

def phase_2_carry_lego_block(left, right):
    # 0.6–1.3 s · Person holds the Lego block with their right hand.
    left.begin(frame=18, position=[0.50898, 0.01686, 0.23197], xyzw=[0.94804, -0.16496, 0.00689, -0.27196])
    left.translate([-0.05625, -0.0173, 0.0323], turn_deg=[-12.04404, -5.68638, -24.27695], frames=20)
    right.begin(frame=18, position=[0.50111, -0.06424, 0.26588], xyzw=[0.99169, 0.06777, -0.05653, 0.09363])
    right.approach_grasp(start=18, at=18, locate=lambda: sample_grasp_pose('Lego block'))
    right.close_at(frame=18)
    right.translate([-0.05619, 0.06202, 0.04976], turn_deg=[-1.29671, -6.10658, 13.59923], frames=10)
    right.translate([-0.01158, 0.01096, 0.0042], turn_deg=[4.10266, 3.86575, 4.89742], frames=10)

def phase_3_carry_lego_block(right):
    # 1.3–1.8 s · Person carries the Lego block with their right hand.
    right.begin(frame=39, position=[0.43258, 0.00845, 0.32153], xyzw=[0.97126, 0.22711, -0.01278, 0.07004])
    right.lift(meters=0.05449, drift_xy=[0.01398, -0.042], turn_deg=[17.71648, -5.86345, -5.49273], frames=9)
    right.translate([0.07181, -0.05814, -0.08855], turn_deg=[-32.81775, 16.03076, -29.03076], frames=5)

def phase_4_carry_lego_block(right):
    # 1.8–2.5 s · Person carries the Lego block with their right hand.
    right.begin(frame=54, position=[0.53811, -0.12247, 0.24437], xyzw=[0.95373, -0.10451, -0.14356, 0.24263])
    right.translate([0.00349, -0.02481, -0.02404], turn_deg=[-0.1995, 7.95001, -7.70357], frames=6)
    right.translate([-0.09049, 0.13385, 0.09862], turn_deg=[32.26165, -8.73238, 43.76621], frames=8)
    right.translate([-0.01351, 0.02035, -0.01165], turn_deg=[-0.86774, 4.70429, 3.4191], frames=6)

def phase_5_carry_lego_block(right):
    # 2.5–3.8 s · Person carries the Lego block with their right hand.
    right.begin(frame=75, position=[0.43777, 0.0061, 0.30755], xyzw=[0.95042, 0.28267, -0.1269, 0.02639])
    right.lift(meters=0.01956, drift_xy=[0.00183, -0.00661], turn_deg=[-1.02449, -16.49073, -7.26808], frames=31)
    right.lift(meters=0.04572, drift_xy=[0.0067, -0.03248], turn_deg=[10.11032, -5.13186, -8.53056], frames=7)

def phase_6_carry_lego_block(left, right):
    # 3.8–4.5 s · Person carries the Lego block with their right hand.
    left.begin(frame=114, position=[0.47827, 0.01651, 0.28751], xyzw=[0.94986, -0.25545, 0.1411, -0.11225])
    left.translate([0.0311, 0.02725, 0.01971], turn_deg=[-14.00162, -0.53322, 15.78459], frames=9)
    left.translate([-0.03155, -0.02762, -0.01682], turn_deg=[11.70008, -4.756, -13.20329], frames=11)
    right.begin(frame=114, position=[0.45132, -0.03911, 0.3726], xyzw=[0.99068, 0.11408, 0.07306, 0.01432])
    right.lower(meters=0.1498, drift_xy=[-0.00154, 0.03926], turn_deg=[-37.03188, 25.22981, 7.51742], frames=8)
    right.open_at(frame=123)
    right.lift(meters=0.08199, drift_xy=[0.01084, -0.0145], turn_deg=[19.41324, -19.61664, -4.43054], frames=7)
    right.approach_grasp(start=124, at=131, locate=lambda: sample_grasp_pose('Lego block'))
    right.close_at(frame=131)
    right.translate([-0.01106, 0.00965, 0.00358], turn_deg=[-5.45525, -1.98307, 4.29907], frames=5)

def phase_7_carry_lego_block(right):
    # 4.5–5.3 s · Person carries the Lego block with their right hand.
    right.begin(frame=135, position=[0.44742, -0.00454, 0.30892], xyzw=[0.96061, 0.17495, 0.0154, 0.21535])
    right.lift(meters=0.05505, drift_xy=[0.00887, -0.05121], turn_deg=[10.34665, -1.32189, -4.03356], frames=6)
    right.lower(meters=0.11777, drift_xy=[0.02921, -0.03733], turn_deg=[-26.15241, 32.64793, -8.05259], frames=5)
    right.lower(meters=0.02787, drift_xy=[0.00357, -0.01109], turn_deg=[-2.8087, 4.00714, -0.30239], frames=3)
    right.open_at(frame=150)
    right.lift(meters=0.03395, drift_xy=[-0.00721, 0.01398], turn_deg=[0.76602, -8.14969, 1.53224], frames=4)
    right.translate([-0.02688, 0.07309, 0.05736], turn_deg=[17.43864, -22.88592, 12.60538], frames=5)

def phase_8_carry_lego_block(left, right):
    # 5.3–6 s · Person carries the Lego block with their right hand.
    left.begin(frame=159, position=[0.4606, 0.01161, 0.29238], xyzw=[0.92776, -0.2159, 0.26444, -0.15072])
    left.translate([-0.01814, -0.01105, 0.0077], turn_deg=[4.99531, -11.24634, 2.47006], frames=6)
    left.translate([0.08421, 0.05258, -0.00111], turn_deg=[-18.84372, 18.32941, 22.2104], frames=8)
    left.hold(frames=6)
    right.begin(frame=159, position=[0.4339, 0.00862, 0.3151], xyzw=[0.95678, 0.18838, 0.01306, 0.22117])
    right.approach_grasp(start=159, at=162, locate=lambda: sample_grasp_pose('Lego block'))
    right.close_at(frame=162)
    right.translate([-0.02655, 0.01593, 0.01191], turn_deg=[2.74317, -6.99277, 10.5267], frames=5)
    right.translate([0.02427, -0.04769, 0.05138], turn_deg=[16.78443, -0.43419, -8.13677], frames=5)
    right.translate([0.03668, -0.02423, -0.03127], turn_deg=[-4.84247, 9.40406, -11.28456], frames=3)
    right.lower(meters=0.0935, drift_xy=[0.03606, -0.00574], turn_deg=[-15.75773, 16.50591, -7.22631], frames=4)
    right.lower(meters=0.0336, drift_xy=[0.00188, -0.00277], turn_deg=[-10.01771, 5.93117, -0.60414], frames=3)

def phase_9_carry_lego_block(left, right):
    # 6–6.8 s · Person carries the Lego block with their right hand.
    left.begin(frame=180, position=[0.52108, 0.04582, 0.29542], xyzw=[0.98074, -0.02629, 0.16682, -0.09813])
    left.open_at(frame=183)
    left.translate([-0.05349, -0.02663, 0.0069], turn_deg=[0.24847, -2.68429, -24.71501], frames=14)
    left.translate([0.05022, 0.04776, 0.02209], turn_deg=[-9.28153, 2.27675, 18.99431], frames=6)
    left.lower(meters=0.04156, drift_xy=[0.01518, -0.00867], turn_deg=[17.46989, 12.66511, 1.29059], frames=3)
    right.begin(frame=180, position=[0.50434, -0.05845, 0.21988], xyzw=[0.92579, 0.03797, -0.1939, 0.3223])
    right.open_at(frame=180)
    right.translate([-0.04865, 0.05873, 0.0709], turn_deg=[29.86346, -3.8366, 16.77744], frames=13)
    right.translate([0.03478, -0.09901, 0.08554], turn_deg=[22.98848, -9.27944, -16.9722], frames=10)

def phase_10_carry_lego_blocks(left, right):
    # 6.8–7.3 s · Person carries the Lego blocks with both hands.
    left.begin(frame=204, position=[0.53274, 0.04699, 0.23956], xyzw=[0.96493, -0.09894, 0.02738, -0.24161])
    left.lower(meters=0.03215, drift_xy=[-0.00858, -0.00718], turn_deg=[18.94371, 2.01941, -2.75755], frames=6)
    left.approach_grasp(start=204, at=215, locate=lambda: sample_grasp_pose('Lego blocks'))
    left.close_at(frame=215)
    left.lift(meters=0.03928, drift_xy=[0.00789, 0.00265], turn_deg=[-19.37451, -6.4173, 2.12124], frames=8)
    right.begin(frame=204, position=[0.49332, -0.11468, 0.38326], xyzw=[0.9932, 0.05724, 0.01561, -0.10018])
    right.translate([0.01715, -0.04225, -0.02899], turn_deg=[-13.33056, 9.88948, -10.59612], frames=5)
    right.lower(meters=0.10846, drift_xy=[-0.00162, -0.03185], turn_deg=[-15.98906, 35.88023, 4.86292], frames=6)
    right.lower(meters=0.0176, drift_xy=[-0.00576, 0.00374], turn_deg=[-1.77114, 5.4259, 4.18436], frames=3)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_lego_block(left, right)
    phase_2_carry_lego_block(left, right)
    phase_3_carry_lego_block(right)
    phase_4_carry_lego_block(right)
    phase_5_carry_lego_block(right)
    phase_6_carry_lego_block(left, right)
    phase_7_carry_lego_block(right)
    phase_8_carry_lego_block(left, right)
    phase_9_carry_lego_block(left, right)
    phase_10_carry_lego_blocks(left, right)
    run_hands({'left': left, 'right': right}, frame_count=221, step=advance_frame)


perform()
