from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48218, -0.04523, 0.31685], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.00904, 0.06068, -0.05528], turn_deg=[-34.83103, 13.73422, 22.74864], frames=14)
    right.translate([0.01633, -0.06342, -0.01258], turn_deg=[-6.14129, 2.53536, -25.57346], frames=14)
    right.translate([-0.00624, 0.04948, 0.01064], turn_deg=[-3.43972, -6.06104, 20.10295], frames=23)
    right.translate([-0.02229, 0.05708, 0.00107], turn_deg=[-0.86695, -1.48843, 18.33651], frames=9)
    right.translate([0.01799, -0.03176, -0.01725], turn_deg=[-3.6342, 6.13572, -16.80502], frames=11)
    right.lift(meters=0.03366, drift_xy=[-0.0133, 0.01006], turn_deg=[17.38931, -4.85027, 7.92072], frames=8)

    run_together({'right': right}, frame_count=80, step=advance_frame)

perform()
