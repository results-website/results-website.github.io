from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48746, -0.13456, 0.26567], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([0.00222, 0.0115, -0.00507], turn_deg=[2.51948, 3.45204, 4.07285], frames=9)
    right.open_at(frame=14)
    right.translate([-0.00772, 0.06978, 0.00381], turn_deg=[8.30793, 6.87921, 30.83505], frames=5)
    right.translate([0.00328, 0.05554, -0.01057], turn_deg=[-3.65879, 3.5601, 3.70212], frames=6)
    right.close_at(frame=40)
    right.open_at(frame=48)
    right.turn(rotvec_deg=[-11.84633, -6.45959, -3.61148], drift_m=[0.00024, 0.00158, -0.00777], frames=37)
    right.translate([-0.01256, -0.0046, 0.01232], turn_deg=[20.02556, 7.78036, 12.78329], frames=11)
    right.turn(rotvec_deg=[-16.51541, -8.09712, -10.67009], drift_m=[0.00762, -0.00091, -0.00588], frames=9)
    right.close_at(frame=106)
    right.turn(rotvec_deg=[13.04284, 6.33275, 12.08059], drift_m=[-0.0077, 0.01096, 0.00351], frames=32)
    right.open_at(frame=112)
    right.translate([-0.00039, -0.01215, 0.01205], turn_deg=[0.94016, -3.38518, -5.76722], frames=26)
    right.translate([0.00666, -0.033, 0.02438], turn_deg=[10.93814, 0.52678, -7.47105], frames=6)
    right.translate([0.02475, -0.06475, -0.03337], turn_deg=[-17.3543, 17.51199, -31.05495], frames=8)
    right.close_at(frame=155)
    right.lower(meters=0.0247, drift_xy=[0.00597, 0.00785], turn_deg=[-26.84048, 1.49852, -1.30571], frames=12)
    right.translate([-0.03215, -0.09155, 0.03555], turn_deg=[82.31179, -30.74988, 12.55597], frames=12)
    right.hold(frames=7)

    run_together({'right': right}, frame_count=181, step=advance_frame)

perform()
