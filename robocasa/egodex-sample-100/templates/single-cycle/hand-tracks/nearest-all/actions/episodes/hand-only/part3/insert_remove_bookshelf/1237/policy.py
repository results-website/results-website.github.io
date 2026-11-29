from timed_hand import TimedHand, run_hands


def phase_1_carry_book(right):
    # 0–2 s · Hand picks up blue book and rotates it to show spine.
    right.begin(frame=0, position=[0.36838, -0.09153, 0.36499], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=1)
    right.approach_grasp(start=2, at=17, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=17)
    right.lower(meters=0.08153, drift_xy=[0.04254, -0.04265], turn_deg=[3.30642, 35.30225, -17.39547], frames=25)
    right.open_at(frame=29)
    right.translate([0.04237, -0.05531, -0.06786], turn_deg=[-13.7234, 33.6319, -15.23141], frames=8)
    right.approach_grasp(start=36, at=51, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=51)
    right.translate([0.03313, 0.03805, 0.05073], turn_deg=[41.97469, -21.82056, -8.35051], frames=20)
    right.lift(meters=0.0589, drift_xy=[-0.01714, 0.01441], turn_deg=[18.74808, -22.00305, -1.13436], frames=6)

def phase_2_carry_book(right):
    # 2–4 s · Hand places blue book upright on shelf.
    right.begin(frame=60, position=[0.45706, -0.13301, 0.35236], xyzw=[-0.83541, 0.00792, 0.26306, 0.48252])
    right.open_at(frame=61)
    right.lift(meters=0.0404, drift_xy=[-0.01878, 0.02021], turn_deg=[-8.59215, -15.56823, 4.11469], frames=6)
    right.translate([0.01705, 0.09351, -0.05349], turn_deg=[-26.4138, 7.49492, 3.04205], frames=9)
    right.translate([0.05455, 0.03255, -0.01535], turn_deg=[-3.81102, 4.25651, -1.57038], frames=17)
    right.lower(meters=0.04148, drift_xy=[-0.02265, 0.00862], turn_deg=[-15.26272, 20.73554, 29.37011], frames=9)
    right.translate([0.04266, 0.01989, -0.00555], turn_deg=[-3.03811, -7.39969, -8.01308], frames=18)

def phase_3_carry_book(right):
    # 4–6 s · Hand picks up red book and rotates it to show spine.
    right.begin(frame=120, position=[0.53225, 0.04218, 0.27604], xyzw=[0.9028, 0.09446, -0.41741, 0.04231])
    right.turn(rotvec_deg=[-6.77397, -9.23721, -4.74581], drift_m=[0.0005, -0.01063, 0.0086], frames=22)
    right.translate([-0.04958, -0.00196, 0.00745], turn_deg=[-11.3122, -3.60228, -2.48205], frames=5)
    right.open_at(frame=149)
    right.translate([-0.09579, 0.02031, -0.04712], turn_deg=[-21.71014, 13.06986, 4.12579], frames=7)
    right.lower(meters=0.03384, drift_xy=[-0.00369, -0.00615], turn_deg=[-4.74914, 6.4112, -2.07235], frames=8)
    right.approach_grasp(start=155, at=170, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=170)
    right.translate([0.0107, 0.02924, 0.03117], turn_deg=[27.10311, -5.4046, -1.44888], frames=9)
    right.lift(meters=0.08476, drift_xy=[-0.0147, -0.00173], turn_deg=[27.46788, -1.60611, 4.76213], frames=8)

def phase_4_carry_book(right):
    # 6–8 s · Hand places red book upright next to blue book.
    right.begin(frame=180, position=[0.38147, 0.06031, 0.35644], xyzw=[0.91412, 0.17647, -0.36074, -0.05583])
    right.translate([0.02369, -0.05426, 0.04531], turn_deg=[9.02036, -12.65063, -14.92475], frames=5)
    right.translate([0.03053, -0.03589, -0.0172], turn_deg=[1.81499, 2.04782, -7.0711], frames=6)
    right.translate([0.07649, 0.02354, -0.03362], turn_deg=[-0.09414, 0.60374, -5.4321], frames=24)
    right.lower(meters=0.05673, drift_xy=[-0.02828, 0.00202], turn_deg=[-19.91329, 24.48559, 27.05527], frames=11)
    right.translate([0.03363, 0.02305, -0.0045], turn_deg=[-0.38683, -4.87874, -4.87761], frames=13)

def phase_5_carry_book(right):
    # 8–10 s · Hand picks up green book and rotates it to show spine.
    right.begin(frame=240, position=[0.52269, 0.01959, 0.2891], xyzw=[0.90192, 0.07538, -0.42463, 0.02351])
    right.translate([-0.00031, -0.0158, 0.00904], turn_deg=[-17.14773, -7.34822, -10.43705], frames=21)
    right.translate([-0.02972, 0.03221, 0.00912], turn_deg=[-9.10386, -2.52869, 5.31992], frames=3)
    right.translate([-0.09302, 0.12248, -0.03714], turn_deg=[-14.25296, -0.34048, 38.6972], frames=6)
    right.open_at(frame=274)
    right.translate([-0.03015, 0.05481, -0.03184], turn_deg=[-14.6124, -12.62433, 13.22759], frames=5)
    right.translate([0.00668, 0.03196, -0.01735], turn_deg=[-14.36497, -5.93663, 7.30496], frames=13)
    right.lift(meters=0.02606, drift_xy=[-0.01166, 0.01782], turn_deg=[29.72984, 19.97669, 0.97418], frames=11)

def phase_6_carry_book(right):
    # 10–12.9 s · Hand places green book upright next to red and blue books.
    right.begin(frame=300, position=[0.36079, 0.25206, 0.27019], xyzw=[0.84262, 0.36173, -0.11154, 0.383])
    right.approach_grasp(start=300, at=304, locate=lambda: sample_grasp_pose('book'))
    right.close_at(frame=304)
    right.translate([0.00926, -0.07524, 0.07435], turn_deg=[31.45643, 9.17727, -8.94268], frames=5)
    right.translate([0.03322, -0.11084, 0.02401], turn_deg=[15.35968, 7.91745, -13.87499], frames=5)
    right.translate([0.07388, -0.11332, -0.02044], turn_deg=[7.62824, 14.51148, -24.73366], frames=13)
    right.translate([0.03022, 0.0177, -0.01298], turn_deg=[-10.0657, 3.39531, -3.52017], frames=20)
    right.close_at(frame=353)
    right.translate([-0.03155, -0.01593, 0.00482], turn_deg=[-5.71568, 9.13273, 15.25067], frames=12)
    right.translate([0.05605, 0.02146, -0.02193], turn_deg=[-15.99466, -11.84195, -15.62931], frames=31)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_book(right)
    phase_2_carry_book(right)
    phase_3_carry_book(right)
    phase_4_carry_book(right)
    phase_5_carry_book(right)
    phase_6_carry_book(right)
    run_hands({'right': right}, frame_count=393, step=advance_frame)


perform()
