from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.41026, -0.02086, 0.2645], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.hold(frames=47)
    right.lift(meters=0.11047, drift_xy=[0.04047, -0.00614], turn_deg=[-0.25356, -8.43666, -2.32733], frames=13)
    right.translate([0.01321, 0.07546, -0.03996], turn_deg=[-42.76006, 1.81992, 9.33652], frames=10)
    right.translate([0.11786, 0.11699, -0.04098], turn_deg=[-6.20328, 7.30325, -2.32805], frames=11)
    right.translate([0.0308, 0.02043, -0.00702], turn_deg=[-1.54844, 0.45251, -1.82022], frames=5)
    right.lower(meters=0.04181, drift_xy=[0.01634, 0.02621], turn_deg=[-8.82902, -7.45138, -2.98977], frames=55)
    right.lift(meters=0.0961, drift_xy=[-0.03086, -0.03821], turn_deg=[9.15191, -6.66176, 9.30235], frames=13)
    right.translate([-0.10676, -0.13992, 0.0146], turn_deg=[1.21777, 0.08969, 0.22631], frames=12)
    right.translate([0.01073, -0.09369, -0.00541], turn_deg=[0.98588, 0.18451, -9.73382], frames=13)
    right.translate([0.06139, -0.00374, -0.02743], turn_deg=[-0.6555, 0.69407, -0.27344], frames=8)
    right.lower(meters=0.07676, drift_xy=[0.01934, 0.00383], turn_deg=[-10.70203, 3.74782, -2.11747], frames=14)
    right.lift(meters=0.02736, drift_xy=[-0.00903, -0.00435], turn_deg=[3.47687, 3.65175, -0.24294], frames=19)
    right.lift(meters=0.05791, drift_xy=[-0.00223, 0.01625], turn_deg=[21.75718, -12.8442, -0.09552], frames=8)
    right.translate([-0.04485, 0.00698, 0.04387], turn_deg=[19.9293, -6.82125, 3.36868], frames=5)
    right.translate([-0.0837, 0.01733, 0.00147], turn_deg=[15.62079, -0.70855, 5.46501], frames=5)
    right.lower(meters=0.10042, drift_xy=[-0.03351, 0.01884], turn_deg=[1.71624, 17.00204, 3.90214], frames=12)
    right.lower(meters=0.01491, drift_xy=[0.0023, 0.00045], turn_deg=[-5.09368, 0.56956, 0.39483], frames=60)

    run_together({'right': right}, frame_count=311, step=advance_frame)

perform()
