from timed_hand import TimedHand, run_hands


def phase_1_other_foil_packet(left, right):
    # 0–1.5 s · adjust position of foil packet on bed
    left.begin(frame=0, position=[0.53061, 0.07829, 0.31471], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=2)
    left.translate([-0.03717, -0.04319, -0.04451], turn_deg=[36.07411, -14.30115, -16.25562], frames=8)
    left.close_at(frame=16)
    left.translate([-0.00608, -0.02111, -0.01309], turn_deg=[7.21571, -9.27095, -3.05022], frames=9)
    left.open_at(frame=30)
    left.lift(meters=0.04441, drift_xy=[-0.01711, -0.00586], turn_deg=[-36.84286, 34.91095, -11.41701], frames=18)
    left.close_at(frame=40)
    left.lower(meters=0.04194, drift_xy=[0.03267, 0.00703], turn_deg=[18.37772, 2.09874, 11.36337], frames=9)
    right.begin(frame=0, position=[0.54919, -0.12693, 0.32819], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.01022, 0.01201, 0.00169], turn_deg=[-2.71553, -3.32704, 3.10362], frames=2)
    right.open_at(frame=3)
    right.translate([-0.05412, 0.05629, -0.01908], turn_deg=[-47.2382, -31.78747, 7.79626], frames=4)
    right.lower(meters=0.0338, drift_xy=[-0.02612, 0.00831], turn_deg=[-19.38229, 6.7308, 10.73968], frames=4)
    right.close_at(frame=17)
    right.turn(rotvec_deg=[-3.49854, 12.58473, -4.20255], drift_m=[0.00626, -0.00527, -0.0132], frames=11)
    right.lift(meters=0.0824, drift_xy=[0.01382, -0.01085], turn_deg=[40.82023, 9.89279, -3.48356], frames=11)
    right.translate([0.02824, 0.00379, -0.02838], turn_deg=[4.00673, 32.88462, -3.39096], frames=6)
    right.lower(meters=0.04811, drift_xy=[0.00913, 0.00952], turn_deg=[-18.51936, -8.9948, -6.55888], frames=6)

def phase_2_other_foil_packet(left, right):
    # 1.5–2.7 s · open top of foil packet
    left.begin(frame=45, position=[0.51245, 0.02181, 0.26177], xyzw=[0.97834, -0.14006, -0.06901, -0.13593])
    left.lift(meters=0.03629, drift_xy=[-0.02033, -0.00054], turn_deg=[-10.67886, -6.70631, -6.00533], frames=26)
    left.open_at(frame=73)
    left.lower(meters=0.04126, drift_xy=[-0.02303, -0.00413], turn_deg=[27.06275, 0.17463, -0.01926], frames=9)
    right.begin(frame=45, position=[0.51604, -0.05638, 0.27931], xyzw=[0.95484, 0.1633, -0.0686, 0.23857])
    right.translate([-0.0364, 0.00141, 0.03594], turn_deg=[10.37987, -16.60327, 17.16577], frames=8)
    right.open_at(frame=75)
    right.lower(meters=0.04257, drift_xy=[-0.01597, 0.01063], turn_deg=[-27.21883, 0.16667, 5.48741], frames=27)

def phase_3_other_foil_packet(left, right):
    # 2.7–6 s · remove contents from foil packet
    left.begin(frame=81, position=[0.46257, 0.01593, 0.24857], xyzw=[0.93339, -0.1836, -0.0385, -0.30592])
    left.close_at(frame=86)
    left.lift(meters=0.05883, drift_xy=[-5e-05, 0.00084], turn_deg=[-21.51058, -13.85445, 1.99564], frames=12)
    left.translate([-0.02393, -0.02409, -0.00661], turn_deg=[6.93073, -10.12834, -6.94656], frames=12)
    left.translate([0.04398, 0.0575, 0.01415], turn_deg=[11.59559, -13.76815, 43.12077], frames=14)
    left.turn(rotvec_deg=[-26.50246, 15.02851, -19.03416], drift_m=[0.00381, -0.00796, 0.00794], frames=14)
    left.translate([0.01181, 0.01619, -0.00251], turn_deg=[11.11603, -5.83248, 13.10787], frames=11)
    left.translate([-0.05297, -0.04229, 0.01209], turn_deg=[15.91493, -26.23613, -20.80418], frames=5)
    left.translate([-0.00907, -0.01223, -0.0153], turn_deg=[2.7475, 12.27655, -7.77463], frames=3)
    left.open_at(frame=155)
    left.translate([0.05589, 0.03597, -0.0455], turn_deg=[-0.79356, 31.15794, 24.33253], frames=11)
    left.lower(meters=0.03547, drift_xy=[-0.02037, 0.00045], turn_deg=[15.46812, 12.4491, -7.25229], frames=16)
    right.begin(frame=81, position=[0.46136, -0.0423, 0.26696], xyzw=[0.8494, 0.33651, 0.05937, 0.4022])
    right.close_at(frame=87)
    right.lift(meters=0.06173, drift_xy=[0.02882, -0.0163], turn_deg=[23.25204, -9.82467, -15.77498], frames=11)
    right.open_at(frame=104)
    right.lower(meters=0.05799, drift_xy=[-0.02027, 0.03154], turn_deg=[-20.13656, -5.68141, 4.05469], frames=28)
    right.close_at(frame=123)
    right.translate([0.03603, -0.02869, 0.03897], turn_deg=[25.51149, 16.67255, -11.43035], frames=9)
    right.translate([0.04074, -0.03766, -0.01081], turn_deg=[19.85983, 24.07759, -11.58443], frames=11)
    right.translate([-0.05612, 0.055, 0.04461], turn_deg=[-30.56472, -35.68245, 12.95241], frames=8)
    right.open_at(frame=150)
    right.lower(meters=0.05659, drift_xy=[-0.00214, 0.03529], turn_deg=[-34.05016, -3.84168, 6.69755], frames=7)
    right.lift(meters=0.07609, drift_xy=[-0.01827, -0.03022], turn_deg=[21.72768, 0.20906, 8.07477], frames=8)
    right.close_at(frame=166)
    right.open_at(frame=173)
    right.lower(meters=0.12343, drift_xy=[-0.00149, -0.08095], turn_deg=[-47.18493, 29.97829, -25.80723], frames=16)

def phase_4_carry_toy_burger(left, right):
    # 6–7.8 s · lift toy burger from foil and place on blue plate
    left.begin(frame=180, position=[0.46876, 0.04269, 0.23004], xyzw=[0.8814, -0.09287, -0.09531, -0.45324])
    left.close_at(frame=186)
    left.lift(meters=0.03359, drift_xy=[0.00953, -0.01212], turn_deg=[-19.57197, -2.61698, -0.59751], frames=10)
    left.open_at(frame=196)
    left.lower(meters=0.04459, drift_xy=[-0.00303, -0.00393], turn_deg=[4.70728, 15.05749, -6.39492], frames=10)
    left.hold(frames=33)
    right.begin(frame=180, position=[0.46944, -0.11499, 0.23174], xyzw=[0.69827, 0.18617, -0.21342, 0.65742])
    right.translate([0.00742, 0.063, 0.0422], turn_deg=[30.26482, -9.72364, 10.61119], frames=9)
    right.lower(meters=0.06851, drift_xy=[0.00555, -0.00213], turn_deg=[-0.11391, 3.34133, 1.5366], frames=9)
    right.lift(meters=0.03783, drift_xy=[0.00553, 0.00619], turn_deg=[15.98644, 20.03237, -1.54489], frames=8)
    right.close_at(frame=216)
    right.translate([-0.02303, 0.04523, 0.01522], turn_deg=[-22.57502, -24.08538, 10.24102], frames=10)
    right.lower(meters=0.02405, drift_xy=[0.00973, 0.00338], turn_deg=[-2.957, 5.82334, -2.16782], frames=6)
    right.lift(meters=0.03829, drift_xy=[0.00429, -0.00139], turn_deg=[22.09371, -2.06478, -0.33445], frames=6)
    right.lift(meters=0.08738, drift_xy=[0.03936, -0.02916], turn_deg=[12.9979, -3.64189, -10.72982], frames=5)

def phase_5_other_toy_burger(left, right):
    # 7.8–8.7 s · hold toy burger above blue plate
    left.begin(frame=234, position=[0.47962, 0.02092, 0.22646], xyzw=[0.92196, -0.19549, -0.19129, -0.27419])
    left.close_at(frame=236)
    left.lift(meters=0.09459, drift_xy=[0.03926, 0.0376], turn_deg=[-29.87891, -25.2868, 18.40601], frames=8)
    left.translate([0.01311, 0.03633, 0.01952], turn_deg=[-8.79232, -4.60856, 12.49245], frames=18)
    right.begin(frame=234, position=[0.54323, -0.0471, 0.38076], xyzw=[0.93368, 0.18893, 0.01349, 0.3039])
    right.translate([0.08762, -0.06511, -0.04487], turn_deg=[-11.37675, 5.74587, -17.42328], frames=7)
    right.lower(meters=0.09372, drift_xy=[0.02929, -0.02424], turn_deg=[-13.7708, 5.57563, -4.5454], frames=11)
    right.lift(meters=0.06896, drift_xy=[-0.02259, 0.01264], turn_deg=[11.03784, -12.91601, 5.10789], frames=4)
    right.translate([-0.09068, -0.00107, 0.05289], turn_deg=[10.17905, -17.86595, 6.59014], frames=4)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_foil_packet(left, right)
    phase_2_other_foil_packet(left, right)
    phase_3_other_foil_packet(left, right)
    phase_4_carry_toy_burger(left, right)
    phase_5_other_toy_burger(left, right)
    run_hands({'left': left, 'right': right}, frame_count=263, step=advance_frame)


perform()
