from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.47318, -0.08921, 0.28827], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.turn(rotvec_deg=[11.59556, 2.55765, 3.34809], drift_m=[-0.00232, 0.00215, 0.00251], frames=20)
    right.translate([0.00477, 0.08095, -0.0027], turn_deg=[-87.69752, 0.39825, 30.54138], frames=11)
    right.lower(meters=0.0411, drift_xy=[0.00709, 0.02688], turn_deg=[-10.67801, 11.05249, 5.09666], frames=8)
    right.hold(frames=11)
    right.lift(meters=0.03321, drift_xy=[-0.00523, 0.00756], turn_deg=[0.97269, -3.40174, 4.16893], frames=3)
    right.lift(meters=0.1486, drift_xy=[0.04538, 0.01074], turn_deg=[13.443, -5.99479, -0.93652], frames=6)
    right.translate([0.08644, -0.01978, -0.01024], turn_deg=[-9.88666, -4.04448, -13.39917], frames=7)
    right.translate([-0.00316, -0.03522, -0.02109], turn_deg=[-1.72918, 2.87089, -8.77808], frames=19)
    right.translate([-0.14118, 0.01365, -0.00519], turn_deg=[71.96129, -7.64404, 21.50194], frames=8)
    right.lower(meters=0.05941, drift_xy=[-0.0323, -0.02697], turn_deg=[16.84651, 8.09908, -4.5262], frames=6)
    right.lower(meters=0.01451, drift_xy=[-0.00149, -0.00398], turn_deg=[4.48118, 2.15148, -2.93322], frames=6)

    run_together({'right': right}, frame_count=106, step=advance_frame)

perform()
