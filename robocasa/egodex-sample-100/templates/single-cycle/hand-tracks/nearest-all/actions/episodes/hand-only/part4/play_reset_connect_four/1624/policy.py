from timed_hand import TimedHand, run_hands


def phase_1_carry_yellow_disc(left, right):
    # 0–0.4 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place a red disc.
    left.begin(frame=0, position=[0.40089, 0.08422, 0.25986], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lift(meters=0.06609, drift_xy=[-0.00681, 0.02047], turn_deg=[-11.41432, -5.98909, 1.59382], frames=6)
    left.translate([0.03451, -0.02337, -0.0043], turn_deg=[18.5931, 22.73952, -2.48512], frames=5)
    right.begin(frame=0, position=[0.3461, -0.26613, 0.25264], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.lift(meters=0.02915, drift_xy=[-0.00391, 0.0015], turn_deg=[6.19576, -4.99202, -1.72373], frames=5)
    right.translate([0.03398, 0.08558, 0.06379], turn_deg=[5.0938, 6.6117, 10.06922], frames=6)

def phase_2_carry_red_disc(left, right):
    # 0.4–0.8 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    left.begin(frame=12, position=[0.44173, 0.06576, 0.30658], xyzw=[0.97597, -0.00148, -0.18444, -0.11601])
    left.lower(meters=0.06431, drift_xy=[0.03944, -0.021], turn_deg=[26.30842, 15.66883, -0.40397], frames=11)
    right.begin(frame=12, position=[0.39053, -0.13973, 0.34212], xyzw=[0.99042, 0.08779, -0.05919, -0.08868])
    right.translate([0.0308, 0.10619, -0.08273], turn_deg=[-0.35885, 31.70142, 13.1088], frames=6)
    right.translate([0.0455, -0.00796, -0.00236], turn_deg=[26.40169, -5.21353, -23.12787], frames=5)

def phase_3_carry_yellow_disc(left, right):
    # 0.8–1.2 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    left.begin(frame=24, position=[0.48413, 0.0413, 0.2336], xyzw=[-0.88976, -0.01213, 0.32319, 0.32206])
    left.translate([0.01504, -0.01946, -0.01602], turn_deg=[-2.50073, -14.47968, -7.23134], frames=11)
    right.begin(frame=24, position=[0.47368, -0.05495, 0.26021], xyzw=[-0.89446, -0.05473, 0.20512, 0.39353])
    right.translate([0.00867, -0.03134, 0.01257], turn_deg=[15.58917, -7.51441, -15.16203], frames=11)

def phase_4_carry_red_disc(left, right):
    # 1.2–1.6 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    left.begin(frame=36, position=[0.49883, 0.02188, 0.21851], xyzw=[0.9299, -0.00835, -0.18352, -0.31864])
    left.hold(frames=11)
    right.begin(frame=36, position=[0.48237, -0.08854, 0.27199], xyzw=[-0.84311, 0.01665, 0.08303, 0.53103])
    right.hold(frames=11)

def phase_5_carry_yellow_disc(left, right):
    # 1.6–2 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    left.begin(frame=48, position=[0.49866, 0.02214, 0.22067], xyzw=[0.93004, -0.003, -0.18389, -0.31812])
    left.hold(frames=11)
    right.begin(frame=48, position=[0.4805, -0.09785, 0.2766], xyzw=[-0.84793, 0.04326, 0.07186, 0.52342])
    right.close_at(frame=52)
    right.translate([-0.00318, -0.01407, 0.00231], turn_deg=[6.36932, 2.13264, -4.25396], frames=11)

def phase_6_carry_red_disc(left, right):
    # 2–2.4 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    left.begin(frame=60, position=[0.49879, 0.02269, 0.22148], xyzw=[0.92952, -7e-05, -0.18473, -0.31917])
    left.hold(frames=11)
    right.begin(frame=60, position=[0.4774, -0.11151, 0.27654], xyzw=[-0.81782, 0.08427, 0.07715, 0.56402])
    right.hold(frames=11)

def phase_7_carry_yellow_disc(left, right):
    # 2.4–2.8 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    left.begin(frame=72, position=[0.49917, 0.02336, 0.22203], xyzw=[0.92866, 0.00289, -0.1852, -0.32139])
    left.hold(frames=11)
    right.begin(frame=72, position=[0.47778, -0.11226, 0.27494], xyzw=[-0.8168, 0.09264, 0.08733, 0.5627])
    right.hold(frames=11)

def phase_8_carry_red_disc(left, right):
    # 2.8–3.2 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    left.begin(frame=84, position=[0.49952, 0.0236, 0.22206], xyzw=[0.92832, 0.00769, -0.18677, -0.32137])
    left.hold(frames=11)
    right.begin(frame=84, position=[0.47885, -0.10013, 0.2726], xyzw=[-0.81581, 0.05303, 0.12952, 0.56113])
    right.hold(frames=11)

def phase_9_carry_yellow_disc(left, right):
    # 3.2–3.6 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    left.begin(frame=96, position=[0.49815, 0.02462, 0.2213], xyzw=[0.92692, 0.0175, -0.19343, -0.32108])
    left.lift(meters=0.06184, drift_xy=[-0.02387, 0.03068], turn_deg=[-27.91588, -12.01591, 4.51011], frames=8)
    right.begin(frame=96, position=[0.46706, -0.09573, 0.27623], xyzw=[-0.81811, 0.00063, 0.1706, 0.54917])
    right.translate([-0.08939, -0.06428, 0.0555], turn_deg=[-16.53573, -8.09586, 12.32496], frames=8)

def phase_10_carry_red_disc():
    # 3.6–4 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_11_carry_yellow_disc():
    # 4–4.4 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.

def phase_12_carry_red_disc():
    # 4.4–4.8 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_13_carry_yellow_disc():
    # 4.8–5.2 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.

def phase_14_carry_red_disc():
    # 5.2–5.6 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_15_carry_yellow_disc():
    # 5.6–6 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.

def phase_16_carry_red_disc():
    # 6–6.4 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_17_carry_yellow_disc():
    # 6.4–6.8 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.

def phase_18_carry_red_disc():
    # 6.8–7.2 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_19_carry_yellow_disc():
    # 7.2–7.6 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.

def phase_20_carry_red_disc():
    # 7.6–8 s · right hand places a red disc into the bottom row of the connect four board while left hand prepares to place another yellow disc.
    pass  # No continuous hand pose in this window.

def phase_21_carry_yellow_disc():
    # 8–8.4 s · left hand places a yellow disc into the bottom row of the connect four board while right hand prepares to place another red disc.
    pass  # No continuous hand pose in this window.


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_yellow_disc(left, right)
    phase_2_carry_red_disc(left, right)
    phase_3_carry_yellow_disc(left, right)
    phase_4_carry_red_disc(left, right)
    phase_5_carry_yellow_disc(left, right)
    phase_6_carry_red_disc(left, right)
    phase_7_carry_yellow_disc(left, right)
    phase_8_carry_red_disc(left, right)
    phase_9_carry_yellow_disc(left, right)
    phase_10_carry_red_disc()
    phase_11_carry_yellow_disc()
    phase_12_carry_red_disc()
    phase_13_carry_yellow_disc()
    phase_14_carry_red_disc()
    phase_15_carry_yellow_disc()
    phase_16_carry_red_disc()
    phase_17_carry_yellow_disc()
    phase_18_carry_red_disc()
    phase_19_carry_yellow_disc()
    phase_20_carry_red_disc()
    phase_21_carry_yellow_disc()
    run_hands({'left': left, 'right': right}, frame_count=105, step=advance_frame)


perform()
