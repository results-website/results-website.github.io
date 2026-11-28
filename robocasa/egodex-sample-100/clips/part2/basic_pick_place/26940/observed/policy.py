from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48139, -0.04034, 0.27614], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.hold(frames=16)
    right.translate([-0.00141, 0.01962, 0.01536], turn_deg=[-5.38899, 32.58378, -5.08012], frames=10)
    right.lower(meters=0.04661, drift_xy=[0.00621, 0.01757], turn_deg=[-7.96731, 14.68717, -5.22016], frames=20)
    right.translate([-0.00948, 0.07107, 0.06374], turn_deg=[6.33752, -6.82861, 9.71767], frames=10)
    right.translate([-0.02614, 0.05532, -0.05399], turn_deg=[-6.37317, 0.55666, 10.75288], frames=9)
    right.translate([0.01114, -0.03056, 0.03165], turn_deg=[12.11803, -0.86491, -2.08819], frames=9)
    right.translate([-0.0118, -0.03144, 0.03093], turn_deg=[42.78693, 13.85526, 4.39997], frames=8)

    run_together({'right': right}, frame_count=83, step=advance_frame)

perform()
