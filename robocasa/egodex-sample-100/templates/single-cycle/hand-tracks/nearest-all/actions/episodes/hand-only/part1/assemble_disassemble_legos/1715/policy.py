from timed_hand import TimedHand, run_hands


def phase_1_other_lego_block(left, right):
    # 0–0.6 s · Both hands reach towards the Lego block, left hand grasps the red piece on top.
    left.begin(frame=0, position=[0.30168, 0.13766, 0.24017], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lift(meters=0.01706, drift_xy=[0.00803, -0.00904], turn_deg=[2.39622, -5.17474, 0.23281], frames=8)
    left.translate([0.06594, -0.09805, 0.07216], turn_deg=[7.0305, -19.27476, 1.19378], frames=9)
    right.begin(frame=0, position=[0.31972, -0.00097, 0.24725], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.01267, drift_xy=[0.00693, -0.00634], turn_deg=[3.13143, 0.60626, -2.7235], frames=9)
    right.open_at(frame=11)
    right.translate([0.09502, -0.05771, 0.01626], turn_deg=[3.07071, 12.08851, -25.90931], frames=8)

def phase_2_other_lego_piece(left, right):
    # 0.6–1.3 s · Left hand detaches the red piece from the blue base and places it to the left side.
    left.begin(frame=18, position=[0.39447, 0.0017, 0.32768], xyzw=[0.9718, 0.01978, 0.21248, -0.10032])
    left.translate([0.05547, -0.10206, -0.06227], turn_deg=[6.78096, 1.73866, 3.09653], frames=10)
    left.close_at(frame=30)
    left.lift(meters=0.0389, drift_xy=[0.00112, 0.01606], turn_deg=[-13.19104, -6.15194, -0.91544], frames=5)
    left.translate([0.04479, 0.08824, 0.06009], turn_deg=[-9.96145, -0.58234, 15.89725], frames=5)
    right.begin(frame=18, position=[0.44517, -0.06899, 0.26449], xyzw=[0.9602, -0.25411, -0.11216, -0.02924])
    right.translate([0.0422, -0.00054, -0.02991], turn_deg=[-5.33316, 4.21058, 1.32504], frames=6)
    right.close_at(frame=27)
    right.translate([-0.00076, -0.00333, 0.00538], turn_deg=[4.19581, -5.71421, 0.31241], frames=14)

def phase_3_other_lego_block(left, right):
    # 1.3–2.2 s · Right hand holds the blue base while left hand picks up the yellow piece attached to it.
    left.begin(frame=39, position=[0.52869, 0.0496, 0.34814], xyzw=[0.94273, 0.24306, 0.22444, -0.0425])
    left.translate([0.05555, 0.1199, -0.0924], turn_deg=[21.27409, 16.31241, 17.14449], frames=6)
    left.lower(meters=0.0345, drift_xy=[-0.00484, 0.01379], turn_deg=[1.10881, 11.41801, -1.45836], frames=6)
    left.open_at(frame=54)
    left.translate([-0.0152, -0.0343, 0.03194], turn_deg=[3.76016, -12.58646, -4.23876], frames=6)
    left.translate([-0.11069, -0.14968, 0.02562], turn_deg=[-28.74693, 19.92292, -23.5087], frames=8)
    right.begin(frame=39, position=[0.48666, -0.07276, 0.24017], xyzw=[0.96527, -0.24195, -0.09626, -0.02118])
    right.translate([-0.00606, 0.0053, -0.00257], turn_deg=[-4.20946, 2.71621, 3.10611], frames=20)
    right.lift(meters=0.03789, drift_xy=[-0.01409, 0.01244], turn_deg=[9.8971, -5.13578, 5.85039], frames=6)

def phase_4_other_lego_pieces(left, right):
    # 2.2–3.7 s · Both hands place the detached pieces (red and yellow) next to each other on the bedsheet, then release them.
    left.begin(frame=66, position=[0.44178, -0.01663, 0.27547], xyzw=[0.99502, 0.053, -0.04491, -0.07142])
    left.translate([-0.01036, 0.01714, 0.02019], turn_deg=[-6.6261, 0.79417, 0.36613], frames=8)
    left.translate([0.0434, 0.1225, 0.00363], turn_deg=[3.48003, -4.56863, 19.36857], frames=7)
    left.close_at(frame=85)
    left.translate([0.01758, 0.07062, -0.04395], turn_deg=[7.2173, 0.85459, 5.93201], frames=6)
    left.lower(meters=0.02616, drift_xy=[-0.00511, -0.00406], turn_deg=[7.40739, -2.81267, -3.24277], frames=14)
    left.translate([-0.05267, -0.01673, 0.01688], turn_deg=[-1.99271, -7.15452, -2.61753], frames=9)
    right.begin(frame=66, position=[0.45581, -0.04327, 0.28777], xyzw=[0.98388, -0.13883, -0.082, -0.07733])
    right.lift(meters=0.05123, drift_xy=[-0.01715, 0.03096], turn_deg=[-15.018, -16.41539, -4.4572], frames=14)
    right.translate([0.09859, 0.11144, -0.08746], turn_deg=[-14.82588, 18.76723, 2.46433], frames=11)
    right.lower(meters=0.03509, drift_xy=[0.02049, 0.01584], turn_deg=[-6.42051, 0.66712, -0.83314], frames=5)
    right.translate([-0.00674, -0.01365, -0.00884], turn_deg=[-8.41962, -2.35282, 1.99949], frames=7)
    right.translate([-0.0765, -0.02875, 0.02244], turn_deg=[5.18512, -2.11809, 5.98097], frames=7)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_lego_block(left, right)
    phase_2_other_lego_piece(left, right)
    phase_3_other_lego_block(left, right)
    phase_4_other_lego_pieces(left, right)
    run_hands({'left': left, 'right': right}, frame_count=116, step=advance_frame)


perform()
