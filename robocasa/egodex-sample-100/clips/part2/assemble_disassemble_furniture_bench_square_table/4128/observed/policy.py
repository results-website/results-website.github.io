from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    left.begin(0, [0.53451, 0.09238, 0.30164], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.lower(meters=0.08575, drift_xy=[-0.00511, -0.03724], turn_deg=[49.38254, 15.59404, -7.94585], frames=9)
    left.lift(meters=0.07428, drift_xy=[-0.02628, -0.02018], turn_deg=[-42.86607, -4.30285, -7.41678], frames=7)
    left.translate([-0.0409, -0.0456, -0.01105], turn_deg=[3.44071, -10.65209, -13.60665], frames=11)
    left.open_at(frame=38)
    left.turn(rotvec_deg=[13.40193, -3.64102, 14.55388], drift_m=[0.01575, 0.00329, -0.00806], frames=13)
    left.close_at(frame=46)
    left.translate([0.02346, 0.03125, -0.01993], turn_deg=[-10.27939, 14.72267, -3.43186], frames=8)
    for _ in range(2):
        left.stroke([-0.02658, -0.03475, 0.01254], turn_deg=[-1.04661, -0.90524, -0.82267], frames=7.5006)
        left.stroke([0.0205, 0.03071, -0.00637], turn_deg=[-1.46505, -1.26717, -1.15158], frames=10.499399999999998)
    left.translate([-0.02467, -0.03142, 0.01519], turn_deg=[0.44493, -0.2201, -0.70258], frames=7)
    left.lower(meters=0.01694, drift_xy=[0.01169, 0.0034], turn_deg=[7.73681, 0.3936, 1.17233], frames=12)

    run_together({'left': left}, frame_count=104, step=advance_frame)

perform()
