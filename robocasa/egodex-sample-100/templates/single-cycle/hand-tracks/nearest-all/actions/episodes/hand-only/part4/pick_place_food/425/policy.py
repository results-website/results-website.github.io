from timed_hand import TimedHand, run_hands


def phase_1_carry_apple(right):
    # 0–1.5 s · Hand picks up an apple from a basket and places it on a plate.
    right.begin(frame=0, position=[0.35561, 0.12125, 0.32574], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.01073, -0.00403, 0.00086], turn_deg=[0.78809, 1.16894, -2.16138], frames=6)
    right.translate([0.09642, 0.00613, 0.02039], turn_deg=[-7.53639, 3.849, -15.08706], frames=6)
    right.translate([0.0722, 0.0289, -0.04168], turn_deg=[-22.33263, 16.80284, -7.59345], frames=5)
    right.translate([0.05865, 0.00155, -0.05601], turn_deg=[-17.01074, 3.10377, -16.17751], frames=8)
    right.open_at(frame=27)
    right.lift(meters=0.08481, drift_xy=[-0.0444, -0.00408], turn_deg=[13.0994, -17.85455, 6.94509], frames=6)
    right.translate([-0.07369, -0.03829, 0.04277], turn_deg=[17.76373, -8.46212, 11.7588], frames=4)
    right.translate([-0.04287, -0.1384, 0.00057], turn_deg=[26.88611, -1.30714, -2.30305], frames=5)
    right.translate([0.0119, -0.10035, -0.01832], turn_deg=[15.43205, 7.0225, -8.31333], frames=4)

def phase_2_carry_lettuce(right):
    # 1.5–2.4 s · Hand picks up some lettuce from a basket.
    right.begin(frame=45, position=[0.45824, -0.14694, 0.33442], xyzw=[0.88454, -0.32298, -0.19687, -0.27298])
    right.lower(meters=0.09073, drift_xy=[0.03329, 0.01264], turn_deg=[1.12642, 28.04025, 4.51864], frames=6)
    right.lower(meters=0.01716, drift_xy=[0.00041, 0.00969], turn_deg=[-2.663, 4.6182, 2.93751], frames=4)
    right.approach_grasp(start=45, at=59, locate=lambda: sample_grasp_pose('lettuce'))
    right.close_at(frame=59)
    right.lift(meters=0.06583, drift_xy=[-0.01336, 0.01835], turn_deg=[-0.37403, -18.57342, 0.03561], frames=4)
    right.lift(meters=0.07615, drift_xy=[-0.01228, 0.0692], turn_deg=[-1.15766, -16.06228, 5.32677], frames=4)
    right.translate([0.03159, 0.10166, 0.01781], turn_deg=[-17.24871, 0.14472, 5.11955], frames=4)
    right.translate([0.06224, 0.05549, -0.02609], turn_deg=[-18.96629, 11.31613, -2.36923], frames=4)

def phase_3_carry_carrot(right):
    # 2.4–3.5 s · Hand picks up a carrot from a basket and places it on a plate.
    right.begin(frame=72, position=[0.58901, 0.12751, 0.33278], xyzw=[0.9125, -0.29119, -0.2454, 0.14943])
    right.lower(meters=0.06958, drift_xy=[0.05177, -0.00076], turn_deg=[-24.89872, 11.2905, -13.47385], frames=7)
    right.lift(meters=0.07884, drift_xy=[-0.02448, 0.00357], turn_deg=[12.67979, -18.23734, 6.52379], frames=9)
    right.translate([-0.07108, -0.00324, 0.07107], turn_deg=[11.88265, -18.34923, 18.75357], frames=4)
    right.translate([-0.09941, -0.04376, 0.03819], turn_deg=[7.33852, -13.02348, 13.28928], frames=4)
    right.translate([-0.06236, -0.07502, -0.00834], turn_deg=[5.12412, -6.29744, -1.80458], frames=4)
    right.translate([-0.00941, -0.07882, -0.0335], turn_deg=[6.75078, 2.04812, -9.74217], frames=4)

def phase_4_carry_banana(right):
    # 3.5–4.4 s · Hand picks up a banana from a basket and places it on a plate.
    right.begin(frame=105, position=[0.37943, -0.10051, 0.38813], xyzw=[0.95378, -0.26464, 0.07705, -0.11974])
    right.lower(meters=0.04154, drift_xy=[0.02156, -0.02259], turn_deg=[-0.47281, 4.86934, -2.11322], frames=4)
    right.lower(meters=0.12007, drift_xy=[0.08601, 0.05298], turn_deg=[-44.49983, 10.34456, -3.63731], frames=10)
    right.lower(meters=0.02371, drift_xy=[-0.00213, -0.01484], turn_deg=[-5.23747, 14.27161, -7.92728], frames=6)
    right.open_at(frame=126)
    right.lift(meters=0.06225, drift_xy=[-0.01951, 0.01861], turn_deg=[10.89298, -6.85579, 0.94882], frames=6)

def phase_5_carry_bread(right):
    # 4.4–5.8 s · Hand picks up a piece of bread from a basket and places it on a plate.
    right.begin(frame=132, position=[0.46031, -0.05417, 0.29508], xyzw=[0.92221, -0.31242, -0.01688, 0.22722])
    right.translate([0.00237, 0.06651, 0.0093], turn_deg=[2.83724, 6.73168, 8.94519], frames=8)
    right.translate([0.04927, -0.00106, -0.03906], turn_deg=[-13.24606, 31.28261, -21.12624], frames=12)
    right.translate([0.02708, -0.01764, -0.02645], turn_deg=[-8.20148, 2.18227, -2.87316], frames=11)
    right.lift(meters=0.03374, drift_xy=[-0.00278, 0.00678], turn_deg=[-1.03913, -11.78471, 7.41309], frames=4)
    right.lift(meters=0.08905, drift_xy=[-0.05214, -0.01978], turn_deg=[12.66758, -20.71914, 6.06432], frames=6)

def phase_6_carry_banana(right):
    # 5.8–6.7 s · Hand picks up another banana from a basket and places it on a plate.
    right.begin(frame=174, position=[0.45418, -0.03483, 0.37737], xyzw=[0.90856, -0.34316, -0.08029, 0.2243])
    right.translate([-0.059, -0.07727, -0.03805], turn_deg=[17.64307, 14.51308, 5.34736], frames=6)
    right.lower(meters=0.1085, drift_xy=[0.01071, -0.04863], turn_deg=[-0.09381, 21.71647, -2.98204], frames=8)
    right.open_at(frame=193)
    right.translate([0.01125, -0.00111, -0.00013], turn_deg=[-3.52372, -1.41796, -0.58169], frames=7)
    right.approach_grasp(start=194, at=198, locate=lambda: sample_grasp_pose('banana'))
    right.close_at(frame=198)
    right.lift(meters=0.05361, drift_xy=[0.02929, 0.03599], turn_deg=[-0.62817, -13.68324, -0.45815], frames=5)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_apple(right)
    phase_2_carry_lettuce(right)
    phase_3_carry_carrot(right)
    phase_4_carry_banana(right)
    phase_5_carry_bread(right)
    phase_6_carry_banana(right)
    run_hands({'right': right}, frame_count=254, step=advance_frame)


perform()
