from timed_hand import TimedHand, run_hands


def phase_1_carry_paper(left, right):
    # 0–0.3 s · Both hands pick up two sheets of paper from the table.
    left.begin(frame=0, position=[0.53307, 0.29683, 0.25119], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=5)
    left.translate([0.02703, -0.03144, -0.01423], turn_deg=[3.80877, 4.97639, -0.45944], frames=8)
    right.begin(frame=0, position=[0.48039, -0.1775, 0.26687], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=7)
    right.hold(frames=8)

def phase_2_carry_paper(left, right):
    # 0.3–1.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=9, position=[0.56425, 0.26342, 0.23529], xyzw=[0.9984, -0.00486, -0.04349, -0.03568])
    left.approach_grasp(start=9, at=14, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=14)
    left.lift(meters=0.01454, drift_xy=[-0.00307, -0.0126], turn_deg=[2.53012, -8.55349, -6.26343], frames=10)
    left.lift(meters=0.06946, drift_xy=[-0.01799, -0.01069], turn_deg=[-42.71312, 12.63788, -9.59415], frames=7)
    left.translate([-0.03279, -0.07804, -0.02307], turn_deg=[-0.57833, 13.55907, -12.50103], frames=6)
    left.open_at(frame=35)
    left.translate([-0.0284, -0.05487, -0.02563], turn_deg=[47.04076, -28.84903, -7.40968], frames=6)
    left.translate([0.01417, -0.04907, -0.00973], turn_deg=[6.16488, -8.31159, -4.41884], frames=6)
    right.begin(frame=9, position=[0.48056, -0.17524, 0.2657], xyzw=[0.9999, 0.00305, -0.00172, 0.01365])
    right.translate([-0.00104, 0.02277, -0.00958], turn_deg=[-14.03417, 2.32805, 3.99836], frames=12)
    right.translate([-0.05723, 0.16454, 0.01778], turn_deg=[8.7148, 12.57429, 34.08888], frames=9)
    right.approach_grasp(start=16, at=31, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=31)
    right.translate([0.01832, -0.16277, -0.03392], turn_deg=[-0.56688, 12.27274, -13.76536], frames=14)

def phase_3_carry_paper(left, right):
    # 1.5–2 s · Both hands move the papers to the left side of the table.
    left.begin(frame=45, position=[0.50189, 0.0437, 0.25482], xyzw=[-0.94582, 0.25325, -0.01619, 0.20254])
    left.lower(meters=0.03727, drift_xy=[-0.00268, -0.02688], turn_deg=[14.79065, -4.65503, -12.15639], frames=14)
    right.begin(frame=45, position=[0.44317, -0.15705, 0.239], xyzw=[0.95343, 0.23269, -0.19138, 0.01385])
    right.translate([0.01188, -0.01312, 0.00127], turn_deg=[-1.43052, -3.24589, -2.18417], frames=14)

def phase_4_carry_paper(left, right):
    # 2–2.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=60, position=[0.50024, 0.01695, 0.21871], xyzw=[-0.87855, 0.3431, -0.0431, 0.32951])
    left.translate([0.00044, -0.00878, 0.01119], turn_deg=[0.41915, -3.96629, 1.79496], frames=14)
    right.begin(frame=60, position=[0.45598, -0.17157, 0.24139], xyzw=[0.96353, 0.20752, -0.16771, 0.02024])
    right.hold(frames=14)

def phase_5_carry_paper(left, right):
    # 2.5–3 s · Both hands move the papers to the left side of the table.
    left.begin(frame=75, position=[0.49697, 0.0242, 0.23618], xyzw=[-0.88453, 0.32566, -0.03342, 0.33232])
    left.translate([0.01239, 0.05676, 0.00471], turn_deg=[-2.58648, 5.88396, 6.64742], frames=3)
    left.translate([0.04856, 0.15768, -0.00421], turn_deg=[0.10959, -6.10882, 25.90903], frames=5)
    left.translate([0.00939, 0.02451, -0.00181], turn_deg=[-18.96182, 0.38879, 3.38093], frames=6)
    right.begin(frame=75, position=[0.46081, -0.18252, 0.24165], xyzw=[0.97031, 0.17624, -0.1648, 0.01655])
    right.open_at(frame=81)
    right.translate([-0.00396, -0.08711, 0.01266], turn_deg=[-45.57894, -6.94098, -15.94283], frames=8)
    right.translate([-0.02852, 0.08289, -0.03282], turn_deg=[-11.09873, 26.42219, 12.02227], frames=6)

def phase_6_carry_paper(left, right):
    # 3–3.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=90, position=[0.57082, 0.25957, 0.23758], xyzw=[0.99171, -0.04372, -0.04049, -0.11388])
    left.approach_grasp(start=90, at=93, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=93)
    left.translate([0.00623, -0.01575, 9e-05], turn_deg=[3.4125, -5.61077, -3.11201], frames=14)
    right.begin(frame=90, position=[0.41698, -0.18473, 0.20674], xyzw=[0.79056, 0.15035, -0.34789, 0.48101])
    right.translate([-0.0006, -0.01945, -0.00214], turn_deg=[4.89676, -3.02128, 2.29345], frames=7)
    right.translate([0.00421, 0.12403, 0.03299], turn_deg=[-0.53694, -23.24838, 17.05747], frames=7)

def phase_7_carry_paper(left, right):
    # 3.5–4 s · Both hands move the papers to the left side of the table.
    left.begin(frame=105, position=[0.57487, 0.24106, 0.22978], xyzw=[0.98268, -0.07374, 0.00203, -0.16999])
    left.open_at(frame=109)
    left.turn(rotvec_deg=[12.11373, -0.36855, -1.25673], drift_m=[-0.00339, -0.00349, -0.0111], frames=14)
    right.begin(frame=105, position=[0.40989, -0.03617, 0.23966], xyzw=[-0.85034, -0.21098, 0.06779, -0.4773])
    right.approach_grasp(start=105, at=106, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=106)
    right.translate([-0.02069, 0.05798, -0.00555], turn_deg=[22.19694, 20.17626, 3.27662], frames=5)
    right.hold(frames=9)

def phase_8_carry_paper(left, right):
    # 4–4.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=120, position=[0.57121, 0.23736, 0.21838], xyzw=[0.95694, -0.08399, 0.00087, -0.27788])
    left.approach_grasp(start=120, at=127, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=127)
    left.hold(frames=7)
    left.lift(meters=0.04861, drift_xy=[-0.01336, -0.01446], turn_deg=[-36.1959, 12.27591, -5.96223], frames=7)
    right.begin(frame=120, position=[0.38845, 0.02567, 0.2283], xyzw=[-0.8932, -0.30385, 0.14368, -0.2987])
    right.lift(meters=0.01506, drift_xy=[0.00711, -0.00107], turn_deg=[6.11523, -6.52386, -3.27812], frames=14)

def phase_9_carry_paper(left, right):
    # 4.5–5 s · Both hands move the papers to the left side of the table.
    left.begin(frame=135, position=[0.5443, 0.20922, 0.28352], xyzw=[-0.96671, 0.18927, 0.09049, -0.14646])
    left.translate([-0.07073, -0.06272, 0.04837], turn_deg=[-23.25849, 9.36528, -32.06012], frames=14)
    right.begin(frame=135, position=[0.40137, 0.01745, 0.2467], xyzw=[-0.93068, -0.25546, 0.08414, -0.24799])
    right.open_at(frame=148)
    right.translate([0.01472, -0.02977, 0.01653], turn_deg=[20.69168, 13.89108, -6.10929], frames=14)

def phase_10_carry_paper(left, right):
    # 5–5.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=150, position=[0.47069, 0.14563, 0.33663], xyzw=[-0.81738, 0.45049, 0.16177, -0.3206])
    left.translate([0.0164, -0.00712, -0.00949], turn_deg=[2.84403, 3.1288, 8.44917], frames=5)
    left.translate([0.03418, -0.08491, -0.06454], turn_deg=[27.15885, 0.04077, 11.20728], frames=9)
    right.begin(frame=150, position=[0.4174, -0.01674, 0.26176], xyzw=[-0.95691, -0.23571, 0.15851, -0.06034])
    right.approach_grasp(start=150, at=154, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=154)
    right.translate([-0.00249, -0.01649, 0.01289], turn_deg=[10.31421, 2.36962, 6.97551], frames=6)
    right.translate([0.02774, -0.09161, -0.00471], turn_deg=[1.93598, 1.87238, -12.98171], frames=8)

def phase_11_carry_paper(left, right):
    # 5.5–6 s · Both hands move the papers to the left side of the table.
    left.begin(frame=165, position=[0.52609, 0.03686, 0.25724], xyzw=[0.93859, -0.23864, -0.21963, 0.11771])
    left.translate([0.00021, -0.03647, -0.01094], turn_deg=[18.44912, -27.63349, -4.73338], frames=14)
    right.begin(frame=165, position=[0.44563, -0.13925, 0.26662], xyzw=[0.96658, 0.19251, -0.1593, -0.05736])
    right.translate([0.01138, -0.04065, -0.00464], turn_deg=[-2.95383, -1.29935, -6.19449], frames=14)

def phase_12_carry_paper(left, right):
    # 6–6.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=180, position=[0.52466, -0.00102, 0.24587], xyzw=[-0.95715, 0.26503, 0.01935, 0.1151])
    left.open_at(frame=193)
    left.turn(rotvec_deg=[17.68891, -24.88305, -2.63361], drift_m=[0.00243, 0.00047, 0.00542], frames=14)
    right.begin(frame=180, position=[0.45929, -0.18555, 0.25806], xyzw=[0.97963, 0.12055, -0.15733, -0.03211])
    right.translate([0.0036, -0.00905, -0.00751], turn_deg=[-4.56658, 1.78118, -3.6431], frames=14)

def phase_13_carry_paper(left, right):
    # 6.5–7 s · Both hands move the papers to the left side of the table.
    left.begin(frame=195, position=[0.52171, -0.00195, 0.24813], xyzw=[-0.89302, 0.25745, -0.14657, 0.33875])
    left.translate([-0.00535, 0.04078, 0.00255], turn_deg=[6.80073, 11.91377, 2.09302], frames=5)
    left.translate([0.03972, 0.1808, -0.01055], turn_deg=[-5.43786, 2.13213, 29.37319], frames=6)
    left.translate([0.00116, 0.03736, -0.02145], turn_deg=[-6.77373, 3.8017, 3.20462], frames=3)
    right.begin(frame=195, position=[0.46306, -0.19435, 0.2503], xyzw=[0.98084, 0.08274, -0.17637, 0.00042])
    right.translate([0.00033, -0.00863, 0.00839], turn_deg=[-1.06659, -2.79904, 0.31085], frames=5)
    right.translate([0.00738, -0.11054, -0.01491], turn_deg=[-29.91473, -2.80139, -12.04868], frames=9)

def phase_14_carry_paper(left, right):
    # 7–7.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=210, position=[0.55414, 0.25213, 0.21696], xyzw=[0.96677, -0.06349, -0.10018, -0.22649])
    left.approach_grasp(start=210, at=218, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=218)
    left.lift(meters=0.04537, drift_xy=[0.00857, -0.02068], turn_deg=[-20.61071, -8.96498, -1.38336], frames=14)
    right.begin(frame=210, position=[0.47464, -0.32067, 0.23583], xyzw=[0.94825, -0.06533, -0.1426, 0.27608])
    right.open_at(frame=214)
    right.turn(rotvec_deg=[-11.53054, -0.81032, -0.56389], drift_m=[0.0028, 0.01523, -0.0006], frames=5)
    right.translate([-0.01564, 0.15729, 0.04374], turn_deg=[-1.82038, -4.18687, 9.24284], frames=9)

def phase_15_carry_paper(left, right):
    # 7.5–8 s · Both hands move the papers to the left side of the table.
    left.begin(frame=225, position=[0.55665, 0.22045, 0.28982], xyzw=[0.99583, -0.08577, 0.00477, -0.03063])
    left.translate([-0.04784, -0.05917, 0.04853], turn_deg=[-31.09851, 16.24109, -23.95153], frames=7)
    left.lower(meters=0.06123, drift_xy=[0.00314, -0.04139], turn_deg=[16.64887, 14.71704, 1.7223], frames=7)
    right.begin(frame=225, position=[0.45376, -0.10954, 0.2812], xyzw=[-0.92053, 0.00477, 0.05275, -0.38705])
    right.translate([-0.03697, 0.10158, -0.02768], turn_deg=[18.55181, 18.88576, 25.17988], frames=6)
    right.approach_grasp(start=225, at=233, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=233)
    right.translate([0.0023, -0.0497, 0.01924], turn_deg=[26.85349, 20.38633, 0.84156], frames=8)

def phase_16_carry_paper(left, right):
    # 8–8.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=240, position=[0.513, 0.10442, 0.25914], xyzw=[0.92988, -0.21935, -0.26941, 0.12091])
    left.translate([0.01749, -0.09708, -0.01671], turn_deg=[9.80252, -9.24513, -3.08865], frames=14)
    right.begin(frame=240, position=[0.41844, -0.07636, 0.27235], xyzw=[0.91414, 0.33397, -0.22345, -0.05362])
    right.translate([0.00705, -0.09105, -0.01199], turn_deg=[-2.57002, 2.74704, -7.77352], frames=14)

def phase_17_carry_paper(left, right):
    # 8.5–9 s · Both hands move the papers to the left side of the table.
    left.begin(frame=255, position=[0.53028, 0.00466, 0.24584], xyzw=[0.95099, -0.2305, -0.20516, 0.01995])
    left.translate([0.00443, -0.00425, 0.00388], turn_deg=[-1.49105, -6.18807, 1.35298], frames=9)
    left.turn(rotvec_deg=[14.99916, -27.41137, -5.45167], drift_m=[-0.00153, -0.00348, 0.01222], frames=5)
    right.begin(frame=255, position=[0.42405, -0.17315, 0.26166], xyzw=[0.93119, 0.26422, -0.24526, -0.05406])
    right.translate([0.00073, -0.00722, -0.00354], turn_deg=[-2.03283, -1.67151, 0.04994], frames=14)

def phase_18_carry_paper(left, right):
    # 9–9.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=270, position=[0.52737, -0.00608, 0.25895], xyzw=[-0.93614, 0.25774, -0.09349, 0.22018])
    left.translate([-0.0173, 0.02153, -0.02146], turn_deg=[15.096, 2.40795, -3.62685], frames=7)
    left.open_at(frame=284)
    left.translate([0.02512, 0.11343, 0.02314], turn_deg=[-11.4364, -0.15962, 15.22471], frames=7)
    right.begin(frame=270, position=[0.42503, -0.18047, 0.258], xyzw=[0.93548, 0.26076, -0.23614, -0.03331])
    right.translate([0.00466, -0.00678, -0.0024], turn_deg=[-5.13126, -3.26154, -1.67077], frames=8)
    right.translate([0.0057, -0.05279, 0.00769], turn_deg=[-4.42008, -3.57172, -12.15559], frames=6)

def phase_19_carry_paper(left, right):
    # 9.5–10 s · Both hands move the papers to the left side of the table.
    left.begin(frame=285, position=[0.54539, 0.16278, 0.25562], xyzw=[-0.95492, 0.14921, -0.02103, 0.25579])
    left.translate([0.01671, 0.0715, -0.02358], turn_deg=[-5.29841, 7.72234, 11.63668], frames=6)
    left.translate([0.00371, 0.00372, 0.00507], turn_deg=[-4.92443, -3.23804, -3.28608], frames=8)
    right.begin(frame=285, position=[0.43541, -0.25515, 0.26128], xyzw=[0.97231, 0.11298, -0.20093, 0.03855])
    right.open_at(frame=287)
    right.translate([-0.00176, -0.05322, -0.02932], turn_deg=[-29.50936, 1.07028, -6.3431], frames=9)
    right.translate([0.00885, 0.02482, 0.01885], turn_deg=[-11.1987, -5.67671, 3.91575], frames=5)

def phase_20_carry_paper(left, right):
    # 10–10.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=300, position=[0.56408, 0.23703, 0.23395], xyzw=[0.98026, -0.09742, -0.03176, -0.1691])
    left.approach_grasp(start=300, at=306, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=306)
    left.translate([-0.01665, -0.02235, 0.02303], turn_deg=[-12.87483, 7.12324, -7.60306], frames=14)
    right.begin(frame=300, position=[0.44442, -0.25777, 0.25956], xyzw=[0.90835, 0.0106, -0.16459, 0.3843])
    right.translate([-0.02689, 0.18975, -0.00541], turn_deg=[3.87955, 1.8677, 25.62208], frames=14)

def phase_21_carry_paper(left, right):
    # 10.5–11 s · Both hands move the papers to the left side of the table.
    left.begin(frame=315, position=[0.5388, 0.20574, 0.27523], xyzw=[-0.97848, 0.1936, 0.06525, 0.02909])
    left.translate([-0.03618, -0.03828, 0.05258], turn_deg=[-24.37015, 8.18159, -15.82043], frames=8)
    left.translate([0.00057, -0.0357, -0.02166], turn_deg=[2.64286, 9.95792, 1.29296], frames=6)
    right.begin(frame=315, position=[0.41451, -0.05464, 0.25431], xyzw=[-0.90113, -0.23135, 0.09234, -0.35483])
    right.approach_grasp(start=315, at=323, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=323)
    right.translate([-0.01168, 0.03962, 0.0047], turn_deg=[26.87213, 16.34614, 3.98207], frames=10)
    right.translate([0.00829, -0.03569, 0.01036], turn_deg=[9.74691, 7.90632, -0.76349], frames=4)

def phase_22_carry_paper(left, right):
    # 11–11.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=330, position=[0.50547, 0.10925, 0.28188], xyzw=[-0.91791, 0.29579, 0.2047, -0.16749])
    left.translate([0.02878, -0.11043, -0.03096], turn_deg=[10.68201, 0.84041, 4.59171], frames=14)
    right.begin(frame=330, position=[0.41475, -0.07566, 0.27265], xyzw=[0.91937, 0.33826, -0.19925, -0.02524])
    right.translate([0.01354, -0.096, -0.00892], turn_deg=[1.9643, 7.64071, -11.19363], frames=14)

def phase_23_carry_paper(left, right):
    # 11.5–12 s · Both hands move the papers to the left side of the table.
    left.begin(frame=345, position=[0.53908, -0.00377, 0.2515], xyzw=[0.94534, -0.22734, -0.21611, 0.08913])
    left.turn(rotvec_deg=[32.04327, -42.91105, -6.73275], drift_m=[-0.00728, 0.00287, 0.00541], frames=8)
    left.lower(meters=0.02232, drift_xy=[-0.01207, 0.00969], turn_deg=[16.22201, -5.39498, -5.66028], frames=6)
    right.begin(frame=345, position=[0.42866, -0.17669, 0.26112], xyzw=[0.93225, 0.24887, -0.25114, -0.07683])
    right.hold(frames=14)

def phase_24_carry_paper(left, right):
    # 12–12.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=360, position=[0.51902, 0.01499, 0.22641], xyzw=[-0.85778, 0.27099, -0.09101, 0.42719])
    left.open_at(frame=364)
    left.translate([0.00071, 0.03027, 0.0061], turn_deg=[-0.66243, 6.86561, 3.96626], frames=5)
    left.translate([0.05136, 0.17011, -0.00029], turn_deg=[-23.6457, 5.5355, 29.8896], frames=9)
    right.begin(frame=360, position=[0.42941, -0.18168, 0.25809], xyzw=[0.93408, 0.24268, -0.25358, -0.0656])
    right.translate([-0.00055, -0.08994, -0.0047], turn_deg=[-25.91481, -7.0017, -11.43092], frames=14)

def phase_25_carry_paper(left, right):
    # 12.5–13 s · Both hands move the papers to the left side of the table.
    left.begin(frame=375, position=[0.57603, 0.2275, 0.23452], xyzw=[0.98192, -0.0303, -0.07253, -0.17222])
    left.approach_grasp(start=375, at=377, locate=lambda: sample_grasp_pose('paper'))
    left.close_at(frame=377)
    left.lift(meters=0.02597, drift_xy=[0.00182, 0.01027], turn_deg=[-14.66658, -2.8904, 1.37413], frames=7)
    left.lift(meters=0.07647, drift_xy=[-0.03635, -0.031], turn_deg=[-23.487, -1.25173, -18.46131], frames=7)
    right.begin(frame=375, position=[0.42826, -0.28062, 0.24571], xyzw=[0.95471, 0.08139, -0.2424, 0.15217])
    right.open_at(frame=377)
    right.turn(rotvec_deg=[-23.55636, -3.26078, -2.88332], drift_m=[0.01115, -0.00544, -0.00967], frames=7)
    right.translate([-0.0001, 0.15765, 0.03073], turn_deg=[12.51443, -8.78811, 19.93463], frames=7)

def phase_26_carry_paper(left, right):
    # 13–13.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=390, position=[0.52885, 0.19594, 0.35461], xyzw=[-0.95838, 0.21829, 0.02536, -0.18225])
    left.translate([-0.01963, -0.04539, 0.00449], turn_deg=[-11.82546, 12.67709, -11.67472], frames=7)
    left.lower(meters=0.11291, drift_xy=[0.0122, -0.09601], turn_deg=[31.7231, 9.82125, 0.38898], frames=7)
    right.begin(frame=390, position=[0.42857, -0.08812, 0.26656], xyzw=[-0.94408, -0.19552, 0.09478, -0.24798])
    right.approach_grasp(start=390, at=394, locate=lambda: sample_grasp_pose('paper'))
    right.close_at(frame=394)
    right.translate([-0.01958, 0.06067, 0.01375], turn_deg=[24.34923, 9.87796, 11.4212], frames=7)
    right.translate([0.0169, -0.09171, -0.0053], turn_deg=[12.22383, 19.03529, -5.5118], frames=7)

def phase_27_carry_paper(left, right):
    # 13.5–14 s · Both hands move the papers to the left side of the table.
    left.begin(frame=405, position=[0.52614, 0.03487, 0.24441], xyzw=[0.93396, -0.22224, -0.27355, 0.05916])
    left.translate([0.01603, -0.0351, -0.00045], turn_deg=[-4.90475, 0.49966, 3.78233], frames=14)
    right.begin(frame=405, position=[0.42649, -0.13499, 0.26831], xyzw=[0.92329, 0.28289, -0.23215, -0.11665])
    right.translate([-0.00052, -0.02979, -0.00391], turn_deg=[-1.73096, -0.08993, -0.43829], frames=14)

def phase_28_carry_paper(left, right):
    # 14–14.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=420, position=[0.54303, -0.00072, 0.24701], xyzw=[0.93467, -0.20239, -0.26574, 0.12168])
    left.translate([-0.00278, 0.00359, 0.00719], turn_deg=[-5.68539, 2.43371, 0.27926], frames=9)
    left.translate([-0.0324, 0.05545, 0.01773], turn_deg=[-13.46455, 8.89578, -5.33484], frames=5)
    right.begin(frame=420, position=[0.42628, -0.16539, 0.2643], xyzw=[0.92644, 0.27535, -0.23496, -0.10332])
    right.hold(frames=9)
    right.translate([-0.01485, 0.05781, 0.02244], turn_deg=[8.12745, -2.77556, 8.45446], frames=5)

def phase_29_carry_paper(left, right):
    # 14.5–15 s · Both hands move the papers to the left side of the table.
    left.begin(frame=435, position=[0.49464, 0.08461, 0.27978], xyzw=[-0.84308, 0.2754, 0.3397, -0.31302])
    left.translate([-0.02474, 0.06635, 0.02031], turn_deg=[2.97277, -4.4425, -3.20129], frames=8)
    left.translate([0.03087, 0.04454, -0.01727], turn_deg=[10.6616, -2.56018, 14.39994], frames=6)
    right.begin(frame=435, position=[0.40804, -0.08212, 0.29349], xyzw=[0.90756, 0.35338, -0.18826, -0.12657])
    right.translate([-0.00839, 0.05771, -0.00356], turn_deg=[-7.09115, -8.07606, 2.80665], frames=7)
    right.translate([0.02393, -0.05539, 0.00297], turn_deg=[-0.42217, -1.72773, -10.12844], frames=7)

def phase_30_carry_paper(left, right):
    # 15–15.5 s · Both hands move the papers to the right side of the table.
    left.begin(frame=450, position=[0.51543, 0.21494, 0.26361], xyzw=[0.93272, -0.12725, -0.28928, 0.17364])
    left.open_at(frame=458)
    left.translate([0.02743, 0.02784, -0.02214], turn_deg=[39.17678, -18.76554, 3.21902], frames=9)
    left.translate([-0.02199, -0.11465, 0.0401], turn_deg=[4.43813, -18.70564, -27.84735], frames=5)
    right.begin(frame=450, position=[0.42696, -0.11002, 0.29512], xyzw=[0.94863, 0.27786, -0.13801, -0.06201])
    right.translate([-0.00037, -0.06526, -0.01276], turn_deg=[0.96936, 2.22788, -0.4022], frames=6)
    right.translate([0.00105, -0.0074, -0.00466], turn_deg=[-0.92288, -0.04323, 1.12913], frames=8)

def phase_31_carry_paper(left, right):
    # 15.5–16 s · Both hands move the papers to the left side
    left.begin(frame=465, position=[0.50217, 0.07976, 0.27744], xyzw=[-0.92617, 0.26947, -0.06639, 0.25533])
    left.translate([-0.01071, -0.06087, -0.05996], turn_deg=[13.33685, 6.88538, -10.00714], frames=6)
    left.translate([0.02012, -0.00911, 0.0201], turn_deg=[-10.8236, -9.24306, 2.94357], frames=8)
    right.begin(frame=465, position=[0.43082, -0.18616, 0.27478], xyzw=[0.94562, 0.27038, -0.16515, -0.07364])
    right.hold(frames=14)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_paper(left, right)
    phase_2_carry_paper(left, right)
    phase_3_carry_paper(left, right)
    phase_4_carry_paper(left, right)
    phase_5_carry_paper(left, right)
    phase_6_carry_paper(left, right)
    phase_7_carry_paper(left, right)
    phase_8_carry_paper(left, right)
    phase_9_carry_paper(left, right)
    phase_10_carry_paper(left, right)
    phase_11_carry_paper(left, right)
    phase_12_carry_paper(left, right)
    phase_13_carry_paper(left, right)
    phase_14_carry_paper(left, right)
    phase_15_carry_paper(left, right)
    phase_16_carry_paper(left, right)
    phase_17_carry_paper(left, right)
    phase_18_carry_paper(left, right)
    phase_19_carry_paper(left, right)
    phase_20_carry_paper(left, right)
    phase_21_carry_paper(left, right)
    phase_22_carry_paper(left, right)
    phase_23_carry_paper(left, right)
    phase_24_carry_paper(left, right)
    phase_25_carry_paper(left, right)
    phase_26_carry_paper(left, right)
    phase_27_carry_paper(left, right)
    phase_28_carry_paper(left, right)
    phase_29_carry_paper(left, right)
    phase_30_carry_paper(left, right)
    phase_31_carry_paper(left, right)
    run_hands({'left': left, 'right': right}, frame_count=1092, step=advance_frame)


perform()
