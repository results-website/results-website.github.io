from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.44348, -0.05208, 0.28787], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([0.02944, 0.01912, -0.01094], turn_deg=[-7.67259, 1.3333, -0.90506], frames=11)
    right.translate([0.03731, 0.02929, -0.01261], turn_deg=[-52.9284, -48.14371, -12.66851], frames=6)
    right.translate([0.02897, 0.00555, -3e-05], turn_deg=[-16.19942, -13.28677, -6.61706], frames=11)
    right.translate([-0.07786, 0.00483, 0.00541], turn_deg=[0.16548, -1.09845, 8.38517], frames=14)
    right.open_at(frame=46)
    right.translate([0.0286, -0.01879, -0.02293], turn_deg=[3.31679, 17.15165, -7.08929], frames=28)
    right.close_at(frame=74)
    right.translate([-0.06473, 0.0316, 0.03954], turn_deg=[11.45563, -9.28061, 12.05403], frames=6)
    right.translate([-0.02816, 0.01275, -0.02996], turn_deg=[-7.53285, 14.0682, 1.18696], frames=4)
    right.translate([0.10788, -0.03497, -0.01131], turn_deg=[4.3858, 5.11104, -17.37893], frames=24)
    right.turn(rotvec_deg=[6.19485, 11.79107, 12.00513], drift_m=[-0.01498, -0.00709, -0.00025], frames=6)

    run_together({'right': right}, frame_count=111, step=advance_frame)

perform()
