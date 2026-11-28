from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.47323, 0.01436, 0.30879], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.lower(meters=0.01334, drift_xy=[-0.00158, -0.00108], turn_deg=[-1.41963, 5.34527, -2.20085], frames=15)
    right.lower(meters=0.04676, drift_xy=[0.00809, -0.01197], turn_deg=[-11.74709, 6.28586, -5.49178], frames=9)
    right.close_at(frame=32)
    right.translate([-0.00102, -0.00376, -0.00803], turn_deg=[-4.18387, 0.27304, -0.22311], frames=29)
    right.lift(meters=0.11444, drift_xy=[0.0071, -0.00422], turn_deg=[-1.49944, -3.55148, -1.81233], frames=15)
    right.translate([0.08615, -0.1128, -0.03596], turn_deg=[2.09741, 4.2624, -22.29691], frames=15)
    right.lower(meters=0.04972, drift_xy=[0.00331, -0.01559], turn_deg=[1.39796, 3.96199, -3.55031], frames=10)

    run_together({'right': right}, frame_count=94, step=advance_frame)

perform()
