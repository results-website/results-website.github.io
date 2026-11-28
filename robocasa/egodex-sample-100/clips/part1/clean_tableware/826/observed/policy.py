from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.50429, 0.03228, 0.23982], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.hold(frames=13)
    left.lift(meters=0.0461, drift_xy=[-0.03235, -0.01961], turn_deg=[-18.75533, -13.5774, -18.10891], frames=17)
    left.hold(frames=96)
    left.lower(meters=0.04099, drift_xy=[-0.00906, -0.01747], turn_deg=[19.66995, 7.38225, -7.15528], frames=18)
    left.open_at(frame=160)
    left.lift(meters=0.0379, drift_xy=[-0.00691, 0.00902], turn_deg=[-18.58905, -5.01488, -2.06462], frames=107)
    left.close_at(frame=272)
    left.lower(meters=0.05849, drift_xy=[0.03845, 0.01379], turn_deg=[26.59407, 13.31145, 19.45854], frames=25)
    left.turn(rotvec_deg=[25.43132, -26.9297, 8.15934], drift_m=[-0.00192, 0.00291, 0.01205], frames=12)
    left.open_at(frame=294)
    left.turn(rotvec_deg=[5.11634, 6.73515, 9.01111], drift_m=[0.00107, 0.00788, -0.01609], frames=11)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.49691, -0.02541, 0.28539], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=0)
    right.translate([0.00238, -0.014, 0.01419], turn_deg=[4.69431, -3.59424, -4.30672], frames=32)
    right.translate([-0.01502, 0.02603, -0.00218], turn_deg=[-4.93379, -2.15363, 9.79542], frames=11)
    right.translate([0.00231, -0.03278, 0.03105], turn_deg=[11.46854, -7.97263, -9.15499], frames=9)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([-0.01441, 0.03379, -0.01172], [-7.67883, 0.53749, 12.03435], 9),
        ([0.02191, -0.03931, 0.00352], [8.58102, 3.20323, -14.05479], 10),
        ([-0.0151, 0.04214, -0.01892], [-10.59524, 2.28458, 14.61977], 9),
        ([0.02152, -0.03805, 0.00438], [10.63419, 4.44233, -12.51015], 10),
        ([-0.02279, 0.03962, -0.00433], [-7.98918, -3.06674, 14.57826], 11),
        ([0.02552, -0.04811, 0.00647], [8.30405, 2.00782, -18.14685], 15),
    ]:
        right.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    right.translate([-0.02193, 0.04546, -0.00877], turn_deg=[-8.39161, -0.96041, 16.81026], frames=11)
    right.translate([0.01617, -0.02802, 0.00527], turn_deg=[5.02386, 0.68315, -10.82589], frames=45)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([-0.0257, 0.04148, -0.01025], [-9.8259, -2.42038, 15.36186], 13),
        ([0.03029, -0.0478, 0.00746], [12.99289, 5.58671, -16.62782], 12),
        ([-0.03495, 0.0488, -0.00111], [-13.82244, -9.65419, 17.0027], 9),
        ([0.03258, -0.05035, 0.00715], [16.94188, 8.69326, -16.08641], 11),
        ([-0.03537, 0.04535, 0.00501], [-11.55792, -10.67849, 16.1355], 12),
        ([0.04074, -0.05914, -0.00493], [26.52819, 19.27562, -13.19037], 11),
    ]:
        right.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    right.translate([-0.02933, 0.05646, -0.00836], turn_deg=[-27.08802, -12.41615, 12.3567], frames=11)
    right.translate([0.02157, -0.0311, 0.0022], turn_deg=[6.98729, 4.22689, -11.50784], frames=11)
    right.hold(frames=37)

    run_together({'left': left, 'right': right}, frame_count=300, step=advance_frame)

perform()
