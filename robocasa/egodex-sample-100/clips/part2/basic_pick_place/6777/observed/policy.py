from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.49306, -0.15014, 0.26294], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lift(meters=0.02279, drift_xy=[-0.00207, 0.0072], turn_deg=[0.61521, -1.35405, 0.99374], frames=9)
    right.lift(meters=0.08578, drift_xy=[-0.04092, 0.06498], turn_deg=[4.62906, -9.25054, 12.36869], frames=7)
    right.translate([-0.03695, 0.07037, -0.0205], turn_deg=[-7.73455, 5.16332, 12.40385], frames=7)
    right.lower(meters=0.10919, drift_xy=[-0.00971, 0.00877], turn_deg=[-20.92942, 24.26105, -3.57207], frames=13)
    right.hold(frames=14)
    right.lift(meters=0.08946, drift_xy=[0.05619, 0.0246], turn_deg=[1.58682, -9.30862, -3.43317], frames=10)
    right.lower(meters=0.10004, drift_xy=[0.02661, 0.02532], turn_deg=[-9.55841, 9.33018, -5.08579], frames=12)
    right.lift(meters=0.09813, drift_xy=[0.00194, -0.05381], turn_deg=[18.39178, -18.27929, 0.95562], frames=11)
    right.translate([0.01894, -0.09224, -0.05216], turn_deg=[8.44453, -15.28012, -11.45029], frames=9)
    right.hold(frames=11)

    run_together({'right': right}, frame_count=104, step=advance_frame)

perform()
