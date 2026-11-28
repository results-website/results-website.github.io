from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    left.begin(0, [0.56769, 0.09209, 0.27276], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lower(meters=0.07521, drift_xy=[0.00697, -0.02443], turn_deg=[31.15244, 26.49481, -6.07108], frames=7)
    left.lift(meters=0.0893, drift_xy=[-0.03856, -0.01001], turn_deg=[-42.69046, -21.31245, -15.1995], frames=8)
    left.translate([-0.0487, -0.04121, -0.00485], turn_deg=[8.3117, -7.05604, -21.69431], frames=10)
    left.turn(rotvec_deg=[7.68646, -12.59034, 4.61567], drift_m=[-0.00651, -0.00713, -0.00639], frames=19)
    left.close_at(frame=51)
    left.open_at(frame=101)
    left.close_at(frame=131)
    left.turn(rotvec_deg=[-5.36923, 32.3031, -17.07134], drift_m=[-0.00708, -0.01443, 0.00037], frames=92)

    run_together({'left': left}, frame_count=137, step=advance_frame)

perform()
