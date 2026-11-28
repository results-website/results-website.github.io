from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48064, -0.13603, 0.27514], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.open_at(frame=7)
    right.translate([-0.0286, 0.12112, 0.00465], turn_deg=[-35.60103, -14.6086, 19.95954], frames=11)
    right.translate([-0.00348, 0.03949, -0.04109], turn_deg=[-26.76222, -1.92862, 10.09481], frames=8)
    right.close_at(frame=27)
    right.lift(meters=0.11032, drift_xy=[0.05857, 0.00363], turn_deg=[15.89302, -1.07927, 0.31814], frames=8)
    right.translate([0.06024, -0.01559, 0.01672], turn_deg=[3.34398, -4.75859, -5.28856], frames=5)
    right.lower(meters=0.04469, drift_xy=[-0.01425, -0.02182], turn_deg=[5.18421, -13.44382, -6.24144], frames=13)

    run_together({'right': right}, frame_count=46, step=advance_frame)

perform()
