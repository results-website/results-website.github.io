from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48368, -0.00489, 0.2579], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lower(meters=0.01699, drift_xy=[-0.00581, 0.00309], turn_deg=[-15.80036, 8.38401, 11.97821], frames=299)

    run_together({'right': right}, frame_count=300, step=advance_frame)

perform()
