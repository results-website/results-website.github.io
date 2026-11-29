from timed_hand import TimedHand, run_hands


def phase_1_other_pink_donut(right):
    # 0–0.8 s · Hand reaches towards pink donut, then moves away without touching it.
    right.begin(frame=0, position=[0.49496, -0.15021, 0.24293], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lift(meters=0.022, drift_xy=[-0.00172, 0.00662], turn_deg=[0.61521, -1.35405, 0.99374], frames=9)
    right.open_at(frame=15)
    right.lift(meters=0.08713, drift_xy=[-0.04123, 0.06539], turn_deg=[4.62906, -9.25054, 12.36869], frames=7)
    right.translate([-0.03717, 0.06916, -0.01623], turn_deg=[-7.73455, 5.16332, 12.40385], frames=7)

def phase_2_other_green_block(right):
    # 0.8–1.2 s · Hand picks up green block.
    right.begin(frame=24, position=[0.41389, 4e-05, 0.31557], xyzw=[0.97362, 0.22714, 0.00897, 0.01973])
    right.lower(meters=0.09166, drift_xy=[-0.00883, 0.00094], turn_deg=[-18.55313, 21.66821, -3.52999], frames=11)

def phase_3_use_tool_green_block(right):
    # 1.2–2.7 s · Hand places green block onto white spatula.
    right.begin(frame=36, position=[0.40532, 0.0012, 0.22094], xyzw=[0.94831, 0.19423, -0.2117, 0.13475])
    right.hold(frames=14)
    right.lift(meters=0.09084, drift_xy=[0.05656, 0.02439], turn_deg=[1.58682, -9.30862, -3.43317], frames=10)
    right.lower(meters=0.1011, drift_xy=[0.02615, 0.02463], turn_deg=[-9.05631, 9.96296, -5.11919], frames=13)
    right.lift(meters=0.07453, drift_xy=[0.01084, -0.02312], turn_deg=[11.07961, -13.27456, 1.85477], frames=7)

def phase_4_other_pink_donut(right):
    # 2.7–3.4 s · Hand reaches towards pink donut again, then stops.
    right.begin(frame=81, position=[0.49749, 0.01264, 0.31035], xyzw=[0.98326, 0.13881, -0.07456, 0.09153])
    right.translate([0.01457, -0.10956, -0.04757], turn_deg=[13.06247, -18.66396, -11.84002], frames=11)
    right.hold(frames=9)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_pink_donut(right)
    phase_2_other_green_block(right)
    phase_3_use_tool_green_block(right)
    phase_4_other_pink_donut(right)
    run_hands({'right': right}, frame_count=104, step=advance_frame)


perform()
