from timed_hand import TimedHand, run_hands


def phase_1_carry_cup(left, right):
    # 0–0.6 s · Both hands move toward objects on bed.
    left.begin(frame=0, position=[0.39748, 0.11337, 0.27047], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=3)
    left.translate([0.02526, -0.013, 0.01782], turn_deg=[3.13816, 2.27674, 1.91982], frames=17)
    right.begin(frame=0, position=[0.36638, -0.08821, 0.25643], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=11)
    right.translate([0.02497, -0.03326, 0.03706], turn_deg=[5.74235, -1.25199, -9.19775], frames=6)

def phase_2_carry_cup(left, right):
    # 0.6–1.2 s · Right hand picks up the cup.
    left.begin(frame=18, position=[0.43629, 0.09048, 0.29075], xyzw=[0.99863, 0.02308, -0.01336, -0.04512])
    left.translate([0.06485, -0.06344, -0.05095], turn_deg=[21.74482, -6.62156, -0.40886], frames=9)
    left.lower(meters=0.0201, drift_xy=[-0.00022, -0.01831], turn_deg=[7.61404, -9.60645, -3.26352], frames=8)
    right.begin(frame=18, position=[0.40879, -0.14242, 0.31074], xyzw=[0.98956, -0.11604, 0.00499, -0.08531])
    right.open_at(frame=24)
    right.translate([0.05513, -0.03893, 0.02113], turn_deg=[-4.04936, -5.4155, -14.74144], frames=7)
    right.lower(meters=0.07356, drift_xy=[0.02975, 0.00884], turn_deg=[-9.84407, 9.85675, 0.61593], frames=10)

def phase_3_turn_cup(left, right):
    # 1.2–2.7 s · Cup is rotated to show its features.
    left.begin(frame=36, position=[0.50039, 0.00878, 0.22017], xyzw=[0.94635, 0.01335, 0.13955, -0.29114])
    left.hold(frames=44)
    right.begin(frame=36, position=[0.49406, -0.17254, 0.25694], xyzw=[-0.97183, 0.22973, -0.00619, -0.05232])
    right.lift(meters=0.01532, drift_xy=[-0.00173, 0.00117], turn_deg=[6.94205, 0.783, 1.20215], frames=12)
    right.lift(meters=0.12896, drift_xy=[-0.00217, 0.04218], turn_deg=[3.11806, -17.1935, 3.05453], frames=8)
    right.translate([-0.00624, 0.0508, 0.03498], turn_deg=[0.5127, -5.43638, 7.31323], frames=4)
    right.translate([0.0176, 0.07705, -0.07867], turn_deg=[-13.1296, 10.92766, 7.70411], frames=10)
    right.lower(meters=0.05321, drift_xy=[-0.00212, -0.00124], turn_deg=[-5.29101, 2.64374, 0.87698], frames=10)

def phase_4_carry_cup(right):
    # 2.7–3 s · Cup is placed upright on the base.
    right.begin(frame=81, position=[0.49884, -0.00252, 0.30487], xyzw=[0.99476, -0.03421, 0.06071, 0.07483])
    right.lift(meters=0.03176, drift_xy=[-0.02044, -0.01564], turn_deg=[4.61886, -4.50627, 0.4221], frames=8)

def phase_5_other_cup(left, right):
    # 3–4.2 s · Hands rest beside the placed cup.
    left.begin(frame=90, position=[0.48523, 0.02951, 0.238], xyzw=[0.94736, -0.00713, 0.11407, -0.29907])
    left.close_at(frame=97)
    left.translate([-0.06692, 0.07159, 0.07244], turn_deg=[-38.51014, 20.54381, 3.71831], frames=11)
    left.lower(meters=0.03927, drift_xy=[-0.01551, 0.02893], turn_deg=[-1.25184, 3.47645, 1.68438], frames=8)
    left.translate([0.01058, 0.00613, 0.00564], turn_deg=[-5.43481, -0.85663, 3.9702], frames=16)
    right.begin(frame=90, position=[0.46768, -0.02916, 0.35439], xyzw=[0.99323, -0.03625, 0.10975, 0.01207])
    right.translate([-0.0756, -0.06406, 0.00758], turn_deg=[16.02947, 2.63559, 1.50471], frames=11)
    right.lower(meters=0.10131, drift_xy=[-0.01971, 0.00456], turn_deg=[-5.51058, 14.83965, 3.9929], frames=10)
    right.close_at(frame=122)
    right.translate([-0.00242, 0.00366, -0.00339], turn_deg=[-5.05264, -4.25164, 1.49981], frames=14)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_cup(left, right)
    phase_2_carry_cup(left, right)
    phase_3_turn_cup(left, right)
    phase_4_carry_cup(right)
    phase_5_other_cup(left, right)
    run_hands({'left': left, 'right': right}, frame_count=130, step=advance_frame)


perform()
