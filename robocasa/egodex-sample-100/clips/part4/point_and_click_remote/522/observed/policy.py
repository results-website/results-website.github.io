from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    left_site, _ = sample_grasp_pose('left pinch site')
    left.begin(0, left_site + [0.0696, 0.04241, -0.00071], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.open_at(frame=9)
    left.translate([-0.04817, -0.04627, -0.002], turn_deg=[19.855, -11.89941, 3.74948], frames=17)
    left.translate([0.0481, 0.02947, 0.04667], turn_deg=[-54.85946, 14.67769, 1.43092], frames=13)
    left.open_at(frame=47)
    left.lift(meters=0.02298, drift_xy=[0.00532, 0.01126], turn_deg=[-11.45493, 1.12971, 1.23535], frames=23)
    left.lower(meters=0.01201, drift_xy=[-0.00641, -0.0064], turn_deg=[8.21387, -1.18043, -0.43365], frames=9)
    left.translate([-0.05589, -0.04767, -0.02425], turn_deg=[25.33248, -4.63898, -11.02428], frames=11)
    left.turn(rotvec_deg=[12.03076, -11.6897, -2.34531], drift_m=[-0.0014, -0.00166, -0.01268], frames=17)
    left.close_at(frame=99)
    left.translate([0.06323, 0.06097, -0.01272], turn_deg=[-1.16946, 4.83944, 6.90234], frames=10)
    left.translate([-0.0144, -0.0106, -0.00316], turn_deg=[1.03627, 2.67643, -4.26708], frames=19)
    left.lift(meters=0.06899, drift_xy=[-0.03187, -0.03223], turn_deg=[-16.42371, -25.61327, -2.57818], frames=10)
    left.open_at(frame=133)
    left.lower(meters=0.05577, drift_xy=[-0.0191, -0.0026], turn_deg=[29.23978, 14.16097, 1.18872], frames=7)
    left.lower(meters=0.01979, drift_xy=[-0.01316, 0.00481], turn_deg=[7.03266, 9.20737, -3.28909], frames=13)
    left.close_at(frame=151)
    left.translate([0.07424, 0.02732, 0.04744], turn_deg=[-46.4595, 8.77886, 19.49497], frames=14)
    left.open_at(frame=240)
    left.translate([0.01485, 0.02117, -0.00355], turn_deg=[9.03825, -1.90825, 14.17328], frames=100)
    left.open_at(frame=267)
    left.translate([-0.02057, -0.01826, 0.02228], turn_deg=[-13.91536, 0.26371, -11.40837], frames=12)
    left.lower(meters=0.05307, drift_xy=[0.00822, 0.01207], turn_deg=[15.91199, 14.91151, -4.07581], frames=10)
    left.open_at(frame=288)
    left.translate([0.05777, 0.07787, -0.01857], turn_deg=[22.29695, -13.94201, 11.96969], frames=8)
    left.close_at(frame=294)
    left.translate([-0.00895, -0.0152, 0.01389], turn_deg=[-10.7588, -1.37738, -7.43333], frames=6)

    run_together({'left': left}, frame_count=300, step=advance_frame)

perform()
