from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.40078, 0.08444, 0.28056], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.lift(meters=0.07252, drift_xy=[0.00597, 0.01662], turn_deg=[-9.1624, -0.17632, 2.70418], frames=8)
    left.translate([0.06035, -0.05536, -0.0678], turn_deg=[45.90814, 36.10029, -3.81807], frames=9)
    left.lower(meters=0.04836, drift_xy=[0.03176, -0.02367], turn_deg=[-2.21887, -8.43472, -5.51119], frames=16)
    left.hold(frames=64)
    left.lift(meters=0.05933, drift_xy=[-0.02169, 0.03046], turn_deg=[-25.35644, -13.66617, 4.39117], frames=7)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.34606, -0.26626, 0.27287], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lift(meters=0.02942, drift_xy=[-0.00341, 0.00249], turn_deg=[6.19576, -4.99202, -1.72373], frames=5)
    right.translate([0.02808, 0.07194, 0.05826], turn_deg=[5.51176, 3.85481, 7.49587], frames=5)
    right.translate([0.03759, 0.12788, -0.05708], turn_deg=[-12.27443, 35.29018, 17.90681], frames=6)
    right.translate([0.03331, 0.03813, -0.02715], turn_deg=[22.13275, 1.85847, -9.84632], frames=4)
    right.translate([0.04059, -0.05688, 0.01449], turn_deg=[34.61423, -9.21426, -29.45896], frames=11)
    right.translate([-0.00481, -0.02911, 0.00885], turn_deg=[5.32706, 1.76675, -10.21177], frames=25)
    right.translate([0.0007, 0.01676, -0.00854], turn_deg=[-0.54845, 4.84245, 10.04549], frames=38)
    right.translate([-0.09932, -0.06391, 0.06058], turn_deg=[-17.69058, -7.42162, 16.58654], frames=10)

    run_together({'left': left, 'right': right}, frame_count=105, step=advance_frame)

perform()
