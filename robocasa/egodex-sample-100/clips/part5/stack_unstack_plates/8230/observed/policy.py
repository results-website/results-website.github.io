from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.3257, -0.07437, 0.27574], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00641, 0.1318, -0.03762], turn_deg=[-32.37497, 9.81254, 5.0129], frames=12)
    right.translate([0.00464, 0.01832, 0.01524], turn_deg=[0.85335, -10.82775, 4.54042], frames=4)
    right.close_at(frame=22)
    right.lift(meters=0.09965, drift_xy=[0.06739, -0.03417], turn_deg=[36.31826, -4.86369, -10.26358], frames=7)
    right.translate([0.06827, -0.0315, -0.03854], turn_deg=[-14.74424, 7.53413, -12.93857], frames=5)
    right.lower(meters=0.04244, drift_xy=[0.00455, -0.00634], turn_deg=[-2.77259, 19.10295, -2.02514], frames=4)
    right.translate([-0.13107, 0.0048, -0.02339], turn_deg=[-12.40495, 20.04045, -1.77958], frames=10)
    right.lift(meters=0.09296, drift_xy=[0.02999, 0.03413], turn_deg=[13.59785, -37.44562, 8.46841], frames=7)
    right.close_at(frame=51)
    right.translate([0.12343, -0.03093, -0.06315], turn_deg=[0.41195, 6.91213, -7.95307], frames=7)
    right.lower(meters=0.022, drift_xy=[0.00411, -0.01788], turn_deg=[9.87494, 21.47621, -2.02983], frames=3)
    right.translate([-0.0151, -0.11263, -0.0155], turn_deg=[-15.02469, 15.91691, -30.46963], frames=8)
    right.translate([0.02088, 0.01765, 0.02712], turn_deg=[-9.17997, -18.3371, 4.49014], frames=6)
    right.translate([0.01514, 0.06806, -0.00261], turn_deg=[1.83165, -10.87802, 20.78257], frames=8)
    right.lower(meters=0.01317, drift_xy=[-0.00548, -0.00905], turn_deg=[0.47223, 1.51969, 1.42719], frames=6)
    right.translate([-0.01001, -0.04702, 0.04667], turn_deg=[53.55135, -19.47207, -3.82929], frames=7)
    right.translate([-0.00244, -0.01152, 0.00551], turn_deg=[6.41109, -1.82757, -0.06163], frames=6)

    run_together({'right': right}, frame_count=101, step=advance_frame)

perform()
