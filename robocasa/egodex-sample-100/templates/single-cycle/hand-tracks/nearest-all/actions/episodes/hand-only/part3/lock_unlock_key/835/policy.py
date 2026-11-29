from timed_hand import TimedHand, run_hands


def phase_1_carry_padlock(left, right):
    # 0–0.5 s · Both hands move toward the padlock and key on the bed.
    left.begin(frame=0, position=[0.51403, 0.06442, 0.23689], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=4)
    left.translate([-0.04845, 0.0066, -0.008], turn_deg=[4.40576, 8.82693, -18.03421], frames=14)
    right.begin(frame=0, position=[0.51251, -0.03624, 0.31616], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.06067, drift_xy=[-0.03407, 0.02444], turn_deg=[-22.30084, 19.57549, 19.36509], frames=14)

def phase_2_carry_key(right):
    # 0.5–1 s · Right hand picks up the key.
    right.begin(frame=15, position=[0.47589, -0.0126, 0.25098], xyzw=[0.94814, 0.17131, -0.17682, 0.20104])
    right.translate([0.00084, -0.00745, -0.00792], turn_deg=[-6.81137, 0.05921, 0.42013], frames=14)

def phase_3_carry_padlock(left, right):
    # 1–1.5 s · Left hand holds the padlock steady while right hand prepares to insert the key.
    left.begin(frame=30, position=[0.45791, 0.07429, 0.21903], xyzw=[0.98027, -0.16985, -0.06456, -0.07779])
    left.translate([0.00285, -0.00836, 0.00377], turn_deg=[-2.35838, -3.75734, 1.48327], frames=14)
    right.begin(frame=30, position=[0.47678, -0.02025, 0.243], xyzw=[0.93369, 0.1639, -0.18636, 0.25814])
    right.open_at(frame=40)
    right.translate([0.01852, -0.0129, -0.01201], turn_deg=[-9.98511, -11.03197, -5.32034], frames=14)

def phase_4_operate_fixture_key(left, right):
    # 1.5–2 s · Right hand inserts the key into the padlock.
    left.begin(frame=45, position=[0.46117, 0.06134, 0.2281], xyzw=[0.98685, -0.14973, -0.03678, -0.04857])
    left.lift(meters=0.04809, drift_xy=[0.02665, -0.02345], turn_deg=[-23.43906, -6.38942, 12.50854], frames=14)
    right.begin(frame=45, position=[0.49767, -0.02906, 0.24346], xyzw=[0.93946, 0.07506, -0.12389, 0.31055])
    right.close_at(frame=48)
    right.lift(meters=0.04917, drift_xy=[-0.01899, 0.02698], turn_deg=[33.40465, 14.8119, -0.28863], frames=14)

def phase_5_operate_fixture_key(right):
    # 2–2.5 s · Right hand turns the key in the padlock.
    right.begin(frame=60, position=[0.47834, -0.00207, 0.29898], xyzw=[0.96776, 0.14496, -0.2059, 0.00591])
    right.hold(frames=14)

def phase_6_operate_fixture_key(right):
    # 2.5–3 s · Right hand continues turning the key in the padlock.
    right.begin(frame=75, position=[0.47559, 0.00123, 0.30261], xyzw=[0.9709, 0.13845, -0.1954, -0.00204])
    right.turn(rotvec_deg=[1.78096, 10.05294, -8.25311], drift_m=[0.00899, -0.00151, -0.00857], frames=14)

def phase_7_operate_fixture_key(right):
    # 3–3.5 s · Right hand keeps turning the key in the padlock.
    right.begin(frame=90, position=[0.4908, -0.00432, 0.28878], xyzw=[0.958, 0.04998, -0.28008, -0.0361])
    right.open_at(frame=92)
    right.translate([-0.00555, 0.00399, -0.00747], turn_deg=[-7.85702, -4.531, 2.05982], frames=10)
    right.turn(rotvec_deg=[12.69931, 15.80485, 4.32168], drift_m=[-0.00756, 0.00496, 0.0047], frames=4)

def phase_8_operate_fixture_key(right):
    # 3.5–4 s · Right hand continues turning the key in the padlock.
    right.begin(frame=105, position=[0.47532, 0.00587, 0.28475], xyzw=[0.86829, 0.13826, -0.4583, -0.13005])
    right.turn(rotvec_deg=[10.93293, 22.17442, 4.52382], drift_m=[-0.00108, -0.00203, 0.00483], frames=5)
    right.turn(rotvec_deg=[-18.54104, -46.94946, -4.74733], drift_m=[0.00531, -0.00101, 0.00112], frames=9)

def phase_9_operate_fixture_key(right):
    # 4–4.5 s · Right hand keeps turning the key in the padlock.
    right.begin(frame=120, position=[0.47886, 0.00331, 0.29094], xyzw=[0.95306, 0.13221, -0.27061, -0.03108])
    right.translate([0.02083, -0.02103, 0.01797], turn_deg=[0.09592, -5.64733, -8.51023], frames=14)

def phase_10_carry_padlock(left, right):
    # 4.5–5.2 s · Both hands move away from the padlock and key on the bed.
    left.begin(frame=135, position=[0.51507, 0.04458, 0.30315], xyzw=[0.95637, 0.04419, 0.2239, 0.18239])
    left.open_at(frame=154)
    left.lower(meters=0.06609, drift_xy=[-0.04506, 0.00162], turn_deg=[23.26673, 25.45892, -14.31221], frames=20)
    right.begin(frame=135, position=[0.51219, -0.03035, 0.31643], xyzw=[0.9768, 0.04716, -0.2011, -0.05645])
    right.approach_grasp(start=135, at=136, locate=lambda: sample_grasp_pose('padlock'))
    right.close_at(frame=136)
    right.hold(frames=8)
    right.lower(meters=0.0638, drift_xy=[-0.02936, 0.01739], turn_deg=[-27.11426, 1.45983, 17.12207], frames=12)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_padlock(left, right)
    phase_2_carry_key(right)
    phase_3_carry_padlock(left, right)
    phase_4_operate_fixture_key(left, right)
    phase_5_operate_fixture_key(right)
    phase_6_operate_fixture_key(right)
    phase_7_operate_fixture_key(right)
    phase_8_operate_fixture_key(right)
    phase_9_operate_fixture_key(right)
    phase_10_carry_padlock(left, right)
    run_hands({'left': left, 'right': right}, frame_count=160, step=advance_frame)


perform()
