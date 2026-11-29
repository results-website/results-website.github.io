from timed_hand import TimedHand, run_hands


def phase_1_carry_yellow_cup(left):
    # 0–0.6 s · picks up the yellow cup
    left.begin(frame=0, position=[0.3671, -0.00428, 0.24148], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([0.04407, 0.07237, -0.01399], turn_deg=[-3.57636, 11.77701, 37.4851], frames=11)
    left.open_at(frame=13)
    left.translate([0.04492, -0.0152, -0.00776], turn_deg=[-8.50073, 2.87545, -6.71512], frames=6)

def phase_2_use_tool_yellow_cup(left):
    # 0.6–2.4 s · pours water from the yellow cup into the gray tray
    left.begin(frame=18, position=[0.46447, 0.04254, 0.22853], xyzw=[-0.95264, -0.2305, 0.14881, -0.13117])
    left.translate([0.02811, -0.00837, 0.01732], turn_deg=[4.01652, -6.07075, 2.27212], frames=8)
    left.lift(meters=0.05862, drift_xy=[-0.00228, -0.05192], turn_deg=[39.7285, -14.1428, -7.10131], frames=9)
    left.translate([-0.00542, -0.04684, 0.00804], turn_deg=[40.48422, -24.93232, -15.11758], frames=20)
    left.translate([0.0167, 0.03575, 0.00742], turn_deg=[-29.7637, 16.97802, 13.50332], frames=6)
    left.translate([-0.03884, 0.06019, -0.0632], turn_deg=[-62.79121, 31.94507, -5.85928], frames=6)
    left.turn(rotvec_deg=[-26.1298, 8.25747, -0.91533], drift_m=[-0.00685, 0.00775, -0.00389], frames=4)


def perform():
    left = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_yellow_cup(left)
    phase_2_use_tool_yellow_cup(left)
    run_hands({'left': left}, frame_count=75, step=advance_frame)


perform()
