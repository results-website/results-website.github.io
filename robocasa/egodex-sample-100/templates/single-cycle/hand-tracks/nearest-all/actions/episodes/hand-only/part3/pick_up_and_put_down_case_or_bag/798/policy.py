from timed_hand import TimedHand, run_hands


def phase_1_carry_shopping_bag(right):
    # 0–0.4 s · picks up the shopping bag by its handles
    right.begin(frame=0, position=[0.40172, 0.00745, 0.30277], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.lift(meters=0.15735, drift_xy=[0.03383, -0.09867], turn_deg=[-11.47164, -25.57765, -25.18462], frames=11)

def phase_2_carry_shopping_bag(right):
    # 0.4–3.5 s · lifts and slightly rotates the shopping bag
    right.begin(frame=12, position=[0.43933, -0.10072, 0.4831], xyzw=[0.94706, -0.22356, 0.21493, 0.08309])
    right.approach_grasp(start=12, at=14, locate=lambda: sample_grasp_pose('shopping bag'))
    right.close_at(frame=14)
    right.lift(meters=0.07636, drift_xy=[0.01259, 0.00034], turn_deg=[53.94107, 34.53906, 27.41079], frames=15)
    right.open_at(frame=32)
    right.lower(meters=0.02601, drift_xy=[-0.00289, 0.00547], turn_deg=[-8.64314, -12.52692, -0.60967], frames=13)
    right.approach_grasp(start=33, at=42, locate=lambda: sample_grasp_pose('shopping bag'))
    right.close_at(frame=42)
    right.lift(meters=0.02634, drift_xy=[-0.00898, -0.01901], turn_deg=[26.31328, 26.26268, 21.69548], frames=9)
    right.translate([0.02325, -0.0148, -0.00127], turn_deg=[-3.83099, -11.86218, -19.19452], frames=24)
    right.lift(meters=0.02996, drift_xy=[0.01107, -0.00079], turn_deg=[12.42369, -3.95324, 0.17319], frames=7)
    right.open_at(frame=93)
    right.lift(meters=0.04547, drift_xy=[0.00276, 0.04251], turn_deg=[-35.47003, 14.69034, 0.27856], frames=16)
    right.lift(meters=0.06863, drift_xy=[0.00525, 0.0174], turn_deg=[0.52166, -14.76713, -9.92043], frames=8)

def phase_3_carry_shopping_bag(right):
    # 3.5–6.2 s · places the shopping bag against the wall corner
    right.begin(frame=105, position=[0.48036, -0.06377, 0.71873], xyzw=[0.94097, -0.10719, -0.09072, -0.30798])
    right.lift(meters=0.04763, drift_xy=[-0.00282, 0.00644], turn_deg=[11.76963, -15.44337, -0.6982], frames=8)
    right.translate([0.0779, 0.06852, -0.06556], turn_deg=[-7.83274, 1.82766, 7.18209], frames=14)
    right.lower(meters=0.11792, drift_xy=[0.10091, 0.04098], turn_deg=[-0.15757, 7.02789, 7.71338], frames=20)
    right.lower(meters=0.0855, drift_xy=[-0.02054, 0.00337], turn_deg=[-31.01495, 1.32352, -1.84639], frames=9)
    right.open_at(frame=160)
    right.approach_grasp(start=161, at=165, locate=lambda: sample_grasp_pose('shopping bag'))
    right.close_at(frame=165)
    right.translate([-0.03877, -0.01108, -0.0161], turn_deg=[-1.71061, -7.24678, 1.30313], frames=11)
    right.open_at(frame=169)
    right.lower(meters=0.15341, drift_xy=[-0.08033, -0.05679], turn_deg=[9.32376, 15.57128, -0.57626], frames=18)

def phase_4_touch_shopping_bag(right):
    # 6.2–7.8 s · briefly touches the top of the shopping bag
    right.begin(frame=186, position=[0.51012, -0.01062, 0.30652], xyzw=[0.96698, -0.00931, -0.19313, -0.16599])
    right.lower(meters=0.08477, drift_xy=[-0.05117, 0.01098], turn_deg=[-5.33542, 12.48885, 1.69935], frames=13)
    right.hold(frames=34)

def phase_5_carry_shopping_bag(right):
    # 7.8–9.9 s · lifts the shopping bag again by its handles
    right.begin(frame=234, position=[0.45687, -4e-05, 0.22035], xyzw=[0.95285, -0.02848, -0.28896, -0.08808])
    right.approach_grasp(start=234, at=242, locate=lambda: sample_grasp_pose('shopping bag'))
    right.close_at(frame=242)
    right.translate([0.02383, 0.0057, 0.01537], turn_deg=[-0.98795, -4.29274, -1.49002], frames=11)
    right.open_at(frame=249)
    right.lift(meters=0.17516, drift_xy=[0.07347, 0.02411], turn_deg=[-10.71204, -43.66801, -10.68272], frames=9)
    right.approach_grasp(start=250, at=262, locate=lambda: sample_grasp_pose('shopping bag'))
    right.close_at(frame=262)
    right.lift(meters=0.07935, drift_xy=[0.05197, 0.00153], turn_deg=[-1.29618, 10.60966, -8.43486], frames=9)
    right.lift(meters=0.06817, drift_xy=[-0.00342, 0.0336], turn_deg=[35.45585, 32.36755, 19.19167], frames=17)
    right.open_at(frame=281)
    right.translate([0.01936, -0.02388, -0.02075], turn_deg=[-25.48848, -4.60321, -15.44708], frames=16)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_shopping_bag(right)
    phase_2_carry_shopping_bag(right)
    phase_3_carry_shopping_bag(right)
    phase_4_touch_shopping_bag(right)
    phase_5_carry_shopping_bag(right)
    run_hands({'right': right}, frame_count=300, step=advance_frame)


perform()
