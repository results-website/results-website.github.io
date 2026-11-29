from timed_hand import TimedHand, run_hands


def phase_1_carry_remote_control(right):
    # 0–0.8 s · picks up remote control from table
    right.begin(frame=0, position=[0.48103, 0.03371, 0.24491], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.approach_grasp(start=0, at=14, locate=lambda: sample_grasp_pose('remote control'))
    right.close_at(frame=14)
    right.translate([-0.01404, 0.00012, -0.01], turn_deg=[-6.16792, 5.15939, 2.85397], frames=23)

def phase_2_other_remote_control(right):
    # 0.8–2.7 s · places remote control inside bowl
    right.begin(frame=24, position=[0.46446, 0.03359, 0.24463], xyzw=[0.99724, 0.02521, -0.04419, 0.05408])
    right.lift(meters=0.04034, drift_xy=[-0.00861, -0.01692], turn_deg=[-0.2183, 0.47844, 0.78542], frames=11)
    right.translate([0.02607, -0.05131, 0.01795], turn_deg=[1.43687, 1.21452, -0.35052], frames=13)
    right.translate([0.05751, -0.06223, -0.02549], turn_deg=[3.73975, 11.96353, -15.95409], frames=16)
    right.translate([0.01876, -0.00498, 0.01422], turn_deg=[6.24494, -6.10351, -4.23744], frames=15)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_remote_control(right)
    phase_2_other_remote_control(right)
    run_hands({'right': right}, frame_count=80, step=advance_frame)


perform()
