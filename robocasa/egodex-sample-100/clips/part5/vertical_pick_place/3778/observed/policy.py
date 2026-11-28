from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48954, -0.06311, 0.29752], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.translate([-0.01036, 0.09874, -0.01749], turn_deg=[-65.09395, -1.51872, 33.71244], frames=9)
    right.lower(meters=0.03951, drift_xy=[-0.00109, 0.01985], turn_deg=[-26.24716, 13.7898, 2.76766], frames=12)
    right.lift(meters=0.07713, drift_xy=[0.00589, -0.01878], turn_deg=[3.33734, -9.2838, 1.06284], frames=4)
    right.translate([0.06807, -0.08128, 0.09773], turn_deg=[5.9612, -3.51253, -19.82237], frames=5)
    right.translate([0.03752, -0.06998, -0.04935], turn_deg=[-10.46532, 10.61247, -17.08466], frames=7)
    right.hold(frames=7)
    right.translate([-0.03208, 0.04591, 0.01823], turn_deg=[5.21387, -10.38223, 9.04191], frames=6)
    right.translate([-0.09791, 0.09405, -0.06791], turn_deg=[37.20482, -18.52656, 20.8571], frames=8)
    right.translate([0.00786, -0.02214, -0.02165], turn_deg=[35.85672, 8.07131, -6.32657], frames=12)

    run_together({'right': right}, frame_count=71, step=advance_frame)

perform()
