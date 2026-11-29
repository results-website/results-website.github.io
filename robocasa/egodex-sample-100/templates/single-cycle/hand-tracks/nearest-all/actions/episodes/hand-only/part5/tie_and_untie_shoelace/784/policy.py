from timed_hand import TimedHand, run_hands


def phase_1_other_shoe_laces(left, right):
    # 0–1.3 s · person begins to tie shoelaces on a single shoe
    left.begin(frame=0, position=[0.4556, 0.08067, 0.21135], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=11)
    left.open_at(frame=19)
    left.translate([0.03577, -0.07986, 0.06373], turn_deg=[1.52012, -8.7738, -8.07461], frames=16)
    left.close_at(frame=37)
    left.translate([-0.00069, 0.02684, 0.01571], turn_deg=[15.68327, -8.5825, -1.60722], frames=11)
    right.begin(frame=0, position=[0.4343, -0.09161, 0.22466], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.02415, drift_xy=[-0.01108, 0.01921], turn_deg=[1.62972, -4.60113, 1.70668], frames=13)
    right.open_at(frame=23)
    right.translate([0.05777, 0.07393, 0.03038], turn_deg=[-12.60077, 2.18097, 13.50602], frames=15)
    right.close_at(frame=35)
    right.lift(meters=0.01965, drift_xy=[0.00879, 0.00108], turn_deg=[8.23443, -0.4037, 2.88609], frames=10)

def phase_2_other_shoe_laces(left, right):
    # 1.3–4.4 s · person continues tying shoelaces on the shoe
    left.begin(frame=39, position=[0.48735, 0.04273, 0.31015], xyzw=[-0.97346, 0.0964, -0.14487, 0.14865])
    left.lift(meters=0.05992, drift_xy=[-0.03209, 0.03819], turn_deg=[-17.0618, 3.06682, -11.91883], frames=5)
    left.translate([-0.03827, -0.00599, 0.02882], turn_deg=[-21.1348, 9.5332, -22.46595], frames=5)
    left.translate([0.02171, -0.02944, -0.02138], turn_deg=[-5.13661, 10.14574, 2.89914], frames=5)
    left.lower(meters=0.07466, drift_xy=[0.0505, -0.04104], turn_deg=[21.15436, -6.81532, 31.51376], frames=9)
    left.open_at(frame=73)
    left.turn(rotvec_deg=[12.30088, -18.8558, 11.39397], drift_m=[0.00254, 0.00235, 0.00544], frames=10)
    left.translate([0.01086, 0.01783, -0.00105], turn_deg=[-34.81354, 25.20922, -9.73637], frames=20)
    left.close_at(frame=100)
    left.translate([-0.03511, -0.00243, -0.01757], turn_deg=[30.42524, -20.19146, -10.84464], frames=20)
    left.translate([0.01268, 0.0174, -0.00134], turn_deg=[6.27694, -7.62335, 8.08842], frames=6)
    left.translate([0.0249, 0.1205, -0.0114], turn_deg=[7.34192, -3.14415, 14.16959], frames=12)
    right.begin(frame=39, position=[0.49127, -0.00088, 0.30573], xyzw=[0.98722, 0.15458, 0.03102, -0.02337])
    right.lift(meters=0.02698, drift_xy=[0.00499, -0.02078], turn_deg=[36.04699, 6.28667, 1.7213], frames=20)
    right.translate([-0.01387, -0.00226, 0.01207], turn_deg=[-4.13544, -7.77719, -0.32127], frames=45)
    right.translate([-0.00517, -0.04023, 0.01931], turn_deg=[17.70551, 0.89402, -0.87163], frames=14)
    right.translate([-0.03061, -0.04784, -0.04221], turn_deg=[-5.64373, 3.88808, -2.00937], frames=13)

def phase_3_other_shoe_laces(left, right):
    # 4.4–5.5 s · person adjusts the position of the laces while tying
    left.begin(frame=132, position=[0.51602, 0.18761, 0.26888], xyzw=[-0.95102, -0.07382, -0.24383, 0.17508])
    left.translate([0.01742, 0.05564, -0.02277], turn_deg=[3.25458, 4.70624, 21.02024], frames=4)
    left.lower(meters=0.01469, drift_xy=[0.00172, -0.01305], turn_deg=[-0.94193, 5.51987, -1.13948], frames=5)
    left.translate([-0.00876, -0.04792, -0.00876], turn_deg=[-1.835, 8.95187, -8.83035], frames=4)
    left.translate([-0.04994, -0.14441, 0.03089], turn_deg=[-14.45197, 1.72218, -25.99701], frames=8)
    left.lower(meters=0.01631, drift_xy=[-0.00044, -0.01539], turn_deg=[6.80277, 1.664, -1.13682], frames=11)
    right.begin(frame=132, position=[0.44482, -0.11462, 0.31723], xyzw=[-0.91016, -0.12049, -0.06956, 0.39019])
    right.lower(meters=0.0523, drift_xy=[0.00607, -0.0068], turn_deg=[-0.48263, 20.19905, -2.74175], frames=8)
    right.lower(meters=0.04149, drift_xy=[0.00284, -0.00297], turn_deg=[-25.99935, 12.03202, -4.23369], frames=5)
    right.translate([0.00205, 0.09079, 0.03163], turn_deg=[-23.53462, -20.08506, 17.98233], frames=10)
    right.turn(rotvec_deg=[-16.44318, -8.63838, -4.14858], drift_m=[0.00865, 0.00355, -0.00183], frames=9)

def phase_4_other_shoe_laces(left, right):
    # 5.5–11.4 s · person finishes tying the shoelaces and lets go of the shoe
    left.begin(frame=165, position=[0.48053, 0.02588, 0.23716], xyzw=[-0.97159, 0.0971, -0.10552, 0.1883])
    left.hold(frames=4)
    left.lift(meters=0.04211, drift_xy=[-0.02722, 0.00701], turn_deg=[-36.45347, 34.40888, -19.41235], frames=7)
    left.lift(meters=0.02866, drift_xy=[0.00851, -0.0101], turn_deg=[-15.51208, -1.90511, 6.73756], frames=11)
    left.translate([0.00952, -0.0337, -0.01887], turn_deg=[28.03709, -24.47993, 15.27911], frames=20)
    left.translate([0.01551, 0.01737, 0.01272], turn_deg=[-7.90574, 0.86541, 5.98132], frames=46)
    left.turn(rotvec_deg=[-8.00233, 17.50283, -1.57133], drift_m=[0.0066, 0.00447, -0.00932], frames=9)
    left.open_at(frame=264)
    left.translate([0.00917, 0.03441, 0.00422], turn_deg=[-38.75597, 23.09417, -12.30118], frames=7)
    left.close_at(frame=276)
    left.lower(meters=0.02321, drift_xy=[-0.00294, -0.00488], turn_deg=[26.86045, -13.73062, 0.58931], frames=7)
    left.translate([0.01108, 0.04209, 0.00398], turn_deg=[-20.63679, 6.88011, 1.14726], frames=5)
    left.translate([0.01029, 0.02376, -0.00673], turn_deg=[-15.43752, 10.66249, 1.21053], frames=18)
    left.lower(meters=0.05293, drift_xy=[-0.04572, -0.01786], turn_deg=[60.66974, -24.08592, 11.98596], frames=23)
    left.translate([-0.01503, 0.00484, -0.00319], turn_deg=[2.2364, -0.2, 1.44288], frames=19)
    right.begin(frame=165, position=[0.46707, -0.03484, 0.24483], xyzw=[0.97085, 0.033, 0.05343, 0.23131])
    right.translate([-0.00402, -0.00928, -0.00092], turn_deg=[-0.55897, 4.98512, 2.06949], frames=8)
    right.open_at(frame=177)
    right.lift(meters=0.06993, drift_xy=[0.00067, -0.00304], turn_deg=[64.35963, 14.29968, 12.30218], frames=14)
    right.translate([0.01961, 0.01366, 0.0061], turn_deg=[2.82261, 0.03096, -3.6388], frames=28)
    right.translate([-0.0067, 0.02893, 0.00099], turn_deg=[-42.76517, -18.73045, -5.72083], frames=15)
    right.lower(meters=0.01378, drift_xy=[-0.00561, -0.00104], turn_deg=[-1.30267, 2.7043, -4.19762], frames=15)
    right.close_at(frame=246)
    right.turn(rotvec_deg=[-38.74582, -32.17665, -12.24132], drift_m=[0.00967, 0.00678, 0.00044], frames=16)
    right.turn(rotvec_deg=[12.38602, 7.1784, 2.75754], drift_m=[0.00017, -0.00563, -0.0004], frames=3)
    right.translate([-0.0042, -0.05171, -0.00338], turn_deg=[90.87949, 40.06904, 37.28493], frames=8)
    right.translate([-0.00649, 0.01798, -0.01777], turn_deg=[-31.03868, -5.85313, 3.26651], frames=5)
    right.translate([-0.03219, -0.02847, -0.0334], turn_deg=[-2.88033, -0.96616, 6.6427], frames=19)
    right.translate([0.02702, -0.04881, -0.01088], turn_deg=[1.28217, 3.08346, -22.39069], frames=14)
    right.translate([-0.02371, 0.02082, -0.01342], turn_deg=[-19.39777, -4.50213, -3.88873], frames=31)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_shoe_laces(left, right)
    phase_2_other_shoe_laces(left, right)
    phase_3_other_shoe_laces(left, right)
    phase_4_other_shoe_laces(left, right)
    run_hands({'left': left, 'right': right}, frame_count=345, step=advance_frame)


perform()
