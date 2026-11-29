from timed_hand import TimedHand, run_hands


def phase_1_other_olives(left, right):
    # 0–6.5 s · washing olives under running water
    left.begin(frame=0, position=[0.4834, 0.00642, 0.42019], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lift(meters=0.01393, drift_xy=[0.00049, 0.01146], turn_deg=[8.28771, -9.55081, 7.37358], frames=46)
    left.lower(meters=0.05059, drift_xy=[-0.00188, -0.02339], turn_deg=[-3.30723, 23.69777, -9.50072], frames=47)
    left.translate([0.01863, 0.05427, 0.01658], turn_deg=[-0.74588, -5.39039, 21.59409], frames=14)
    left.close_at(frame=113)
    left.open_at(frame=118)
    left.translate([-0.01913, -0.04924, 0.03125], turn_deg=[2.94093, -13.4142, -18.67989], frames=13)
    left.close_at(frame=132)
    left.translate([-0.00214, -0.00511, -0.00161], turn_deg=[6.77662, -3.24588, -0.4264], frames=13)
    left.lower(meters=0.02487, drift_xy=[0.00365, -0.00289], turn_deg=[12.12601, 3.1292, 0.74483], frames=13)
    left.translate([0.01279, 0.02625, -0.0247], turn_deg=[-13.65843, 17.23815, 11.28764], frames=8)
    left.lift(meters=0.03384, drift_xy=[-0.00324, -0.00756], turn_deg=[-9.0595, -10.4459, -2.91616], frames=13)
    left.open_at(frame=175)
    left.translate([-0.015, -0.02222, 0.00128], turn_deg=[26.03117, -11.88728, -6.55559], frames=16)
    left.close_at(frame=189)
    left.lift(meters=0.0894, drift_xy=[-0.04008, 0.07379], turn_deg=[-31.30234, 7.67559, 2.02562], frames=11)
    right.begin(frame=0, position=[0.48099, -0.06809, 0.44854], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.04081, drift_xy=[0.0046, -0.02985], turn_deg=[12.47463, 14.42383, -9.29105], frames=15)
    right.translate([-0.00136, 0.05612, -0.03352], turn_deg=[-11.74878, 12.62779, 21.36115], frames=11)
    right.lift(meters=0.03229, drift_xy=[0.00277, -0.01277], turn_deg=[6.31583, -11.36334, -4.64318], frames=31)
    right.lower(meters=0.02713, drift_xy=[-0.00124, 0.00248], turn_deg=[1.80548, 10.83556, 0.74197], frames=11)
    right.close_at(frame=71)
    right.lift(meters=0.05934, drift_xy=[-0.01049, 0.02452], turn_deg=[-23.43222, -26.54393, 6.65523], frames=17)
    right.translate([-0.00259, -0.04203, 0.0219], turn_deg=[4.44215, -8.14172, -15.8287], frames=8)
    right.open_at(frame=106)
    right.translate([-0.00059, 0.06254, -0.04155], turn_deg=[-7.01111, 15.23579, 22.84688], frames=15)
    right.translate([0.01279, -0.05629, -0.01994], turn_deg=[27.10025, 13.20744, -18.88947], frames=17)
    right.lift(meters=0.03555, drift_xy=[-0.00761, 0.02722], turn_deg=[-31.00878, -16.70234, 5.82693], frames=11)
    right.translate([-0.01383, 0.04693, -0.02177], turn_deg=[-33.82739, -3.96248, 12.21543], frames=8)
    right.translate([0.00943, -0.02812, 0.0159], turn_deg=[6.49613, -4.45417, -10.76643], frames=7)
    right.translate([0.01056, -0.04078, -0.03705], turn_deg=[51.47773, 23.22905, -9.69531], frames=10)
    right.translate([-0.01283, 0.04271, 0.04151], turn_deg=[-25.78838, -20.60297, 13.55541], frames=22)
    right.translate([0.01005, -0.03397, -0.01462], turn_deg=[27.14948, 11.55053, -8.07193], frames=11)

def phase_2_carry_olives(left):
    # 6.5–7.5 s · placing washed olives into a white bowl
    left.begin(frame=195, position=[0.43036, 0.07919, 0.52084], xyzw=[0.99829, 0.00912, 0.00691, 0.05735])
    left.translate([-0.00762, 0.0685, 0.04802], turn_deg=[-4.77374, -0.90479, 9.02842], frames=5)
    left.translate([0.01966, 0.15117, 0.00221], turn_deg=[6.75204, 5.96797, 24.52806], frames=8)
    left.open_at(frame=216)
    left.lower(meters=0.05833, drift_xy=[0.00745, 0.03819], turn_deg=[10.11099, 15.61895, 1.8707], frames=10)
    left.translate([-0.012, 0.02712, 0.00905], turn_deg=[10.87956, 0.63686, 10.47186], frames=6)

def phase_3_carry_apple(left, right):
    # 7.5–9.9 s · picking an apple from a basket
    left.begin(frame=225, position=[0.42054, 0.3577, 0.551], xyzw=[0.90155, 0.39678, -0.05701, -0.16285])
    left.translate([-0.088, 0.01981, 0.06806], turn_deg=[-2.12405, -21.07565, 1.98382], frames=5)
    left.translate([-0.09765, 0.08881, -0.03153], turn_deg=[-3.74793, -1.20548, 17.29258], frames=6)
    left.translate([-0.07865, 0.08077, -0.07739], turn_deg=[-6.94531, 9.41672, 18.22344], frames=5)
    left.translate([-0.10759, 0.06949, -0.11212], turn_deg=[-8.05693, 18.33348, 18.09683], frames=4)
    left.lower(meters=0.06008, drift_xy=[-0.03316, 0.00896], turn_deg=[-6.72201, 6.11197, 2.88986], frames=3)
    left.translate([0.13852, -0.04733, -0.08829], turn_deg=[16.8904, 44.85419, -40.3039], frames=12)
    left.open_at(frame=271)
    left.lower(meters=0.11156, drift_xy=[0.0703, -0.00263], turn_deg=[31.69732, 42.84573, -36.82572], frames=15)
    left.translate([0.00465, 0.00901, 0.00384], turn_deg=[6.94924, -0.03978, -2.78135], frames=10)
    left.lift(meters=0.06021, drift_xy=[-0.01326, 0.00951], turn_deg=[-1.29619, -7.87078, 4.37289], frames=6)
    left.lift(meters=0.10323, drift_xy=[-0.00517, -0.00992], turn_deg=[-7.92773, -35.19931, 7.33161], frames=5)
    right.begin(frame=225, position=[0.47812, -0.08529, 0.3961], xyzw=[0.98214, -0.04429, -0.17889, -0.03795])
    right.lift(meters=0.02166, drift_xy=[-0.00421, -0.00551], turn_deg=[-8.50375, -6.18507, -2.52999], frames=15)
    right.translate([-0.04196, 0.02505, 0.03758], turn_deg=[3.33978, -4.34005, -1.00774], frames=6)
    right.translate([-0.07399, 0.19304, -0.05484], turn_deg=[-9.40178, 5.80411, 14.97075], frames=10)
    right.lower(meters=0.08541, drift_xy=[-0.03627, 0.05902], turn_deg=[-0.39187, 22.16147, 14.4177], frames=5)
    right.lower(meters=0.04045, drift_xy=[-0.02126, 0.0102], turn_deg=[-2.37557, 7.75591, 3.74686], frames=4)
    right.translate([-0.01089, -0.01182, -0.0077], turn_deg=[0.95559, 3.71672, -2.83414], frames=31)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_olives(left, right)
    phase_2_carry_olives(left)
    phase_3_carry_apple(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
