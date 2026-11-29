from timed_hand import TimedHand, run_hands


def phase_1_carry_plush_toy(right):
    # 0–0.3 s · picks up plush toy from bed
    right.begin(frame=0, position=[0.2197, 0.08006, 0.26007], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.translate([0.17213, -0.06172, 0.02007], turn_deg=[-1.60929, -9.23187, -29.88985], frames=8)

def phase_2_carry_plush_toy(right):
    # 0.3–1.3 s · places plush toy on top of box
    right.begin(frame=9, position=[0.42838, 0.00575, 0.26444], xyzw=[0.95492, -0.28027, 0.09434, 0.02582])
    right.approach_grasp(start=9, at=14, locate=lambda: sample_grasp_pose('plush toy'))
    right.close_at(frame=14)
    right.lower(meters=0.0448, drift_xy=[0.04086, -0.00225], turn_deg=[7.81837, 4.06617, -5.98432], frames=6)
    right.lift(meters=0.02023, drift_xy=[0.00906, 0.00204], turn_deg=[6.44743, -1.04755, -2.6796], frames=4)
    right.translate([0.06497, -0.02007, 0.05907], turn_deg=[0.22541, -8.5297, -11.68921], frames=6)
    right.translate([0.04213, 0.00333, -0.03781], turn_deg=[1.88371, 3.99152, -1.75681], frames=7)
    right.lift(meters=0.0364, drift_xy=[-0.0245, -0.00809], turn_deg=[-2.84161, -8.24984, 1.66472], frames=7)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_plush_toy(right)
    phase_2_carry_plush_toy(right)
    run_hands({'right': right}, frame_count=40, step=advance_frame)


perform()
