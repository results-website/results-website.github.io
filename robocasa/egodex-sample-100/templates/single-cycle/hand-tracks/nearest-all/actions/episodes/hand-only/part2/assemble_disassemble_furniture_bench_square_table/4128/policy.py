from timed_hand import TimedHand, run_hands


def phase_1_carry_bottle_cap(left):
    # 0–3.5 s · The left hand picks up a bottle cap and moves it towards the white structure on the green surface.
    left.begin(frame=0, position=[0.53447, 0.09275, 0.28205], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lower(meters=0.08773, drift_xy=[-0.00515, -0.03752], turn_deg=[49.38254, 15.59404, -7.94585], frames=9)
    left.lift(meters=0.07659, drift_xy=[-0.02619, -0.02006], turn_deg=[-42.86607, -4.30285, -7.41678], frames=7)
    left.translate([-0.04111, -0.04604, -0.01194], turn_deg=[3.44071, -10.65209, -13.60665], frames=11)
    left.open_at(frame=35)
    left.translate([0.01606, 0.0033, -0.00803], turn_deg=[13.40193, -3.64102, 14.55388], frames=13)
    left.approach_grasp(start=36, at=45, locate=lambda: sample_grasp_pose('bottle cap'))
    left.close_at(frame=45)
    left.translate([0.02399, 0.03197, -0.02026], turn_deg=[-10.27939, 14.72267, -3.43186], frames=8)
    left.open_at(frame=67)
    left.approach_grasp(start=68, at=82, locate=lambda: sample_grasp_pose('bottle cap'))
    left.close_at(frame=82)
    for _ in range(2):
        left.stroke([-0.02755, -0.0359, 0.01283], turn_deg=[-1.04661, -0.90524, -0.82267], frames=7.5006)
        left.stroke([0.02119, 0.03168, -0.00639], turn_deg=[-1.46505, -1.26717, -1.15158], frames=10.499399999999998)
    left.translate([-0.02532, -0.03215, 0.01541], turn_deg=[0.44493, -0.2201, -0.70258], frames=7)
    left.lower(meters=0.01731, drift_xy=[0.0122, 0.00391], turn_deg=[7.73681, 0.3936, 1.17233], frames=12)


def perform():
    left = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_bottle_cap(left)
    run_hands({'left': left}, frame_count=104, step=advance_frame)


perform()
