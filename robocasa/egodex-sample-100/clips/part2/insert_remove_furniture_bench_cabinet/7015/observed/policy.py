from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [0.03, -0.16012, 0.12643], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lower(meters=0.02372, drift_xy=[0.00144, 0.01728], turn_deg=[-6.79627, 7.38424, 5.35296], frames=3)
    right.open_at(frame=5)
    right.lower(meters=0.12774, drift_xy=[-0.02646, 0.08039], turn_deg=[-38.78991, 26.11627, 20.14239], frames=6)
    right.translate([-0.03319, 0.07912, -0.01605], turn_deg=[-6.43095, -13.2178, 19.27363], frames=7)
    right.close_at(frame=24)
    right.lift(meters=0.04354, drift_xy=[0.02984, -0.01924], turn_deg=[27.76529, -6.52739, -8.81991], frames=8)
    right.translate([0.04497, -0.0851, 0.04987], turn_deg=[77.27873, 37.17828, -19.48464], frames=5)
    right.translate([0.01072, -0.03574, -0.00536], turn_deg=[29.02895, 13.57744, -2.57868], frames=3)
    right.turn(rotvec_deg=[-2.27984, 4.61527, 9.68729], drift_m=[-0.00152, 0.00843, 0.00122], frames=11)
    right.translate([-0.02978, 0.05521, -0.02598], turn_deg=[-79.70811, -26.34404, 32.25372], frames=8)
    right.lift(meters=0.0232, drift_xy=[-0.0083, -0.02041], turn_deg=[-12.94967, -8.15699, 5.37246], frames=10)

    run_together({'right': right}, frame_count=62, step=advance_frame)

perform()
