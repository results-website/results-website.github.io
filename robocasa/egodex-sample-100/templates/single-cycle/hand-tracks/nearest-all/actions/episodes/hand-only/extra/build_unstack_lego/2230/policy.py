from timed_hand import TimedHand, run_hands


def phase_1_carry_stack(left):
    # 0–0.4 s · left hand picks up the stack
    left.begin(frame=0, position=[0.56159, 0.17892, 0.19245], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([-0.00117, -0.01873, 0.0161], turn_deg=[-9.54615, -3.15436, -3.78854], frames=4)
    left.open_at(frame=8)
    left.lift(meters=0.08863, drift_xy=[-0.02534, -0.07906], turn_deg=[-14.23897, -17.71684, -13.84624], frames=7)

def phase_2_other_stack(left, right):
    # 0.4–1.2 s · both hands hold and rotate the stack
    left.begin(frame=12, position=[0.53727, 0.07007, 0.29864], xyzw=[-0.95481, 0.15747, -0.16702, -0.18879])
    left.translate([0.01856, -0.00291, -0.00744], turn_deg=[4.06331, 2.37055, 8.52286], frames=12)
    left.lift(meters=0.05304, drift_xy=[-0.02896, -0.00933], turn_deg=[-20.81525, -16.87097, -14.27383], frames=11)
    right.begin(frame=12, position=[0.46995, 0.0008, 0.26533], xyzw=[0.99995, -0.00722, -0.00638, 0.00283])
    right.open_at(frame=35)
    right.translate([0.01678, -0.01609, 0.00611], turn_deg=[2.24246, -2.14988, -9.07149], frames=23)

def phase_3_other_stack(left, right):
    # 1.2–2 s · both hands disassemble the stack
    left.begin(frame=36, position=[0.51523, 0.04521, 0.34882], xyzw=[-0.86918, 0.22419, -0.26971, -0.3486])
    left.close_at(frame=43)
    left.translate([-0.05302, -0.04359, -0.00103], turn_deg=[-7.01298, 9.78482, -32.56053], frames=8)
    left.translate([0.01259, 0.01086, 0.00905], turn_deg=[-6.74776, 0.00021, 8.00463], frames=10)
    left.lower(meters=0.04415, drift_xy=[-0.01583, -0.02695], turn_deg=[20.35109, 2.10066, -9.13595], frames=5)
    right.begin(frame=36, position=[0.48467, -0.01574, 0.28498], xyzw=[0.99548, -0.08005, 0.01114, -0.04987])
    right.close_at(frame=41)
    right.translate([-0.03367, 0.00678, 0.01951], turn_deg=[21.12721, 19.54378, 23.0799], frames=13)
    right.translate([0.07057, -0.09365, -0.03402], turn_deg=[-20.75361, -2.28121, -37.65704], frames=10)

def phase_4_carry_block(left, right):
    # 2–2.5 s · right hand carries the block away
    left.begin(frame=60, position=[0.44539, -0.02659, 0.28536], xyzw=[-0.82082, 0.44173, -0.00587, -0.36207])
    left.lower(meters=0.06256, drift_xy=[-0.01916, -0.01589], turn_deg=[23.71724, -6.40784, -5.71584], frames=6)
    left.translate([0.02806, 0.01973, 0.02254], turn_deg=[-3.90485, -10.12261, 8.19581], frames=8)
    right.begin(frame=60, position=[0.52999, -0.12025, 0.2727], xyzw=[0.95831, -0.25676, -0.08248, -0.09441])
    right.translate([0.00931, -0.03691, -0.01874], turn_deg=[8.20167, 5.04072, -4.09448], frames=6)
    right.open_at(frame=67)
    right.translate([-0.0369, -0.03938, -0.00781], turn_deg=[-25.39174, 16.67196, -13.6057], frames=8)

def phase_5_carry_block(left, right):
    # 2.5–3 s · left hand carries the block away
    left.begin(frame=75, position=[0.47365, -0.01006, 0.25632], xyzw=[-0.89361, 0.41903, -0.07337, -0.14316])
    left.translate([0.06565, 0.0689, 0.00498], turn_deg=[0.92422, -4.82727, 24.5597], frames=8)
    left.translate([0.01335, 0.01739, -0.0069], turn_deg=[-0.46977, 1.29036, 3.61962], frames=6)
    right.begin(frame=75, position=[0.49197, -0.1975, 0.24974], xyzw=[-0.87469, 0.43992, 0.18463, -0.08546])
    right.translate([-0.03669, 0.07066, 0.03306], turn_deg=[6.30123, -10.62628, 17.52107], frames=4)
    right.close_at(frame=83)
    right.translate([-0.13545, 0.17243, -0.01149], turn_deg=[17.90457, 3.62806, 56.71552], frames=5)
    right.translate([-0.02922, 0.01813, -0.01807], turn_deg=[-2.10065, 6.63009, 10.2643], frames=5)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_carry_stack(left)
    phase_2_other_stack(left, right)
    phase_3_other_stack(left, right)
    phase_4_carry_block(left, right)
    phase_5_carry_block(left, right)
    run_hands({'left': left, 'right': right}, frame_count=92, step=advance_frame)


perform()
