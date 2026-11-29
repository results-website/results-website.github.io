from timed_hand import TimedHand, run_hands


def phase_1_carry_string(left, right):
    # 0–2.5 s · Person carries string across bed to right side.
    left.begin(frame=0, position=[0.52476, 0.02516, 0.24742], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.turn(rotvec_deg=[1.99982, -14.77463, -2.28986], drift_m=[-0.00361, -0.0036, 0.01387], frames=32)
    left.lift(meters=0.02275, drift_xy=[0.00107, 0.00258], turn_deg=[-19.53643, 13.06396, 0.08789], frames=18)
    left.lower(meters=0.03427, drift_xy=[0.00905, 0.00262], turn_deg=[19.80565, -1.68965, 5.79219], frames=24)
    right.begin(frame=0, position=[0.4648, -0.05832, 0.41092], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.08048, drift_xy=[0.0001, 0.0647], turn_deg=[-17.73599, 19.32609, 5.22315], frames=4)
    right.lower(meters=0.05819, drift_xy=[0.03959, 2e-05], turn_deg=[-1.5202, -3.89399, -7.54901], frames=4)
    right.close_at(frame=23)
    right.turn(rotvec_deg=[8.47724, -5.87875, 4.12583], drift_m=[-0.00106, 0.00596, 0.00585], frames=46)
    right.translate([-0.07011, 0.02148, -0.01079], turn_deg=[-24.13812, -4.2926, 24.17589], frames=7)
    right.translate([-0.15492, -9e-05, 0.01501], turn_deg=[-14.25409, 31.58268, 35.047], frames=8)
    right.translate([-0.03788, -0.01424, 0.00826], turn_deg=[-0.73495, 1.07802, 8.39092], frames=5)

def phase_2_carry_string(left, right):
    # 2.5–3.5 s · Person carries string across bed to left side.
    left.begin(frame=75, position=[0.53112, 0.02641, 0.24918], xyzw=[0.99793, 0.0453, 0.04007, -0.02174])
    left.translate([0.00436, -0.01311, 0.00069], turn_deg=[4.39498, -2.95862, 0.5021], frames=29)
    right.begin(frame=75, position=[0.22792, 0.00987, 0.29378], xyzw=[0.69818, 0.59021, -0.18846, 0.35871])
    right.translate([-0.04862, -0.06938, -0.00254], turn_deg=[12.74664, 2.79208, -25.77157], frames=9)
    right.lower(meters=0.06461, drift_xy=[-0.01307, -0.06029], turn_deg=[-8.20488, 12.12254, -25.80291], frames=11)
    right.translate([0.02863, -0.01408, 0.01452], turn_deg=[-3.29075, -5.83434, -2.62435], frames=4)
    right.translate([0.07186, 0.02155, 0.07078], turn_deg=[3.97224, -25.80182, 1.41258], frames=5)

def phase_3_operate_fixture_tape_dispenser(left, right):
    # 3.5–7.5 s · Person presses down on tape dispenser to dispense tape.
    left.begin(frame=105, position=[0.53658, 0.01272, 0.24887], xyzw=[0.99442, 0.04978, 0.06869, -0.06278])
    left.translate([0.01293, 0.00771, 0.01106], turn_deg=[4.05202, -12.68608, 8.15526], frames=11)
    left.lift(meters=0.1332, drift_xy=[0.0224, 0.01848], turn_deg=[-8.10355, -8.04589, 3.62622], frames=10)
    left.open_at(frame=134)
    left.lower(meters=0.07487, drift_xy=[0.00807, -0.01077], turn_deg=[6.38995, 29.51051, -5.83652], frames=15)
    left.lower(meters=0.02049, drift_xy=[0.01227, -0.00719], turn_deg=[14.4747, -10.01633, -3.09598], frames=77)
    left.lift(meters=0.01804, drift_xy=[-0.00782, -0.0051], turn_deg=[-0.35347, -0.8437, -0.54265], frames=2)
    left.close_at(frame=223)
    left.lift(meters=0.1385, drift_xy=[-0.08286, -0.0248], turn_deg=[-15.83623, -43.3178, -6.98703], frames=4)
    right.begin(frame=105, position=[0.29751, -0.0929, 0.33408], xyzw=[0.95647, 0.17853, -0.0834, 0.21528])
    right.translate([0.06614, 0.04493, 0.01545], turn_deg=[2.98317, -9.9618, -1.5345], frames=4)
    right.translate([0.07108, 0.03567, -0.04933], turn_deg=[-4.58431, -5.55588, -9.67566], frames=5)
    right.lower(meters=0.03579, drift_xy=[0.02808, 0.0034], turn_deg=[-8.89393, -5.03616, -4.40271], frames=12)
    right.open_at(frame=152)
    right.lower(meters=0.03484, drift_xy=[0.02078, -0.00363], turn_deg=[-12.95952, 3.96698, -5.14616], frames=89)
    right.lift(meters=0.05109, drift_xy=[0.00045, 0.00377], turn_deg=[15.55179, -13.56995, 1.4161], frames=5)
    right.lift(meters=0.10378, drift_xy=[-0.04476, -0.05604], turn_deg=[30.7493, -30.70766, 3.56981], frames=4)

def phase_4_other_none(left, right):
    # 7.5–9.9 s · Camera pans away from person's hands.
    left.begin(frame=225, position=[0.46093, -0.01587, 0.49439], xyzw=[0.84838, 0.12851, 0.51347, 0.00915])
    left.translate([-0.06699, -0.02852, -0.02252], turn_deg=[0.75475, -10.93975, -5.23898], frames=4)
    left.lower(meters=0.17671, drift_xy=[-0.1168, -0.02059], turn_deg=[44.59091, 15.63249, -16.78798], frames=4)
    left.open_at(frame=236)
    left.lower(meters=0.07105, drift_xy=[-0.04598, 0.01383], turn_deg=[16.12941, 15.17627, 0.92061], frames=4)
    left.translate([-0.04626, -0.04458, 0.01139], turn_deg=[3.29248, -8.42851, -3.72343], frames=18)
    left.close_at(frame=261)
    left.open_at(frame=267)
    left.lower(meters=0.04148, drift_xy=[0.03104, -0.01577], turn_deg=[32.48521, -22.94557, 6.59355], frames=16)
    left.close_at(frame=272)
    left.open_at(frame=282)
    left.translate([-0.0188, 0.00684, -0.00541], turn_deg=[0.24118, 10.25956, -6.53273], frames=12)
    left.lift(meters=0.04006, drift_xy=[-0.00339, -0.01238], turn_deg=[-24.12839, -0.72732, -12.07827], frames=13)
    right.begin(frame=225, position=[0.41597, -0.09266, 0.40658], xyzw=[0.92057, -0.14527, 0.36195, -0.02072])
    right.close_at(frame=226)
    right.translate([-0.04007, -0.03209, -0.00318], turn_deg=[4.82177, -0.53865, -0.71964], frames=3)
    right.translate([-0.07695, -0.0489, -0.05522], turn_deg=[-1.39612, 8.70117, -2.20217], frames=3)
    right.lower(meters=0.07204, drift_xy=[-0.04421, -0.02088], turn_deg=[-2.85168, 14.4418, -3.02484], frames=3)
    right.translate([-0.02701, 0.00073, -0.02338], turn_deg=[0.04269, -0.64354, 0.65205], frames=3)
    right.lift(meters=0.06316, drift_xy=[-0.01436, 0.03801], turn_deg=[-2.17544, -18.23385, 7.6681], frames=11)
    right.lower(meters=0.0218, drift_xy=[-0.01654, 0.01003], turn_deg=[2.27252, 7.73041, 4.07794], frames=7)
    right.hold(frames=41)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_string(left, right)
    phase_2_carry_string(left, right)
    phase_3_operate_fixture_tape_dispenser(left, right)
    phase_4_other_none(left, right)
    run_hands({'left': left, 'right': right}, frame_count=300, step=advance_frame)


perform()
