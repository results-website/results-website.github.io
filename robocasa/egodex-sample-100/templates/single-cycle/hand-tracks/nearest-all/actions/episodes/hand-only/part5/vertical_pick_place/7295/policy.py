from timed_hand import TimedHand, run_hands


def phase_1_other_green_toy(right):
    # 0–0.8 s · right hand moves toward green toy, grasps it, lifts it slightly
    right.begin(frame=0, position=[0.45577, 0.0125, 0.24456], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.02226, -0.02976, 0.00911], turn_deg=[26.91416, 17.76444, -9.3249], frames=15)
    right.lift(meters=0.09257, drift_xy=[0.01343, 0.02564], turn_deg=[-8.08421, -7.31557, 10.59172], frames=8)

def phase_2_carry_green_toy(right):
    # 0.8–2.9 s · right hand carries green toy to container and places it inside
    right.begin(frame=24, position=[0.48783, 0.03001, 0.34548], xyzw=[0.99255, 0.03178, -0.1015, -0.05936])
    right.lower(meters=0.07984, drift_xy=[-0.01997, 0.03055], turn_deg=[-58.41224, -1.43305, 14.08434], frames=6)
    right.lower(meters=0.04597, drift_xy=[-0.00271, 0.01037], turn_deg=[-4.11017, 0.33017, -0.80769], frames=10)
    right.lift(meters=0.03571, drift_xy=[0.01124, -0.0135], turn_deg=[-5.73905, 0.45364, -1.50879], frames=3)
    right.lift(meters=0.10414, drift_xy=[0.0591, -0.04489], turn_deg=[2.86338, -8.08325, -12.59146], frames=4)
    right.translate([0.03974, -0.04134, 0.03175], turn_deg=[-2.73853, -2.30714, -11.21903], frames=3)
    right.translate([0.03721, -0.05143, -0.0333], turn_deg=[-3.39957, 8.57479, -13.86922], frames=7)
    right.translate([-0.00133, 0.01415, 0.00911], turn_deg=[2.63894, -1.14241, 3.18641], frames=7)
    right.translate([-0.04929, 0.02759, -0.00137], turn_deg=[3.46887, -6.99214, 9.99996], frames=6)
    right.lower(meters=0.11556, drift_xy=[-0.08627, 0.05021], turn_deg=[32.40153, -5.60237, 19.22209], frames=9)
    right.lower(meters=0.02537, drift_xy=[-0.00919, -0.01108], turn_deg=[23.53403, -0.56311, -4.34894], frames=7)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_other_green_toy(right)
    phase_2_carry_green_toy(right)
    run_hands({'right': right}, frame_count=89, step=advance_frame)


perform()
