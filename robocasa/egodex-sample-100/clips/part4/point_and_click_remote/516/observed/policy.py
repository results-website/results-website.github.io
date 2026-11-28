from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    left_site, _ = sample_grasp_pose('left pinch site')
    left.begin(0, left_site + [-0.00048, 0.0113, -0.00022], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.turn(rotvec_deg=[-7.66417, 10.63331, -1.95793], drift_m=[0.00173, -0.00057, -0.01038], frames=9)
    left.lift(meters=0.06279, drift_xy=[0.00095, -0.02179], turn_deg=[-47.3129, 2.6069, -7.91076], frames=17)
    left.close_at(frame=47)
    left.translate([-0.0098, -0.00537, 0.00725], turn_deg=[-0.73799, -7.04159, -3.72156], frames=89)
    left.open_at(frame=119)
    left.lower(meters=0.06798, drift_xy=[0.02028, 0.03098], turn_deg=[40.13446, 4.24389, 19.68341], frames=17)
    left.translate([0.04901, 0.06916, -0.01194], turn_deg=[14.35481, -3.92533, 5.73114], frames=13)
    left.open_at(frame=184)
    left.translate([-0.00142, -0.01048, 0.01071], turn_deg=[-4.718, -4.06963, -0.89042], frames=39)
    left.translate([-0.05598, -0.05752, 0.0027], turn_deg=[1.19595, 6.86421, -14.65505], frames=13)
    left.close_at(frame=200)
    left.lift(meters=0.039, drift_xy=[-0.00827, -0.03138], turn_deg=[-45.21136, 11.89592, -8.99096], frames=8)
    left.lift(meters=0.04943, drift_xy=[-0.00957, 0.0066], turn_deg=[-34.68992, 16.12187, -10.75651], frames=21)
    left.translate([0.03574, 0.01675, -0.03671], turn_deg=[30.61374, -9.76299, 22.6412], frames=73)

    run_together({'left': left}, frame_count=300, step=advance_frame)

perform()
