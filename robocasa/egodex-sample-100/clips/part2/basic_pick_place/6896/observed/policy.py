from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.52295, -0.18672, 0.25625], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.0044, 0.01022, -0.00139], turn_deg=[5.33055, 6.27292, 4.42912], frames=14)
    right.translate([-0.05467, 0.09325, 0.07523], turn_deg=[0.6298, -6.2535, 13.2354], frames=8)
    right.translate([-0.0128, 0.11226, 0.0106], turn_deg=[-18.71006, 4.94562, 6.25551], frames=10)
    right.translate([-0.00347, 0.07938, -0.04433], turn_deg=[-8.7261, 6.56189, 3.87254], frames=8)
    right.lower(meters=0.06212, drift_xy=[-0.00804, 0.03497], turn_deg=[-4.99736, 6.75047, 4.25397], frames=9)
    right.lift(meters=0.01629, drift_xy=[0.00235, -0.00518], turn_deg=[4.54156, -2.48218, 1.14496], frames=5)
    right.translate([0.02891, -0.06202, 0.06154], turn_deg=[6.26326, -5.84335, -9.33625], frames=8)
    right.translate([0.01844, -0.0612, -0.02135], turn_deg=[1.50827, 1.70131, -6.40545], frames=7)
    right.lower(meters=0.03916, drift_xy=[-0.00597, -0.0209], turn_deg=[-3.59235, 3.90106, -1.67702], frames=8)
    right.translate([-0.0017, -0.04518, 0.03576], turn_deg=[10.79054, -6.02395, -3.47179], frames=11)

    run_together({'right': right}, frame_count=89, step=advance_frame)

perform()
