from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [0.01063, -0.13013, 0.06172], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=5)
    right.translate([-0.02021, 0.08765, -0.02036], turn_deg=[-29.13569, 1.62424, 20.85994], frames=11)
    right.close_at(frame=20)
    right.translate([0.01047, 0.04433, -0.03741], turn_deg=[-25.68284, -3.72894, 9.25665], frames=10)
    right.lift(meters=0.13125, drift_xy=[0.05332, -0.01635], turn_deg=[14.07632, -13.65642, -9.32139], frames=9)
    right.translate([0.07701, -0.04953, 0.01107], turn_deg=[6.47096, -11.89923, -12.04542], frames=8)
    right.translate([-0.05488, 0.02875, 0.01251], turn_deg=[7.24664, -5.71223, 12.74631], frames=10)
    right.lower(meters=0.12414, drift_xy=[-0.08575, 0.03854], turn_deg=[0.39942, 21.08716, 18.73885], frames=10)
    right.turn(rotvec_deg=[8.00962, 6.28312, -4.9025], drift_m=[0.00399, -0.01363, -0.00088], frames=19)

    run_together({'right': right}, frame_count=78, step=advance_frame)

perform()
